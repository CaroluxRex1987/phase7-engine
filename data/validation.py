"""
Item 3 — Data Integrity. Sequence item 8, the first Critical.

The invariant names its defect classes by hand:

    "Missing candles, duplicated candles, impossible prices, timestamp
     inconsistencies, NaN/Inf values, stale data, malformed API responses,
     and abnormal volume must be detected before they become analysis."

Before this module, nothing detected any of the first six. What existed instead
was ffill/bfill, which fills the defect in and carries on — so the engine could
not distinguish "no defect found" from "defect fabricated away". Every one of
the eight test_data_integrity fixtures was accepted without complaint.

REJECT, NOT DEGRADE — AND WHY THAT IS NOT A CONTRADICTION

Viktor's ruling of 29 August says that when an INDICATOR fails, the engine
continues in an explicitly degraded state rather than halting. That ruling
governs sequence item 9 and it is not in tension with this module.

The difference is what is being salvaged. A failed indicator leaves the rest of
the analysis standing: bias, structure and volume are still real measurements,
and a decision built on fewer of them can be reported honestly as such. A
negative price is not a measurement at all. There is no partial analysis of
impossible data to degrade to, and "degrading" would mean deciding which
fabricated number to substitute — the exact behaviour Item 3 exists to stop.

So: defective input is rejected before analysis. Defective analysis, once the
input is sound, is item 9's problem.

STALENESS TAKES AN EXPLICIT REFERENCE TIME

`now` is a parameter, and when it is omitted the staleness check does not run.

A CSV on disk is not stale — it is historical. What would be stale is treating
it as current. So the module refuses to guess: fetch_ohlc passes the wall clock,
because a live feed that claims to be current must be, and a file load asserts
every other invariant while making no currency claim.

This is also the only rule that could be satisfied durably. The clean fixture
this suite validates against spans 2025-01-01 to 2025-03-16 — 531 days old as of
30 August 2026 — and the corrupted "stale" fixture is the same data shifted back
another 730 days. A wall-clock threshold separating them has to sit between 531
and 1261 days, and the clean fixture's age grows by one every day. Any constant
chosen there is a magic number with an expiry date.

Ruled by Viktor, 30 August 2026.

FINDING 16: A SERIES IS MEASURED BY ITS LAST CLOSED CANDLE

Ruled by Viktor, 26 September 2026 (PHASE7_DECISIONS.md, "Ruling, 26 September
2026 -- decisions are made on closed candles (finding 16)"). Decisions are made
on closed candles only. data_fetcher.fetch_ohlc removes the candle still
forming before a frame reaches this module, so a frame checked against a `now`
here is a frame of CLOSED candles, and this module now holds it to that:

  - A last candle that has not closed at `now` is rejected. It can only arrive
    here if a caller skipped the drop, and deciding on it is the finding.
  - Staleness is measured from the last candle's CLOSE (its open time plus the
    bar length), no longer from its open. The series fails unless its last
    candle is the latest one that should have closed: once a newer candle
    has closed, the series is stale. This replaces the old allowance of three
    bars from the last OPEN, which let a forming candle of any age pass and
    let a closed series fall more than two whole candles behind.
  - A candle that closed less than FINALITY_GRACE_SECONDS ago is rejected too:
    the grace is for exchange delay. Inside it the run fails rather than
    deciding on the previous candle -- Viktor confirmed that reading of point
    3 of the ruling on 26 September 2026, and it is the "Accepted with it"
    sentence of the ruling in force.

Both failures reach the operator exactly as a stale series always has: as a
validation error, which fetch_ohlc returns as {"error": ...}.

ITEM 3 RE-AUDIT (Finding 1): ABNORMAL VOLUME, RULED

The independent audit found this module's volume check checks only
non-negativity, and named four cases to distinguish: negative, all-zero /
unusable, isolated extreme spikes, and non-finite. Ruled by Viktor, 31 August
2026, having delegated the ruling itself:

  negative       already rejected below (unchanged).
  non-finite     already rejected — NaN/Inf in 'volume' is caught by the
                 OHLCV loop above, since "volume" is one of the five columns
                 it walks. The audit read this module's comment ("checks only
                 that volume is finite and non-negative") and took it as a
                 complete list of what runs; it undersold its own coverage.
  all-zero       REJECTED, new below. A series where every candle reports
                 zero volume is not a quiet market — a quiet market still
                 trades something — it is an absent measurement wearing the
                 shape of one, and indicators/indicators.py's VWMA calculation
                 (and structure.py's volume-weighted reads) cannot compute
                 anything real from it. There is no partial analysis to
                 salvage, which is this module's existing rule for
                 no-measurement-at-all cases (see REJECT, NOT DEGRADE above).
  isolated spike DELIBERATELY LEFT TO indicators.py, not rejected here — see
                 below. This is the one case that stays out of this file.

**Isolated extreme spikes are not validation's job, and remain accepted here.**
The reasoning below predates the re-audit and still holds: a spike is real
market data, frequently the most informative bar in the series, and rejecting
a run because the market got busy would make the engine least available
exactly when it matters. Detecting "abnormal" requires a model of normal,
which is analysis, not validation.

What changed is that "accepted here" no longer means "reaches every downstream
calculation unflagged." indicators.add_technical_indicators() now detects an
isolated spike (a candle far above the recent rolling volume) and records it
as a degradation — Viktor's standing rule that a failed or suspect input
degrades the run rather than halting it, and that a degraded run does not by
itself authorize a trade. The spike's real value is never altered or
substituted; only the operator's confidence in the result is capped. See
indicators/indicators.py for the detection and core/engine_core.py's
`degradation` list for where it surfaces. This module still rejects nothing
over a spike — Item 3's "reject or degrade" is satisfied one layer down.

ENTRY 2, 17 DECEMBER 2026: A POSSIBLE CANDLE CAN STILL BE WRONG

Ruled by Viktor, 17 December 2026 (PHASE7_DECISIONS.md, "Ruling, 17 December
2026 -- entry 2 ..."). On price, this module rejected NaN, inf, non-positive
values and impossible candles, and nothing else, so a wrong price that still
made a possible candle passed. Three checks read for it, in three places,
because they are three different claims:

  - here, the turnover against the prices: true of any candle of any market;
  - data_fetcher.fetch_ohlc, each candle's open against the close before it:
    how close the two lie is the exchange's, so it is asked where its replies
    are read. They were one number on MEXC, and lie within 1% on OKX, where the
    engine reads since 27 December 2026;
  - indicators.unbacked_candle, a range far over the usual with no volume
    behind it: a judgement and not an impossibility, so it degrades the run,
    as the isolated volume spike above does, and rejects nothing.

**Row count.** engine_core._validate_dataframe already requires 20 rows and
reports its own message. Duplicating it here would mean two thresholds to keep
in agreement.
"""

