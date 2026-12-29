"""
Exit-side logic for the Phase-7 engine.

SEQUENCE ITEM 5b removed `compute_exit` from this file. What it was, why it
went, and what replaced it:

It took the price frame, the entry signals and the risk block, and returned six
keys — final_action, exit_reason, stop_loss, target_hit, exit_status and
current_price. It read as the engine's exit-management brain: stop-loss
evaluated before targets, three target tiers, PARTIAL EXIT versus EXITED
status.

Five of those six keys reached nothing. signal_router.py assembles the
decision object's "exit" entry itself, as {"action": <DecisionModel's
final_action>, "current_price": ...}, so everything else was dropped one call
later. The panel does print a stop loss, but reads risk["atr_stop"]. The panel
does print a DECISION, but that is DecisionModel's verdict, not this one — the
key names collided, which is how this survived earlier reads of the file
including mine.

The sixth key, current_price, was float(price_data["close"].iloc[-1]) computed
from the same frame on which engine_core had already evaluated exactly that
expression. It is now passed straight through from there.

So the deletion is output-invariant, and what looked like an exit-management
system was a stop/target ladder whose verdicts were computed every run and
thrown away. Nothing in the engine ever acted on "STOP LOSS HIT". Nothing
could — Item 18 forbids execution, and the engine holds no positions to exit.

The real exit-side feature is build_exit_watch below, which is advisory by
design and is consumed. It stays.
"""

# SEQUENCE ITEM 5b: pandas and numpy were imported for compute_exit's frame
# access and its isfinite check. build_exit_watch uses neither, so both imports
# go with it.
from typing import Dict, Any, Optional, List

# The prices below print with the decimals the panel's own price lines have.
# Four, until 29 December 2026: PEPE, in the ten pairs since 26 December, read
# "once price reaches Target 1 ($0.0000)".
from core.panel_render import _price_decimals

# FINDING 5, 27 September 2026. The opening words of the always-on Target 1
# note below, named once so core/panel_render.py can recognise that note
# without copying its text: under a NEUTRAL bias the panel prints no stop,
# targets or R:R (Viktor's ruling, panel only), and this note names Target 1.
# The note itself is unchanged -- it is still built and logged on every run.
TARGET1_NOTE_PREFIX = "If you're already in this trade"

# ============================================================
# C3 BUILD: EXIT WATCH -- advisory-only flags, never automatic actions
# ============================================================
#
# Per the fix plan's C3: the originally-planned exit triggers (trailing
# stop, break-even, trend failure, bias flip, HVN/LVN hit, SuperTrend flip,
# exhaustion, divergence) become flags you read on the panel, not a
# conflict-resolution system the engine acts on. This function collects
# whichever of those are currently true/relevant and returns them as plain
# sentences -- nothing here changes DECISION above; it's a separate,
# advisory "things to keep an eye on" list for a position you're already in
# or considering.
#
# Two of the eight (SuperTrend flip, bias flip) need to compare against the
# PREVIOUS run, since a "flip" is a change, not a snapshot. Since this tool
# is normally run as a fresh command each time (not a long-running process),
# that comparison has to come from state persisted to disk between runs --
# engine_core.py reads/writes that small state file and passes the prior
# values in as `prior_state`. If there's no prior run yet (first-ever run,
# or the state file is missing/corrupt), those two flags are simply skipped
# rather than guessed at.

# ENTRY 72, 20 December 2026: the key under which the state file counts the
# runs since the one whose measured bias it holds under "raw_bias" -- runs
# whose direction could not be read. 0, or absent, when that run was the last.
UNMEASURED_RUNS_KEY = "direction_unmeasured_runs"

# ENTRY 83, 23 December 2026: what Exit Watch prints for a check it could not
# make. See build_exit_watch's docstring.
SEQUENCE_NOT_READ = (
    "The swing sequence could not be read this run, so a break of the last "
    "swing point against the trend was not checked.")
SUPERTREND_NOT_READ = (
    "SuperTrend could not be read this run, so a flip since the last run was "
    "not checked.")


def unmeasured_runs_in(state: Any) -> int:
    """
    How many runs since the last measured bias a state file records, read
    safely: a count that is absent, not a whole number, a bool or negative
    reads as 0, which is what a state file from before entry 72 means.
    """
    if not isinstance(state, dict):
        return 0
    count = state.get(UNMEASURED_RUNS_KEY)
    if isinstance(count, bool) or not isinstance(count, int) or count < 0:
        return 0
    return count


