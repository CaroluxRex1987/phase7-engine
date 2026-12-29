from typing import NamedTuple

import pandas as pd
import numpy as np
import pandas_ta as ta

from core import config

# ROUND 6 (Meta Muse Spark 1.3), F1 -- T2-4 Explicit Configuration, Moderate.
# Was a function local inside add_technical_indicators, invisible to
# decision_log.module_snapshot() -- getattr(module, name) cannot reach a name
# that only exists inside a function's own frame. Promoted to module scope,
# value unchanged, and registered in core/decision_log.py's
# FINGERPRINTED_MODULES. See that function's own comment for what this
# threshold does and why 10x.
SPIKE_RATIO = 10.0

# ENTRY 2, 17 December 2026 (Viktor's ruling of that day; DECISIONS, "Ruling,
# 17 December 2026 -- entry 2 ..."). What unbacked_candle below reads: a candle
# whose true range is over UNBACKED_RANGE_RATIO times the median of the
# UNBACKED_LOOKBACK candles before it, on a volume under UNBACKED_VOLUME_RATIO
# times theirs, anywhere in the last UNBACKED_LOOKBACK candles.
#
# 5 and 2 are starting values, chosen on the same candles they were measured
# on: of 9,683 real 4h candles (eleven pairs and BTC, July to December 2026),
# 94 ranged over 5x and every one of them on at least 2.18x its usual volume.
# The lookback is the volume-spike guard's 20 by value and not by name: entry
# 16 asks whether that guard's window should be wider, and an answer to it
# should not move this.
UNBACKED_RANGE_RATIO = 5.0
UNBACKED_VOLUME_RATIO = 2.0
UNBACKED_LOOKBACK = 20


class IndicatorFailure(NamedTuple):
    """
    One indicator that could not be computed, and what the engine loses by it.

    SEQUENCE ITEM 9a. `consequence` is written for the person reading the
    panel, not for the person reading the traceback: "trend health is computed
    without ADX" tells an operator what to distrust, where
    "ta.adx returned None" does not.
    """
    indicator: str
    reason: str
    consequence: str

    def __str__(self):
        return f"{self.indicator}: {self.reason} — {self.consequence}"

def clean_series(series: pd.Series, method: str = "forward_fill", fallback_value: float = None) -> pd.Series:
    """
    Clean a series by turning inf into NaN, and filling gaps FORWARD.

    SEQUENCE ITEM 15 — Item 2 (No Future Information / Look-Ahead Bias) and the
    remainder of item 9a.

    THIS FUNCTION DID TWO THINGS IT DID NOT SAY IT DID

    (1) `method="forward_fill"` ran `.ffill().bfill()`. Every caller asked for a
    forward fill and got a backward one too. `ffill` covers every gap after the
    first valid value, so `bfill` only ever fired on the leading edge — the
    warm-up rows of an indicator, filled with the first value that indicator
    ever produced, which lies in their future.

    In the engine as it stands that cannot reach a decision: the analysis is
    made at the last bar of a 450-row frame and the contaminated rows are four
    hundred bars behind every window. It is a latent leak, not a live one. But
    Item 2 says "information unavailable at the exact decision timestamp must
    never influence that decision", and the Constitution's own note on
    backtesting says Item 2 "deserves the most explicit, deliberate checking of
    any invariant in this document once that work starts, since a backtest with
    a hidden look-ahead leak is the single most common way a system convinces
    itself it works when it doesn't." A backtest walks the decision timestamp
    backwards. On the day that harness is written, every one of these fills
    becomes a live leak, silently, with no code change to blame.

    (2) The final sweep — `fillna(median or 0.0)` — was a fabrication of the
    exact kind item 9a was written to remove, one layer below where item 9a
    looked.

    It mattered more than the backfill. An indicator that came back entirely
    NaN left this function as a column of ZEROS, and the callers' guards read

        rsi = clean_series(ta.rsi(...))
        if rsi is None or rsi.isna().all():   # can never be true
            raise ValueError("pandas_ta returned no usable RSI")

    `isna().all()` was already false, because this function had replaced every
    NaN with 0.0 before the check ran. So a completely failed RSI became RSI=0
    on every bar — maximum oversold — with no failure reported. A completely
    failed ATR became ATR=0, which is a stop distance of zero and three targets
    on top of the entry price. Item 9a's tests injected failures by raising, so
    the returns-nothing path was never exercised and the guards were never
    watched to see whether they could fire.

    WHAT IT DOES NOW

    Forward only, and NaN is a legitimate return value. A series that is all
    NaN comes back all NaN, so the caller's guard means what it says. Leading
    NaNs stay NaN, because a 14-period RSI genuinely has no value at bar 3 and
    inventing one is the leak.

    Args:
        series: Input series to clean
        method: 'forward_fill' or 'fill_value'. Any other name raises
            ValueError (round 8's F6; see the comment above the methods).
        fallback_value: Value to use when method='fill_value' — the one
            explicit substitution left, and the caller has to ask for it by
            name and supply the number itself. 'fill_value' without it
            raises ValueError.

    Returns:
        Cleaned series. May contain NaN. That is the point.
    """
    # ROUND 8's F6, 11 October 2026 (point 8 of the triage of 5 October, the
    # label and record batch). Two methods stood here beside the two that
    # remain, and no caller outside tests/ used either:
    #
    #   - 'interpolate' ran `series.interpolate(method='linear',
    #     limit_direction='forward')`. A linear interpolation fills an
    #     interior gap from the values on BOTH sides of it, so every filled
    #     row read the next valid row -- a bar in its future (Item 2). It
    #     also carried the last value across the trailing edge, the decision
    #     bar the forward_fill branch below refuses to fill (finding 3).
    #   - 'drop' ran `series.dropna()`: no future, but unused (Item 16), and
    #     it returned a shorter series whose rows no longer lined up with the
    #     frame's.
    #
    # Both are removed. A name this function does not know, and 'fill_value'
    # without a number, used to fall through every branch and return the
    # series with only inf turned to NaN -- no error, nothing filled. They
    # now raise, so a caller who writes method="interpolate" is told so,
    # rather than getting a series it did not ask for.
    accepted = ("forward_fill", "fill_value")
    if method not in accepted:
        raise ValueError(
            f"clean_series: unknown method {method!r}; accepted: "
            f"{', '.join(accepted)}")
    if method == "fill_value" and fallback_value is None:
        raise ValueError(
            "clean_series: method 'fill_value' needs a fallback_value")

    if series is None or series.empty:
        return series

    # Replace inf values with NaN
    series = series.replace([np.inf, -np.inf], np.nan)

    # FINDING 7, ruled by Viktor on 27 September 2026 (DECISIONS, "Ruling,
    # 27 September 2026 -- indicator values are no longer replaced beyond
    # 5 sigma (finding 7)"). A block stood here that set every value more
    # than five standard deviations from the series' mean to NaN, once the
    # series had more than 10 values. It was removed; the inf step above is
    # kept. Three reasons, each measured:
    #
    #   - It erased real readings. A fresh SuperTrend flip of fewer than
    #     n/26 bars, in a direction series of n values that is otherwise
    #     one-sided, lies beyond 5 sigma (16 bars on a 450-bar frame, whose
    #     direction has 440 values after the warm-up); so did an ATR of about
    #     2.2x its usual level at the decision bar.
    #   - At the decision bar an erased value is not "cleaned", it is a
    #     reported indicator FAILURE (the trailing-edge rule below leaves it
    #     NaN, and unusable_reason() refuses it). Inside the frame it was
    #     quietly replaced by the previous bar's value, and nothing recorded
    #     either.
    #   - The mean and standard deviation spanned the whole series, so
    #     whether bar k survived depended on bars after k. A backtest that
    #     computes indicators once over its history would have leaked later
    #     bars into earlier decisions (Item 2).
    #
    # Checking the CANDLES for bad data is a different question. It was put
    # on the list for after the audit and built on 17 December 2026, entry 2:
    # data/validation.py's docstring names its three checks, of which
    # unbacked_candle below is one. Nothing in the test suite pinned the old
    # behaviour: the rule needed more than 10 values, the longest series a
    # test passed to this function directly had 10, and on the fixture frames
    # the engine tests use it fired on no value at all.
    # tests/test_no_outlier_replacement.py now pins its absence.

    # Apply cleaning method. SEQUENCE ITEM 15: `.bfill()` removed from the
    # forward_fill branch and limit_direction changed from 'both' to 'forward'
    # in the interpolate branch (removed since, F6 above). Both filled from
    # later rows; see the docstring.
    #
    # FINDING 3 RE-AUDIT, 1 September 2026 -- THE TRAILING EDGE.
    #
    # `ffill()` fills every gap after the first valid value, and the decision
    # bar is the last row. So an indicator that had no value at the bar the
    # analysis is made on came back holding the PREVIOUS bar's number, and
    # every guard downstream tests `.isna().all()`, which such a series can
    # never satisfy. A stale reading occupied the decision row, indis-
    # tinguishable from a measurement, and nothing recorded a failure.
    #
    # The argument is item 15's own, applied to the other end of the series:
    # leading NaNs stay NaN because "a 14-period RSI genuinely has no value at
    # bar 3 and inventing one is the leak". A missing value at the LAST bar is
    # the same claim about the one row that decides the trade. Interior gaps
    # still fill forward -- the last real observation carried across a gap is
    # a defensible reading, and a real value follows it. Nothing follows the
    # trailing edge.
    last_valid = series.last_valid_index()
    if method == "forward_fill":
        series = series.ffill()
        if last_valid is not None:
            trailing = series.index > last_valid
            if trailing.any():
                series.loc[trailing] = np.nan
    elif method == "fill_value":
        series = series.fillna(fallback_value)

    # SEQUENCE ITEM 15: the final sweep lived here.
    #
    #     if series.isna().any():
    #         median_val = series.median()
    #         series = series.fillna(median_val if isfinite(median_val) else 0.0)
    #
    # It is gone. A median is a plausible number and that is precisely what
    # makes it dangerous — the reader cannot distinguish it from a measurement.
    # An all-NaN input took the `else 0.0` branch and came back as a column of
    # zeros, which is what silenced three of item 9a's guards.
    return series