import numpy as np
import pandas as pd

OHLCV = ["open", "high", "low", "close", "volume"]

# REDESIGN, STAGE 1, 14 November 2026 (draft section 5). The candle's turnover
# in the quote asset. Not one of the required columns: a frame without it is
# still a frame (a pinned file may not carry it), and what its absence means
# for a run is the liquidity gate's to say. A frame that DOES carry it has it
# checked exactly as `volume` is -- a number, finite, not negative, and not
# zero on every candle.
QUOTE_VOLUME = "quote_volume"

# ENTRY 2, 17 December 2026 (Viktor's ruling of that day; DECISIONS, "Ruling,
# 17 December 2026 -- entry 2 ..."). A candle's turnover divided by its volume
# is the average price its trades were made at, and an average of prices lies
# between the lowest and the highest of them. This is the step the exchange's
# two figures are rounded to, and the check below allows each of them that much
# and nothing more. 0.01 is the coarsest step seen: volumes come with two to
# eight decimals and turnovers with two to six, on the 8,254 candles of eleven
# pairs and BTC it was read on (August to December 2026, archived runs, from
# MEXC). On OKX a volume can be whole coins, for PEPE at $0.000004 each, and no
# candle of the ten pairs fails the check for that (June to December 2026). Like
# FINALITY_GRACE_SECONDS below, it decides whether a run happens at all, not
# what it decides, so it is not in the fingerprint.
ROUNDING_STEP = 0.01

