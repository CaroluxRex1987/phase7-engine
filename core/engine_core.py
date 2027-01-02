import math
import pandas as pd
from typing import Dict, Any, Optional, List
import json
import os
import logging
import tempfile
import traceback

from . import config
from data.data_fetcher import data_fetcher
from data import validation
from indicators.indicators import add_technical_indicators, unbacked_candle
from structure.structure import calculate_structure
from indicators.trend_readings import compute_trend_readings
from indicators.activity import read_activity
from models.bias_engine import (
    calculate_dynamic_regime,
    direction_from_emas,
    plan_side,
)
from models.risk_model import RiskModel
# Entry 9, 20 December 2026: the module, for the floor's two constants and
# t1_net_percent -- read as attributes, so neither number is a second copy here.
from models import risk_model as risk_model_module
from models.entry_model import generate_entry_signals, calculate_entry_quality
# Stage 3 of the redesign: the module, for its constants and read_trigger. A
# fingerprinted constant imported by name would be a second, unlisted copy
# (tests/test_fingerprint_names_every_constant.py).
from models import entry_model
from models.exit_model import build_exit_watch
# Entry 72, 20 December 2026: the module, for the state key and its reader.
from models import exit_model
from core import lineage
from core import decision_log
from core import code_fingerprint
from models.btc_context import (compute_correlation_beta, classify_correlation,
                                classify_stress, name_missing_readings)
from models.decision_model import asset_name
from core.panel_render import plan_is_withheld
from utils.plotting import plot_engine_chart

logger = logging.getLogger(__name__)


# ============================================================
# 4h ONLY -- the guard of B5, 26 November 2026
# ============================================================
#
# DECISIONS, "Ruling, 20 October 2026 -- B5: 4h only for now, and a guard
# refuses any other timeframe". The volatility bands and the stop limits are
# percentages of price whatever the timeframe, and have been used on 4h
# candles only: on AERO's daily candles every bar read EXTREME VOLATILITY.
# So no timeframe but this one is decided on until it has thresholds of its
# own, ruled with evidence.
#
# A constant here, not a setting in config.py beside TIMEFRAME, so that
# changing config.TIMEFRAME cannot also change what is allowed: a run on
# another timeframe needs this line changed, which is a code change and a
# ruling. Exact match: "4H" and " 4h" are refused too (finding 26, the bar
# table is case-sensitive). The macro series' own timeframe
# (config.MACRO_TIMEFRAME, "1d") is not what B5 is about and is not checked.
DECISION_TIMEFRAME = "4h"

# ENTRY 71, 20 December 2026: the names an IndicatorFailure carries for the 4h
# SuperTrend -- "SuperTrend" when the calculation raised, and either name when
# indicators/indicators.py's decision-bar sweep found a column unreadable.
# What the 4h frame records for them, and why, is in section 2 of run().
STRUCT_SUPERTREND_COLUMNS = ("SuperTrend", "ST_Direction")

# 27 December 2026: what the coin is traded against in the pair whose turnover
# the liquidity floor is read from. SUIUSDT is decided on, and SUIUSDC's
# turnover says whether a customer in the EEA could have traded it. See gate 7
# in run(), and above LIQUIDITY_FLOOR_USDC in models/entry_model.py.
FLOOR_QUOTE = "USDC"


# ============================================================
# VALIDATION'S TWO PARTS -- volume_agreement REMOVED, macro_agreement
# REDUCED TO ITS NOTE, at the redesign's stage 5, 15 November 2026
# ============================================================
#
# validation_score was 50, plus macro_agreement's delta (+10 agreeing, -20
# disagreeing, 0 with nothing to compare) and volume_agreement's (+15
# supporting, -25 against or on either warning label, 0 otherwise), banded
# into validation_state at 70 and 45. Ruling 2 of 25 October 2026 takes
# macro out of the validation score and makes it a gate on LONG (gate 6,
# built at stage 3), and the draft's section 4 removes validation_score,
# validation_state and validation_note from the decision with H1's branch,
# whose inputs they were. All three leaves go here.
#
# WHY THE SCORE GOES AND NOT JUST ITS NAME. Its two parts are each a
# comparison between two readings the panel already prints: the bias
# against MACRO TREND, and the bias against VOLUME. Banding that into a
# 0-100 number and a STRONG/NEUTRAL/WEAK word presented the comparison as a
# third measurement. Its own history is the argument: the macro half
# printed a sentence that contradicted MACRO TREND (2 September 2026, the
# finding this comment replaces), and the volume half scored STRONG BEARISH
# DISTRIBUTION as +15 towards a BULLISH validation because it matched the
# word STRONG and ignored the direction (5 September 2026). Both were
# direction-blind tests producing a directional claim, and both were found
# by running the engine rather than by review.
#
# WHAT SURVIVES, AND WHERE IT WENT.
#
#   The macro COMPARISON is now gate 6 -- no LONG while the daily trend is
#   BEARISH (stage 3, models/entry_model.py). A refusal there is a blocker
#   with its own label, NO-TRADE (MACRO AGAINST), not a number.
#
#   The macro NOTE stays, as the draft's section 4 asks: "the macro note
#   stays on the panel as information beside gate 6". It needed a home in
#   the decision object to reach the panel at all, so it is recorded as the
#   top-level leaf `macro_note`, beside `macro_bias`, which is the reading
#   it is about -- not in `risk`, where validation_note was and where a
#   macro note does not belong. One leaf added; the draft's section 13.3
#   does not list it.
#
#   The VOLUME comparison survives nowhere, by ruling 2's own words: volume
#   enters the redesign as the two gates of 31 October (the liquidity floor
#   and the trigger's volume, both built at stage 3), and the panel's VOLUME
#   line still prints structure.py's sentiment label. volume_agreement and
#   its weights are gone.
#
# macro_agreement returns the note ALONE now. Keeping the delta beside it
# with no reader is the unreachable-value shape this project keeps finding;
# the +10/-20 are in this comment, which is the record of them.


def macro_agreement(macro_bias, raw_bias):
    """
    How the higher timeframe stands relative to this run's bias, as one
    sentence for the panel.

    AUDIT FINDING (2 September 2026), found by running the engine, and the
    reason this is a function rather than four inline branches. The panel
    printed, four lines apart:

        MACRO TREND: BULLISH
        ...
        Validation Notes:
         - The higher timeframe is neutral.

    Two claims about the same thing, in one panel, and the second one
    false. The block had three branches -- agrees, disagrees, and an else
    that said "The higher timeframe is neutral." That else covered two
    different situations: the macro really is neutral, where the sentence
    is true, and the macro has a direction while the BIAS is neutral, where
    it describes the bias and attributes it to the macro. On a neutral-bias
    run the panel contradicted its own MACRO TREND line every time.

    Extracted so the four cases can be tested directly; inline, the only
    way to reach the false branch was to find market data that produced a
    neutral bias under a directional macro.
    """
    macro = str(macro_bias).upper()
    macro_up = "BULLISH" in macro
    macro_down = "BEARISH" in macro
    bias_up = raw_bias == "BULLISH"
    bias_down = raw_bias == "BEARISH"

    if (macro_up and bias_up) or (macro_down and bias_down):
        return "The higher timeframe agrees with this bias."

    if (macro_up and bias_down) or (macro_down and bias_up):
        return "The higher timeframe disagrees with this bias."

    if not (macro_up or macro_down):
        return "The higher timeframe is neutral."

    # The macro has a direction and the bias does not. Naming the macro read
    # here matters: the operator can see MACRO TREND on the panel above and
    # check this sentence against it.
    return (
        f"The bias is neutral, so there is nothing for the higher timeframe "
        f"({macro}) to agree or disagree with."
    )