def unusable_reason(series, name: str = "the series"):
    """
    Why this series cannot be used for a decision, or None if it can.

    FINDING 3 RE-AUDIT, 1 September 2026. Every guard in this file used to ask
    only `.isna().all()` -- "did the calculation return nothing at all". That
    catches total failure and nothing else. It does not catch the case the
    engine actually depends on: a series with 299 good values and no value at
    the bar the decision is made on.

    The audit named ATR and SuperTrend direction. Injecting a trailing NaN into
    each indicator in turn showed the same result for ATR, RSI, ADX, SuperTrend
    AND both EMAs -- no failure recorded, column present, decision row holding
    the previous bar's number. It is a property of the guard, not of any one
    indicator, so the guard is now one function and every caller asks it.

    Three ways a series is unusable, in the order they are worth reporting:

        1. it does not exist          -- the call returned None or an empty frame
        2. it is empty of values      -- every entry is NaN (the old check)
        3. it has no value HERE       -- the decision bar, the last row

    (3) is the new one. It reads the last row rather than scanning, because
    that is the row every consumer of this frame reads: engine_core.py takes
    .iloc[-1] of ATR, ST_Direction, EMA_20, EMA_50, HVN and LVN; entry_model
    takes .iloc[-1] of ATR and HVN (VWMA and RSI too until the redesign's
    stage 4, and VWMA is not computed since stage 7); bias_engine takes
    .iloc[-1] of ATR and close.
    """
    if series is None:
        return f"{name} was not returned by the calculation"
    if len(series) == 0:
        return f"{name} came back empty"
    if series.isna().all():
        return f"{name} computed without raising, but every value is NaN"
    last = series.iloc[-1]
    try:
        finite = bool(np.isfinite(last))
    except (TypeError, ValueError):
        finite = False
    if not finite:
        return (f"{name} has no usable value at the decision bar (the last "
                f"candle); the rest of the series computed, so this is a gap "
                f"at exactly the row the analysis is made on")
    return None


