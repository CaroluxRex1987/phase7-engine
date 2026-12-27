"""
Finding 27 (docs/PHASE7_NEXT.md, "Review findings", deferred read of
21 September 2026) -- data/data_fetcher.py's fetch_ohlc discarded the
exchange's own error text, and imported `time` without using it.

THE MOVE TO OKX, 27 December 2026. OKX puts a code and a msg in every reply,
the good ones too: code "0" with the candles, any other code with the reason
there are none. The replies are tests/made_up_okx.py's.

Fixture-free on purpose: run_tests.py calls every test_* with no arguments.
Nothing touches the network or logs/.
"""

import ast
import io
import os

import data.data_fetcher as fetcher_module
import made_up_okx as okx

FETCHER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "data", "data_fetcher.py")

OKX_ERROR = {"code": "51001", "msg": "Instrument ID doesn't exist.", "data": []}


def _fetch_with(reply):
    with okx.answering(lambda *a, **k: reply):
        return fetcher_module.DataFetcher().fetch_ohlc("NOPEUSDT", "4h", limit=5)


def test_a_code_and_msg_in_a_200_reply_reach_the_error():
    """OKX's answer for a pair it does not trade."""
    out = _fetch_with(okx.Reply(OKX_ERROR))
    assert isinstance(out, dict) and "error" in out, out
    assert "51001" in out["error"] and "doesn't exist" in out["error"], out["error"]
    assert "NOPE-USDT 4H" in out["error"], out["error"]


def test_a_code_and_msg_in_a_4xx_reply_reach_the_error():
    """OKX's answer when it is asked too often is a 429 with the pair in it."""
    out = _fetch_with(okx.Reply({"code": "50011", "msg": "Too Many Requests"}, status=429))
    assert isinstance(out, dict) and "error" in out, out
    assert out["error"].startswith("API request failed: 429"), out["error"]
    assert "50011" in out["error"] and "Too Many Requests" in out["error"], out["error"]


def test_a_plain_text_4xx_body_reaches_the_error():
    out = _fetch_with(okx.Reply(status=403, text="Access denied by WAF rule 17"))
    assert "Access denied by WAF rule 17" in out["error"], out["error"]


def test_a_4xx_with_no_body_still_reports_the_status():
    out = _fetch_with(okx.Reply(status=429))
    assert out["error"].startswith("API request failed: 429"), out["error"]
    assert "The exchange said" not in out["error"], out["error"]


def test_a_long_reply_is_truncated():
    out = _fetch_with(okx.Reply({"page": "x" * 5000}))
    err = out["error"]
    assert "characters)" in err, err[:400]
    assert len(err) < fetcher_module.EXCHANGE_TEXT_LIMIT + 200, len(err)


def test_an_empty_list_is_reported_as_no_candles():
    out = _fetch_with(okx.candles([]))
    assert "empty list" in out["error"], out["error"]


def test_a_reply_of_no_error_and_no_candles_is_quoted_and_not_read():
    """
    A code of "0" says that nothing went wrong, so it explains nothing: the
    whole reply is quoted. A bare list, MEXC's shape, is not OKX's either.
    """
    for body in ({"code": "0", "msg": "", "data": {"candles": 7}}, {"code": "0", "msg": ""},
                 [[1700000000000, "1.05", "1.10", "0.90", "1.05", "100", 1700014400000, "105"]]):
        out = _fetch_with(okx.Reply(body))
        assert "was not a list of candles. The exchange said: " + repr(body)[:40] in (
            out["error"]), out["error"]


def test_a_list_of_candles_is_not_an_error():
    """The control: a well-formed reply still becomes a frame."""
    rows = [okx.candle(1700006400000 + i * okx.H4, "1.05", "1.10", "0.90", "1.05", "100", "105")
            for i in range(30)]
    original_validate = fetcher_module.validate_ohlcv
    fetcher_module.validate_ohlcv = lambda *a, **k: None   # fixed past candles
    try:
        with okx.serving({("NOPE-USDT", "4H"): rows}):
            out = fetcher_module.DataFetcher().fetch_ohlc("NOPEUSDT", "4h", limit=30)
    finally:
        fetcher_module.validate_ohlcv = original_validate
    assert not isinstance(out, dict), out
    assert len(out) == 30


def test_every_import_in_the_fetcher_is_used():
    """`import time` sat unused; this fails on the next unused import too."""
    with io.open(FETCHER, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    imported = {}
    for node in tree.body:
        if isinstance(node, ast.Import):
            for a in node.names:
                imported[(a.asname or a.name).split(".")[0]] = node.lineno
        elif isinstance(node, ast.ImportFrom):
            for a in node.names:
                imported[a.asname or a.name] = node.lineno
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    unused = sorted(name for name in imported if name not in used)
    assert not unused, f"imported and never used in data_fetcher.py: {unused}"