class Phase7Engine:
    """
    Phase‑7 Structural Quant Engine
    Main orchestrator for:
        - Data & Macro Confluence (MTF)
        - Indicators
        - Structure & Volume Sentiment
        - Trend Readings & Direction
        - Entry Quality, Risk & Exit
        - Charting
        - BTC Market Context (informational only)

    SEQUENCE ITEM 5b: this class no longer renders. It returns a decision
    object; SignalRouter assembles the final one and renders it. That was
    already the intent — signal_router.py:83 says so in a comment, and it was
    the only caller — but engine_core kept a render path that no entry point
    reached. See the run() docstring for why leaving it in place became
    actively wrong once compute_exit was removed.
    """

    def __init__(self) -> None:
        # FINDING 18, 27 September 2026: self.bias_state_machine and
        # self.btc_bias_state_machine were built here, the second "tracked
        # independently ... with their own history of confirmations". Neither
        # kept a history: transition() never read its previous state, and an
        # instance lived one run. Both labels then came from
        # models.bias_engine.bias_label, which had no state.
        # THE REDESIGN'S STAGE 2, 14 November 2026: bias_label is gone too.
        # Each label is the direction itself (models/bias_engine.py,
        # direction_from_emas).
        self.risk_model = RiskModel()
        # SEQUENCE ITEM 6: _indicator_cache, _structure_cache and
        # _max_cache_size lived here. See the run() docstring for why they went.

    def _validate_dataframe(self, df: Optional[pd.DataFrame], required_columns: List[str], context: str = "") -> bool:
        """
        Validate DataFrame has required columns and sufficient data length.
        """
        if df is None or df.empty:
            logger.error(f"DataFrame validation failed - empty or None DataFrame in {context}")
            return False

        if len(df) < 20:
            logger.error(f"DataFrame validation failed - insufficient data ({len(df)} rows) in {context}")
            return False

        missing_cols = [col for col in required_columns if col not in df.columns]
        if missing_cols:
            logger.error(f"DataFrame validation failed - missing columns {missing_cols} in {context}")
            return False

        return True

    # SEQUENCE ITEM 6: _manage_cache (FIFO eviction at 15 entries) was here.
    # It was correct code serving two caches that never returned a hit in any
    # production path.

    # ============================================================
    # C3 BUILD: cross-run state persistence
    # ============================================================
    #
    # Two of the Exit Watch flags (SuperTrend flip, bias flip) are only
    # meaningful as a COMPARISON against the previous run. This tool is
    # normally invoked as a fresh command each time rather than left running
    # continuously, so in-memory instance state doesn't survive between
    # runs -- it has to be a small file on disk instead. Defensive by design: a missing or corrupt state file
    # just means "nothing to compare against yet," never a crash.

    @staticmethod
    def _is_live_run() -> bool:
        """
        B6, 6 October 2026: True only when this run's candles come from the
        live exchange -- no pinned source is set.

        A PHASE7_PINNED_DATA that does not name a directory makes
        pinned_source() raise. That is a broken pinned request, not a live
        run, so it answers False: nothing is read from or written to the
        live record on its account. The fetch then fails on the same error
        and the run ends there, as it did before this method existed.
        """
        try:
            return data_fetcher.pinned_source() is None
        except Exception:
            return False

    def _state_path(self, symbol: str, timeframe: str, records_dir: str) -> str:
        # SEQUENCE ITEM 14: was getattr(config, "LOG_DIR", "Logs/"). A
        # fallback for a name config always defines is a second, undeclared
        # setting that only takes effect when the first goes missing — so a
        # deleted or misspelled config entry relocates the engine's output
        # silently instead of failing where it can be seen.
        #
        # B6, 6 October 2026 (the ruling of 5 October, point 6): the
        # directory is the run's records directory, which run() decides once
        # from the run's source -- config.LOG_DIR for a live run, its pinned/
        # subdirectory otherwise (decision_log.records_dir). It was always
        # config.LOG_DIR, so a run on pinned candles left its state for the
        # next live run to compare against: on 6 September the first live
        # run's Exit Watch read its prior state from a pinned run 27 seconds
        # earlier, comparing live AERO with a synthetic series. Required,
        # with no default, for the reason given above: a default would be a
        # second way to choose the directory.
        return os.path.join(records_dir, f"phase7_state_{symbol}_{timeframe}.json")

    # ============================================================
    # AUDIT FINDINGS 6 AND 7 -- Items 5 (Reproducibility) and 6
    # (Traceability), the last Critical.
    #
    # Item 6 was raised from Major to Critical by Viktor's ruling of 29
    # August 2026, which is what makes it the finding holding the release
    # gate shut: "no output of this engine may be relied on for a real
    # trading decision while any Critical Tier 1 finding stands unresolved."
    #
    # What sequence item 12 built was a decision log: what the engine
    # concluded, plus a five-field fingerprint of what it saw. What the
    # re-audit asked for is the chain underneath the conclusion --
    #
    #   decision <- decision components <- normalized signals <- raw signals
    #            <- indicators <- validated market data <- raw source data
    #
    # -- and enough of the input to rebuild the run rather than merely
    # describe it. The three methods below collect the middle links; the
    # ends are the input hash (core/lineage.py) and the archive.
    #
    # Every one of them is read-only over frames the analysis already
    # produced. Nothing here can change a decision, which is deliberate:
    # an audit trail that can alter the thing it records is not one.
    # ============================================================

    @staticmethod
    def _decision_bar_row(df) -> Dict[str, Any]:
        """
        Every column's value at the decision bar -- the last row, the one the
        analysis is actually made on.

        Read off the frame rather than re-listed by name, so an indicator
        added later is recorded without anyone remembering to add it here. A
        hand-maintained list of what to record is a list that goes stale, and
        this project has already fixed that defect twice: seven config
        constants that were fingerprinted but read by nothing (sequence item
        14), and a guard list that named two indicators when the defect had
        five (Finding 3).
        """
        out: Dict[str, Any] = {}
        if df is None or len(df) == 0:
            return out
        try:
            row = df.iloc[-1]
        except Exception:
            return out
        for name in df.columns:
            try:
                value = row[name]
            except Exception:
                continue
            try:
                as_float = float(value)
            except (TypeError, ValueError):
                out[str(name)] = str(value)
                continue
            # A non-finite value is recorded as None rather than as the string
            # "nan": this record is read back as JSON, and "nan" in a numeric
            # field is the exact defect Observation 5 named in the panel.
            out[str(name)] = as_float if math.isfinite(as_float) else None
        return out

    @staticmethod
    def _decision_bar_value(df, column) -> Optional[float]:
        """
        One column's value at the decision bar, as a finite float; None when
        the column is absent or the cell is not a finite number.

        For a reader that must tell "not measured" from a reading, and names
        the column when it is not (the direction, stage 2 of the redesign).
        A failed indicator leaves no column (indicators/indicators.py), so
        absent and not-a-number are the same answer here.
        """
        if df is None or len(df) == 0 or column not in df.columns:
            return None
        try:
            value = float(df[column].iloc[-1])
        except (TypeError, ValueError):
            return None
        return value if math.isfinite(value) else None

    @staticmethod
    def _bar_value(df, column, position) -> Optional[float]:
        """
        _decision_bar_value for another row: `position` counts from the end,
        -1 the decision bar, -2 the candle before it. None when the frame has
        no such row. (Stage 3 of the redesign: the previous candle's close,
        for the trigger.)
        """
        if (df is None or column not in df.columns
                or position >= 0 or len(df) < -position):
            return None
        try:
            value = float(df[column].iloc[position])
        except (TypeError, ValueError):
            return None
        return value if math.isfinite(value) else None

    @staticmethod
    def _bar_values_before_decision(df, column, count) -> List[Any]:
        """
        `column` on up to `count` candles before the decision bar, oldest
        first, each cell as the frame holds it: the reader decides what is a
        reading (models/entry_model.py, read_trigger, which refuses a median
        over fewer than it asked for or over a cell that is not a number).
        Empty when the column is absent.
        """
        if df is None or column not in df.columns or len(df) < 2:
            return []
        cells = df[column].iloc[-(int(count) + 1):-1].tolist()
        out: List[Any] = []
        for cell in cells:
            try:
                out.append(float(cell))
            except (TypeError, ValueError):
                out.append(None)
        return out

    @staticmethod
    def _frame_summary(df, digest) -> Dict[str, Any]:
        """One input frame, identified rather than described."""
        if df is None:
            return {"sha256": None, "rows": 0, "first_candle": None, "last_candle": None}
        return {
            "sha256": digest,
            "rows": int(len(df)),
            "columns": sorted(str(c) for c in df.columns),
            "first_candle": str(df.index[0]) if len(df) else None,
            "last_candle": str(df.index[-1]) if len(df) else None,
        }

    @staticmethod
    def _last_closed(df, count):
        """
        The last `count` rows of a fetched frame, or all when it has fewer.

        2 January 2027 (DECISIONS, that date, point 2). A series is
        asked for with one candle more than is decided on, for the one still
        forming, which the fetcher drops. A reply without it, and every pinned
        file, has none to drop and left one closed candle too many: 201 daily
        ones where 200 were decided, 31 of the floor's where 30 were. The
        attributes are carried by hand; pandas does not promise to.
        """
        if df is None or len(df) <= count:
            return df
        cut = df.iloc[-count:].copy()
        cut.attrs = dict(df.attrs)
        return cut

    @staticmethod
    def _decision_candle(df, timeframe) -> Optional[Dict[str, Any]]:
        """
        FINDING 16, 26 September 2026: which candle this series decided on.

        Viktor's ruling, point 4: the decision log records, for each series,
        the decision candle's open time and whether a forming candle was
        dropped. Read from the frame exactly as get_tf returned it, before any
        indicator column exists, because pandas does not reliably carry
        `.attrs` through the operations that follow.

          open_time                the decision candle's open time (UTC)
          close_time               open_time plus one bar; None for a
                                   timeframe the bar-length table does not list
          exchange_marked_closed   True on a live fetch: OKX had marked that
                                   candle as closed, and a run without its
                                   mark is refused (27 December 2026; until
                                   then this was exchange_close_time, MEXC's
                                   own end of the candle). None for pinned
                                   data
          forming_candles_dropped  0, 1 or (at a boundary, clocks apart) 2 on
                                   a live fetch; None for pinned data, where
                                   the question cannot be asked
          live_price               the forming candle's close -- information
                                   only, read by nothing that decides; None
                                   when none was dropped, or its close could
                                   not be read
          basis                    "live" or "pinned"

        None for a series that never became usable, as its input hash is.
        """
        if df is None or len(df) == 0:
            return None
        info = df.attrs.get("candles") or {}
        open_time = df.index[-1]
        bar = validation.bar_length(timeframe)
        return {
            "open_time": str(open_time),
            "close_time": str(open_time + bar) if bar is not None else None,
            "exchange_marked_closed": info.get("exchange_marked_closed"),
            "forming_candles_dropped": info.get("forming_candles_dropped"),
            "live_price": info.get("live_price"),
            "basis": info.get("basis"),
        }

    def _load_state(self, symbol: str, timeframe: str, records_dir: str) -> Dict[str, Any]:
        try:
            path = self._state_path(symbol, timeframe, records_dir)
            if not os.path.exists(path):
                return {}
            with open(path, "r") as f:
                loaded = json.load(f)
            return loaded if isinstance(loaded, dict) else {}
        except Exception as e:
            logger.warning(f"Could not load prior engine state (first run, or file is corrupt): {e}")
            return {}

    def _save_state(self, symbol: str, timeframe: str, state: Dict[str, Any],
                    records_dir: str) -> None:
        # Was open(path, "w") + json.dump(state, f): that truncates the file
        # to zero length before a single byte of the new state is written, so
        # a process killed or crashing mid-dump (the disk fills, the box
        # loses power) leaves the *next* run's _load_state reading a
        # zero-byte or half-written file -- silently swallowed there as
        # "first run, or file is corrupt" -- instead of leaving the perfectly
        # good prior state that a crash should not have touched at all.
        # Writing to a temp file in the same directory and os.replace()-ing
        # it over the real path makes the swap atomic: _load_state either
        # sees the old complete state or the new complete state, never a
        # partial one, on every platform this project targets.
        tmp_path = None
        try:
            os.makedirs(records_dir, exist_ok=True)
            path = self._state_path(symbol, timeframe, records_dir)
            fd, tmp_path = tempfile.mkstemp(
                prefix=f"{os.path.basename(path)}.", suffix=".tmp", dir=records_dir
            )
            with os.fdopen(fd, "w") as f:
                json.dump(state, f)
            os.replace(tmp_path, path)
            tmp_path = None
        except Exception as e:
            logger.warning(f"Could not persist engine state for next run's Exit Watch comparison: {e}")
        finally:
            if tmp_path is not None:
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass

    def run(
        self,
        symbol: Optional[str] = None,
        timeframe: Optional[str] = None,
        limit: int = 450,
        save_chart: bool = True,
    ) -> Dict[str, Any]:
        """
        Execute full engine pipeline with Multi-Timeframe Confluence and safe
        error containment. Returns a decision object; rendering is the router's.

        SEQUENCE ITEM 5b removed the `render` parameter and the five
        `render_panel` calls it guarded.

        The parameter defaulted to True, but the only caller in the codebase —
        signal_router.py:87 — passed render=False, so no entry point ever
        printed this panel. It was reachable only by calling run() by hand.

        Removing compute_exit turned that from unused into misleading. The
        panel reads its DECISION line from decision["exit"]["action"], which is
        assembled by the router from DecisionModel. The raw object this method
        returns has never carried that key — before 5b the panel fell through
        to compute_exit's "final_action" and printed an exit verdict ("HOLD",
        "TARGET 1 HIT") in the slot labelled DECISION; after 5b it would have
        fallen through again to the literal default and printed "WAIT" on every
        run regardless of analysis.

        Either way it is the panel asserting a decision nothing computed, which
        is the Item 6 defect family. Deleting the path is Item 16 (unconsumed
        complexity) and closes the Item 6 exposure in one move. Ruled by Viktor,
        30 August 2026.

        SEQUENCE ITEM 6 removed the indicator and structure caches.

        They never returned a hit in any production path. main.py builds one
        SignalRouter, calls route once and exits; live_trading.run_once does the
        same. Each process began with both caches empty and ended without a
        single hit. The key embedded the last close, so even a long-running
        process would miss on every new bar.

        They were not merely useless. On the one reachable hit path they were a
        corruption hazard: the miss path stored a copy (df.copy()), but the hit
        path returned the cached object itself, and calculate_structure was
        called with copy_df=False and wrote STRUCTURE, HVN and LVN into it plus
        an ffill/bfill/fillna(0.0) across the OHLCV columns. The two caches
        shared a key and normally moved together, which hid this — but if
        structure analysis raised after the indicator cache had been written,
        the next run with that key took a hit on one and a miss on the other,
        and mutated the cached frame.

        Deletion rather than repair of the key: recomputation at 450 bars is
        trivial, and this removes the stale-serving hazard rather than
        rescheduling it. This is what dissolves the Items 4/12 dispute — both
        readings become true once the cache is gone.
        """
        symbol = symbol or config.SYMBOL
        timeframe = timeframe or config.TIMEFRAME

        # B5's guard (DECISION_TIMEFRAME, above). Before anything is read or
        # written -- the Exit Watch state, the candles, the archive -- so a
        # refused run leaves nothing of the engine's behind. The error object
        # is the shape of a failed fetch's: the router renders it, writes no
        # decision record and, since entry 24 (2 December 2026), one record in
        # the pair's failure log (core/decision_log.py, write_failure); and
        # main.py logs it and counts the pair as failed.
        if timeframe != DECISION_TIMEFRAME:
            return {
                "symbol": symbol,
                "timeframe": timeframe,
                "error": (
                    f"Refused: timeframe {timeframe!r}. The engine decides on "
                    f"{DECISION_TIMEFRAME} candles only, until another "
                    f"timeframe has thresholds of its own (ruling of "
                    f"20 October 2026, B5)."
                ),
            }

        macro_tf = config.MACRO_TIMEFRAME
        required_base_cols = ["open", "high", "low", "close", "volume"]

        # B6, 6 October 2026 (the ruling of 5 October, point 6): where this
        # run's records go -- its Exit Watch state, its archive and, through
        # provenance's source and fetch.pinned below, its decision log --
        # decided once, here, from the run's source rather than from a
        # setting someone has to remember. A live run keeps config.LOG_DIR
        # exactly as before; a run on pinned candles gets config.LOG_DIR's
        # pinned/ subdirectory.
        live = self._is_live_run()
        records_dir = decision_log.records_dir(config.LOG_DIR, live)

        # C3: load whatever was persisted from the last run (for the
        # SuperTrend-flip / bias-flip Exit Watch comparisons below) -- the
        # last run from the same source.
        prior_state = self._load_state(symbol, timeframe, records_dir)

        # SEQUENCE ITEM 9a: every input this run could not compute, in the
        # operator's words. Empty means the analysis below used everything it
        # claims to. Anything in it blocks the run from authorizing a trade —
        # see models/decision_model.py.
        degradation = []

        # FINDING 16: the decision candle of each series, filled in as each
        # series is fetched and recorded in provenance. See _decision_candle.
        decision_candles = {"struct": None, "macro": None, "btc": None, "floor": None}

        try:
            # 1. FETCH EXECUTION DATA
            df = data_fetcher.get_tf(symbol, timeframe, limit=limit)

            if not self._validate_dataframe(df, required_base_cols, "base market data"):
                # A13 FIX: distinguish a genuine data-fetch/API failure from an
                # ordinary "insufficient data" condition, instead of both
                # collapsing into the same generic message (which looked
                # identical to a normal no-signal HOLD in the panel).
                fetch_error = df.attrs.get("fetch_error") if df is not None else None
                error_message = (
                    f"Data fetch failed: {fetch_error}"
                    if fetch_error
                    else "Invalid or insufficient market data"
                )
                decision_object = {
                    "symbol": symbol,
                    "timeframe": timeframe,
                    "error": error_message,
                }
                return decision_object

            # AUDIT FINDING 6: the input, as validated and before a single
            # derived column exists.
            #
            # Taken HERE and not later, for a reason that decides whether the
            # hash means anything. The frame the decision is assembled from
            # carries every indicator column, and those are this engine's own
            # arithmetic. Hashing them would fingerprint the code together
            # with the market data, so changing an indicator length would
            # present as the exchange having changed its candles -- and the
            # one question this hash exists to answer, "was the input the
            # same?", would stop having an answer.
            #
            # A copy, because add_technical_indicators() returns a frame that
            # may share storage with this one. The whole point is a record of
            # what arrived, and a record that later mutates into what the
            # engine made of it is not a record.
            raw_struct = df.copy()
            decision_candles["struct"] = self._decision_candle(df, timeframe)

            # 1b. FETCH MACRO DATA (Multi-Timeframe Confluence)
            # None means "not archived because it was never usable", which is
            # a different fact from "archived and empty". The record keeps
            # them different.
            raw_macro = None
            raw_btc = None
            raw_floor = None
            # AUDIT FINDING 6 requires the fetch parameters actually used to
            # be recoverable. Bound to a name and then both passed and
            # recorded, so the call and the record cannot disagree -- a
            # literal here and a literal in the provenance block would be two
            # declarations of one number, which is how they drift.
            #
            # ENTRY 25, 20 December 2026 (DECISIONS, "Decision, 19 December
            # 2026 -- entries 16 and 25 ..."): 201, where it was 100. The
            # forming candle is dropped, so the daily EMA_50 is computed over
            # 200 closed candles, where it was 99: pandas_ta starts EMA_50
            # from the mean of the first 50 closes, and over 99 that mean
            # still made up about 14% of the average's last value; over 200,
            # about 0.25%. A pair with fewer daily candles gets the ones
            # there are, and EMA_50 still needs 50. 201 is within one of the
            # exchange's replies (data/data_fetcher.py, OKX_PAGE).
            macro_limit = 201
            df_macro = self._last_closed(
                data_fetcher.get_tf(symbol, macro_tf, limit=macro_limit), macro_limit - 1)
            macro_bias = "NEUTRAL"
            # ENTRIES 61 AND 67, 18 December 2026 (DECISIONS, "Ruling,
            # 17 December 2026 -- entries 61 and 67 ..."): what the daily
            # frame could not be read for, and nothing reads. Recorded in the
            # lineage, never in `degradation`, as BTC's `degraded_inputs` are.
            macro_unread = []
            # ENTRY 71, 20 December 2026: the same for the 4h frame, filled in
            # section 2 below -- its SuperTrend, which only Exit Watch reads --
            # and, since entry 83, in section 3: the structure readings no gate
            # uses.
            struct_unread = []

            if self._validate_dataframe(df_macro, required_base_cols, "macro timeframe data"):
                raw_macro = df_macro.copy()  # AUDIT FINDING 6 -- see raw_struct above
                decision_candles["macro"] = self._decision_candle(df_macro, macro_tf)
                try:
                    # SEQUENCE ITEM 9a: macro failures are recorded like any
                    # other. A macro read computed without ADX is still a macro
                    # read the operator should know about.
                    df_macro, macro_failures = add_technical_indicators(df_macro)
                    # ENTRIES 61 AND 67, 18 December 2026: the daily frame is
                    # read for its last close and its EMA_50, and gate 6
                    # compares them; nothing else in it reaches a decision
                    # (the processed frame is read at the two lines below and
                    # nowhere else; every later use reads raw_macro). So a
                    # failure of EMA_50 refuses the trade, as every missing
                    # input does, and a failure of anything else is recorded
                    # for the reader and refuses nothing. It is recorded as
                    # the indicator and the reason: the failure's own
                    # consequence says "no trade is authorised", which is no
                    # longer true of it.
                    for failure in macro_failures:
                        if failure.indicator == "EMA_50":
                            degradation.append(f"macro {failure}")
                        else:
                            macro_unread.append(
                                f"macro {failure.indicator}: {failure.reason}")
                    if "EMA_50" in df_macro.columns:
                        macro_close = float(df_macro["close"].iloc[-1])
                        macro_ema50 = float(df_macro["EMA_50"].iloc[-1])

                        if macro_close > macro_ema50:
                            macro_bias = "BULLISH"
                        elif macro_close < macro_ema50:
                            macro_bias = "BEARISH"
                except Exception as e:
                    # ITEM 8/13 RE-AUDIT: this used to only log.warning and
                    # leave macro_bias at "NEUTRAL" -- indistinguishable from a
                    # genuinely flat higher timeframe. Same fabricated-fallback
                    # shape item 9 named for indicator failures (a failure
                    # rendered as a real reading), so it gets the same fix:
                    # recorded as a degradation instead of only logged.
                    logger.warning(f"Failed to process macro timeframe data: {e}")
                    degradation.append(
                        f"macro timeframe data failed to process ({e}) -- "
                        f"macro_bias reported as NEUTRAL by default, not "
                        f"because the higher timeframe is genuinely flat"
                    )
                    macro_bias = "NEUTRAL"
            else:
                # ITEM 8/13 RE-AUDIT (roadmap "Item 8/13 macro degradation"):
                # a macro fetch failure or an insufficient/malformed macro
                # frame used to leave macro_bias at its initialised "NEUTRAL"
                # with nothing added to `degradation` -- a failed higher-
                # timeframe read and a genuinely neutral macro trend rendered
                # identically, both on the panel and to every downstream
                # consumer of macro_bias (bias_engine's macro factor,
                # signal_router's macro/volume agreement check, the
                # AGGRESSIVE-gate macro checks in decision_model).
                # tests/test_golden_path.py::test_the_macro_series_is_actually_read
                # documented this in its own docstring as "recorded rather
                # than fixed... a rider on sequence item 9's degrade ruling."
                #
                # Ruled: report the failure like any other degraded input,
                # per Viktor's item 9 "degrade, don't fabricate" ruling.
                # macro_bias still can't invent a direction from missing
                # data, so it stays NEUTRAL -- but the run is now marked
                # degraded instead of silently trusted.
                macro_fetch_error = df_macro.attrs.get("fetch_error") if df_macro is not None else None
                degradation.append(
                    f"macro timeframe fetch failed: {macro_fetch_error}"
                    if macro_fetch_error
                    else "macro timeframe data is invalid or insufficient"
                )

            # 2. INDICATORS
            try:
                df, indicator_failures = add_technical_indicators(df)
                # ENTRY 71, 20 December 2026 (DECISIONS, "Ruling, 18 December
                # 2026 -- entry 71 ..."): the 4h SuperTrend is read by Exit
                # Watch's flip check and the state the next run compares
                # against, and by nothing that decides (section 5 below;
                # models/exit_model.py). So its failure -- raised, or found
                # unreadable at the decision bar under either of its two
                # columns -- refuses nothing: it is recorded in the lineage,
                # with its consequence, which is still true of it, and not in
                # `degradation`. Entry 67's shape for the daily frame
                # (`macro_unread`, the macro block above). Until this patch a
                # run whose 4h SuperTrend failed alone was NO-TRADE (DEGRADED
                # INPUT); none of 1,672 records had one when this was ruled.
                for failure in indicator_failures:
                    if failure.indicator in STRUCT_SUPERTREND_COLUMNS:
                        struct_unread.append(str(failure))
                    else:
                        degradation.append(str(failure))

                # ENTRY 2, 17 December 2026: on this frame alone, the candles
                # the decision is made on. See unbacked_candle's docstring.
                unbacked = unbacked_candle(df)
                if unbacked is not None:
                    degradation.append(str(unbacked))

                # SEQUENCE ITEM 9a: this used to require all five indicators
                # and raise if any were missing — which, now that a failed
                # indicator drops its column instead of inventing a value,
                # would turn every indicator failure into a halt.
                #
                # Viktor ruled degrade, not halt. So a missing indicator is
                # recorded above and the run continues without it.
                #
                # ATR is the one exception, and it is not a change of policy.
                # Without ATR there is no stop distance and no targets, so
                # there is no risk plan to degrade — the object the engine
                # would return has no risk section at all. That is the
                # difference between an analysis missing a component and an
                # analysis that does not exist.
                if "ATR" not in df.columns:
                    raise ValueError(
                        "ATR is unavailable, so no stop or targets can be "
                        "computed. There is no degraded form of a risk plan "
                        "with no levels in it."
                    )

            except Exception as e:
                logger.error(f"Failed to add technical indicators: {e}")
                decision_object = {
                    "symbol": symbol,
                    "timeframe": timeframe,
                    "error": f"Technical indicator calculation failed: {str(e)}",
                }
                return decision_object

            # 3. STRUCTURE ENGINE
            try:
                structure_obj = calculate_structure(
                    df, lookback=config.STRUCT_LOOKBACK,
                    volume_profile_bins=config.VOLUME_PROFILE_BINS
                )
                if not isinstance(structure_obj, dict):
                    raise ValueError("Structure engine returned invalid format")

                df_struct = structure_obj.get("df", df)

                # SEQUENCE ITEM 9a: was `required_indicators`, a list defined
                # inside section 2's try block. That definition went with the
                # block when the all-five requirement was removed, and this
                # line kept referring to it — every run died here with a
                # NameError that the outer handler reported as "Structure
                # analysis failed", naming the wrong stage.
                #
                # required_base_cols is what this check actually needs, and is
                # more correct than what it replaced: structure.py raises on
                # missing OHLCV, and section 2 already guarantees ATR. Under
                # the degrade ruling the other indicators may legitimately be
                # absent, so requiring all five here would have re-imposed the
                # halt this item exists to remove — one stage further down.
                if not self._validate_dataframe(df_struct, required_base_cols, "structure analysis"):
                    raise ValueError("Structure analysis produced invalid DataFrame")

                # 2 SEPTEMBER 2026: these four .get defaults were
                # "NEUTRAL STRUCTURE", "NONE", "NEUTRAL VOLUME" and 0.0 -- a
                # second layer of the same invention structure.py's handlers
                # were making, ready to fire if a key ever went missing. An
                # absent reading is UNKNOWN, and an absent price level is NaN.
                structure_regime = structure_obj.get("regime", "UNKNOWN STRUCTURE")
                trend_sequence = structure_obj.get("sequence", "UNKNOWN")
                volume_sentiment = structure_obj.get("volume_sentiment", "UNKNOWN VOLUME")
                # A6-adjacent FIX: swing_struct was computed by structure.py but never
                # extracted here, so it never made it into the decision object / panel.
                swing_struct = structure_obj.get("swing_struct", float("nan"))

                # Sub-routine failures inside StructureEngine.analyze() reach
                # the run's degradation list here, the same way trend_health's
                # do further down. Until 2 September there was nothing to
                # extend: analyze() swallowed its five sub-routine exceptions
                # and reported nothing, so a run with a crashed detector was
                # indistinguishable from a clean one and still authorised a
                # trade.
                # ENTRY 33, 5 December 2026: read directly, where it was
                # .get("degraded_inputs", []). Every return of
                # calculate_structure carries the key, so the default could
                # not fire; had one lost it, an absent list would have read
                # as "nothing degraded". Now the KeyError ends the run in the
                # handler below, named.
                degradation.extend(structure_obj["degraded_inputs"])

                # ENTRY 83, 23 December 2026 (DECISIONS, "Ruling, 23 December
                # 2026 -- entry 83 ..."): a failed swing sequence, swing level
                # or volume sentiment is not in that list, nor, since the
                # structure gate went on 28 December, a failed regime. Nothing
                # that decides reads any of the four (structure.py's analyze()
                # says who reads what), so it is recorded beside the SuperTrend's
                # failure (entry 71), warned of here, and refuses nothing.
                # Until this patch it made the run NO-TRADE (DEGRADED INPUT);
                # none of 1,767 records from 6 September to 22 December had
                # one. Read directly, as the list above is.
                for unread in structure_obj["unread"]:
                    logger.warning(
                        f"Structure reading failed; no gate uses it, so it "
                        f"refuses nothing: {unread}")
                    struct_unread.append(unread)

            except Exception as e:
                logger.error(f"Structure analysis failed: {e}")
                decision_object = {
                    "symbol": symbol,
                    "timeframe": timeframe,
                    "error": f"Structure analysis failed: {str(e)}",
                }
                return decision_object

            # 4. TREND READINGS (indicators/trend_readings.py, which was
            #    indicators/trend_health.py until the redesign's stage 7;
            #    this heading said TREND HEALTH ENGINE)
            #
            # AUDIT FINDING 6 (the surviving fabrication constants), 5 September
            # 2026. This stage used to wrap the call in a try whose handler
            # substituted {"trend_health": 50.0, ...}. Three things were wrong
            # with that, and they compound:
            #
            #   1. 50.0 is the exact centre of the scale. It is the value
            #      sequence item 9a deleted from trend_health.py's OWN default,
            #      for the reason recorded there — it is a reading a real
            #      market can produce, so nothing downstream can tell it from a
            #      measurement. Deleting it in the module and leaving a copy in
            #      the caller left the fabrication one stage further out.
            #   2. It could not run. compute_trend_health is total: every path
            #      through it returns a dict containing "trend_health",
            #      including its own `except`, which returns 0.0 and names the
            #      failure in degraded_inputs. There is nothing that function
            #      can do that reaches a handler here.
            #   3. If it ever HAD run, it would not have degraded the run — it
            #      would have killed it. The substitute dict has no
            #      "trend_direction_sign", and the bias engine call below reads
            #      that key by subscript OUTSIDE the try. The run would die of
            #      a KeyError at the next stage, reported as neither a trend
            #      failure nor a bias failure.
            #
            # A module breaking its own return contract is a defect in this
            # program, not a condition of the market, so "degrade, don't halt"
            # does not apply: there is no partial trend health to carry
            # forward, and no honest number to carry it with. It is reported as
            # the failure it is, in the same shape sections 2 and 3 already use.
            trend = compute_trend_readings(df_struct)
            # THE REDESIGN'S STAGE 5, 15 November 2026: the key checked was
            # "trend_health", the score that module no longer computes. "adx"
            # is checked instead: it is on every one of that function's
            # returns, and it is the reading the confirmation gate compares
            # (models/entry_model.py, MIN_TREND_ADX), so the guard now names
            # the value the run actually depends on. Its absence still means
            # the module broke its return contract.
            # ENTRY 33, 5 December 2026: "degraded_inputs" is checked too, and
            # read directly below, where it was .get("degraded_inputs", []).
            # Every return of compute_trend_readings carries it, so the
            # default could not fire; a return without it would have read as
            # "nothing degraded". It is the same contract, so the same error.
            if (not isinstance(trend, dict) or "adx" not in trend
                    or "degraded_inputs" not in trend):
                logger.error("Trend reading engine returned an invalid format")
                decision_object = {
                    "symbol": symbol,
                    "timeframe": timeframe,
                    "error": (
                        "Trend readings failed: compute_trend_readings "
                        "returned an invalid format. That is a contract "
                        "violation in indicators/trend_readings.py, not a market "
                        "condition, so no substitute value is invented for it."
                    ),
                }
                return decision_object

            # SEQUENCE ITEM 9a: the trend readings name the inputs they were
            # taken without. Those are degradations of this run, not of that
            # module, so they join the same list. Stage 5, 15 November 2026:
            # that list is ADX and RSI now; the two EMA slopes left it with
            # the score, and the EMA columns the direction reads are degraded
            # by direction_from_emas below.
            degradation.extend(trend["degraded_inputs"])

            # 5. BIAS ENGINE
            # ENTRY 33, 5 December 2026 (DECISIONS, "Ruling, 5 December 2026
            # -- entry 33 ..."): SuperTrend's direction is read for Exit
            # Watch's flip check and the state the next run compares against,
            # and for nothing else. It is None when the column is absent -- a
            # failed SuperTrend, named in struct_unread above (in the
            # degradation list until entry 71, 20 December 2026) -- where
            # it was 0.0: a number standing for "not measured", saved as the
            # next run's prior state. This comment said bias_engine's
            # weighted blend read it, with structure_regime, volume_sentiment
            # and macro_bias; nothing has since the redesign's stage 5,
            # 15 November 2026, which removed that call.
            supertrend_direction = float(df_struct["ST_Direction"].iloc[-1]) if "ST_Direction" in df_struct.columns else None

            # THE REDESIGN'S STAGE 5, 15 November 2026: the call to
            # bias_engine.calculate_dynamic_bias stood here, filling
            # bias_components as it ran. Stage 2 discarded the label it
            # returned and kept the call for its score, because confidence
            # was that score's magnitude; confidence leaves in this stage, so
            # the score has no reader and the call, bias.score and
            # lineage.bias_components all go. The function's own record is in
            # models/bias_engine.py.

            # THE DIRECTION -- Viktor's ruling of 7 November 2026: EMA50's
            # slope and the order of EMA_20 and EMA_50, read off the decision
            # candle. The three are read through one helper that answers None
            # for a column that is absent or a cell that is not a number, and
            # direction_from_emas answers None for a direction it could not
            # measure. That is not NEUTRAL, which is a measurement (the two
            # disagree). The run is degraded with the columns named, so no
            # trade can follow, and bias.raw carries NEUTRAL because there is
            # no side -- the shape the macro block above uses for a daily
            # trend it could not read. lineage.direction keeps the
            # difference: its result is null on such a run.
            direction_components: Dict[str, Any] = {}
            direction_inputs = {
                column: self._decision_bar_value(df_struct, column)
                for column in ("EMA50_Slope", "EMA_20", "EMA_50")
            }
            measured_direction = direction_from_emas(
                direction_inputs["EMA50_Slope"],
                direction_inputs["EMA_20"],
                direction_inputs["EMA_50"],
                components=direction_components,
            )
            if measured_direction is None:
                not_measured = [column for column, value in direction_inputs.items()
                                if value is None]
                degradation.append(
                    f"direction ({'/'.join(not_measured)} not measured) -- "
                    f"reported as NEUTRAL because no side could be read, not "
                    f"because EMA50's slope and the EMAs' order disagree"
                )
                raw_bias = "NEUTRAL"
            else:
                raw_bias = measured_direction
            # The side the risk plan and entry quality are computed for. Under
            # NEUTRAL it is a stand-in: see plan_side.
            side = plan_side(raw_bias)

            dynamic_regime, volatility_mode = calculate_dynamic_regime(df_struct)
            # Until stage 2 this was bias_label(raw_bias, bias_score): the raw
            # label, with CONFIRMED past a score of 30. There is no score
            # behind the direction now, so the label is the direction. The key
            # stays: the panel's BIAS line and the contract read it.
            detailed_bias = raw_bias

            bias = {
                "raw": raw_bias,
                "detailed": detailed_bias,
                # Stage 5, 15 November 2026: "score" stood here, the
                # weighted sum. It went with confidence, its one reader.
                "regime": dynamic_regime,
                "volatility": volatility_mode,
            }

            # 6. STRUCTURE SUMMARY
            # 2 SEPTEMBER 2026: both fallbacks were 0.0. A structural level of
            # zero is finite, so risk_model would have accepted it and placed
            # a long's stop at $0.0000. NaN is what "not located" means here.
            # SWEEP ITEM 14, 8 September 2026. calculate_structure writes HVN/LVN
            # onto the frame and into the dict; the engine used to read both.
            # One path: the dict is the analysis result; the frame columns are
            # a downstream convenience for indicators that need a series.
            hvn = float(structure_obj.get("hvn", float("nan")))
            lvn = float(structure_obj.get("lvn", float("nan")))

            structure = {
                "regime": structure_regime,
                "sequence": trend_sequence,
                "hvn": hvn,
                "lvn": lvn,
                "volume_sentiment": volume_sentiment,
                # A6-adjacent FIX: now propagated through to the decision object
                # instead of being dropped, so panel_render.py's SWING STRUCT line
                # reflects the value from structure.py: the confirmed swing level
                # nearest the close, NaN when there is none.
                "swing_struct": swing_struct,
            }

            # 6b. BTC MARKET CONTEXT (new feature, informational only).
            #
            # This NEVER changes BIAS, DECISION, entry, risk, or targets
            # above -- per the explicit requirement this was built to: BTC
            # context is additive, never a replacement or distortion of the
            # traded asset's own analysis. It reuses the exact same,
            # already-tested indicators/structure/bias_engine
            # functions above, just run a second time on BTC's own data, plus
            # a correlation + beta reading between the asset and BTC. Wrapped
            # end-to-end so any failure here (bad fetch, bad data) can never
            # break or alter the asset's panel -- it just falls back to
            # "unavailable."
            btc_context = {"available": False}
            try:
                if symbol.upper() != "BTCUSDT":
                    df_btc = data_fetcher.get_tf("BTCUSDT", timeframe, limit=limit)
                    if self._validate_dataframe(df_btc, required_base_cols, "BTC context data"):
                        raw_btc = df_btc.copy()  # AUDIT FINDING 6 -- see raw_struct above
                        decision_candles["btc"] = self._decision_candle(df_btc, timeframe)
                        # BTC failures are recorded but do not degrade the run:
                        # BTC context is informational and already has its own
                        # available/unavailable flag. Naming them still beats
                        # silence when the BTC panel looks wrong.
                        df_btc, btc_failures = add_technical_indicators(df_btc)
                        # ENTRY 75, 21 December 2026: the indicator and its
                        # reason only. str(f) ends with f.consequence, which
                        # add_technical_indicators writes for the ASSET's run
                        # ("the confirmation gate refuses both sides, since no
                        # trade is taken without an ADX reading"), and BTC's
                        # frame feeds no gate. What BTC's section went without
                        # is recorded by entry 47's reading below.
                        for f in btc_failures:
                            logger.warning(
                                f"BTC context indicator failure: {f.indicator}: {f.reason}")
                        btc_structure_obj = calculate_structure(
                            df_btc, lookback=config.STRUCT_LOOKBACK,
                            volume_profile_bins=config.VOLUME_PROFILE_BINS
                        )
                        # ENTRY 47, 16 December 2026: read, where nothing read
                        # it, and directly, as entry 33 reads the asset's. A
                        # BTC structure failure reached neither the record nor
                        # the log. Each is warned of here, as the indicators'
                        # are above; the regime, the one of the five readings
                        # a line of BTC's section prints, is named in the
                        # record as well, below. A result without the key
                        # makes the section unavailable through the handler.
                        # Entry 83, 23 December 2026: both of its lists, so
                        # that all five readings are still warned of.
                        for f in (btc_structure_obj["degraded_inputs"]
                                  + btc_structure_obj["unread"]):
                            logger.warning(f"BTC context structure failure: {f}")
                        df_btc_struct = btc_structure_obj.get("df", df_btc)
                        # RULING, 12 September 2026 (Viktor). SWEEP ITEM 11 (8
                        # September) fed BTC-side trend degradations into
                        # AERO's OWN degradation list -- the one
                        # DecisionModel.evaluate() reads to cap confidence at
                        # DEGRADED_CONFIDENCE_CEILING and gate
                        # trading_authorized. A BTC-only indicator failure
                        # (ADX, in the case that surfaced this) then capped
                        # AERO's confidence and blocked trading on an AERO
                        # analysis that was itself complete -- the opposite of
                        # this block's own stated purpose two screens up:
                        # "This NEVER changes BIAS, DECISION, entry, risk, or
                        # targets above." Viktor ruled: BTC context is
                        # informational, a bonus to consider, and must not
                        # gate AERO's own confidence or trading authorization
                        # -- the same relationship btc_adjusted_confidence
                        # already has with the main confidence_score (a
                        # separate, clearly-labelled number, never a gate).
                        # (N5, 9 October 2026: btc_adjusted_confidence is
                        # gone, by Viktor's ruling of 5 October; the BTC block
                        # is reference only, and still never a gate.)
                        #
                        # Item 11's own motivation stands, though: a reading
                        # BTC's section went without should not be silently
                        # dropped with nothing but a log line. So it is
                        # recorded below, inside btc_context itself (reaches
                        # the decision log for anyone auditing a run later) --
                        # never appended to the shared `degradation` list, and
                        # never rendered on the live panel (panel_render.py
                        # does not read this field).
                        #
                        # ENTRY 47, 16 December 2026 (Viktor's ruling of that
                        # day, shape B): what is recorded is the readings the
                        # section's own lines lacked, name_missing_readings in
                        # models/btc_context.py. Until then it was
                        # compute_trend_readings's list, run here on BTC for
                        # that list alone since the redesign's stage 5: it
                        # named ADX and RSI, which no line of the section
                        # reads, and not the regime or the volatility, which
                        # it prints. The call is gone with it. A failed BTC
                        # indicator that no line reads -- ADX, RSI, SuperTrend
                        # -- reaches the log line above ("BTC context
                        # indicator failure") and nothing else.

                        # THE REDESIGN'S STAGE 2, 14 November 2026. BTC's
                        # direction is the asset's rule on BTC's own candles
                        # (models/bias_engine.py, direction_from_emas), and
                        # stays reference only. Until this stage the weighted
                        # sum was computed here a second time, for its label
                        # alone: BTC's score was recorded nowhere (N5,
                        # 9 October).
                        #
                        # B9, 15 OCTOBER 2026, and what becomes of it. BTC's
                        # SuperTrend was read here directly, so that a failed
                        # one made the section unavailable where it had been
                        # scored as a neutral factor of that sum (Viktor's
                        # ruling of that day). The sum is no longer computed
                        # for BTC, so nothing reads BTC's SuperTrend and it
                        # cannot be read as anything; the read is gone with
                        # its reader. The ruling's shape is kept for what the
                        # label reads now: the three columns are read by
                        # subscript, so a missing one raises here, and a
                        # direction that could not be measured raises below.
                        # Either way this block's handler reports BTC
                        # unavailable for the run, and no BTC BIAS is printed
                        # from a reading that was not made. The asset's own
                        # SuperTrend read in section 5 is unchanged: the sum
                        # still reads it there, until stage 5.
                        btc_raw_bias = direction_from_emas(
                            df_btc_struct["EMA50_Slope"].iloc[-1],
                            df_btc_struct["EMA_20"].iloc[-1],
                            df_btc_struct["EMA_50"].iloc[-1],
                        )
                        if btc_raw_bias is None:
                            raise ValueError(
                                "BTC's direction could not be measured: "
                                "EMA50_Slope, EMA_20 or EMA_50 is not a "
                                "finite number on its decision candle"
                            )
                        btc_dynamic_regime, btc_volatility_mode = calculate_dynamic_regime(df_btc_struct)
                        btc_detailed_bias = btc_raw_bias

                        # ROUND 6 (Meta Muse Spark 1.3), F1: window=30 was a
                        # bare literal here restating compute_correlation_beta's
                        # own default. Removed -- the function's named
                        # CORRELATION_WINDOW constant (models/btc_context.py)
                        # is now the one place this number lives.
                        correlation, beta, n_obs = compute_correlation_beta(
                            df_struct["close"], df_btc_struct["close"]
                        )

                        btc_context = {
                            "available": True,
                            "raw": btc_raw_bias,
                            "detailed": btc_detailed_bias,
                            # N5, 9 October 2026: "score" (BTC's bias score)
                            # stood here. Its only reader was the BTC-adjusted
                            # confidence, gone by Viktor's ruling of 5 October
                            # (point 7); the router never copied it into the
                            # decision object. btc_detailed_bias above came
                            # from it until the redesign's stage 2, when the
                            # label became the direction and BTC's score
                            # stopped being computed.
                            "regime": btc_dynamic_regime,
                            "volatility": btc_volatility_mode,
                            # Stage 5, 15 November 2026: "trend_health" stood
                            # here, BTC's own score. It went with the score
                            # itself; BTC's section keeps its direction, its
                            # regime, its volatility and the correlation
                            # readings, none of which read it.
                            # AUDIT FINDING (a), 5 September 2026. NaN means
                            # "not measured" inside btc_context; None is how
                            # this file already spells it in the record (see
                            # risk_inputs' atr below), and
                            # it is what serialises to JSON null. n_observations
                            # is the flag the panel and decision model gate on.
                            "correlation": (
                                float(correlation)
                                if math.isfinite(correlation) else None),
                            "correlation_label": classify_correlation(correlation),
                            "beta": float(beta) if math.isfinite(beta) else None,
                            "broad_market_stress": classify_stress(btc_volatility_mode),
                            "n_observations": n_obs,
                            # RULING, 12 September 2026 (Viktor) -- see the
                            # comment above the direction. Recorded here, not
                            # in `degradation`: visible to an auditor reading
                            # the decision log, invisible to AERO's own
                            # confidence/trading_authorized gate and to the
                            # live panel.
                            "degraded_inputs": name_missing_readings(
                                btc_dynamic_regime, btc_volatility_mode,
                                correlation),
                        }
            except Exception as e:
                # ENTRY 40, 26 November 2026: this line said "AERO analysis
                # above is unaffected" whatever the pair. The asset's name
                # comes from asset_name(), the function the panel's sentence
                # for the same failure uses (core/panel_render.py's BTC
                # section), so the process log and the panel name it alike.
                logger.warning(f"BTC context analysis failed ({asset_name(symbol)} analysis above is unaffected): {e}")
                btc_context = {"available": False}

            # 7. ENTRY MODEL & ENTRY QUALITY ENGINE
            # WORK ORDER F, 21 September 2026: the signals now CONFIRM the
            # side decision_model chooses (VIKTOR'S RULING) -- see the comment
            # above generate_entry_signals in models/entry_model.py for what
            # each input is and why the others are gone.
            # FIX 2, 5 October 2026: the exhaustion flag no longer reaches the
            # gate; trend health's raw ADX does (None when it could not be
            # read, which the gate refuses). See MIN_TREND_ADX there.
            #
            # THE REDESIGN'S STAGE 3, 15 November 2026: gates 6 and 7 read
            # here too (models/entry_model.py, above LIQUIDITY_FLOOR_USDC).
            #
            # Gate 6 reads the daily trend. macro_bias is one of three words
            # on every path above, and a read that failed is already a
            # degraded run; the check below holds that, so that a fourth
            # value arriving from a later change is a named missing input
            # and not a daily trend that passed.
            if macro_bias not in entry_model.MACRO_READINGS:
                degradation.append(
                    f"daily trend (recorded as {macro_bias!r}, which is not "
                    f"BULLISH, BEARISH or NEUTRAL)")
            # Gate 7 reads the turnover of the coin's pair against USDC in the
            # decision candle's four hours: the second half of the move to OKX,
            # 27 December 2026 (DECISIONS, "Ruling, 26 December 2026 -- NEAR,
            # UNI and PEPE ...", point 3, and "Decision, 27 December 2026 -- the
            # liquidity floor ..."). Until then it read the quote_volume of the
            # frame decided on.
            #
            # It is a series of its own, so it is hashed, archived and recorded
            # like the other three, and it is read only where its last closed
            # candle is the decision candle. Thirty closed candles are asked
            # for and one is read; the others are what validation checks it
            # against. A turnover that cannot be read is a missing input: the
            # run is degraded, the turnover is recorded as None, and neither
            # the USDT pair's nor volume x close takes its place (the draft's
            # section 5, version 1).
            floor_pair = symbol.upper()[:-4] + FLOOR_QUOTE
            floor_limit = 31
            floor_turnover = None
            df_floor = self._last_closed(
                data_fetcher.get_tf(floor_pair, timeframe, limit=floor_limit), floor_limit - 1)
            if self._validate_dataframe(df_floor, required_base_cols + ["quote_volume"],
                                        "liquidity floor data"):
                raw_floor = df_floor.copy()  # AUDIT FINDING 6 -- see raw_struct above
                decision_candles["floor"] = self._decision_candle(df_floor, timeframe)
                if raw_floor.index[-1] == raw_struct.index[-1]:
                    floor_turnover = self._decision_bar_value(raw_floor, "quote_volume")
                    floor_problem = "it is not a number"
                else:
                    floor_problem = (f"its last closed candle opened {raw_floor.index[-1]}, "
                                     f"and the decision candle opened {raw_struct.index[-1]}")
            else:
                floor_problem = ((df_floor.attrs.get("fetch_error") if df_floor is not None else None)
                                 or "too few candles, or candles without a turnover")
            if floor_turnover is None:
                degradation.append(
                    f"the turnover the liquidity floor is read from, "
                    f"{floor_pair}'s in the decision candle's hours, was not "
                    f"measured: {floor_problem}")
            signals = generate_entry_signals(
                price_rsi_disagreement=trend["price_rsi_disagreement"],
                disagreement_direction=trend["disagreement_direction"],
                adx=trend["adx"],
                macro_bias=macro_bias,
                floor_turnover=floor_turnover,
            )
            long_signal = signals["long_signal"]
            short_signal = signals["short_signal"]

            # Gate 8: the trigger and its volume, read on the decision candle
            # for the side the direction gives (models/entry_model.py, above
            # TRIGGER_VOLUME_LOOKBACK). No side under NEUTRAL: the plan's
            # stand-in side (plan_side) is not used here, because a trigger
            # read for a side nobody measured would be a claim about the
            # market, and gate 2 has already returned WAIT.
            trigger_side = {"BULLISH": "LONG", "BEARISH": "SHORT"}.get(raw_bias)
            trigger_reading = entry_model.read_trigger(
                trigger_side,
                open_price=self._decision_bar_value(df_struct, "open"),
                close_price=self._decision_bar_value(df_struct, "close"),
                previous_close=self._bar_value(df_struct, "close", -2),
                volume=self._decision_bar_value(df_struct, "volume"),
                previous_volumes=self._bar_values_before_decision(
                    df_struct, "volume", entry_model.TRIGGER_VOLUME_LOOKBACK),
            )
            if trigger_reading["not_measured"]:
                degradation.append(
                    f"trigger ({'; '.join(trigger_reading['not_measured'])} "
                    f"not measured) -- gate 8 could not be read")

            # AUDIT FINDING (4), 5 September 2026. These two lines were:
            #
            #   entry_zone_lower = float(EMA_20) if present else close * 0.99
            #   entry_zone_upper = float(EMA_50) if present else close * 1.01
            #
            # TWO defects, and only one of them was on the list.
            #
            # The listed one: a missing EMA produced a band one percent either
            # side of the last price. That is not a measurement of anything --
            # not of this instrument, not of its moving averages -- and it fed
            # the 30-point EMA position score, the 25-point ATR distance score
            # (which measures distance to this zone), the entry status and the
            # ZONE DISTANCE percentage. entry_model.py held the mirror image
            # of the same constants, which is why the fix takes two files.
            #
            # The unlisted one, seen on the live run at fa68197 and recorded
            # in PHASE7_NEXT (moved to docs/PHASE7_HISTORY.md, "Patches L and
            # M", on 18 September 2026): EMA_20 went to `lower` and EMA_50 to
            # `upper`
            # unconditionally. In an uptrend the fast EMA is ABOVE the slow
            # one, so the panel printed
            #
            #     ENTRY ZONE    : $0.4981 - $0.4918
            #
            # with the lower bound above the upper. entry_model swaps them
            # before scoring, so the arithmetic was right the whole time and
            # only the display was wrong -- which is why no test caught it and
            # why reading the panel did. The bound named "lower" is now the
            # lower of the two.
            if ("EMA_20" in df_struct.columns and "EMA_50" in df_struct.columns):
                ema_fast = float(df_struct["EMA_20"].iloc[-1])
                ema_slow = float(df_struct["EMA_50"].iloc[-1])
                if math.isfinite(ema_fast) and math.isfinite(ema_slow):
                    entry_zone_lower = min(ema_fast, ema_slow)
                    entry_zone_upper = max(ema_fast, ema_slow)
                else:
                    entry_zone_lower = float("nan")
                    entry_zone_upper = float("nan")
                    degradation.append(
                        "entry zone (EMA_20/EMA_50 present but not finite)")
            else:
                # NaN, not a fabricated band. entry_model leaves entry quality
                # unmeasured and reports ZONE NOT AVAILABLE, and the
                # absence is named here so the run reports itself degraded --
                # which is what stops it authorising a trade.
                entry_zone_lower = float("nan")
                entry_zone_upper = float("nan")
                missing = [c for c in ("EMA_20", "EMA_50")
                           if c not in df_struct.columns]
                degradation.append(
                    f"entry zone ({'/'.join(missing)} unavailable)")

            # THE REDESIGN'S STAGE 4, 15 November 2026: entry quality is
            # D + H, and it takes the frame and the band and nothing else
            # (models/entry_model.py, calculate_entry_quality).
            #
            # What this call passed until this stage, and why none of it is
            # passed now. macro_bias and trade_direction were the macro
            # confluence multiplier's inputs; trend_direction and
            # structure_sequence were the trend and structure multipliers'.
            # All three multipliers are gone -- the first two with the
            # factors they counted a second time, the third by Viktor's
            # ruling of 7 November 2026 -- so there is nothing left for any
            # of the four to move. The dated record of why each was passed
            # in the first place (the A6-adjacent fix, roadmap layer 5, F2
            # of round 5 on 12 September, the fallback sweep of 13 October,
            # and stage 2's `side`) is in docs/PHASE7_HISTORY.md and in the
            # commits that made them.
            #
            # Entry quality has no side. d and h are absolute distances, so
            # the same close scores the same whichever way the direction
            # points; `side` is not passed, and stage 2's note that "entry
            # quality is scored for the same side" as the plan has nothing
            # left to apply to.
            eq_metrics = calculate_entry_quality(
                df_struct,
                entry_zone_lower,
                entry_zone_upper,
            )
            # A part of entry quality that could not be read is a missing
            # input, named here so the run reports itself degraded -- which
            # is what stops it authorising a trade -- and gate 9 reads the
            # absent score as a WAIT with a sentence of its own. The band's
            # own absence is named above, where it is computed and where
            # which of EMA_20 / EMA_50 was missing is known, so
            # calculate_entry_quality does not name it a second time.
            degradation.extend(eq_metrics["not_measured"])

            entry = {
                "zone_lower": entry_zone_lower,
                "zone_upper": entry_zone_upper,
                "long_signal": long_signal,
                "short_signal": short_signal,
                "long_signal_blockers": signals["long_signal_blockers"],
                "short_signal_blockers": signals["short_signal_blockers"],
                # Stage 3 of the redesign, 15 November 2026: the label each
                # side would be refused with, and what gates 7 and 8 read.
                "long_signal_refusal": signals["long_signal_refusal"],
                "short_signal_refusal": signals["short_signal_refusal"],
                "floor_pair": floor_pair,
                "floor_turnover": floor_turnover,
                "liquidity_floor": entry_model.LIQUIDITY_FLOOR_USDC,
                "trigger": trigger_reading["trigger"],
                "trigger_volume": trigger_reading["trigger_volume"],
                "trigger_volume_median": trigger_reading["trigger_volume_median"],
                "score": eq_metrics["score"],
                # Stage 4: D and H, each with the distance it is computed
                # from, in ATRs. The five sub-scores and the whole
                # reconciliation block that stood here -- ema_pos_pts,
                # atr_dist_pts, vwma_pts, rsi_pts, struct_pts, base_score,
                # component_max_points, the three multipliers, their
                # product, scaled_score, score_ceiling and score_clipped --
                # went with the parts and the multipliers they explained.
                # They were added on 5 September 2026 because the panel
                # printed five numbers and a total they did not add up to;
                # D + H needs no reconciliation, since the two parts and
                # the total are the whole of the arithmetic.
                "distance_atr": eq_metrics["distance_atr"],
                "distance_pts": eq_metrics["distance_pts"],
                "hvn_distance_atr": eq_metrics["hvn_distance_atr"],
                "hvn_pts": eq_metrics["hvn_pts"],
                # The fact the AGGRESSIVE tier reads, and the fact STATUS is
                # printed from (Viktor's ruling of 7 November 2026).
                "close_inside_band": eq_metrics["close_inside_band"],
                "entry_status": eq_metrics["entry_status"],
                "distance_from_zone": eq_metrics["distance_from_zone"],
            }

            # 8. RISK MODEL & VALIDATION ENGINE
            # FINDING 16, 26 September 2026: the last row is the decision
            # candle, the latest CLOSED one -- the fetcher has removed the
            # candle still forming -- so this is that candle's close, and stop
            # and targets are measured from it (DECISIONS, "Ruling,
            # 26 September 2026 -- decisions are made on closed candles
            # (finding 16)"). FINDING 4, 27 September 2026: Viktor ruled that
            # it stays so -- this close is the plan's single entry price, not
            # the live price and not the EMA band (DECISIONS, "Ruling,
            # 27 September 2026 -- the plan is measured from the decision
            # close (finding 4)"). It reaches the log as exit.current_price.
            current_price = float(df_struct["close"].iloc[-1])
            # AUDIT FINDING 6, 5 September 2026. This line ended in
            #     ... else (current_price * 0.02)
            # — the same flat 2%-of-price constant sequence item 9a removed
            # from indicators.py and Finding 3 removed from entry_model.py,
            # still alive in the third consumer of the ATR column. On this
            # repo's pinned fixture the real ATR is 0.010554 and that
            # substitute is 0.016035: a 52% overstatement of how far this
            # instrument moves, and it sets the stop distance and all three
            # targets.
            #
            # It was also unreachable, which is how it survived two passes that
            # deleted its siblings. Section 2 above returns an error object
            # when ATR is absent from `df`, and structure.py's
            # calculate_structure works on a .copy() of that frame, so ATR is
            # present in df_struct on every path that reaches this line.
            #
            # Unreachable is not the same as safe: it is one edit to either of
            # those two facts away from being the live path. The invariant is
            # asserted rather than silently substituted.
            if "ATR" not in df_struct.columns:
                raise ValueError(
                    "ATR is absent from the structure frame. Section 2 "
                    "guarantees it on df and structure.py returns a copy of "
                    "that frame, so reaching this means one of those two "
                    "invariants has broken. No stop distance is invented in "
                    "its place — see section 2 for why a risk plan has no "
                    "degraded form."
                )
            atr_val = float(df_struct["ATR"].iloc[-1])

            # F1 FIX, 12 September 2026, GPT-6 Astra round 5: measured volatility
            # never reached this call, so stop/target geometry always used the
            # NORMAL (1.0x) multiplier regardless of actual conditions. Now passes
            # the same volatility_mode the sibling validate_risk_parameters call
            # three lines below already receives.
            # 21 SEPTEMBER 2026, work order C: detailed_bias was passed here
            # and decided nothing -- risk_model tested it for "LONG"/"SHORT",
            # which BiasStateMachine (bias_label since finding 18) never
            # emits, and took the plan's direction from the sign of
            # bias_score every time. The parameter is gone;
            # see calculate_stop_targets' docstring.
            # FINDING 6, 27 September 2026: structural_level=hvn was passed
            # here, and the stop was pulled out to the HVN whenever the HVN
            # lay further away than the ATR stop. Viktor ruled that the stop
            # comes from ATR alone and the HVN stays as information only
            # (DECISIONS, "Ruling, 27 September 2026 -- the stop comes from
            # ATR alone (finding 6)"). The parameter is gone; the HVN is still
            # computed and recorded under structure.hvn.
            # FIX 1, 5 October 2026 (DECISIONS, "Ruling, 5 October 2026 --
            # round 8 triaged ...", point 1): trend_health=trend["trend_health"]
            # was passed here. Inside risk_model it widened the stop by up to
            # x1.5, and the size of bias_score narrowed it by down to x0.667,
            # so conviction decided the 8% risk verdict -- ruled a break of
            # Item 14. The stop is ATR x 1.2 x the volatility factor:
            # trend_health is no longer passed, and bias_score only picks the
            # side.
            # THE REDESIGN'S STAGE 2, 14 November 2026: bias_score no longer
            # picks it. The side is passed, from the direction (section 5).
            atr_stop, t1, t2, t3 = self.risk_model.calculate_stop_targets(
                current_price=current_price,
                atr_val=atr_val,
                side=side,
                volatility_state=volatility_mode,
            )

            # A6 FIX: previously called with a bogus reference_price=current_price
            # kwarg (silently absorbed by **kwargs, doing nothing) and never passed
            # volatility_state/trend_health, so risk validation always ran against
            # the function's hardcoded defaults ("NORMAL", 50.0) regardless of
            # actual market conditions. Now passes the real, current values.
            # ITEM 14 RE-AUDIT (Finding 5): now returns risk_regime as a
            # third value -- see models/risk_model.py. Carried into the risk
            # dict below so decision_model.py can gate the AGGRESSIVE label
            # on it, independently of trend health and entry quality.
            #
            # ITEM 14, 11 September 2026: "independently of trend health" was
            # false about the line below it until today -- trend_health was
            # what classify_risk_regime() read. It now reads ADX, which
            # trend_health is computed FROM rather than the other way round,
            # so the sentence above is finally true of the call beneath it.
            # Viktor's ruling; see models/risk_model.py's constants block.
            #
            # FIX 3, 6 October 2026 (round 8's F2): not independent enough.
            # trend_health spends up to 40 of its 100 points on that same raw
            # ADX, so a high ADX still raised conviction and lowered the
            # assessed risk together. adx=trend.get("adx") was passed here.
            # The regime comes from volatility alone now; the parameter is
            # gone, and passing it raises TypeError.
            risk_valid, risk_reason, risk_regime = self.risk_model.validate_risk_parameters(
                current_price=current_price,
                atr_stop=atr_stop,
                volatility_state=volatility_mode,
            )

            # SEQUENCE ITEM 13 — position sizing removed.
            #
            # This block computed position_size, position_value and risk_amount
            # from config.DEFAULT_ACCOUNT_BALANCE and DEFAULT_RISK_PERCENT.
            # Viktor ruled on 29 August 2026 that the engine must not do this:
            # monetary sizing belongs in the portfolio/execution layer, which is
            # the only layer that knows the real balance and the real exposure.
            #
            # The two config constants are gone with it, so nothing can quietly
            # start reading a placeholder balance again. See
            # models/risk_model.py for the full note.

            # ============================================================
            # THE MACRO NOTE -- what is left of VALIDATION
            # ============================================================
            #
            # THE REDESIGN'S STAGE 5, 15 November 2026. The validation block
            # stood here: val_score from 50 plus macro_agreement's and
            # volume_agreement's deltas, banded into validation_state at 70
            # and 45, with the two notes joined into validation_note. All
            # three leaves leave the decision (the draft's section 4; ruling 2
            # of 25 October takes macro out of the score and makes it gate 6).
            # The record of why is above macro_agreement at the top of this
            # file.
            #
            # One sentence survives, as the draft asks: the macro note, on the
            # panel beside gate 6. It is recorded as a top-level leaf beside
            # macro_bias, the reading it is about.
            macro_note = macro_agreement(macro_bias, raw_bias)

            # ENTRIES 9 AND 4, 20 December 2026: the two readings the gates
            # after gate 7 compare (models/decision_model.py), taken here
            # because both need the plan's Target 1. Read for the side the
            # direction gives, as gate 8's trigger is: under NEUTRAL there is
            # no side, plan_side's stand-in is not used, and both are None,
            # which the panel prints as not read. Under a side, None means
            # not measured, and the gate refuses on it.
            t1_net_pct = risk_model_module.t1_net_percent(trigger_side, current_price, t1)
            hvn_in_the_way = entry_model.hvn_before_t1(trigger_side, current_price, t1, hvn)
            entry["hvn_before_t1"] = hvn_in_the_way

            risk = {
                "atr_stop": atr_stop,
                "targets": (t1, t2, t3),
                "risk_valid": risk_valid,
                "risk_reason": risk_reason,
                "risk_regime": risk_regime,
                # ENTRY 9, 20 December 2026: Target 1's distance after the
                # round trip fee, in percent, for the side the direction
                # gives, and the floor and fee it is judged against -- carried
                # in the record as gate 7's floor is in `entry`.
                "t1_net_pct": t1_net_pct,
                "t1_net_floor_pct": risk_model_module.T1_NET_FLOOR_PCT,
                "round_trip_fee_pct": risk_model_module.ROUND_TRIP_FEE_PCT,
                # SEQUENCE ITEM 13 — risk_score and signal_strength removed.
                # Both were assigned bias_score verbatim, making three names for
                # one number in a single object, and the third — bias.score — is
                # the one that says what it holds. Neither alias was read by any
                # consumer: panel_render.py bound risk_score to a local and then
                # printed validation_score and confidence_score instead. An
                # unread field with a misleading name is worse than no field,
                # because the next reader believes it.
                # ROUND 6 (Meta Muse Spark 1.3), F2 -- Item 10 Consistent
                # Semantics, Minor. This key held trend["trend_health"] --
                # unsigned trend magnitude -- under the dotted name
                # "risk.confidence_score", the exact name
                # signal_router._build_decision_object gives a different
                # quantity (DecisionModel's bias-magnitude confidence) in the
                # final decision object it assembles independently. Nothing
                # reads this key from engine_core's own raw return value --
                # the router overwrites it unconditionally rather than reading
                # it -- so RULED, 13 September 2026: drop rather than rename.
                # The value is not lost: it is already recorded, correctly,
                # a few lines below under decision_object["trend"]["trend_health"].
                # Stage 5, 15 November 2026: four keys stood here.
                # "trade_quality_proposed" was eq_metrics["score"] -- entry
                # quality under a second name, which models/signal_router.py
                # then overwrote with DecisionModel's copy of the same number;
                # it is entry.score, and one name for one meaning (round 8,
                # F8). "validation_state", "validation_score" and
                # "validation_note" went with the validation block above.
            }

            # 9. EXIT MODEL
            #
            # SEQUENCE ITEM 5b: compute_exit was called here and its six-key
            # result placed at decision_object["exit"]. Five of those keys —
            # final_action, exit_reason, stop_loss, target_hit, exit_status —
            # were computed on every run and discarded: signal_router.py:265
            # builds its own two-key "exit" dict from DecisionModel's action
            # and this current_price, and nothing downstream ever saw the rest.
            # The panel prints a stop loss, but reads risk["atr_stop"], not the
            # one compute_exit returned.
            #
            # The sixth key, current_price, was float(df_struct["close"]
            # .iloc[-1]) — the identical expression already evaluated above at
            # the top of section 8, on the same frame. df_struct is assigned
            # once, in section 3, and never reassigned, so the two values were
            # equal by construction rather than by coincidence.
            #
            # exit_model.build_exit_watch stays. It is the advisory-flag
            # function, it is consumed, and it is unrelated.

            # C3 BUILD: Exit Watch -- advisory-only flags (see exit_model.py's
            # build_exit_watch docstring). Uses prior_state (loaded at the top
            # of this run) for the two flags that need a run-over-run
            # comparison (SuperTrend flip, bias flip).
            exit_watch = build_exit_watch(
                trend=trend,
                structure=structure,
                bias=bias,
                current_price=current_price,
                supertrend_direction=supertrend_direction,
                target_t1=t1,
                prior_state=prior_state,
                direction_measured=measured_direction is not None,
            )

            # Persist this run's state so the NEXT run can detect a
            # SuperTrend flip / bias flip against it.
            #
            # THE REDESIGN'S STAGE 2, 14 November 2026: the bias is saved
            # under "raw_bias", and was saved under "detailed_bias". The old
            # key held bias_label's words (BULLISH CONFIRMED ...). Compared
            # with the direction, a state file written before this stage
            # would report "Bias state changed from BULLISH CONFIRMED to
            # BULLISH" on a pair whose direction did not change. Under a new
            # key an old file has nothing to compare, and the first run
            # reports no flip (models/exit_model.py reads the same key).
            #
            # ENTRY 72, 20 December 2026 (DECISIONS, "Ruling, 18 December
            # 2026 -- entry 72 ..."): a run whose direction could not be read
            # leaves "raw_bias" as it found it -- the last measured bias, or
            # nothing when there was none -- and counts itself under
            # exit_model.UNMEASURED_RUNS_KEY, so the next measured run
            # compares with that bias and says "since the last measured run".
            # Until this patch it saved the NEUTRAL that stands for "no side",
            # and the next run reported a change from it. The SuperTrend's
            # direction is saved as before.
            if measured_direction is None:
                saved_bias = prior_state.get("raw_bias") if isinstance(prior_state, dict) else None
                unmeasured_runs = exit_model.unmeasured_runs_in(prior_state) + 1
            else:
                saved_bias = raw_bias
                unmeasured_runs = 0
            self._save_state(
                symbol, timeframe,
                {"supertrend_direction": supertrend_direction,
                 "raw_bias": saved_bias,
                 exit_model.UNMEASURED_RUNS_KEY: unmeasured_runs},
                records_dir,
            )

            # 10. CHARTING
            chart_path = None
            if save_chart:
                chart_path = plot_engine_chart(
                    df=df_struct,
                    entry_data={
                        "entry_zone_lower": entry_zone_lower,
                        "entry_zone_upper": entry_zone_upper,
                    },
                    # ENTRY 82, 23 December 2026: None when the panel prints
                    # no plan, by the panel's own rule, so the two cannot
                    # disagree. The plan is still computed and recorded.
                    risk_data=None if plan_is_withheld(raw_bias) else {
                        "atr_stop": atr_stop,
                        "targets": (t1, t2, t3),
                    },
                    # SEQUENCE ITEM 14: was an f-string joining CHART_DIR —
                    # which already ends in a separator — with "/", producing
                    # "logs/charts//chart_...". Harmless to the filesystem and
                    # wrong in every path this engine reported.
                    save_path=os.path.join(
                        config.CHART_DIR, f"chart_{symbol}_{timeframe}.png"),
                    # 17 December 2026: the price the panel prints as CURRENT
                    # PRICE, for the chart's line of that name. Read here and
                    # in the record, and by nothing that decides.
                    live_price=(decision_candles["struct"] or {}).get("live_price"),
                )

            # ============================================================
            # 10b. LINEAGE -- AUDIT FINDINGS 6 AND 7
            # ============================================================
            #
            # Assembled here, after everything it describes has been computed
            # and before anything is returned, so it cannot describe a state
            # the run never reached.
            input_hashes = {
                "struct": lineage.frame_hash(raw_struct),
                "macro": lineage.frame_hash(raw_macro),
                "btc": lineage.frame_hash(raw_btc),
                "floor": lineage.frame_hash(raw_floor),
            }
            # Entry 42 (11 December 2026): the snapshot records this run's
            # pair, not config.SYMBOL, which only main.py set to the pair run.
            config_fingerprint = decision_log.config_snapshot(config, symbol)
            module_fingerprint = decision_log.module_snapshot()

            # KIMI FINDING 3 (Item 5). The two fingerprints above are lists of
            # names, and the finding is that the lists are short: six of the
            # seven settings it names cannot be held by a dict of module
            # attributes at all. This one is not a list -- it is a hash of the
            # parse tree of every source file, so a constant added tomorrow is
            # covered the moment it is written. See core/code_fingerprint.py.
            #
            # Wrapped, for the reason the archive block below is wrapped:
            # an audit-side concern must not be able to destroy an analysis
            # that was computed correctly. A run whose fingerprint could not be
            # taken records why instead of failing.
            try:
                code_id = code_fingerprint.code_fingerprint()
            except Exception as exc:
                logger.warning(
                    f"Source fingerprint could not be taken ({exc}). The "
                    f"analysis is unaffected; this run records no code identity."
                )
                code_id = {"format": code_fingerprint.CODE_FORMAT,
                           "code_hash": None, "error": str(exc), "files": {}}

            # The run's identity: the data AND the settings that decide what
            # is computed from it. Neither alone identifies a run -- the same
            # candles under different indicator lengths are a different
            # analysis, and so are different candles under the same settings.
            #
            # KIMI FINDING 3, AND THE ONE THING THIS PATCH DELIBERATELY DOES
            # NOT DO. `code_id` is NOT folded in here. Folding it in would make
            # run_hash move on every commit that touches any engine file, and
            # run_hash is pinned by tests/fixtures/golden_decision.json and is
            # the archive's filename -- so every commit would fail the golden
            # test and require a re-baseline. Re-baselining is the step where a
            # real change gets waved through, and making it routine would spend
            # the check that has caught more defects here than any other to buy
            # a property the record already has in a separate field.
            #
            # run_hash keeps its documented meaning -- which inputs, under
            # which settings. `code_hash` beside it says which code. Two runs
            # on different code are distinguishable in the record, which is
            # what the finding asked for. Held by
            # tests/test_code_fingerprint.py so a later change to this is
            # visible rather than silent.
            run_id = lineage.run_hash(
                input_hashes,
                {"config": config_fingerprint, "modules": module_fingerprint},
            )

            # Wrapped, on top of the swallowing those two functions already do
            # internally. Viktor's ruling of 29 August is degrade, not halt,
            # and this is the one place in a run where a purely audit-side
            # concern touches the disk. An analysis that was computed
            # correctly must reach the operator even when the archive cannot
            # be written: a traceability feature able to destroy the analysis
            # it documents would be a worse defect than the gap it closes.
            #
            # Belt and braces deliberately. write_archive() returning None
            # covers the failures it anticipates; this covers the ones it does
            # not.
            archive_path = None
            pruned = []
            try:
                archive_path = lineage.write_archive(
                    {"struct": raw_struct, "macro": raw_macro, "btc": raw_btc,
                     "floor": raw_floor},
                    records_dir, symbol, timeframe, run_id,
                    meta={
                        "engine_version": config.engine_version,
                        "config": config_fingerprint,
                        "modules": module_fingerprint,
                        # KIMI FINDING 3. The whole fingerprint, including the
                        # per-file digests, goes here rather than into the
                        # decision record: the archive is written once per
                        # distinct run and gzipped, so thirty-two digests cost
                        # nothing, while the decision log gets one line per run
                        # forever. The record carries the combined hash, which
                        # answers "is this the same code"; this answers "which
                        # file changed", which is the question you ask next.
                        "code": code_id,
                    },
                )
                # Retention is Viktor's ruling of 2 September 2026: ninety days
                # of rebuildable history, an unlimited life for the hash that
                # verifies. The run just written is passed as `keep` so it can
                # never be removed by its own prune, whatever the clock on this
                # machine says.
                #
                # B6: each source prunes its own archive directory, so a
                # pinned run never ages out a live run's archive, nor the
                # other way round.
                pruned = lineage.prune(
                    records_dir, lineage.RETENTION_DAYS, keep=[archive_path])
            except Exception as exc:
                # Deliberately NOT appended to `degradation`. That list blocks
                # the run from authorizing a trade and is about inputs the
                # ANALYSIS was computed without. The analysis here is complete;
                # what failed is the filing of it. Conflating the two would
                # refuse trades over a full disk.
                logger.warning(
                    f"Raw-input archive could not be written ({exc}). The "
                    f"analysis is unaffected and its input hashes are still "
                    f"recorded, so this run stays verifiable -- it is simply "
                    f"not rebuildable from this machine."
                )
                archive_path = None
            if pruned:
                logger.info(
                    f"Pruned {len(pruned)} raw-input archive(s) older than "
                    f"{lineage.RETENTION_DAYS} days. Their hashes remain in the "
                    f"decision log, so those runs stay verifiable against data "
                    f"fetched later -- they are no longer rebuildable from here."
                )

            # Item 6's chain, walkable end to end:
            #
            #   decision            -> the object returned below
            #   decision components -> direction and risk_inputs, and what the
            #                          gates read, in the decision's own entry
            #                          and risk blocks
            #   indicators          -> indicators_at_decision_bar
            #   validated data      -> inputs[*].sha256
            #   raw source data     -> archive
            #
            # Each link names the one below it, which is the property that
            # makes it a chain rather than a pile of fields.
            lineage_record = {
                "format": lineage.CANONICAL_FORMAT,
                "run_hash": run_id,
                "inputs": {
                    "struct": self._frame_summary(raw_struct, input_hashes["struct"]),
                    "macro": self._frame_summary(raw_macro, input_hashes["macro"]),
                    "btc": self._frame_summary(raw_btc, input_hashes["btc"]),
                    "floor": self._frame_summary(raw_floor, input_hashes["floor"]),
                },
                "indicators_at_decision_bar": self._decision_bar_row(df_struct),
                # ENTRIES 61 AND 67, 18 December 2026: what the daily frame
                # went without that nothing reads. Empty on a clean run.
                "macro_unread": list(macro_unread),
                # ENTRY 71, 20 December 2026: what the 4h frame went without
                # that nothing deciding reads -- its SuperTrend and, since
                # entry 83, its swing sequence, swing level and volume
                # sentiment. Empty on a clean run.
                "struct_unread": list(struct_unread),
                # THE REDESIGN'S STAGE 2, 14 November 2026: what the
                # direction compared, filled by direction_from_emas as it ran.
                # STAGE 5, 15 November 2026: "bias_components" stood beside
                # it, the weighted sum's breakdown -- thirty-four leaves
                # explaining bias.score. Both leave with the sum.
                "direction": direction_components,
                "risk_inputs": {
                    "current_price": current_price,
                    "atr": atr_val if math.isfinite(atr_val) else None,
                    # FINDING 6, 27 September 2026: structural_level (the
                    # HVN) stood here and no longer does, for the reason given
                    # for detailed_bias below -- it no longer feeds the stop or
                    # the targets. The HVN is still recorded under
                    # structure.hvn and indicators_at_decision_bar.HVN.
                    # THE REDESIGN'S STAGE 2, 14 November 2026: bias_score
                    # stood here, because its sign picked the plan's side. The
                    # side is passed now and is what is recorded; the
                    # paragraphs below are dated and say "the sign of
                    # bias_score" where the code now says side.
                    "side": side,
                    # 21 SEPTEMBER 2026, work order C: detailed_bias stood here
                    # and no longer does, for the reason given for trend_health
                    # below -- it never fed the stop or the targets (see
                    # risk_model.calculate_stop_targets). The plan's direction
                    # is the sign of bias_score, recorded on the line above.
                    # detailed_bias is still recorded under `bias`.
                    # ITEM 14, 11 September 2026: trend_health stood here and
                    # no longer does, because this block records what actually
                    # fed the risk decision and trend_health no longer does.
                    # Leaving it would make the lineage assert an input that
                    # is not one -- the same class of false statement the
                    # 7-8 September sweep closed elsewhere. trend_health is
                    # still recorded in full under `trend` and inside
                    # bias_components, so nothing is lost from the record.
                    # FIX 1, 5 October 2026 (round 8's F1): the paragraph
                    # above was false from 11 September until fix 1.
                    # trend_health had left the risk REGIME, but it still
                    # widened the STOP through risk_model's trend_factor, by up
                    # to 50%, so this block left out an input of the stop while
                    # saying it had none. Since fix 1 the paragraph is true:
                    # the stop and the targets read current_price, atr,
                    # volatility_state and the sign of bias_score, all
                    # recorded here, and the regime reads the stop,
                    # volatility_state and adx. bias_score's size, which
                    # narrowed the stop until the same fix, no longer reaches
                    # it.
                    # FIX 3, 6 October 2026: "adx" stood here because the
                    # regime read it. It no longer does, so it leaves this
                    # block for the reason given for trend_health above: the
                    # regime comes from volatility alone and reads the stop and
                    # volatility_state, both recorded here. ADX is still
                    # recorded under indicators_at_decision_bar.ADX.
                    "volatility_state": volatility_mode,
                    "risk_regime": risk_regime,
                },
                "archive": {
                    # The path this run's inputs were written to, or null. Null
                    # is recorded rather than the path that would have been
                    # used, because a record naming a file nothing wrote is the
                    # defect sequence item 12 exists to have closed.
                    "path": archive_path,
                    "pruned_this_run": len(pruned),
                    "retention_days": lineage.RETENTION_DAYS,
                },
            }

            # 11. UNIFIED RETURN OBJECT
            decision_object = {
                "symbol": symbol,
                "timeframe": timeframe,
                "macro_bias": macro_bias,
                # Stage 5, 15 November 2026: the one sentence that survives
                # the validation block, beside the reading it compares the
                # bias against. It decides nothing; the panel prints it under
                # MACRO TREND, and gate 6 is what acts on the macro.
                "macro_note": macro_note,
                # 1 January 2027: how much the decision candle traded, 1 to
                # 10, on the candles as they arrived. For the panel alone: it
                # is worked out here, after the decision's parts are finished,
                # and never joins `degradation` (indicators/activity.py).
                "activity": read_activity(raw_struct),
                "bias": bias,
                "trend": trend,
                "structure": structure,
                "entry": entry,
                "risk": risk,
                # SEQUENCE ITEM 5b: was compute_exit's six-key dict; the router
                # consumed exactly this one value out of it.
                "exit": {"current_price": current_price},
                # SEQUENCE ITEM 9a: every input this analysis was computed
                # without. Empty is the normal case.
                "degradation": list(degradation),

                # SEQUENCE ITEM 12 (Item 5, Reproducibility): what this run
                # actually saw. A stored decision without these cannot be
                # checked against anything — it is a receipt, not an audit
                # trail. engine_version has been defined in config since the
                # engine was built and written nowhere until now.
                "provenance": {
                    "engine_version": config.engine_version,
                    "last_candle": str(df_struct.index[-1]) if len(df_struct) else None,
                    "row_count": int(len(df_struct)),
                    # "pinned" rather than the directory: a pinned path is
                    # machine-specific and, in tests, a fresh temp directory
                    # per run — recording it made provenance differ between two
                    # runs on identical data, which is the opposite of what
                    # this block is for. WHAT the data was is fingerprinted by
                    # last_candle and row_count above; WHERE it sat is not part
                    # of the identity.
                    #
                    # B6, 6 October 2026: from `live`, decided once at the
                    # top of run(), where this asked pinned_source() again.
                    # The same answer on every path that reaches here; one
                    # evaluation makes the record's statement of its source
                    # and the directory its records went to the same fact.
                    "source": "pinned" if not live else str(data_fetcher.base_url),

                    # AUDIT FINDING 6. The five fields above identify a run
                    # only as far as a timestamp and a length can, which is not
                    # far: two different frames can share both, and nothing
                    # stored told them apart. These do.
                    "run_hash": run_id,
                    "input_hashes": input_hashes,
                    "canonical_format": lineage.CANONICAL_FORMAT,
                    "fetch": {
                        # Requested and effective, separately. They differ
                        # whenever the source holds less history than was asked
                        # for, and a record that stores only one of them cannot
                        # say which happened.
                        "requested_limit": limit,
                        "macro_requested_limit": macro_limit,
                        "floor_requested_limit": floor_limit,
                        "effective_rows": {
                            "struct": int(len(raw_struct)) if raw_struct is not None else 0,
                            "macro": int(len(raw_macro)) if raw_macro is not None else 0,
                            "btc": int(len(raw_btc)) if raw_btc is not None else 0,
                            "floor": int(len(raw_floor)) if raw_floor is not None else 0,
                        },
                        # B6: decision_log.write() reads this field and
                        # `source` above to choose the log; a record goes in
                        # the live log only when both say live.
                        "pinned": not live,
                    },
                    # FINDING 16, 26 September 2026: which candle each series
                    # decided on, and whether a forming candle was dropped to
                    # reach it. See _decision_candle.
                    "decision_candles": decision_candles,
                    # The state carried in from the previous run. Two runs on
                    # identical candles produce different Exit Watch flags when
                    # this differs, so a reconstruction without it is not a
                    # reconstruction.
                    "prior_state": prior_state,
                    "module_constants": module_fingerprint,
                    # KIMI FINDING 3 (Item 5). engine_version above is a
                    # release label maintained by hand and has not changed
                    # across any commit in this repository, so it never
                    # identified the code a run was made on. This does: a
                    # SHA-256 over the parse tree of every source file. The
                    # per-file digests are in the archive meta, not here -- one
                    # log line per run forever is the wrong place for
                    # thirty-two hashes.
                    "code_hash": code_id.get("code_hash"),
                    "archive_path": archive_path,
                },
                "exit_watch": exit_watch,
                # AUDIT FINDING 7 (Item 6, Traceability): the chain from this
                # decision back to the raw candles it was made from.
                "lineage": lineage_record,
                "btc_context": btc_context,
                "chart_path": chart_path,
            }

            return decision_object

        except Exception as e:
            logger.error(f"Critical error in Phase7Engine pipeline: {e}")
            traceback.print_exc()
            decision_object = {
                "symbol": symbol,
                "timeframe": timeframe,
                "error": str(e),
            }
            return decision_object