import os

import pandas as pd
import requests
from core import config
from data import validation
from data.validation import validate_ohlcv

# Environment variable naming a directory of pinned OHLCV CSVs. Checked at call
# time rather than import time, so it can be set after this module is loaded.
PINNED_ENV_VAR = "PHASE7_PINNED_DATA"

# Columns a pinned CSV must provide, in the shape fetch_ohlc() produces.
_OHLCV_COLUMNS = ["open", "high", "low", "close", "volume"]

# REDESIGN, STAGE 1, 14 November 2026 (draft section 5). The candle's turnover
# in the quote asset (USDT), MEXC's eighth kline field. fetch_ohlc() read it
# and dropped it until this stage; it is kept now because the liquidity floor
# (gate 7, stage 3) is measured on it. Nothing reads it for a decision yet.
#
# A live frame always carries it. A pinned file carries it or does not: the
# column is kept when the file has it and is not computed when it does not
# (volume x close would be a stand-in presented as the exchange's own number).
# What an absent quote_volume means for a run is gate 7's to say, in stage 3.
QUOTE_VOLUME_COLUMN = validation.QUOTE_VOLUME

# FINDING 27, 21 September 2026. How much of the exchange's own reply an error
# message carries. Enough for MEXC's {"code": ..., "msg": ...} and for most
# plain-text error pages; bounded so an HTML error page cannot flood the panel.
EXCHANGE_TEXT_LIMIT = 300

# FINDING 16, 26 September 2026. How far MEXC's own close_time may sit from a
# kept candle's open time plus the bar length before the reply is treated as
# malformed. The forming candle is identified from the open time and the bar
# length, not from close_time (see _split_forming), so this is the check that
# the exchange agrees on what a candle is. Whether MEXC stamps a candle's
# close at the boundary or one millisecond before it was NOT read from its
# documentation (the fetch was not possible from the sandbox); one second
# covers either, and the first live run confirms it or fails loudly.
CLOSE_TIME_TOLERANCE_SECONDS = 1

# The record's `candles` attribute for a series served from pinned files. A
# pinned file carries no fetch time and no close_time, so whether its last
# row was still forming when it was saved cannot be known: None, not 0.
PINNED_CANDLES = {
    "basis": "pinned",
    "forming_candles_dropped": None,
    "live_price": None,
    "exchange_close_time": None,
}


def _exchange_said(payload):
    """
    The exchange's own words, for an error message. FINDING 27.

    fetch_ohlc used to answer every non-list reply with "Empty or invalid API
    response.", so MEXC's explanation -- {"code": -1121, "msg": "Invalid
    symbol."}, say -- was read and thrown away, and the operator was left to
    guess. A dict carrying MEXC's code/msg pair is quoted as that pair;
    anything else as its repr. Truncated to EXCHANGE_TEXT_LIMIT characters.
    """
    if isinstance(payload, dict) and ("code" in payload or "msg" in payload):
        text = f"code {payload.get('code')!r}, msg {payload.get('msg')!r}"
    else:
        text = repr(payload)
    if len(text) > EXCHANGE_TEXT_LIMIT:
        text = text[:EXCHANGE_TEXT_LIMIT] + f"... ({len(text)} characters)"
    return text


def _http_error_body(response):
    """
    The body of a reply that failed raise_for_status(), as _exchange_said
    quotes it, or None when there is none to quote. MEXC documents 4XX for a
    malformed request, so this is where its code/msg pair usually arrives --
    requests' HTTPError text holds only the status line and the URL.
    """
    if response is None:
        return None
    try:
        return _exchange_said(response.json())
    except Exception:
        pass
    try:
        text = (response.text or "").strip()
    except Exception:
        return None
    return _exchange_said(text) if text else None


