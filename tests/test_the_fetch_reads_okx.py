"""
The engine's candles are OKX's, asked for by OKX's names and read whole.

THE MOVE TO OKX, 27 December 2026 (docs/PHASE7_DECISIONS.md, the two rulings of
26 December 2026 and "Decision, 27 December 2026 -- how OKX's candles are read
..."). MEXC gave 450 candles in one reply. OKX gives 300 at most, newest first,
so the 4h frame is asked for in two parts, and what can go wrong between them is
what these tests are for: a gap, a repeat, a wrong order, or a frame that is
shorter than it looks. Which candle is the last closed one is
tests/test_closed_candles.py's, and what makes a candle wrong
tests/test_wrong_candles_are_read_for.py's.

No fixtures, per run_tests.py. OKX is tests/made_up_okx.py's; nothing here
reaches the network, so what OKX really answers is read off a live run.
"""

import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import made_up_okx as okx
from core import config
from data import data_fetcher
from data.data_fetcher import DataFetcher

BOUNDARY = pd.Timestamp("2026-12-27 12:00:00")
NOW = BOUNDARY + pd.Timedelta(minutes=5)


def _rows(n, bar=okx.H4, last_open=BOUNDARY):
    """n candles, oldest first, the last one forming. Candle i closes at 100 + i / 100."""
    rows = []
    for i in range(n):
        open_ms = okx.ms(last_open) - (n - 1 - i) * bar
        close = 100 + i / 100
        rows.append(okx.candle(open_ms, close - 0.01, close + 1, close - 1, close,
                               1000 + i, (1000 + i) * close, closed=i < n - 1))
    return rows


def _fetch(series, symbol="SUIUSDT", timeframe="4h", limit=450, now=NOW):
    with okx.serving(series) as asked:
        out = DataFetcher().fetch_ohlc(symbol, timeframe, limit=limit, now=now)
    return out, asked


def _error(out):
    assert isinstance(out, dict) and "error" in out, out
    return out["error"]


# --- the frame, in two parts --------------------------------------------------

def test_the_4h_frame_is_read_in_two_parts_that_join():
    rows = _rows(1200)
    out, asked = _fetch({("SUI-USDT", "4H"): rows})
    assert not isinstance(out, dict), out
    assert [(a["instId"], a["bar"], a["limit"]) for a in asked] == [
        ("SUI-USDT", "4H", 300), ("SUI-USDT", "4H", 150)]
    assert "after" not in asked[0] and asked[1]["after"] == rows[-300][0], asked

    # The last 449 closed ones, each with its own numbers, and the forming one gone.
    assert len(out) == 449 and out.attrs["candles"]["forming_candles_dropped"] == 1
    assert [okx.ms(t) for t in out.index] == [int(r[0]) for r in rows[-450:-1]]
    for column, field in (("open", 1), ("high", 2), ("low", 3), ("close", 4),
                          ("volume", 5), ("quote_volume", 7)):
        assert list(out[column]) == [float(r[field]) for r in rows[-450:-1]], column


def test_the_daily_frame_is_asked_for_in_utc_days_and_one_part():
    rows = _rows(400, bar=okx.DAY, last_open=BOUNDARY.normalize())
    out, asked = _fetch({("SUI-USDT", "1Dutc"): rows}, timeframe="1d", limit=201)
    assert not isinstance(out, dict), out
    assert [(a["bar"], a["limit"]) for a in asked] == [("1Dutc", 201)]
    assert len(out) == 200 and out.index[-1] == pd.Timestamp("2026-12-26")


def test_a_young_pair_gets_the_candles_there_are():
    out, asked = _fetch({("SUI-USDT", "4H"): _rows(320)})
    assert not isinstance(out, dict), out
    assert len(out) == 319
    # 300, the 20 there are of the 150 asked for, and an empty one that says it is the end.
    assert [a["limit"] for a in asked] == [300, 150, 130]


def test_a_reply_shorter_than_asked_for_does_not_shorten_the_frame():
    """Should OKX lower the most it sends, the frame takes more requests, and is whole."""
    rows, original = _rows(1200), okx.PAGE
    okx.PAGE = 100
    try:
        out, asked = _fetch({("SUI-USDT", "4H"): rows})
    finally:
        okx.PAGE = original
    assert not isinstance(out, dict), out
    assert len(out) == 449 and len(asked) == 5, (len(out), len(asked))