# FINDING 16, 26 September 2026. How long after a candle's close it is still
# treated as not yet final. The grace is for exchange delay: in the first
# seconds after a boundary the exchange may still be filling the candle that
# just closed, and the clock this machine reads may run ahead of the
# exchange's. A run inside the grace fails, as a stale series fails; it does
# not fall back to the previous candle (Viktor, 26 September 2026).
#
# The evidence for sixty seconds, and its limit. Viktor measured his machine's
# clock against time.windows.com on 26 September 2026 (w32tm /stripchart, five
# samples): +0.198 s to +0.200 s, steady. Sixty seconds is some three hundred
# times that offset. The exchange's own delay in finalising a candle was NOT
# measured, on MEXC or on OKX, so the grace is a margin chosen against the one
# number that was. The cost is a failed run in the first minute after each
# close: six minutes a day on 4h.
#
# Since 27 December 2026 the exchange is asked too: OKX marks a candle once it
# has closed, and one without the mark is refused however old it is
# (data_fetcher.DataFetcher._unconfirmed). The grace stays beside it. Whether a
# candle can still change in its first seconds with the mark on is not known.
#
# Replaces STALE_AFTER_BARS = 3, which measured three bars from the last
# candle's OPEN. Like it, this decides whether a run happens at all, not what
# it decides, so it is not in the fingerprint.
FINALITY_GRACE_SECONDS = 60

# FINDING 25, 21 September 2026. How far AHEAD of `now` the last candle may
# sit before its timestamp is inconsistent with the clock it is measured by.
# The staleness check below bounded the age from above only, so a last candle
# dated a week in the future passed as perfectly current -- a timestamp
# inconsistency, one of Item 3's named classes, accepted by the check meant to
# catch it.
#
# One bar, not zero: the exchange's clock and this machine's are two clocks,
# and at a candle boundary the exchange can open a bar a few seconds before
# the local clock reaches that instant. A candle more than a whole bar ahead
# is not explained by that. Like FINALITY_GRACE_SECONDS, this decides whether a
# run happens at all, not what it decides, so neither is in the fingerprint.
#
# FINDING 16, 26 September 2026: data_fetcher.fetch_ohlc also reads this
# tolerance, to tell a candle still forming (dropped) from one dated in the
# future (kept, so that the check below rejects it).
FUTURE_TOLERANCE_BARS = 1

# Minutes per candle, for the interval and staleness checks. Anything not
# listed here is not validated for spacing rather than guessed at — see
# _interval_minutes.
#
# FINDING 26, 21 September 2026. The keys are matched EXACTLY, case included.
# The lookup used to lower-case what it was given, and the case carries the
# meaning: MEXC spells the month interval "1M", which lower-cased to "1m", one
# minute. And MEXC spells the hour "60m", which was not listed, so a 60m series
# silently lost its spacing and staleness checks. MEXC's spellings are listed
# beside the ones this table already had. The month is deliberately absent:
# a month is not a fixed number of minutes, so its spacing cannot be checked
# this way, and an unknown timeframe skips the check rather than guessing.
TIMEFRAME_MINUTES = {
    "1m": 1, "3m": 3, "5m": 5, "15m": 15, "30m": 30,
    "60m": 60,                                        # MEXC's one hour
    "1h": 60, "2h": 120, "4h": 240, "6h": 360, "8h": 480, "12h": 720,
    "1d": 1440, "3d": 4320,
    "1w": 10080, "1W": 10080,                         # MEXC spells the week 1W
}


def _interval_minutes(timeframe):
    """
    None when the timeframe is unknown, which disables spacing checks.

    Exact match, case included -- "1M" is a month and "1m" a minute. See
    TIMEFRAME_MINUTES.
    """
    if not timeframe:
        return None
    return TIMEFRAME_MINUTES.get(str(timeframe))


def bar_length(timeframe):
    """
    The length of one candle as a Timedelta, or None for a timeframe this table
    does not list. FINDING 16: a candle's close is its open time plus this, for
    the fetcher's drop of the forming candle and for the staleness check.
    """
    minutes = _interval_minutes(timeframe)
    return None if minutes is None else pd.Timedelta(minutes=minutes)