def build_exit_watch(
    trend: Dict[str, Any],
    structure: Dict[str, Any],
    bias: Dict[str, Any],
    current_price: float,
    supertrend_direction: Optional[float],
    target_t1: float,
    prior_state: Optional[Dict[str, Any]] = None,
    direction_measured: bool = True,
) -> List[str]:
    """
    Returns a list of plain-language advisory flags. An empty-looking
    result still returns one line saying nothing is active, so the panel
    section is never blank/ambiguous.

    ENTRY 72, 20 December 2026: `direction_measured` is False on a run whose
    direction could not be read (core/engine_core.py, direction_from_emas
    answered None). bias.raw is then NEUTRAL because there is no side, not
    because anything was measured, so that run prints no bias change.

    ENTRY 83, 23 December 2026: a check that could not be made because its
    reading failed is named, in a line of its own. Two readings can fail and
    leave the run undegraded, and both are read here: the swing sequence
    (entry 83) and the SuperTrend (entry 71). Without the line the panel says
    nothing, which reads as "checked, and nothing found".
    """
    flags: List[str] = []
    prior_state = prior_state if isinstance(prior_state, dict) else {}

    try:
        raw_bias = str(bias.get("raw", "NEUTRAL"))
        sequence = str(structure.get("sequence", "NONE"))
        # SWEEP ITEM 7, 8 September 2026. `or 0.0` invented a real price of
        # zero when the level was missing/None. NaN means not located; the
        # proximity checks below already require hvn > 0 / lvn > 0.
        def _level(v):
            try:
                if v is None:
                    return float("nan")
                x = float(v)
                return x if x == x else float("nan")  # NaN check
            except (TypeError, ValueError):
                return float("nan")
        hvn = _level(structure.get("hvn"))
        lvn = _level(structure.get("lvn"))
        current_price = float(current_price) if current_price else 0.0
        dp = _price_decimals(current_price)

        # --- Trend-quality warnings (no prior-run comparison needed) ---
        # SEQUENCE ITEM 9c: a "Trend failure is active" flag lived here. It
        # could not fire — trend_failure was always False — so this advisory
        # has never once appeared on a panel, while reading as though the
        # engine watches for a lower-high/lower-low pattern. It does not.
        #
        # THE REDESIGN'S STAGE 5, 15 November 2026: the EXHAUSTION flag stood
        # here, reading trend.trend_exhaustion --
        #
        #     "Trend exhaustion is active - momentum looks stretched and may
        #      be due for a pause or pullback."
        #
        # and the REVERSAL flag below it, reading reversal_direction and
        # reversal_strength against the bias at a threshold of 40. VIKTOR
        # RULED BOTH OUT on 9 November 2026 (DECISIONS, "Ruling, 9 November
        # 2026 -- the redesign's exit watch drops its exhaustion and reversal
        # flags"), with NOTHING replacing them, and their inputs leave
        # indicators/trend_health.py in this stage. Every other flag stays:
        # the disagreement below, the CHOCH against the side, the HVN and LVN
        # proximity, the SuperTrend flip, the bias flip and the Target 1
        # note. Neither flag is in the golden exit_watch, which holds only
        # the Target 1 note, so no golden leaf moves by their removal.

        # B4's LABELS, 14 October 2026: this flag said "Momentum divergence
        # is active -- price and momentum are disagreeing". What
        # indicators/trend_readings.py compares is this candle's close and RSI
        # with the close and RSI four candles back, so the flag says that,
        # and which way. A direction outside the two it can record is named
        # as not recorded rather than guessed.
        if bool(trend.get("price_rsi_disagreement", False)):
            direction = trend.get("disagreement_direction")
            if direction == "BEARISH":
                comparison = (
                    " (bearish): the close is above the close four candles "
                    "back, while RSI is below its value then"
                )
            elif direction == "BULLISH":
                comparison = (
                    " (bullish): the close is below the close four candles "
                    "back, while RSI is above its value then"
                )
            else:
                comparison = (
                    f"; which way was not recorded ({direction!r})"
                )
            flags.append(
                f"Price and RSI disagree over the last four candles"
                f"{comparison}. An early warning worth watching."
            )

        # --- Reversal signal opposing the current bias (B1) -- REMOVED at
        # the redesign's stage 5; see the record above the disagreement flag.

        # --- CHOCH opposing the current bias (B2) ---
        choch_opposes = (
            (raw_bias == "BULLISH" and "CHOCH BEARISH" in sequence)
            or (raw_bias == "BEARISH" and "CHOCH BULLISH" in sequence)
        )
        if choch_opposes:
            flags.append(
                f"Structure just flagged {sequence} — price broke the last swing point against the prevailing "
                f"trend, an early sign of a possible reversal."
            )
        # ENTRY 83: "UNKNOWN" is what structure/structure.py writes when the
        # detector raised, and only then; too few swings is "NONE".
        if sequence == "UNKNOWN":
            flags.append(SEQUENCE_NOT_READ)

        # --- Proximity to a high/low volume node ---
        if current_price > 0 and hvn > 0 and abs(current_price - hvn) / current_price * 100.0 < 1.5:
            flags.append(
                f"Price is close to a high-volume node (${hvn:.{dp}f}) — a level where price has often reacted "
                f"before."
            )
        if current_price > 0 and lvn > 0 and abs(current_price - lvn) / current_price * 100.0 < 1.5:
            flags.append(
                f"Price is close to a low-volume node (${lvn:.{dp}f}) — price has tended to move through these "
                f"quickly rather than react."
            )

        # --- SuperTrend flip since the last run (needs prior_state) ---
        # ENTRY 33, 5 December 2026: supertrend_direction is None when this
        # run's SuperTrend failed, and a prior run's failure is saved as
        # null, so either side can be absent; there is then no flip to read,
        # and none is compared. Until then the run's absence came as 0.0 and
        # was skipped by its sign, and a None would have been skipped only by
        # the TypeError below.
        #
        # ENTRY 83, 23 December 2026: this run's failure is said, whether or
        # not there is a prior run: the comparison could not be made.
        if supertrend_direction is None:
            flags.append(SUPERTREND_NOT_READ)
        prior_supertrend = prior_state.get("supertrend_direction")
        if prior_supertrend is not None and supertrend_direction is not None:
            try:
                prior_supertrend = float(prior_supertrend)
                current_sign = 1 if supertrend_direction > 0 else (-1 if supertrend_direction < 0 else 0)
                prior_sign = 1 if prior_supertrend > 0 else (-1 if prior_supertrend < 0 else 0)
                if current_sign != 0 and prior_sign != 0 and current_sign != prior_sign:
                    from_side = "BULLISH" if prior_sign > 0 else "BEARISH"
                    to_side = "BULLISH" if current_sign > 0 else "BEARISH"
                    flags.append(f"SuperTrend flipped from {from_side} to {to_side} since the last run.")
            except (ValueError, TypeError):
                pass

        # --- Bias state flip since the last run (needs prior_state) ---
        # THE REDESIGN'S STAGE 2, 14 November 2026: the state's key is
        # "raw_bias", and what is compared is bias.raw. It was
        # "detailed_bias" and bias.detailed, bias_label's words. A state
        # file from before this stage has no "raw_bias", so the first run
        # after it compares nothing and reports no flip (core/engine_core.py,
        # where the state is saved).
        #
        # ENTRY 72, 20 December 2026 (DECISIONS, "Ruling, 18 December 2026 --
        # entry 72 ..."): a run whose direction could not be read compares
        # nothing, and the state it leaves keeps the last measured bias as
        # the next run's prior (core/engine_core.py, where the state is
        # saved), with the count of such runs since that measurement. A
        # change read after one or more of them is "since the last measured
        # run", not "since the last run". Until this patch the run printed a
        # change to NEUTRAL and the next a change from it, two changes nobody
        # measured; none of 693 records had an unmeasured direction.
        prior_bias = prior_state.get("raw_bias")
        if direction_measured and prior_bias and str(prior_bias) != raw_bias:
            since = ("the last measured run"
                     if unmeasured_runs_in(prior_state) > 0 else "the last run")
            flags.append(f"Bias state changed from {prior_bias} to {raw_bias} since {since}.")

        # --- Always-on informational note (not a warning) ---
        if target_t1 and float(target_t1) > 0:
            flags.append(
                f"{TARGET1_NOTE_PREFIX}, a common approach is moving your stop to breakeven once price "
                f"reaches Target 1 (${float(target_t1):.{dp}f})."
            )

    except Exception as e:
        flags.append(f"Exit watch could not be fully evaluated this run ({e}).")

    if not flags:
        flags.append("No exit-watch flags are active right now — nothing here suggests changing your position early.")

    return flags