class DataFetcher:
    """
    Phase‑7 Data Fetcher
    Supports:
        - Local CSV OHLC loading
        - MEXC API OHLC fetching
        - A pinned data source, for reproducible runs (sequence item 3)

    ------------------------------------------------------------------
    THE PINNED SOURCE
    ------------------------------------------------------------------
    Before this existed, get_tf() always went to the live API. That made the
    engine impossible to run twice on the same input, which in turn made most
    of the audit's Verification fields unsatisfiable: "change a knob, rerun,
    compare" cannot be done when every run sees different data.

    Point the fetcher at a directory of CSVs and every fetch is served from
    disk instead:

        set_pinned_source("tests/fixtures/pinned")     # programmatic
        PHASE7_PINNED_DATA=tests/fixtures/pinned       # or by environment

    Files are named {SYMBOL}_{TIMEFRAME}.csv — AEROUSDT_4h.csv,
    AEROUSDT_1d.csv, BTCUSDT_4h.csv. That covers all three series the engine
    fetches (base, macro, BTC context); pinning only the base series would
    leave two thirds of a run still depending on the network.

    TWO DELIBERATE CHOICES, both about failing loudly:

    1. A missing file under an active pinned source is an ERROR, never a
       silent fall-through to the live API. Falling back would reintroduce
       exactly the nondeterminism the pinned source exists to remove, and
       would do it invisibly.

    2. Nothing is cached between calls. Reading a 450-row CSV three times per
       run costs nothing, and handing the same DataFrame object to multiple
       callers was unsafe in this codebase specifically: four modules rewrote
       their caller's columns in place (T2-1). Closed at sequence item 6 —
       calculate_dynamic_bias no longer takes a frame at all, and
       calculate_structure, compute_volume_profile and plot_engine_chart each
       work on their own copy.

       The fresh copy per call stays regardless. It is the guarantee this class
       makes on its own terms rather than a workaround for someone else's bug,
       and it is what test_each_fetch_returns_an_independent_copy asserts.

    Precedence: an explicit set_pinned_source() call beats the environment
    variable, which beats the live API.
    """

    # Class-level, not instance-level, on purpose. engine_core imports the
    # module-scope `data_fetcher` singleton created at the bottom of this file,
    # but tests and callers may construct their own DataFetcher(). A class
    # attribute means every instance agrees on where data comes from.
    _pinned_dir = None

    def __init__(self):
        self.base_url = config.API_BASE_URL

    # ============================================================
    # PINNED SOURCE CONTROL
    # ============================================================

    @classmethod
    def set_pinned_source(cls, path):
        """Serve every subsequent fetch from CSVs in `path`."""
        if path is None:
            cls._pinned_dir = None
            return
        resolved = os.path.abspath(str(path))
        if not os.path.isdir(resolved):
            raise ValueError(
                f"pinned source directory does not exist: {resolved}"
            )
        cls._pinned_dir = resolved

    @classmethod
    def clear_pinned_source(cls):
        """Return to the live API. Does not clear the environment variable."""
        cls._pinned_dir = None

    @classmethod
    def pinned_source(cls):
        """
        The active pinned directory, or None if fetches go to the live API.

        Explicit set_pinned_source() wins; the environment variable is the
        fallback; otherwise live.

        A set environment variable that does not resolve to a directory is a
        BROKEN pinned-source request, not "no pinned source" -- raising here
        (rather than falling through to None, which get_tf() reads as "go
        live") is the same choice set_pinned_source() already makes for the
        identical problem, and closes the gap where the class's own first
        deliberate choice (fail loudly rather than silently reintroducing
        nondeterminism) covered a missing FILE under an active directory but
        not a missing directory itself. Confirmed real by reading get_tf():
        before this, PHASE7_PINNED_DATA pointing at a typo'd or dropped path
        served live data with nothing in the run's output saying so.
        """
        if cls._pinned_dir is not None:
            return cls._pinned_dir
        env = os.environ.get(PINNED_ENV_VAR)
        if env:
            resolved = os.path.abspath(env)
            if os.path.isdir(resolved):
                return resolved
            raise ValueError(
                f"{PINNED_ENV_VAR} is set to {resolved!r}, which is not a "
                f"directory. Refusing to fall back to the live API, which "
                f"would make this run irreproducible without saying so."
            )
        return None

    @staticmethod
    def pinned_filename(symbol, timeframe):
        """{SYMBOL}_{TIMEFRAME}.csv — symbol upper-cased, timeframe as given."""
        return f"{str(symbol).upper()}_{timeframe}.csv"

    def _load_pinned(self, directory, symbol, timeframe, limit):
        """
        Serve one series from the pinned directory.

        Returns a DataFrame shaped exactly as fetch_ohlc() returns one, or an
        {"error": ...} dict so get_tf()'s existing error path handles it
        unchanged.
        """
        path = os.path.join(directory, self.pinned_filename(symbol, timeframe))
        if not os.path.exists(path):
            return {"error": (
                f"pinned source active ({directory}) but no data for "
                f"{symbol} {timeframe} — expected "
                f"{self.pinned_filename(symbol, timeframe)}. Refusing to fall "
                f"back to the live API, which would make this run "
                f"irreproducible without saying so."
            )}

        try:
            df = self.load_csv(path, timeframe=timeframe)
        except Exception as e:
            return {"error": f"pinned data unreadable ({path}): {e}"}

        # SEQUENCE ITEM 8: checked here, before the reshape below. pandas does
        # not reliably carry .attrs through operations like the column
        # selection and astype that follow, so a later check could silently
        # find nothing wrong with a frame that is.
        #
        # No `now` is passed: a pinned file is historical by definition and
        # asserting it is current would reject the entire fixture set.
        problem = df.attrs.get("validation_error")
        if problem:
            return {"error": f"pinned data {path} failed validation: {problem}"}

        missing = [c for c in _OHLCV_COLUMNS if c not in df.columns]
        if missing:
            return {"error": (
                f"pinned data {path} is missing required columns: "
                f"{', '.join(missing)}"
            )}

        # quote_volume travels with the frame when the file carries it. See
        # QUOTE_VOLUME_COLUMN.
        kept = list(_OHLCV_COLUMNS)
        if QUOTE_VOLUME_COLUMN in df.columns:
            kept.append(QUOTE_VOLUME_COLUMN)
        df = df[kept].astype(float)

        # The API returns the most recent `limit` candles, so the pinned source
        # takes the tail to match. A pinned file shorter than `limit` is not an
        # error — it is simply all the history there is.
        if limit and len(df) > limit:
            df = df.iloc[-int(limit):]

        # A fresh copy per call. See the class docstring, choice 2.
        # FINDING 16: every row of a pinned file is treated as closed, and
        # the record says the question could not be asked. See PINNED_CANDLES.
        out = df.copy()
        out.attrs["candles"] = dict(PINNED_CANDLES)
        return out

    # ============================================================
    # LOCAL CSV LOADING
    # ============================================================

    def load_csv(self, filepath, timeframe=None, now=None):
        """
        Load OHLCV data from a CSV file.
        CSV must contain: timestamp, open, high, low, close, volume

        SEQUENCE ITEM 8: the loaded frame is validated against Item 3's defect
        classes, and any failure is recorded at `.attrs["validation_error"]`.

        Annotate rather than raise, for two reasons. The frame is still wanted
        by callers that want to look at what is wrong with it — the tests do
        exactly that. And every caller in the engine already has an error
        channel; _load_pinned turns this attribute into an {"error": ...} dict,
        get_tf turns that into .attrs["fetch_error"], and engine_core surfaces
        it. Raising here would mean unwinding all of that for no gain.

        The consequence to be aware of: an attribute is easy to ignore, and
        pandas does not reliably propagate .attrs through operations. Anything
        reading a frame from this method must check the attribute BEFORE
        reshaping it. _load_pinned does, immediately.

        `now` defaults to None, so a plain load makes no claim that the file is
        current and the staleness check does not run. See validation.py.
        """

        df = pd.read_csv(filepath)

        # Convert timestamp → datetime index
        if "timestamp" in df.columns:
            df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
            df.set_index("timestamp", inplace=True)

        problem = validate_ohlcv(df, timeframe=timeframe, now=now)
        if problem:
            df.attrs["validation_error"] = problem

        return df

    # ============================================================
    # MEXC API OHLC FETCHER
    # ============================================================

    @staticmethod
    def _split_forming(df, timeframe, now_ts):
        """
        FINDING 16, 26 September 2026: remove the candle still forming.

        `df` is indexed by open time and still carries MEXC's `close_time`.
        Returns (closed_frame, dropped_frame).

        A candle is forming when it has not closed at `now_ts`: its open time
        plus the bar length is later than now. Only trailing rows are
        dropped, and only while a row opens no more than FUTURE_TOLERANCE_BARS
        after now. Normally that is one row; at a boundary, with this
        machine's clock a little behind the exchange's, it can be two (the
        candle the exchange has just closed and the one it has just opened).
        A row opening further ahead is not a candle forming, it is a
        timestamp or clock defect -- finding 25 -- so it is kept, and
        validate_ohlcv rejects the series as future-dated rather than the
        defect being dropped out of sight.

        For a timeframe the bar-length table does not list (MEXC's "1M"), the
        exchange's own close_time decides instead, since there is no other
        way to know where the candle ends; validate_ohlcv checks nothing
        about the time axis of such a series, as before.
        """
        bar = validation.bar_length(timeframe)
        opens = df.index
        if bar is not None:
            closes = opens + bar
            ahead_limit = bar * validation.FUTURE_TOLERANCE_BARS
        else:
            closes = pd.DatetimeIndex(df["close_time"])
            ahead_limit = None

        keep = len(df)
        while keep > 0:
            i = keep - 1
            if not closes[i] > now_ts:
                break
            if ahead_limit is not None and opens[i] - now_ts > ahead_limit:
                break
            keep -= 1
        return df.iloc[:keep], df.iloc[keep:]

    @staticmethod
    def _broken_chain(closed, dropped):
        """
        ENTRY 2, 17 December 2026: the first candle that does not open at the
        close of the candle before it, as a one-line reason, or None.

        MEXC writes a candle's open as the previous candle's close. Read on
        11,651 consecutive candles of eleven pairs and BTC, 4h and 1d, June to
        December 2026 (archived runs): equal on every one, to the last digit.
        So the comparison is exact, and a break means one of the two numbers
        is not the one MEXC recorded.

        The candle still forming is read for its open and nothing else: it is
        what confirms the DECISION candle's close, the one close with no later
        closed candle to confirm it. Equal on the 48 forming candles kept in
        archives from before finding 16, the only ones there are. When the
        exchange has sent no forming candle that close goes unconfirmed, and
        the record already says so: forming_candles_dropped is 0.

        A fact about MEXC and not about markets, so it is checked here, where
        MEXC's replies are read, and not in validation.py: a pinned file is
        not held to it. If MEXC ever changes how it builds a candle, every
        live run fails with this message.
        """
        chain = pd.concat([closed, dropped.iloc[:1]])
        opens = chain["open"].to_numpy()
        closes = chain["close"].to_numpy()
        apart = opens[1:] != closes[:-1]
        if not apart.any():
            return None
        i = int(apart.argmax()) + 1
        forming = (" It is the candle still forming, so the close in doubt is "
                   "the decision candle's." if i == len(closed) else "")
        return (f"{int(apart.sum())} candle(s) that do not open where the "
                f"candle before closed; first the one opened "
                f"{chain.index[i]}, at {opens[i]}, after a close of "
                f"{closes[i - 1]}.{forming} MEXC writes the two as one "
                f"number, so one of them is not what it recorded.")

    def fetch_ohlc(self, symbol, timeframe, limit=300, now=None):
        """
        Fetch OHLCV candles from MEXC API.
        MEXC returns **8 fields**, not 12.

        FINDING 16, 26 September 2026: returns CLOSED candles only. The candle
        still forming is removed (see _split_forming), and what was removed is
        recorded at `.attrs["candles"]`: how many forming candles were dropped,
        the latest one's close as the live price (information only; nothing
        that decides reads it), and MEXC's close_time for the last closed
        candle. `now` is the reference time, the wall clock in UTC when
        omitted; tests pass it so that "now" is not the day the suite runs.
        """

        url = f"{self.base_url}/api/v3/klines"
        params = {
            "symbol": symbol,
            "interval": timeframe,
            "limit": limit
        }

        try:
            # AUDIT FINDING (c), 5 September 2026. This call had no timeout.
            # requests' default is None, which means wait forever: a server
            # that accepts the connection and then never answers hangs the run
            # indefinitely, with no error and no log line. See
            # config.API_TIMEOUT_SECONDS for the value and why it is not
            # fingerprinted.
            response = requests.get(url, params=params,
                                    timeout=config.API_TIMEOUT_SECONDS)
            response.raise_for_status()
            data = response.json()

        except requests.exceptions.HTTPError as e:
            # FINDING 27: the status line alone does not say what was wrong
            # with the request; the body does.
            body = _http_error_body(e.response)
            said = f" The exchange said: {body}" if body else ""
            return {"error": f"API request failed: {e}.{said}"}

        except Exception as e:
            return {"error": f"API request failed: {e}"}

        # FINDING 27: two cases, reported apart, and the reply quoted rather
        # than discarded. They used to share one message, "Empty or invalid
        # API response.", which named neither.
        if not isinstance(data, list):
            return {"error": (
                f"API response for {symbol} {timeframe} was not a list of "
                f"candles. The exchange said: {_exchange_said(data)}"
            )}
        if len(data) == 0:
            return {"error": (
                f"API response for {symbol} {timeframe} was an empty list: "
                f"no candles."
            )}

        # ============================================================
        # CORRECT MEXC FORMAT (8 fields)
        # ============================================================
        #
        # AUDIT FINDING (c), second half. Everything from here to
        # set_index used to sit OUTSIDE the try above, so the handler covered
        # only the network call. The shape check two lines up rejects a
        # response that is not a non-empty list, and nothing else.
        #
        # A response that IS a list and is wrong in any other way raised out of
        # this method uncaught: 8 columns declared against a different number
        # of fields (ValueError), a null where a price should be, a string
        # that is not a number (both from .astype(float)), a timestamp out of
        # range (pd.to_datetime). Every other failure in this class returns
        # {"error": ...}, which get_tf and the engine know how to report; these
        # ones escaped that contract and surfaced as an unhandled exception
        # attributed to whatever stage happened to be running.
        #
        # A malformed API response is a data defect, and data defects are
        # reported, not raised.
        try:
            df = pd.DataFrame(data, columns=[
                "timestamp",        # open time (ms)
                "open",
                "high",
                "low",
                "close",
                "volume",
                "close_time",       # close time (ms)
                "quote_volume"
            ])

            # Keep OHLCV, and -- FINDING 16 -- close_time, which this line
            # used to throw away. It is read below and dropped before the
            # frame is returned. quote_volume is kept too, since stage 1 of
            # the redesign: see QUOTE_VOLUME_COLUMN.
            df = df[["timestamp", "open", "high", "low", "close", "volume",
                     "close_time", QUOTE_VOLUME_COLUMN]]

            # Convert types
            df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
            df["close_time"] = pd.to_datetime(df["close_time"].astype("int64"),
                                              unit="ms")
            df["open"] = df["open"].astype(float)
            df["high"] = df["high"].astype(float)
            df["low"] = df["low"].astype(float)
            df["close"] = df["close"].astype(float)
            df["volume"] = df["volume"].astype(float)
            df[QUOTE_VOLUME_COLUMN] = df[QUOTE_VOLUME_COLUMN].astype(float)

            df.set_index("timestamp", inplace=True)

        except Exception as e:
            return {"error": (
                f"API response for {symbol} {timeframe} was correctly shaped "
                f"at the top level and malformed inside it: "
                f"{type(e).__name__}: {e}"
            )}

        # MEXC timestamps are UTC epoch ms, so the reference must be UTC too.
        # Timestamp.now(tz="UTC") rather than the deprecated utcnow().
        now_ts = validation.as_naive_utc(
            pd.Timestamp.now(tz="UTC") if now is None else now)

        # FINDING 16, 26 September 2026: decisions are made on closed candles
        # only. The candle still forming leaves the frame here, before
        # validation and before anything that decides can read it.
        try:
            closed, dropped = self._split_forming(df, timeframe, now_ts)
        except Exception as e:
            return {"error": (
                f"API response for {symbol} {timeframe} could not be split into "
                f"closed and forming candles: {type(e).__name__}: {e}"
            )}

        # FINDING 16: the exchange must agree on where each kept candle ends.
        # A close_time more than CLOSE_TIME_TOLERANCE_SECONDS from open time
        # plus the bar length means the candles are not what the drop above
        # assumed, and the drop cannot be trusted.
        bar = validation.bar_length(timeframe)
        if bar is not None and len(closed):
            off = (closed["close_time"] - (closed.index + bar)).abs()
            tolerance = pd.Timedelta(seconds=CLOSE_TIME_TOLERANCE_SECONDS)
            if (off > tolerance).any():
                i = int((off > tolerance).to_numpy().argmax())
                return {"error": (
                    f"API response for {symbol} {timeframe}: the exchange's "
                    f"close_time {closed['close_time'].iloc[i]} for the candle "
                    f"opened {closed.index[i]} is not that open time plus one "
                    f"{timeframe} bar (tolerance "
                    f"{CLOSE_TIME_TOLERANCE_SECONDS} s). Which candles are "
                    f"closed cannot be decided from this reply."
                )}

        exchange_close = (str(closed["close_time"].iloc[-1])
                          if len(closed) else None)
        candles = {
            "basis": "live",
            "forming_candles_dropped": int(len(dropped)),
            "live_price": (float(dropped["close"].iloc[-1])
                           if len(dropped) else None),
            "exchange_close_time": exchange_close,
        }
        df = closed[_OHLCV_COLUMNS + [QUOTE_VOLUME_COLUMN]].copy()

        # SEQUENCE ITEM 8: live data is validated too, and this is the one
        # path that DOES claim to be current — so it is the one that passes a
        # reference time and can therefore fail the staleness check.
        #
        # Item 3 lists "malformed API responses" alongside the data defects.
        # The shape checks above catch a response with the wrong number of
        # fields; this catches one that is correctly shaped and wrong, which is
        # the harder case and the one that reaches analysis.
        #
        # FINDING 16: validated AFTER the forming candle has gone, so the
        # staleness check measures the candle the engine decides on.
        problem = validate_ohlcv(df, timeframe=timeframe, now=now_ts)
        if problem:
            return {"error": f"API data for {symbol} {timeframe} failed validation: {problem}"}

        # ENTRY 2, 17 December 2026: after validate_ohlcv, so that a missing,
        # repeated or misplaced candle is named as that and not as a broken
        # chain, which each of them also is.
        problem = self._broken_chain(closed, dropped)
        if problem:
            return {"error": f"API data for {symbol} {timeframe} failed validation: {problem}"}

        df.attrs["candles"] = candles
        return df

    # ============================================================
    # UNIFIED FETCH WRAPPER
    # ============================================================

    def get_tf(self, symbol, timeframe, limit=300):
        """
        Unified fetch wrapper used by the engine.

        A13 FIX: previously, any API failure silently returned an empty
        DataFrame with only a logger warning upstream — indistinguishable
        from a genuine "no signal" / insufficient-history condition once it
        reached engine_core.py. A real data outage would look identical to
        a normal HOLD in the panel, with no visibility into what actually
        happened.

        Now the failure reason is attached to the empty DataFrame via
        `.attrs["fetch_error"]` so engine_core.py can surface a distinct
        "data fetch failed" error state instead of the generic
        "insufficient market data" message. The return type is unchanged
        (still always a DataFrame) so nothing else calling get_tf() breaks.

        SEQUENCE ITEM 3: when a pinned source is active, data is served from
        disk instead of the API. The error handling below is shared — a
        missing pinned file surfaces through exactly the same
        `.attrs["fetch_error"]` path as an API failure, so engine_core needs
        no changes to report it.
        """

        pinned_dir = self.pinned_source()
        if pinned_dir:
            df = self._load_pinned(pinned_dir, symbol, timeframe, limit)
        else:
            df = self.fetch_ohlc(symbol, timeframe, limit)

        # If API returned an error dict, surface it as a distinct,
        # identifiable error state rather than falling through as an
        # ordinary empty-data path.
        if isinstance(df, dict) and "error" in df:
            empty_df = pd.DataFrame()
            empty_df.attrs["fetch_error"] = df["error"]
            return empty_df

        return df


# ============================================================
# GLOBAL FETCHER INSTANCE
# ============================================================

data_fetcher = DataFetcher()