def as_naive_utc(now):
    """
    `now` as a naive UTC Timestamp, the form the candles' times are in.

    FINDING 28, 21 September 2026. The candles' times are naive UTC (the exchange
    sends UTC epoch milliseconds). tz_localize(None) alone drops the zone and KEEPS
    the wall-clock reading, so a `now` of 12:00 in Stockholm was read as 12:00
    UTC, two hours out. Convert to UTC first. A naive `now` is taken to be UTC
    already. Moved here from validate_ohlcv on 26 September 2026 (finding 16),
    unchanged, so that data_fetcher reads the clock the same way.
    """
    now_ts = pd.Timestamp(now)
    if now_ts.tzinfo is not None:
        now_ts = now_ts.tz_convert("UTC").tz_localize(None)
    return now_ts


def _timestamps(df):
    """
    The series' time axis, whichever form it is in.

    load_csv sets a DatetimeIndex; fetch_ohlc does too; a frame read straight
    from disk has a `timestamp` column of epoch milliseconds. All three reach
    this module, so all three are handled rather than one being assumed.
    """
    if isinstance(df.index, pd.DatetimeIndex):
        return pd.Series(df.index)
    if "timestamp" in df.columns:
        col = df["timestamp"]
        if pd.api.types.is_datetime64_any_dtype(col):
            return pd.Series(col.to_numpy())
        try:
            return pd.Series(pd.to_datetime(col, unit="ms"))
        except Exception:
            return None
    return None


