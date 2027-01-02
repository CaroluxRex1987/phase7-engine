import os

import numpy as np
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
# in the pair's second coin, USDT or USDC. fetch_ohlc() read it and dropped it
# until this stage; it is kept now because the liquidity floor (gate 7, stage 3)
# is measured on it, since 27 December 2026 on the USDC pair's, and because the
# turnover has to fit the prices (entry 2, validation.py).
#
# A live frame always carries it. A pinned file carries it or does not: the
# column is kept when the file has it and is not computed when it does not
# (volume x close would be a stand-in presented as the exchange's own number).
# What an absent quote_volume means for a run is gate 7's to say, in stage 3.
QUOTE_VOLUME_COLUMN = validation.QUOTE_VOLUME

# THE MOVE TO OKX, 27 December 2026 (DECISIONS, the two rulings of 26 December
# 2026 and "Decision, 27 December 2026 -- how OKX's candles are read ...").
# Until then the live half of this file asked MEXC:
# `git show 1b0c54f:data/data_fetcher.py`.
#
# OKX's public candles, which need no key, and OKX's own names. A bar is asked
# for by name, and only the two the engine reads are here. "1Dutc" and not
# "1D": OKX's plain day opens at midnight in Hong Kong, 16:00 UTC, so the daily
# trend would be read on other days than the 4h candles add up to.
OKX_CANDLES = "/api/v5/market/candles"
OKX_BARS = {"4h": "4H", "1d": "1Dutc"}

# The coins a pair may be against. Every decision is made on the USDT pairs'
# candles; the USDC pair's are asked for by the liquidity floor alone.
OKX_QUOTES = ("USDT", "USDC")

# The most candles OKX puts in one reply. The 4h frame, 450, takes two.
OKX_PAGE = 300

# One candle, field by field. For a spot pair OKX sends the turnover twice,
# as volCcy and as volCcyQuote; the second is read. `confirm` is "1" for a
# candle OKX has closed and "0" for the one still forming.
OKX_FIELDS = ["timestamp", "open", "high", "low", "close", "volume", "volCcy",
              QUOTE_VOLUME_COLUMN, "confirm"]

# FINDING 27, 21 September 2026. How much of the exchange's own reply an error
# message carries. Enough for OKX's {"code": ..., "msg": ...} and for most
# plain-text error pages; bounded so an HTML error page cannot flood the panel.
EXCHANGE_TEXT_LIMIT = 300

# ENTRY 2 AFTER THE MOVE TO OKX. How far from the close before it a candle may
# open, in percent of that close. MEXC wrote the two as one number, so the
# check could ask for equality. OKX writes the first trade's price and the
# last one's, and most of its candles open a little off the last close. Read
# on 13,783 4h candles and 2,288 daily ones of the ten pairs and BTC against
# USDT, 1 June to 26 December 2026: never more than 0.31%. One percent is
# three times that. The USDC pairs are not asked: they open up to 2.3% off, and
# no price of theirs is read. Like FINALITY_GRACE_SECONDS in validation.py, it
# decides whether a run happens at all, not what it decides, so it is not in
# the fingerprint.
CHAIN_TOLERANCE_PCT = 1.0

# The record's `candles` attribute for a series served from pinned files. A
# pinned file carries no fetch time and no mark, so whether its last row was
# still forming when it was saved cannot be known: None, not 0 or False.
PINNED_CANDLES = {
    "basis": "pinned",
    "forming_candles_dropped": None,
    "live_price": None,
    "exchange_marked_closed": None,
}


def _exchange_said(payload):
    """
    The exchange's own words, for an error message. FINDING 27.

    fetch_ohlc used to answer every reply it could not use with "Empty or
    invalid API response.", so the exchange's explanation -- {"code": "51001",
    "msg": "Instrument ID doesn't exist."}, say -- was read and thrown away,
    and the operator was left to guess. A dict carrying a code/msg pair is
    quoted as that pair; anything else as its repr, and so is a reply whose
    code is "0", OKX's word for no error: its pair explains nothing.
    Truncated to EXCHANGE_TEXT_LIMIT characters.
    """
    if (isinstance(payload, dict) and ("code" in payload or "msg" in payload)
            and payload.get("code") != "0"):
        text = f"code {payload.get('code')!r}, msg {payload.get('msg')!r}"
    else:
        text = repr(payload)
    if len(text) > EXCHANGE_TEXT_LIMIT:
        text = text[:EXCHANGE_TEXT_LIMIT] + f"... ({len(text)} characters)"
    return text