def unbacked_candle(df):
    """
    The widest recent candle with no volume behind it, as an IndicatorFailure,
    or None.

    ENTRY 2, 17 December 2026, ruled by Viktor: the third of its three checks
    and the only one that is a judgement (data/validation.py's docstring names
    all three). A price the exchange really printed, far from where the market
    was, makes a possible candle that agrees with its own turnover and with
    its neighbours. What it does not have is volume: a real move of that size
    trades. So the size is not what is asked about -- on size alone this
    refused 424 of 3,860 replayed runs, all on real moves -- but size without
    volume.

    The candle is used as it is, as the isolated volume spike is; the run is
    degraded, so no trade is authorised on it. It stays degraded while the
    candle is among the last UNBACKED_LOOKBACK, because ATR carries it for
    that long: what such a print does is widen the stop, and the targets with
    it, on every run after it.

    For the candles the decision is made on, so engine_core calls it on the
    asset's own 4h frame alone. Two of 1,531 real daily candles would meet it
    and the daily frame decides by its close and EMA_50; BTC is reference.

    A candle with fewer than UNBACKED_LOOKBACK candles before it is not judged,
    nor is one after a stretch whose median range or volume is zero: there is
    no usual to compare it with.
    """
    previous_close = df["close"].shift(1)
    true_range = pd.concat([df["high"] - df["low"],
                            (df["high"] - previous_close).abs(),
                            (df["low"] - previous_close).abs()],
                           axis=1).max(axis=1)
    usual_range = true_range.shift(1).rolling(UNBACKED_LOOKBACK).median()
    usual_volume = df["volume"].shift(1).rolling(UNBACKED_LOOKBACK).median()
    unbacked = ((true_range > UNBACKED_RANGE_RATIO * usual_range)
                & (df["volume"] < UNBACKED_VOLUME_RATIO * usual_volume)
                & (usual_range > 0))

    recent = unbacked.iloc[-UNBACKED_LOOKBACK:]
    if not recent.any():
        return None

    times_range = (true_range / usual_range).iloc[-UNBACKED_LOOKBACK:][recent]
    when = times_range.idxmax()
    times_volume = df.loc[when, "volume"] / usual_volume.loc[when]
    others = int(recent.sum()) - 1
    more = f" ({others} more like it)" if others else ""
    return IndicatorFailure(
        indicator="candle",
        reason=(f"the candle of {when}, in the last {UNBACKED_LOOKBACK}, "
                f"ranges {times_range.loc[when]:.1f}x the median of the "
                f"{UNBACKED_LOOKBACK} before it on {times_volume:.2f}x their "
                f"median volume{more}"),
        consequence=("a price with no volume behind it is used as-is in ATR, "
                     "which sets the stop, the targets and entry quality's "
                     "distances, and in ADX -- not fabricated away -- but "
                     "this run is degraded, so no trade is authorised on it"),
    )


def _start_from_mean(series, length):
    """
    `series` with its first `length` values replaced by their mean, placed on
    the last of them, the rows before it NaN.

    ENTRY 80, 22 December 2026. This is where pandas_ta starts ta.ema and
    ta.atr (pandas_ta 0.4.71b0, `presma` in both), so an ewm() over the result
    is their number and not one that approaches it. The EMA and ATR fallbacks
    below ran their ewm() over the series itself, which starts from its first
    value. The two starts fade together, but not within a short frame.
    """
    started = series.astype(float).copy()
    mean = started.iloc[:length].mean()
    started.iloc[:length] = np.nan
    started.iloc[length - 1] = mean
    return started