def validate_ohlcv(df, timeframe=None, now=None):
    """
    Return a one-line reason the frame must not become analysis, or None.

    A string rather than an exception: every caller here already has an error
    channel — _load_pinned returns {"error": ...}, get_tf converts that to
    .attrs["fetch_error"], and engine_core surfaces it as a distinct failure
    state. Raising would mean unwinding all of that.

    Args:
        df:         the frame to check
        timeframe:  e.g. "4h". Enables the spacing and staleness checks;
                    without it, both are skipped rather than guessed.
        now:        reference time for staleness. Omitted means the caller
                    makes no claim that this data is current, and the check
                    does not run. See the module docstring.
    """
    if df is None:
        return "no data: the frame is None"
    if not isinstance(df, pd.DataFrame):
        return f"malformed data: expected a DataFrame, got {type(df).__name__}"
    if df.empty:
        return "no data: the frame is empty"

    missing = [c for c in OHLCV if c not in df.columns]
    if missing:
        return f"malformed data: missing required columns {', '.join(missing)}"

    # --- values must be numbers, and real ones ---------------------------
    checked = OHLCV + ([QUOTE_VOLUME] if QUOTE_VOLUME in df.columns else [])
    for col in checked:
        series = pd.to_numeric(df[col], errors="coerce")

        n_nan = int(series.isna().sum())
        if n_nan:
            first = df.index[series.isna().to_numpy().argmax()]
            return (f"{n_nan} NaN or non-numeric value(s) in '{col}', first at "
                    f"{first}. Filling these would make a fabricated value "
                    f"indistinguishable from a measurement.")

        n_inf = int(np.isinf(series.to_numpy()).sum())
        if n_inf:
            return f"{n_inf} infinite value(s) in '{col}'"

    prices = df[["open", "high", "low", "close"]].apply(pd.to_numeric, errors="coerce")
    volume = pd.to_numeric(df["volume"], errors="coerce")

    nonpositive = (prices <= 0).to_numpy().sum()
    if nonpositive:
        col = prices.columns[(prices <= 0).any().to_numpy().argmax()]
        worst = float(prices[col].min())
        return (f"{int(nonpositive)} non-positive price(s); lowest is "
                f"{worst} in '{col}'. A price of zero or less is not a "
                f"measurement error, it is not a price.")

    if (volume < 0).any():
        return f"negative volume; lowest is {float(volume.min())}"

    # ITEM 3 RE-AUDIT (Finding 1): all-zero volume is a missing measurement,
    # not a quiet market — see the module docstring. `volume` here has already
    # passed the NaN/Inf checks above, so a series that is all zero really
    # reported zero on every candle rather than failing to parse.
    if len(volume) and (volume == 0).all():
        return ("all volume values are zero; there is no genuine volume "
                "measurement in this series. The volume profile's HVN and "
                "LVN, and every other volume-weighted read downstream, would "
                "be computed from an absence, not a quiet market.")

    # quote_volume, when the frame carries it: the same two checks, for the
    # same reasons. It has passed the NaN/Inf loop above.
    if QUOTE_VOLUME in df.columns:
        quote_volume = pd.to_numeric(df[QUOTE_VOLUME], errors="coerce")
        if (quote_volume < 0).any():
            return (f"negative quote_volume; lowest is "
                    f"{float(quote_volume.min())}")
        if len(quote_volume) and (quote_volume == 0).all():
            return ("all quote_volume values are zero; there is no genuine "
                    "turnover measurement in this series. A liquidity floor "
                    "read from it would be measured on an absence, not a "
                    "thin market.")

    # --- candles must be internally possible -----------------------------
    #
    # Three ways a candle can be impossible, not one. high < low is the obvious
    # case; a high below the open or close, or a low above them, is the same
    # defect wearing a different shape and would survive a check that only
    # compared high against low.
    body_max = prices[["open", "close"]].max(axis=1)
    body_min = prices[["open", "close"]].min(axis=1)
    impossible = (prices["high"] < prices["low"]) | \
                 (prices["high"] < body_max) | \
                 (prices["low"] > body_min)
    n_bad = int(impossible.sum())
    if n_bad:
        i = int(impossible.to_numpy().argmax())
        row = prices.iloc[i]
        return (f"{n_bad} impossible candle(s); first at index {i}: "
                f"open={row['open']}, high={row['high']}, low={row['low']}, "
                f"close={row['close']}. The high must be the highest of the "
                f"four and the low the lowest.")

    # ENTRY 2, 17 December 2026: the turnover must agree with the prices, when
    # the frame carries it. See ROUNDING_STEP. Written as a product and not as
    # quote_volume / volume, so that a candle nothing traded on needs no case
    # of its own: zero volume with zero turnover passes, and either of the two
    # without the other does not. ENTRY 86, 2 January 2027: the rounding let a
    # small one of the two pass alone, so that is asked beside it, with no
    # rounding allowed. It catches a volume, a turnover or a whole
    # candle that is not the one the exchange recorded. It cannot catch a price
    # the exchange did record, however far off: that trade is in all three
    # figures. indicators.unbacked_candle reads for those.
    if QUOTE_VOLUME in df.columns:
        least = prices["low"] * (volume - ROUNDING_STEP) - ROUNDING_STEP
        most = prices["high"] * (volume + ROUNDING_STEP) + ROUNDING_STEP
        apart = ((quote_volume < least) | (quote_volume > most)
                 | ((volume == 0) != (quote_volume == 0)))
        n_apart = int(apart.sum())
        if n_apart:
            i = int(apart.to_numpy().argmax())
            row = prices.iloc[i]
            return (f"{n_apart} candle(s) whose turnover does not fit their "
                    f"prices; first at index {i}: quote_volume "
                    f"{float(quote_volume.iloc[i])} on volume "
                    f"{float(volume.iloc[i])}, with low={row['low']} and "
                    f"high={row['high']}. Turnover divided by volume is the "
                    f"average price paid, and must lie between the two; a "
                    f"candle has both figures or neither.")

    # --- the time axis ---------------------------------------------------
    #
    # ROUND 8, F3, 10 October 2026: a frame without a readable time axis is
    # rejected. It used to be accepted here -- "some callers hand over a
    # positionally-indexed frame" -- and every temporal check below was skipped
    # without a word: missing candles, duplicates, order, spacing, future-dated,
    # forming and stale data, five of Item 3's named classes. A pinned file with
    # its `timestamp` column removed then became a full panel and a decision
    # record whose decision candle was a row number. No caller in the engine
    # hands over such a frame: load_csv and fetch_ohlc both index by time. The
    # caller with nothing to say about time is the one that must say so.
    if not isinstance(df.index, pd.DatetimeIndex) and "timestamp" not in df.columns:
        return ("no time axis: the frame has neither a DatetimeIndex nor a "
                "'timestamp' column. Missing, duplicated, out-of-order, "
                "future-dated, forming and stale candles cannot be detected "
                "without one, and the decision candle could not be named.")
    ts = _timestamps(df)
    if ts is None:
        return ("unreadable time axis: the 'timestamp' column could not be read "
                "as epoch milliseconds, so none of the time checks can run.")
    n_nat = int(ts.isna().sum())
    if n_nat:
        i = int(ts.isna().to_numpy().argmax())
        return (f"{n_nat} missing timestamp(s), first at index {i}. A candle "
                f"with no time cannot be placed in the series or checked for "
                f"order, spacing or currency.")

    n_dupes = int(ts.duplicated().sum())
    if n_dupes:
        first = ts[ts.duplicated(keep=False)].iloc[0]
        return (f"{n_dupes} duplicated timestamp(s), first at {first}. "
                f"A repeated candle double-counts one bar of history in every "
                f"rolling window that crosses it.")

    if not ts.is_monotonic_increasing:
        i = int((ts.diff() < pd.Timedelta(0)).to_numpy().argmax())
        return (f"timestamps are not in increasing order; index {i} "
                f"({ts.iloc[i]}) is earlier than the row before it. Every "
                f"indicator here assumes time runs forwards.")

    minutes = _interval_minutes(timeframe)
    if minutes is None:
        return None                       # spacing and staleness need the bar size

    expected = pd.Timedelta(minutes=minutes)

    if len(ts) > 1:
        gaps = ts.diff().dropna()
        wrong = gaps[gaps != expected]
        if len(wrong):
            i = int(gaps.to_numpy().__ne__(expected.to_timedelta64()).argmax()) + 1
            return (f"{len(wrong)} irregular interval(s) for a {timeframe} "
                    f"series; first at index {i}, gap of {wrong.iloc[0]} where "
                    f"{expected} was expected. A missing candle silently "
                    f"shortens every rolling window that spans it.")

    # --- currency, only if the caller claims it --------------------------
    #
    # FINDING 16, 26 September 2026: the frame is a frame of CLOSED candles
    # (see the module docstring), so everything below is measured from the
    # last candle's close, not its open.
    if now is not None:
        # FINDING 28: converted, not relabelled. See as_naive_utc.
        now_ts = as_naive_utc(now)
        last_open = ts.iloc[-1]
        # FINDING 25: a candle that opens after the reference instant. Checked
        # first, and unchanged by finding 16. See FUTURE_TOLERANCE_BARS.
        if last_open - now_ts > expected * FUTURE_TOLERANCE_BARS:
            return (f"future-dated data: the last candle is {last_open}, "
                    f"{last_open - now_ts} after the reference time {now_ts} "
                    f"(UTC), more than {FUTURE_TOLERANCE_BARS} {timeframe} "
                    f"bar(s) ahead. A candle cannot open after the time it is "
                    f"read at; either its timestamp or the clock is wrong.")
        last_close = last_open + expected
        if last_close > now_ts:
            return (f"forming candle: the last candle opened {last_open} and "
                    f"closes {last_close}, after the reference time {now_ts} "
                    f"(UTC). Decisions are made on closed candles only "
                    f"(finding 16); the candle still forming must be removed "
                    f"before a series is validated as current.")
        since_close = now_ts - last_close
        if since_close >= expected:
            return (f"stale data: the last closed candle opened {last_open} "
                    f"and closed {last_close}, {since_close} before the "
                    f"reference time {now_ts} (UTC). A newer {timeframe} "
                    f"candle has closed since and is missing. The engine would "
                    f"analyse an older candle and present the result with no "
                    f"indication that the market has moved since.")
        if since_close < pd.Timedelta(seconds=FINALITY_GRACE_SECONDS):
            return (f"not yet final: the last candle closed at {last_close} "
                    f"(UTC), {since_close} before the reference time -- inside "
                    f"the {FINALITY_GRACE_SECONDS}-second grace for exchange "
                    f"delay. Run again after {last_close + pd.Timedelta(seconds=FINALITY_GRACE_SECONDS)} UTC.")

    return None