def _http_error_body(response):
    """
    The body of a reply that failed raise_for_status(), as _exchange_said
    quotes it, or None when there is none to quote. requests' HTTPError text
    holds only the status line and the URL; the code/msg pair is in the body.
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
        - OKX's public candles, over the network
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
    AEROUSDT_1d.csv, BTCUSDT_4h.csv, AEROUSDC_4h.csv. That covers all four
    series the engine fetches (base, macro, BTC context and, since 27 December
    2026, the liquidity floor's); pinning only the base series would leave the
    rest of a run still depending on the network.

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
    # OKX'S CANDLES
    # ============================================================

    @staticmethod
    def _instrument(symbol):
        """
        A pair by OKX's name for it: "SUIUSDT" is "SUI-USDT". None for a name
        that is not a coin against one of OKX_QUOTES.
        """
        coin, against = str(symbol)[:-4], str(symbol)[-4:]
        return f"{coin}-{against}" if coin and against in OKX_QUOTES else None

    def _page(self, instrument, bar, count, opened_before):
        """
        One reply: up to `count` candles, newest first, of those that opened
        before `opened_before` (the newest there are, when None). Returns
        (rows, None), or (None, what went wrong).
        """
        params = {"instId": instrument, "bar": bar, "limit": count}
        if opened_before is not None:
            params["after"] = opened_before     # OKX's "after" goes back in time

        try:
            # AUDIT FINDING (c), 5 September 2026. This call had no timeout.
            # requests' default is None, which means wait forever: a server
            # that accepts the connection and then never answers hangs the run
            # indefinitely, with no error and no log line. See
            # config.API_TIMEOUT_SECONDS for the value and why it is not
            # fingerprinted.
            response = requests.get(f"{self.base_url}{OKX_CANDLES}", params=params,
                                    timeout=config.API_TIMEOUT_SECONDS)
            response.raise_for_status()
            reply = response.json()

        except requests.exceptions.HTTPError as e:
            # FINDING 27: the status line alone does not say what was wrong
            # with the request; the body does.
            body = _http_error_body(e.response)
            said = f" The exchange said: {body}" if body else ""
            return None, f"API request failed: {e}.{said}"

        except Exception as e:
            return None, f"API request failed: {e}"

        # OKX answers a request it cannot serve with status 200 and a code
        # other than "0": a pair it does not trade, for one (51001). FINDING
        # 27: the reply is quoted, not discarded.
        if (not isinstance(reply, dict) or reply.get("code") != "0"
                or not isinstance(reply.get("data"), list)):
            return None, (f"API response for {instrument} {bar} was not a list "
                          f"of candles. The exchange said: {_exchange_said(reply)}")
        rows = reply["data"]
        misshapen = [r for r in rows
                     if not isinstance(r, list) or len(r) != len(OKX_FIELDS)]
        if misshapen:
            return None, (f"API response for {instrument} {bar} was correctly "
                          f"shaped at the top level and malformed inside it: "
                          f"{len(misshapen)} of {len(rows)} candles are not the "
                          f"{len(OKX_FIELDS)} fields OKX sends, the first "
                          f"{_exchange_said(misshapen[0])}")
        return rows, None

    @staticmethod
    def _split_forming(df, timeframe, now_ts):
        """
        FINDING 16, 26 September 2026: remove the candle still forming.

        `df` is indexed by open time. Returns (closed_frame, dropped_frame).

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

        This is the clock's answer alone. The exchange's own is asked in
        _unconfirmed, and a series is used only when the two agree.
        """
        bar = validation.bar_length(timeframe)
        ahead_limit = bar * validation.FUTURE_TOLERANCE_BARS

        keep = len(df)
        while keep > 0:
            opened = df.index[keep - 1]
            if not opened + bar > now_ts:
                break
            if opened - now_ts > ahead_limit:
                break
            keep -= 1
        return df.iloc[:keep], df.iloc[keep:]

    @staticmethod
    def _unconfirmed(closed, dropped, timeframe, now_ts):
        """
        THE MOVE TO OKX, 27 December 2026: where the exchange's own mark does
        not bear out _split_forming, as a one-line reason, or None.

        OKX marks every candle as closed or still forming. MEXC did not: it
        sent the time a candle ends, and a candle was final because this
        machine's clock was a minute past that. Now both are asked.

          - Ended by the clock and not marked closed. The last candle is not
            yet final, however long ago it ended, and the run fails as it does
            inside the grace (validation.py), in the same words, so that it is
            counted as the same refusal. Deciding on the candle before it
            instead is what the ruling of 26 September 2026 rules out. An
            earlier candle without its mark is a broken reply.
          - Marked closed and not ended by the clock. This clock is behind the
            exchange's. Up to the grace that is two clocks, and the candle is
            dropped as before; past it, the engine would decide on a candle
            that has already been followed by another.

        How soon after its end OKX marks a candle was not measured when this
        was written. If it takes longer than the grace, the runs in between
        are refused.
        """
        bar = validation.bar_length(timeframe)

        unmarked = closed.index[closed["confirm"] != "1"]
        if len(unmarked) == 1 and unmarked[0] == closed.index[-1]:
            ended = unmarked[0] + bar
            return (f"not yet final: the last candle closed at {ended} (UTC), "
                    f"{now_ts - ended} before the reference time, and the "
                    f"exchange has not marked it as closed. Run again in a "
                    f"minute.")
        if len(unmarked):
            return (f"{len(unmarked)} candle(s) that ended before the reference "
                    f"time {now_ts} (UTC) and that the exchange has not marked "
                    f"as closed, the first opened {unmarked[0]}. Which candles "
                    f"are closed cannot be decided from this reply.")

        marked = dropped.index[dropped["confirm"] == "1"]
        if len(marked):
            early = marked[-1] + bar - now_ts
            if early > pd.Timedelta(seconds=validation.FINALITY_GRACE_SECONDS):
                return (f"the exchange has marked the candle opened {marked[-1]} "
                        f"as closed, and by this machine's clock, {now_ts} "
                        f"(UTC), it closes in {early}. The clock is behind, or "
                        f"the mark is wrong; either way which candle is the "
                        f"last closed one cannot be decided.")
        return None

    @staticmethod
    def _broken_chain(closed, dropped):
        """
        ENTRY 2, 17 December 2026: the first candle that opens away from the
        close of the candle before it, as a one-line reason, or None.

        On MEXC, where the two were one number, the comparison was exact.
        After the move to OKX it allows CHAIN_TOLERANCE_PCT, whose comment has
        what that was read on. What it still sees is a close or an open that
        is wrong by more than that, in a candle whose four prices are possible
        and agree with its turnover.

        The candle still forming is read for its open and nothing else: it is
        what confirms the DECISION candle's close, the one close with no later
        closed candle to confirm it, and the price the plan is measured from.
        When the exchange has sent no forming candle that close goes
        unconfirmed, and the record already says so: forming_candles_dropped
        is 0. One that was sent without a readable open is refused: NaN is over
        no tolerance, so the comparison alone let it pass until 2 January 2027
        (DECISIONS, that date, point 2).

        Asked of live candles alone, here where OKX's replies are read and not
        in validation.py: how close is close enough was read on OKX, and a
        pinned file need not be OKX's.
        """
        chain = pd.concat([closed, dropped.iloc[:1]])
        opens = chain["open"].to_numpy()
        closes = chain["close"].to_numpy()
        if not np.isfinite(opens[-1]):
            return (f"the candle still forming, opened {chain.index[-1]}, came "
                    f"without an open that can be read ({opens[-1]}), so nothing "
                    f"confirms the decision candle's close of "
                    f"{closes[len(closed) - 1]}.")
        off = abs(opens[1:] - closes[:-1]) / closes[:-1] * 100.0
        apart = off > CHAIN_TOLERANCE_PCT
        if not apart.any():
            return None
        i = int(apart.argmax()) + 1
        forming = (" It is the candle still forming, so the close in doubt is "
                   "the decision candle's." if i == len(closed) else "")
        return (f"{int(apart.sum())} candle(s) that open more than "
                f"{CHAIN_TOLERANCE_PCT:g}% from where the candle before closed; "
                f"first the one opened {chain.index[i]}, at {opens[i]}, after a "
                f"close of {closes[i - 1]}.{forming} One of the two prices is "
                f"wrong, or the market jumped while nothing traded.")

    def fetch_ohlc(self, symbol, timeframe, limit=300, now=None):
        """
        The last `limit` candles of a pair from OKX, the one still forming
        among them, oldest first and in the shape the engine reads.

        FINDING 16, 26 September 2026: returns CLOSED candles only. The candle
        still forming is removed (see _split_forming), and what was removed is
        recorded at `.attrs["candles"]`: how many forming candles were dropped,
        the latest one's close as the live price (information only; nothing
        that decides reads it), and that the exchange had marked the last
        closed candle as closed. `now` is the reference time, the wall clock
        in UTC when omitted; tests pass it so that "now" is not the day the
        suite runs.
        """
        instrument, bar = self._instrument(symbol), OKX_BARS.get(timeframe)
        if instrument is None or bar is None:
            return {"error": (
                f"no candles asked for: {symbol!r} {timeframe!r}. The engine "
                f"reads OKX's pairs against {' and '.join(OKX_QUOTES)}, on "
                f"{' and '.join(OKX_BARS)} candles."
            )}

        # OKX sends the newest candles first, OKX_PAGE at most, so a longer
        # frame is asked for back in time, each reply from where the last one
        # ended. An empty reply is the pair's whole history, and nothing else
        # ends the loop early: a short reply that did would hand over a short
        # frame without a word.
        rows = []
        while len(rows) < limit:
            page, problem = self._page(instrument, bar,
                                       min(limit - len(rows), OKX_PAGE),
                                       rows[-1][0] if rows else None)
            if problem:
                return {"error": problem}
            if not page:
                break
            rows.extend(page)
        if not rows:
            return {"error": (
                f"API response for {instrument} {bar} was an empty list: "
                f"no candles."
            )}

        # AUDIT FINDING (c), second half. Everything from here to the float
        # conversion used to sit OUTSIDE the try above, so the handler covered
        # only the network call, and a null where a price should be, a string
        # that is not a number or a timestamp out of range raised out of this
        # method uncaught. A malformed API response is a data defect, and data
        # defects are reported, not raised.
        try:
            df = pd.DataFrame(rows[::-1], columns=OKX_FIELDS)
            df["timestamp"] = pd.to_datetime(df["timestamp"].astype("int64"),
                                             unit="ms")
            numbers = _OHLCV_COLUMNS + [QUOTE_VOLUME_COLUMN]
            df[numbers] = df[numbers].astype(float)
            unknown = sorted(set(df["confirm"]) - {"0", "1"}, key=str)
            if unknown:
                raise ValueError(f"a mark that is neither '0' nor '1': "
                                 f"{unknown[0]!r}")
            df.set_index("timestamp", inplace=True)

        except Exception as e:
            return {"error": (
                f"API response for {instrument} {bar} was correctly shaped "
                f"at the top level and malformed inside it: "
                f"{type(e).__name__}: {e}"
            )}

        # OKX's timestamps are UTC epoch ms, so the reference must be UTC too.
        # Timestamp.now(tz="UTC") rather than the deprecated utcnow().
        now_ts = validation.as_naive_utc(
            pd.Timestamp.now(tz="UTC") if now is None else now)

        # FINDING 16, 26 September 2026: decisions are made on closed candles
        # only. The candle still forming leaves the frame here, before
        # validation and before anything that decides can read it.
        closed, dropped = self._split_forming(df, timeframe, now_ts)
        # A close that is not a finite number is no price: None, and the panel
        # tells the two ways to have none apart by the count beside it.
        live_price = float(dropped["close"].iloc[-1]) if len(dropped) else None
        candles = {
            "basis": "live",
            "forming_candles_dropped": int(len(dropped)),
            "live_price": (live_price if live_price is not None
                           and np.isfinite(live_price) else None),
            "exchange_marked_closed": True,
        }
        df = closed[numbers].copy()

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
        #
        # In this order, so that a missing, repeated or misplaced candle is
        # named as that, and not by the mark or the chain it also breaks. A
        # frame past the second check holds no candle without its mark, which
        # is what `exchange_marked_closed` above says of it. The third is not
        # asked of the USDC pairs. See CHAIN_TOLERANCE_PCT.
        problem = (validate_ohlcv(df, timeframe=timeframe, now=now_ts)
                   or self._unconfirmed(closed, dropped, timeframe, now_ts)
                   or (self._broken_chain(closed, dropped)
                       if instrument.endswith("-USDT") else None))
        if problem:
            return {"error": f"API data for {instrument} {bar} failed validation: {problem}"}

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