def add_technical_indicators(df: pd.DataFrame, inplace: bool = False):
    """
    Add the core technical indicators, and report anything that could not be
    computed instead of inventing a value for it.

    Returns:
        (df, failures) — the frame, and a list of IndicatorFailure records.
        An empty list means every indicator was computed from real data.

    SEQUENCE ITEM 9a. Item 13 (Fail Safely) and Item 8 (Epistemic Honesty),
    which the audit reported separately and which are one defect.

    WHAT THIS USED TO DO

    Every indicator here had an `except` that substituted a constant:

        RSI          50.0     the exact centre of the scale — "no opinion",
                              which is a reading, not the absence of one
        ADX          25.0     the conventional trend/no-trend boundary
        ATR          close × 0.02
        SuperTrend   close
        ST_Direction 1.0      bullish
        EMA_20/50    an ewm() fallback, which is a real computation

    Every one of those is a number the engine then treated as a measurement.
    Nothing downstream could tell a fabricated 50.0 from a market that really
    is at RSI 50, and the panel printed both identically.

    ST_Direction = 1.0 is the sharpest case: a failed SuperTrend calculation
    reported *bullish*. Not neutral, not unknown — a direction, chosen by
    whoever wrote the fallback, presented as the market's.

    WHAT IT DOES NOW

    On failure the column is NOT WRITTEN and the failure is recorded. Two
    channels on purpose: the absent column means no fabricated value can be
    read by accident, and the record is the explicit signal the engine acts on.

    An absent column alone would have been quieter but not safer — Item 3's
    lesson is that a defect you cannot name is a defect you cannot report, and
    engine_core needs to tell the operator *which* indicator failed, not merely
    that something did.

    THE EMA FALLBACK IS KEPT, DELIBERATELY

    It is the same EMA computed with pandas instead of pandas_ta: an ewm() of
    the same span, started from the mean of the first `length` closes as
    ta.ema is (_start_from_mean). A fallback that recomputes the same quantity
    by another route is not the defect this item is about — substituting a
    constant for a measurement is. Recorded so the distinction is deliberate
    rather than an oversight.

    ENTRY 80, 22 December 2026: until then it started from the first close,
    and this section said the two gave the same number. On a frame of 450
    candles they do. On one of 50 they do not: over 150 random frames a
    length, at 3% a candle, EMA_50 at the last candle was off by a median of
    1.5% and at most 7.1% at 50 candles, 0.1% and 0.6% at 120. A pair listed
    20 days ago has 120 4h candles; one listed 50 days ago has 50 daily ones.
    The RSI and ATR fallbacks had the same fault, smaller (0.9 points and 0.7%
    at 50 candles, medians), and start as pandas_ta's do now.

    The RSI and ATR fallbacks make the same claim, and until 5 September 2026
    it was not true of them. Both smoothed with a simple moving average where
    pandas_ta uses Wilder's RMA, so "the same quantity by another route" was
    a different quantity under the same column name — 15.3 RSI points and 1.8%
    of ATR apart on this repo's own fixture. Audit Finding 5. Both now use
    Wilder's smoothing; see the notes at each fallback. The distinction this
    section draws is only worth drawing if the equivalence it rests on is
    checked, so tests/test_no_fabricated_fallbacks.py checks it on the
    fixture's 450 candles, and
    tests/test_a_fallback_gives_pandas_tas_number.py on short frames.

    RUNS THAT DEGRADE DO NOT HALT

    Viktor ruled on 29 August that a failed indicator degrades rather than
    halts: the engine continues, records what failed, reduces confidence and
    trade quality accordingly, and a degraded result does not by itself
    authorize trading. That ruling went against both GLM's recommendation and
    Claude's instinct, which is why it was Viktor's to make.

    So this returns failures rather than raising. engine_core decides what a
    run missing ADX is still allowed to say.
    """

    if not inplace:
        df = df.copy()

    failures = []

    def failed(indicator, exc, consequence):
        failures.append(IndicatorFailure(
            indicator=indicator,
            reason=f"{type(exc).__name__}: {exc}",
            consequence=consequence,
        ))

    # Validate and clean input data (vectorized operations)
    required_cols = ["open", "high", "low", "close", "volume"]

    # Batch clean all columns at once to reduce overhead
    #
    # SEQUENCE ITEM 15: was `.ffill().bfill()`. Backfilling a price column
    # invents a bar out of the one after it. Forward only now.
    #
    # Worth knowing that this loop is close to unreachable for the NaN case:
    # data/validation.py rejects any NaN in an OHLCV column (validate_ohlcv)
    # and runs in data_fetcher before the frame gets here. It is kept as a
    # guard for callers that did not come through the fetcher, not deleted,
    # because the cost is one pass and the failure it guards against is a
    # fabricated price.
    #
    # FINDING 3 RE-AUDIT, 1 September 2026: this loop forward-filled the
    # PRICE columns with no trailing-edge exception, so a truncated or
    # corrupt final candle became a synthetic bar repeating the previous
    # close -- and then every indicator, the current price, the stop distance
    # and the panel's CURRENT PRICE read it as a real bar. It is the same
    # trailing-edge fabrication clean_series now refuses, one layer further
    # up and on the rawest input there is.
    #
    # The comment above says this loop is close to unreachable because
    # validation.py rejects NaN OHLCV upstream, and that it is kept "as a
    # guard for callers that did not come through the fetcher". A guard whose
    # action is to invent the value it was guarding against is not a guard.
    # Interior gaps still fill forward; the decision bar does not, so the
    # indicator guards below see the gap and report it.
    for col in required_cols:
        if col in df.columns:
            # Use in-place operations where possible
            df[col] = df[col].replace([np.inf, -np.inf], np.nan)
            last_valid = df[col].last_valid_index()
            df[col] = df[col].ffill()
            if last_valid is not None:
                trailing = df.index > last_valid
                if trailing.any():
                    df.loc[trailing, col] = np.nan

    # ============================================================
    # CORE INDICATORS WITH NaN PROTECTION (Optimized)
    # ============================================================

    # Pre-extract close prices to avoid repeated column access
    close_prices = df["close"]

    # Calculate EMAs with optimized fallback
    # The ewm() fallbacks below are NOT fabrications and are kept — see the
    # function docstring. They compute the same exponential moving average
    # pandas_ta would, using pandas directly.
    # SEQUENCE ITEM 14: the lengths were 20 and 50 literal, while
    # config.EMA_FAST and config.EMA_SLOW held 20 and 50 and were read by
    # nothing. The column NAMES stay literal on purpose — they are the
    # dataframe's contract with trend_health, entry_model and plotting, and a
    # column named from a config value cannot be looked up by anything that
    # does not also read that value.
    for length, name in ((config.EMA_FAST, "EMA_20"), (config.EMA_SLOW, "EMA_50")):
        # ENTRIES 61 AND 67, 18 December 2026: a frame shorter than the
        # average's length has no such average. ta.ema returns None on one
        # (run on 39 candles, pandas_ta 0.4.71b0), and the ewm fallback below
        # used to compute an average over the candles there were and store it
        # under this name -- a 39-day average called EMA_50, with nothing
        # recorded. It is the same quantity by another route only when the
        # frame is long enough for the first route, so the fallback is for a
        # failed calculation and not for a short frame. The column is absent
        # and the failure named; engine_core decides what that means for the
        # frame it came from.
        if len(close_prices) < length:
            failed(name, ValueError(
                       f"the frame has {len(close_prices)} candles and an "
                       f"average of length {length} needs {length}"),
                   f"there is no {name} on this frame, so nothing is "
                   f"computed from it: the direction cannot be read from "
                   f"it, and entry quality cannot score the close's "
                   f"distance from the band's midpoint")
            continue
        try:
            ema = ta.ema(close_prices, length=length)
            # SEQUENCE ITEM 15: was ema.ffill().bfill(). An EMA's leading
            # NaNs are its warm-up and backfilling them stated a value the
            # average did not have yet.
            #
            # FINDING 3 RE-AUDIT: this branch had NO guard of any kind -- not
            # even the all-NaN one every other indicator here had. A completely
            # failed EMA that returned without raising was written to the frame
            # as a column of NaN, and engine_core reads EMA_20/EMA_50 at
            # .iloc[-1] to build the entry zone. Routed through clean_series
            # now so the trailing edge is handled identically, then checked.
            ema = clean_series(ema, method="forward_fill")
            unusable = unusable_reason(ema, f"ta.ema's {name}")
            if unusable:
                raise ValueError(unusable)
            df[name] = ema
        except Exception as primary:
            try:
                fallback_ema = clean_series(
                    _start_from_mean(close_prices, length)
                    .ewm(span=length, adjust=False).mean(),
                    method="forward_fill")
                unusable = unusable_reason(fallback_ema, f"the manual {name}")
                if unusable:
                    raise ValueError(unusable)
                df[name] = fallback_ema
            except Exception as e:
                # THE REDESIGN'S STAGE 5, 15 November 2026: this read
                # "trend health loses its slope component and entry quality
                # cannot score EMA zone position". Trend health is gone;
                # what these two columns now decide is the DIRECTION itself
                # (models/bias_engine.py, direction_from_emas, which reads
                # EMA50_Slope and the order of the two averages) and D, the
                # first of entry quality's two parts, which measures the
                # close's distance from the band's midpoint in ATRs.
                failed(name, e,
                       "the direction cannot be read, since it is EMA50's "
                       "slope and the order of EMA_20 and EMA_50, and entry "
                       "quality cannot score the close's distance from the "
                       f"band's midpoint (primary: {primary})")

    # SEQUENCE ITEM 9a: both paths used to end in fallback_value=50.0.
    #
    # The second path is a real RSI calculation, so it stays — like the EMA
    # fallback, it computes the same quantity by another route. What goes is
    # the constant underneath both: 50.0 is the exact centre of the scale, and
    # an oscillator pinned there reads as "perfectly balanced", which is a
    # measurement. A failed RSI is not balanced. It is absent.
    try:
        rsi = clean_series(ta.rsi(df["close"], length=config.RSI_LENGTH),
                           method="forward_fill")
        # FINDING 3 RE-AUDIT: was `if rsi is None or rsi.isna().all()`.
        unusable = unusable_reason(rsi, "pandas_ta's RSI")
        if unusable:
            raise ValueError(unusable)
        df["RSI"] = rsi
    except Exception as primary:
        try:
            # AUDIT FINDING 5, 5 September 2026. These two lines used
            # `.rolling(window=config.RSI_LENGTH).mean()` — a SIMPLE moving
            # average of the gains and losses. pandas_ta's RSI smooths them
            # with Wilder's RMA, which is a different average, so the "second
            # route" this fallback claims to be was computing a different
            # indicator under the same column name.
            #
            # Measured on this repo's pinned AEROUSDT 4h fixture (450 bars):
            # on the final bar pandas_ta reads 69.14 and the SMA version read
            # 84.45 — 15.3 points apart, across the 70 line that entry_model
            # scored RSI extension against. The largest divergence anywhere in
            # the frame was 38.9 points. Nothing reported it, because
            # test_degraded_state asserts this path is NOT a degradation, on
            # the stated grounds that it "recomputes the same quantity by
            # another route". That claim was false. It is true now.
            #
            # Wilder's RMA is an EWM with alpha = 1/length and no adjustment.
            # Same fixture, same bar: this version reads 69.140344 against
            # pandas_ta's 69.140344.
            #
            # ENTRY 80, 22 December 2026. This note went on to say that the
            # two seed differently and that it does not matter on a 300-bar
            # frame. A young pair's frame is shorter. And it was wrong that
            # pandas_ta's RSI is seeded from an SMA (0.4.71b0, read): it
            # averages from the first CHANGE. The first candle has none, and
            # `where` turned that absence into a change of zero, which the
            # average then started from. clip() leaves it absent, so the two
            # start on the same candle.
            delta = df["close"].diff()
            _rsi_alpha = 1.0 / float(config.RSI_LENGTH)
            gain = delta.clip(lower=0).ewm(alpha=_rsi_alpha, adjust=False).mean()
            loss = (-delta).clip(lower=0).ewm(alpha=_rsi_alpha, adjust=False).mean()
            # RULING, 12 September 2026 (Viktor): fix the RSI fallback.
            # AUDIT (requested-run 5, GPT-6 Astra's round-5 report, 12
            # September). A purely monotonic price run -- a real, if rare,
            # market condition, and the one where an overbought/oversold RSI
            # reading matters most -- has zero down-bars, so `loss` is zero
            # throughout. `loss.replace(0, np.nan)` turned that into rs = NaN
            # everywhere, so `unusable_reason` correctly saw an all-NaN series
            # and this fallback failed OUTRIGHT: RSI went missing for the
            # whole run rather than reading the mathematically correct value.
            # pandas_ta, given the identical input, returns 100.0 (all gains,
            # no losses -- the textbook definition). Restoring that: `rs`
            # still avoids the literal division by zero, and the two cases
            # `replace(0, np.nan)` had silently made unusable are resolved
            # explicitly afterward -- zero loss with any gain is maximally
            # overbought (100), zero loss AND zero gain is a flat price with
            # no information (the conventional 50, the same "no opinion"
            # value RSI's centre already means elsewhere in this file).
            # Verified this does not move the pinned 450-bar fixture's RSI at
            # any bar: real market data does not hold a Wilder-smoothed
            # average loss at exactly zero, so `zero_loss` is False
            # throughout it and both `.mask()` calls below are no-ops there.
            rs = gain / loss.replace(0, np.nan)
            rsi = 100 - (100 / (1 + rs))
            zero_loss = loss == 0
            rsi = rsi.mask(zero_loss & (gain > 0), 100.0)
            rsi = rsi.mask(zero_loss & (gain == 0), 50.0)
            rsi = clean_series(rsi, method="forward_fill")
            unusable = unusable_reason(rsi, "the manual RSI")
            if unusable:
                raise ValueError(unusable)
            df["RSI"] = rsi
        except Exception as fallback:
            # FINDING 3 RE-AUDIT: this said "scores RSI extension at 0 of 15",
            # which was never what happened. entry_model's fallback was 50.0 --
            # inside the 40-60 band, so a missing RSI scored the FULL 15 of 15.
            # The consequence text was a user-facing claim that contradicted
            # the calculation, which is the same Item 8 defect as the "Lookback
            # 8" line the audit flagged. entry_model now leaves the component
            # at its neutral default and this says so.
            # THE REDESIGN'S STAGE 5, 15 November 2026. This read "entry
            # quality scores RSI extension at its neutral 10 of 15 rather
            # than from a reading, and trend health loses its momentum
            # component". BOTH HALVES WERE STALE, and the first became stale
            # one stage earlier than the second: entry quality has been D + H
            # since stage 4 (15 November 2026) and has no RSI part at all, so
            # this string has been a user-facing claim about a component that
            # does not exist since that commit -- the same Item 8 defect F9(4)
            # fixed here on 12 October and the re-audit fixed before that, for
            # the third time on this one line. Found by scanning every
            # operator-facing string in the engine for the names this stage
            # removes, not by a failing test.
            #
            # What RSI decides now: nothing scores it, and its one remaining
            # reader is the price/RSI disagreement
            # (indicators/trend_readings.py), which the confirmation gate
            # consults as gate 5 and the exit watch prints as a flag. The
            # sentence called it the momentum divergence until 17 December
            # 2026, when the record's key was renamed.
            failed("RSI", fallback,
                   "the price/RSI disagreement cannot be read, so the "
                   "confirmation gate's check for one does not run and the "
                   "exit watch raises no flag for one (primary: "
                   f"{primary})")

    # SEQUENCE ITEM 5a: Bollinger Bands removed. BB_lower, BB_middle and
    # BB_upper were written on both the success and fallback paths and read
    # nowhere in the engine — verified by scanning every module for a read.
    # Item 16 (no unconsumed complexity): computing three columns per run that
    # nothing consumes is cost without benefit, and every fallback that writes
    # a fabricated value is one more path Item 13 would otherwise have to give
    # honest semantics to.
    #
    # config.BB_LENGTH and config.BB_STD were left unused by 5a and are
    # removed from config.py at sequence item 14.

    # ADX / DI with error handling
    try:
        adx_df = ta.adx(df["high"], df["low"], df["close"], length=config.ADX_LENGTH)
        if adx_df is not None and not adx_df.empty:
            # SEQUENCE ITEM 5a: DIP and DIM (the directional indicators at
            # columns 1 and 2) were written here and read nowhere. ADX itself
            # is consumed — trend_health and bias both read it — so the call
            # stays and only the two unread columns go.
            #
            # Note for anyone deleting by name: `DIM` is also colorama's
            # dim-text style, used at panel_render.py:1181 as `dim =
            # Style.DIM`. That is unrelated to this dataframe column and
            # removing it breaks the panel's formatting.
            adx = clean_series(adx_df.iloc[:, 0], method="forward_fill")

            # SEQUENCE ITEM 15: ADX had no all-NaN guard, unlike RSI, ATR and
            # SuperTrend. It did not need one while clean_series was quietly
            # turning an all-NaN column into zeros — nothing looked NaN, ever.
            # With that removed, a frame that comes back present but empty of
            # values has to be caught here or it reaches trend_health as a
            # column of NaN with no failure recorded. ADX 0 would have read as
            # "no trend at all", the opposite end of the scale from the 25.0
            # item 9a removed.
            # FINDING 3 RE-AUDIT: was `if adx.isna().all()`.
            unusable = unusable_reason(adx, "ta.adx's ADX column")
            if unusable:
                raise ValueError(unusable)
            df["ADX"] = adx
        else:
            raise ValueError("ta.adx returned an empty frame")
    except Exception as e:
        # SEQUENCE ITEM 9a: was pd.Series(25.0, index=df.index).
        #
        # 25 is the conventional line between "trending" and "not trending",
        # so a failed ADX did not merely invent a number — it invented the
        # single most ambiguous one, sitting exactly on the boundary that
        # trend_health and bias both tested against then.
        #
        # ROUND 8, F9(4), 12 October 2026: the consequence read "(25 of its
        # 100 points) and bias cannot test trend strength". Both halves were
        # stale. trend_health's adx_strength is min(ADX * 1.2, 40), so the
        # component is worth up to 40; 25 was the ceiling of
        # continuation_strength's ADX term, removed on 19 September. Bias has
        # read no ADX of its own since then -- it reaches bias only through
        # trend health. And the consequence that matters most was missing:
        # since fix 2 (1b25f36) the confirmation gate refuses both sides when
        # ADX has no valid reading. Round 5 reported the "25" on 12 September;
        # it was not fixed then.
        # THE REDESIGN'S STAGE 5, 15 November 2026: the first half named
        # trend health's adx_strength, min(ADX * 1.2, 40). Trend health is
        # gone and ADX reaches no score at all now -- the gate is its one
        # reader, which is the half that always mattered and the half F9(4)
        # added. Third correction of this one string; each time the prose
        # outlived the calculation it described.
        failed("ADX", e,
               "the confirmation gate refuses both sides, since no trade is "
               "taken without an ADX reading")

    # SuperTrend with error handling
    # A9 FIX: This is now the single, canonical SuperTrend implementation for the
    # engine (pandas_ta-based). The previous standalone custom loop-based
    # implementation in supertrend.py was never imported/called anywhere in the
    # pipeline (main.py, engine_core.py, structure.py, plotting.py, or any other
    # module) — it was dead code that only posed a future collision risk on the
    # same "SuperTrend" / "ST_Direction" column names. It has been deleted.
    # Length/multiplier are pulled from config.py instead of being hardcoded,
    # so config.SUPERTREND_LENGTH / config.SUPERTREND_MULT actually control the
    # calculation. Sequence item 14 did the same for every other length in this
    # file — until then SuperTrend was the only indicator config could reach.
    try:
        st_df = ta.supertrend(
            df["high"], df["low"], df["close"],
            length=config.SUPERTREND_LENGTH,
            multiplier=config.SUPERTREND_MULT,
        )
        if st_df is not None and not st_df.empty:
            # FINDING 3 RE-AUDIT: the LEVEL had no guard at all -- only the
            # direction was checked, and only for all-NaN. The level is drawn
            # on the chart and read by plotting; the direction feeds bias and
            # Exit Watch. Both are now checked the same way, at the decision
            # bar, before either is written.
            # ENTRY 33, 5 December 2026: the last sentence but one is not so
            # at eb0819a. utils/plotting.py does not name SuperTrend, and the
            # direction feeds Exit Watch alone since the redesign's stage 5
            # (15 November 2026). Comment only; the check is unchanged.
            level = clean_series(st_df.iloc[:, 0], method="forward_fill")
            direction = clean_series(st_df.iloc[:, 1], method="forward_fill")

            unusable = (unusable_reason(level, "SuperTrend's level")
                        or unusable_reason(direction, "SuperTrend's direction"))
            if unusable:
                raise ValueError(unusable)

            df["SuperTrend"] = level
            df["ST_Direction"] = direction
        else:
            raise ValueError("ta.supertrend returned an empty frame")
    except Exception as e:
        # SEQUENCE ITEM 9a: was df["SuperTrend"] = df["close"] and
        # df["ST_Direction"] = pd.Series(1.0, index=df.index).
        #
        # This is the sharpest of the fabrications. ST_Direction = 1.0 is
        # BULLISH. A failed SuperTrend calculation did not report "unknown" or
        # even "neutral" — it reported a direction, chosen by whoever wrote the
        # fallback, and the engine presented it as the market's.
        #
        # bias_engine reads supertrend_direction as one of its factors and
        # build_exit_watch compares it against the previous run to raise a
        # "SuperTrend flipped" flag. Both were being fed a constant.
        #
        # ENTRY 33, 5 December 2026: bias_engine has read nothing of it since
        # the redesign's stage 5 (15 November 2026), and the consequence said
        # "bias loses its SuperTrend factor and Exit Watch cannot detect a
        # SuperTrend flip against the previous run" -- a factor that no
        # longer existed, recorded in every degraded run's list. The next run
        # now finds this run's direction saved as null, not 0.0, so it
        # cannot compare either, and the consequence says so.
        failed("SuperTrend", e,
               "Exit Watch cannot detect a SuperTrend flip against the "
               "previous run, and the next run cannot either")

    # SEQUENCE ITEM 5a: Typical_Price removed — written once, read nowhere.
    # It is the classic (H+L+C)/3 input to VWAP and CCI, neither of which this
    # engine calculates.

    # ============================================================
    # SECONDARY INDICATORS WITH NaN PROTECTION
    # ============================================================

    # SEQUENCE ITEM 9a: the primary path's fallback_value was
    # df["close"].iloc[-1] * 0.02 — a flat 2% of the last price, asserted as
    # this market's volatility.
    #
    # ATR sets the stop distance and all three targets. A fabricated ATR does
    # not produce a wrong indicator reading; it produces a wrong risk plan,
    # with stop and targets placed by a constant that has nothing to do with
    # how this instrument actually moves.
    #
    # The manual true-range calculation stays: like the EMA and RSI fallbacks
    # it is the same quantity by another route, not a substitute for it.
    try:
        atr = clean_series(
            ta.atr(df["high"], df["low"], df["close"], length=config.ATR_LENGTH),
            method="forward_fill")
        # FINDING 3 RE-AUDIT: was `if atr is None or atr.isna().all()`. This is
        # the guard the audit quoted. ATR sets the stop distance and all three
        # targets, so a stale value here is not a wrong indicator reading -- it
        # is a risk plan measured on the wrong bar.
        unusable = unusable_reason(atr, "pandas_ta's ATR")
        if unusable:
            raise ValueError(unusable)
        df["ATR"] = atr
    except Exception as primary:
        try:
            tr1 = df["high"] - df["low"]
            tr2 = (df["high"] - df["close"].shift(1)).abs()
            tr3 = (df["low"] - df["close"].shift(1)).abs()
            tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1, skipna=True)
            # AUDIT FINDING 5, 5 September 2026 — the same defect as the RSI
            # fallback above, in the indicator where it costs the most. This
            # was `tr.rolling(window=config.ATR_LENGTH).mean()`, a simple
            # average of the true range; pandas_ta's ATR uses Wilder's RMA.
            #
            # On the pinned fixture the final bar read 0.01036334 against
            # pandas_ta's 0.01055373 — 1.80% low, with a worst case of 29.8%
            # earlier in the frame. ATR sets the stop distance and all three
            # targets, so that is the risk plan measured with a different
            # instrument, silently, on any run where pandas_ta's ATR failed.
            #
            # With Wilder's smoothing the final bar reads 0.01055373 — equal to
            # pandas_ta to the printed precision.
            #
            # ENTRY 80, 22 December 2026: started from the mean of the first
            # `length` true ranges, as ta.atr is (_start_from_mean). It
            # started from the first one, which left ATR off by a median of
            # 0.7% and at most 3.5% on random 50-candle frames. The first
            # n-1 bars are NaN again, as they are in pandas_ta's.
            atr = clean_series(
                _start_from_mean(tr, config.ATR_LENGTH)
                .ewm(alpha=1.0 / float(config.ATR_LENGTH), adjust=False).mean(),
                method="forward_fill")
            unusable = unusable_reason(atr, "the manual true range")
            if unusable:
                raise ValueError(unusable)
            df["ATR"] = atr
        except Exception as fallback:
            failed("ATR", fallback,
                   "no stop distance and no targets can be computed — the "
                   f"entire risk plan is unavailable (primary: {primary})")

    # SEQUENCE ITEM 5a: KAMA removed. The column itself was read by exactly
    # one thing — the slope loop below, which produced KAMA_Slope, which
    # nothing read. A dead chain two links long: the only consumer of KAMA
    # existed to feed a consumer that did not exist.
    #
    # config.KAMA_LENGTH was left unused by 5a and is removed from config.py at
    # sequence item 14.

    # THE REDESIGN'S STAGE 7, 21 November 2026: VWMA IS NO LONGER COMPUTED.
    # Its one reader was entry quality's VWMA distance, and that part left
    # entry quality at stage 4, when it became D + H (Viktor's ruling of
    # 7 November; the draft's section 3.2). From then until this stage the
    # column was computed every run, recorded in
    # lineage.indicators_at_decision_bar and read by nothing -- an Item 16
    # breach (no unconsumed complexity), recorded by stage 5 and removed here
    # by Viktor's ruling of 17 November 2026 (DECISIONS, "Ruling, 17 November
    # 2026 -- the redesign's build is seven stages ..."). The block's history
    # -- item 3's re-audit, sequence items 9a and 15, and round 5's F3, each a
    # fabrication or a trailing-edge fill removed from it in turn -- is in the
    # dated record and in git at the commit before this one. The volume-spike
    # guard below kept config.VWMA_LENGTH as its window, and nothing else read
    # it; the constant is VOLUME_SPIKE_WINDOW since 17 December 2026.

    # ============================================================
    # ITEM 3 RE-AUDIT (Finding 1): ISOLATED VOLUME SPIKE, DEGRADED NOT REJECTED
    # ============================================================
    #
    # data/validation.py deliberately does not reject an isolated extreme
    # volume reading — see that module's docstring. A spike is real data, and
    # rejecting the run over a busy market would make the engine least
    # available exactly when it matters most.
    #
    # But "not rejected" cannot mean "reaches bias, structure and entry quality
    # with no record of it" either — that was the auditor's concrete scenario:
    # a single candle with volume = 10^12 can move volume_expansion,
    # volume_sentiment, the bias score, VWMA and entry quality, and the panel
    # would show a clean analysis. Ruled by Viktor, 31 August 2026: the spike's
    # real value reaches every calculation UNALTERED — nothing here fabricates
    # a cap or a substitute for it — but the run is recorded as degraded, so
    # DecisionModel caps confidence rather than letting a single extreme bar
    # buy full conviction.
    #
    # Checked against a rolling median of config.VOLUME_SPIKE_WINDOW candles,
    # 20, the window gate 8 reads: the trigger's volume against the median of
    # the twenty candles before it (models/entry_model.py,
    # TRIGGER_VOLUME_LOOKBACK). Not the volume profile's 449: measured over
    # 3,864 runs, that window would degrade 58% of them on real trading, and a
    # volume the exchange did not record is refused anywhere in the frame by
    # validate_ohlcv's turnover check (DECISIONS, "Decision, 19 December 2026
    # -- entries 16 and 25 ..."). The
    # median rather than the mean, because one extreme value cannot drag its
    # own baseline away from itself the way a mean would. 10x is deliberately
    # loose — a busy market can easily run 2-3x an ordinary bar; the audit's
    # own illustration was many orders of magnitude past any real trading
    # session, and this is sized to catch that, not to flag Tuesday.
    if "volume" in df.columns:
        vol = pd.to_numeric(df["volume"], errors="coerce")
        window = min(config.VOLUME_SPIKE_WINDOW, len(vol))
        # SPIKE_RATIO is now module-level -- see top of file (round 6, F1).
        if window >= 5:
            recent = vol.iloc[-window:]
            finite_recent = recent[np.isfinite(recent)]
            baseline_median = float(finite_recent.median()) if len(finite_recent) else 0.0
            if baseline_median > 0:
                spikes = finite_recent[finite_recent > SPIKE_RATIO * baseline_median]
                if len(spikes):
                    worst = float(spikes.max())
                    failures.append(IndicatorFailure(
                        indicator="volume",
                        reason=(f"a candle in the last {window} carries volume "
                                f"{worst:.0f}, {worst / baseline_median:.1f}x "
                                f"the window's median ({baseline_median:.0f})"),
                        # THE REDESIGN'S STAGE 5, 15 November 2026: this
                        # named VWMA, volume sentiment and the bias score,
                        # and said confidence was capped. The bias score and
                        # confidence are gone, and nothing reads VWMA at all
                        # since stage 4 took the VWMA part out of entry
                        # quality. What this frame's volume decides now is
                        # the trigger's volume against the median of the
                        # twenty candles before it (gate 8). The turnover
                        # gate 7 compares with the liquidity floor is the
                        # USDC pair's since 27 December 2026, and no longer
                        # this frame's. A degraded run authorises no trade
                        # at all, which is a stronger statement than a capped
                        # number and is what the ruling of 29 August now
                        # rests on here.
                        consequence=("an isolated extreme volume reading is "
                                      "used as-is in the trigger's volume and "
                                      "its median, and in volume sentiment -- "
                                      "not fabricated away -- but this run is "
                                      "degraded, so no trade is authorised on "
                                      "it"),
                    ))

    # ============================================================
    # SLOPES WITH OPTIMIZED CALCULATION
    # ============================================================

    # Batch calculate slopes to reduce function call overhead
    #
    # SEQUENCE ITEM 5a: was four columns; VWMA_Slope and KAMA_Slope were
    # produced here and read nowhere, and KAMA itself is now gone.
    #
    # THE REDESIGN'S STAGE 7, 21 November 2026: EMA20_Slope goes too. Its
    # readers were trend health's score and acceleration, both removed at
    # stage 5, and Viktor's ruling of 7 November gave the direction EMA50's
    # slope and the EMAs' order, with EMA20's slope not read. One slope is
    # left, and it has one reader: models/bias_engine.py's
    # direction_from_emas, at the decision bar, for the asset and for BTC.
    slope_columns = ["EMA_50"]
    slope_names = ["EMA50_Slope"]

    for col, slope_name in zip(slope_columns, slope_names):
        if col in df.columns:
            # Optimized slope calculation without function call overhead
            series = df[col]
            prev_values = series.shift(1)
            # SEQUENCE ITEM 15: was slope.ffill().bfill().fillna(0.0). Zero
            # is not a neutral filler for a slope — it is the specific claim
            # that the moving average is flat, and the direction reads EMA50's
            # sign (stage 7: this said trend_health read these at four places,
            # which stopped being true at stage 5).
            #
            # ENTRY 84, 23 December 2026: an infinite slope, which is a
            # division by a previous average of zero, was still replaced by
            # that same 0.0, so a run would have read FLAT, decided NEUTRAL
            # and recorded no failure. It is a missing value now, and the
            # forward fill that stood on the next line is gone with it: it
            # would have put the slope of an earlier candle in its place.
            # direction_from_emas answers None for a missing slope, and
            # engine_core degrades the run and names the column. Neither can
            # happen while data/validation.py refuses prices at or below zero.
            df[slope_name] = ((series - prev_values) / prev_values * 100).replace(
                [np.inf, -np.inf], np.nan)

    # ============================================================
    # FINAL SWEEP
    # ============================================================
    #
    # SEQUENCE ITEM 9a: this block used to be a second fabrication layer.
    # Any critical indicator that came out all-NaN was overwritten with the
    # same constants the except branches used — 50.0, 25.0, close, close × 0.02
    # — so even an indicator that failed *quietly*, without raising, ended up
    # as an invented number.
    #
    # It now drops the column and reports, which is the same treatment a raised
    # exception gets. An indicator that produced nothing but NaN did not
    # compute; how it failed to compute is not the operator's problem.
    # FINDING 3 RE-AUDIT: two changes here.
    #
    # (1) The list gained SuperTrend and ST_Direction. Both are read at the
    #     decision bar -- ST_Direction by Exit Watch (and bias_engine then), the
    #     level by plotting -- and neither was swept.
    #
    # (2) The test is the shared guard rather than `.isna().all()`, so a column
    #     whose only missing value is at the decision bar is caught here too --
    #     the same defect this sweep was written to catch, one row over.
    #
    # F3 FIX, 12 September 2026, GPT-6 Astra round 5: VWMA now belongs here
    # too. This comment used to say VWMA was "deliberately NOT here: item 3
    # made it NaN for exactly the windows with no usable volume, and
    # entry_model checks np.isfinite before scoring it. That is an honest
    # absence already handled at the reader, not a silent one." That claim
    # was false about the code beside it: VWMA's own forward-fill, a few
    # lines above in this same function, ran with no trailing-edge exception,
    # so a decision-bar miss became the prior bar's reading before
    # np.isfinite ever saw it -- the identical shape of wrong comment this
    # project already caught once in decision_contract.py. Fixed at the
    # source above, so the miss now survives to reach this sweep, and VWMA
    # gets the same failed()/degraded-inputs treatment every other critical
    # indicator gets.
    #
    # THE REDESIGN'S STAGE 7, 21 November 2026: VWMA leaves this list with the
    # column. A frame whose VWMA could not be read at the decision bar was a
    # degraded run on that account until this stage, for the 4h frame and the
    # macro frame alike; it is not now, because nothing reads VWMA. What such
    # a frame's volume still decides is gate 8, which reads the decision
    # candle's volume against the median of the twenty before it: on the
    # pinned series with the last twenty candles' volume zeroed, the run was
    # degraded (VWMA and macro VWMA named) and a WAIT before this stage, and
    # is a clean run and a WAIT at gate 8 after it (Linux sandbox; held by
    # tests/test_decision_bar_integrity.py).
    critical_indicators = ["EMA_20", "EMA_50", "RSI", "ATR", "ADX",
                           "SuperTrend", "ST_Direction"]
    for indicator in critical_indicators:
        if indicator not in df.columns:
            continue
        unusable = unusable_reason(df[indicator], indicator)
        if unusable:
            df.drop(columns=[indicator], inplace=True)
            failed(indicator,
                   ValueError(unusable),
                   "silent failure — the calculation returned, and what it "
                   "returned cannot be read at the bar being analysed")

    return df, failures