"""
OKX's candle endpoint, made up: what a test's fetch meets in place of the network.

Written with the move to OKX, 27 December 2026. Until then each test file that
drives the live path built MEXC's replies by hand. OKX's shape is here once, as
its documentation and Viktor's run of 26 December 2026 have it: the newest
candle first, at most 300 to a reply and never more than was asked for, `after`
going back in time, every cell a string, and last in each candle OKX's mark,
"1" when it has closed and "0" while it is forming.

    rows = [candle(...), ...]                                 oldest first
    with serving({("TEST-USDT", "4H"): rows}) as asked:
        DataFetcher().fetch_ohlc("TESTUSDT", "4h", now=...)

`asked` lists the parameters of every request, in order. Not a test module:
neither runner collects it.
"""

import contextlib

import pandas as pd
import requests

import data.data_fetcher as fetcher_module

H4 = 4 * 60 * 60 * 1000
DAY = 24 * 60 * 60 * 1000
BAR = {"4H": H4, "1Dutc": DAY}
PAGE = 300


def ms(when):
    """A time, as the UTC epoch milliseconds OKX names a candle by."""
    return int(pd.Timestamp(when).value // 1_000_000)


def candle(opened, open_, high, low, close, volume, turnover, closed=True):
    """One candle as OKX sends it. A string goes through as it is."""
    text = [v if isinstance(v, str) else repr(float(v))
            for v in (open_, high, low, close, volume, turnover, turnover)]
    return [str(opened if isinstance(opened, int) else ms(opened)), *text,
            "1" if closed else "0"]


class Reply:
    """What requests.get returns: a status, and a JSON body or a text one."""

    def __init__(self, body=None, status=200, text=""):
        self.status_code, self._body, self.text = status, body, text

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.exceptions.HTTPError(
                f"{self.status_code} Client Error: for url: "
                f"https://eea.okx.com/api/v5/market/candles", response=self)

    def json(self):
        if self._body is None:
            raise ValueError("no JSON body")
        return self._body


def candles(rows):
    """A reply that holds these candles, given as OKX sends them: newest first."""
    return Reply({"code": "0", "msg": "", "data": rows})


@contextlib.contextmanager
def answering(get):
    """requests.get replaced by `get`, in the fetcher alone, and put back."""
    original = fetcher_module.requests.get
    fetcher_module.requests.get = get
    try:
        yield
    finally:
        fetcher_module.requests.get = original


@contextlib.contextmanager
def serving(series):
    """OKX trading these pairs and no others: {(pair, bar): rows, oldest first}."""
    asked = []

    def get(url, params=None, timeout=None):
        assert url.endswith("/api/v5/market/candles"), url
        assert timeout, "a request without a timeout"
        asked.append(dict(params))
        rows = series.get((params["instId"], params["bar"]))
        if rows is None:
            return Reply({"code": "51001", "data": [],
                          "msg": "Instrument ID, Instrument ID code, or Spread ID doesn't exist."})
        if "after" in params:
            rows = [r for r in rows if int(r[0]) < int(params["after"])]
        return candles(rows[::-1][:min(int(params["limit"]), PAGE)])

    with answering(get):
        yield asked