def test_a_candle_that_opens_between_the_two_parts_changes_nothing():
    """The second part is asked for by where the first one ended, not by a count."""
    rows = _rows(1200)
    later = rows + [okx.candle(BOUNDARY + pd.Timedelta(hours=4), 112, 113, 111, 112,
                               1.0, 112.0, closed=False)]
    whole, _ = _fetch({("SUI-USDT", "4H"): rows})

    class _Moves(dict):
        """The pair's candles, with one more from the second request on."""
        reads = 0

        def get(self, key):
            self.reads += 1
            return rows if self.reads == 1 else later

    out, asked = _fetch(_Moves())
    assert len(asked) == 2 and not isinstance(out, dict), out
    assert out.equals(whole)


# --- what goes wrong ------------------------------------------------------------

def test_a_second_part_that_fails_fails_the_fetch():
    """300 candles are a frame the engine could run on, and not the one it asked for."""
    rows = _rows(1200)

    def get(url, params=None, timeout=None):
        if "after" in params:
            return okx.Reply({"code": "50011", "msg": "Too Many Requests", "data": []},
                             status=429)
        return okx.candles(rows[::-1][:300])

    with okx.answering(get):
        out = DataFetcher().fetch_ohlc("SUIUSDT", "4h", limit=450, now=NOW)
    error = _error(out)
    assert "429" in error and "50011" in error and "Too Many Requests" in error, error


def test_parts_that_do_not_join_are_refused():
    rows = _rows(1200)
    for second, said in ((rows[-452:-302], "irregular interval"),     # two candles missing
                         (rows[-449:-299], "duplicated timestamp"),   # one sent twice
                         (rows[-450:-300][::-1], "not in increasing order")):

        def get(url, params=None, timeout=None):
            return okx.candles((second if "after" in params else rows[-300:])[::-1])

        with okx.answering(get):
            out = DataFetcher().fetch_ohlc("SUIUSDT", "4h", limit=450, now=NOW)
        assert said in _error(out), (said, out)


def test_a_pair_okx_does_not_trade_is_an_error_in_okxs_words():
    out, asked = _fetch({("SUI-USDT", "4H"): _rows(600)}, symbol="BLESSUSDT")
    error = _error(out)
    assert "BLESS-USDT" in error and "51001" in error and "doesn't exist" in error, error
    assert len(asked) == 1


def test_a_usdc_pair_is_read_like_the_others_and_not_held_to_the_last_close():
    """
    The liquidity floor's series (27 December 2026). USDC pairs open up to 2.3%
    from the last close, and no price of theirs is read. A USDT pair with these
    candles is refused.
    """
    rows = _rows(31)
    rows[12][1], rows[12][3] = "98.0", "97.9"       # opens 2.1% under the close before it
    series = {("SUI-USDC", "4H"): rows, ("SUI-USDT", "4H"): rows}
    out, asked = _fetch(series, symbol="SUIUSDC", limit=31)
    assert not isinstance(out, dict), out
    assert [(a["instId"], a["bar"], a["limit"]) for a in asked] == [("SUI-USDC", "4H", 31)]
    assert len(out) == 30 and out["quote_volume"].iloc[-1] == float(rows[-2][7])
    out, _ = _fetch(series, limit=31)
    assert "open more than 1% from where the candle before closed" in _error(out)


def test_a_name_the_engine_has_no_okx_name_for_is_refused_unasked():
    for symbol, timeframe in (("SUIEUR", "4h"), ("USDT", "4h"), ("SUI", "4h"), (None, "4h"),
                              ("SUIUSDT", "4H"), ("SUIUSDT", "1D"), ("SUIUSDT", "1h")):
        out, asked = _fetch({}, symbol=symbol, timeframe=timeframe)
        assert "no candles asked for" in _error(out) and asked == [], (symbol, timeframe, out)


# --- where from -----------------------------------------------------------------

def test_the_address_is_okx_europes_and_the_record_can_name_it():
    assert config.API_BASE_URL == "https://eea.okx.com"
    assert DataFetcher().base_url == config.API_BASE_URL
    assert data_fetcher.OKX_BARS == {"4h": "4H", "1d": "1Dutc"}
    asked = []

    def get(url, params=None, timeout=None):
        asked.append((url, timeout))
        return okx.candles([])

    with okx.answering(get):
        out = DataFetcher().fetch_ohlc("SUIUSDT", "4h", limit=5)
    assert "no candles" in _error(out)
    assert asked == [("https://eea.okx.com/api/v5/market/candles", config.API_TIMEOUT_SECONDS)]
