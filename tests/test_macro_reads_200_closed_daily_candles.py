"""
Entry 25 -- DECISIONS, "Decision, 19 December 2026 -- entries 16 and 25: ...
macro reads 200 closed daily candles, built in wave 4's patch" (Claude's,
under Viktor's delegation, his to reverse).

THE ENGINE ASKS FOR 201 DAILY CANDLES, where it asked for 100. A live reply
ends in the candle still forming, which the fetcher drops, so EMA_50 is
computed over 200 closed candles instead of 99, and the mean of the first 50
closes it starts from weighs about 0.25% in its last value instead of about
14%. A reply without a forming candle, and every pinned file, has none to drop:
the engine cuts such a series to its last 200 itself, and the liquidity floor's to
its last 30 (2 January 2027; until then those runs read 201 and 31). A pair with fewer daily candles gets the ones there are.

No fixtures and no pytest import outside the skip: run_tests.py calls each
test with no arguments (entry 35).
"""

import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import test_golden_path as golden

ONE_DAY_MS = 24 * 60 * 60 * 1000


def _skip_without_pandas_ta():
    try:
        import pandas_ta  # noqa: F401
    except ImportError:
        import pytest
        pytest.skip("pandas_ta not installed")


def _long_daily(last_open_ms, count):
    """`count` clean daily candles, a steady walk, the last opening at last_open_ms."""
    import pandas as pd
    rows = []
    price = 0.30
    for i in range(count):
        open_ms = last_open_ms - (count - 1 - i) * ONE_DAY_MS
        close = price * (1.004 if i % 3 else 0.997)
        rows.append({"timestamp": open_ms, "open": round(price, 8),
                     "high": round(max(price, close) * 1.01, 8),
                     "low": round(min(price, close) * 0.99, 8),
                     "close": round(close, 8),
                     "volume": 1_000_000.0 + 1000.0 * (i % 7)})
        price = close
    return pd.DataFrame(rows)


def _run_with_daily(count):
    import pandas as pd
    from data.data_fetcher import DataFetcher, data_fetcher
    from models.signal_router import SignalRouter

    golden._clear_state()
    tmp = tempfile.mkdtemp(prefix="phase7_entry25_")
    original_url = data_fetcher.base_url
    try:
        golden._write_pinned_set(tmp, golden.BASE_4H)
        path = os.path.join(tmp, f"{golden.SYMBOL}_{golden.MACRO_TIMEFRAME}.csv")
        last_open = int(pd.read_csv(path)["timestamp"].iloc[-1])
        _long_daily(last_open, count).to_csv(path, index=False)
        data_fetcher.base_url = golden.UNREACHABLE
        DataFetcher.set_pinned_source(tmp)
        with golden._golden_workspace():
            return SignalRouter().route(symbol=golden.SYMBOL, timeframe=golden.TIMEFRAME)
    finally:
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original_url
        shutil.rmtree(tmp, ignore_errors=True)


def test_the_engine_asks_for_201_daily_candles_and_records_it():
    _skip_without_pandas_ta()
    fetch = golden._run()["provenance"]["fetch"]
    assert (fetch["macro_requested_limit"], fetch["requested_limit"]) == (201, 450), fetch
    assert fetch["effective_rows"] == {"struct": 450, "macro": 75, "btc": 450, "floor": 30}, fetch


def test_a_pinned_daily_series_of_250_is_read_as_its_last_200():
    _skip_without_pandas_ta()
    decision = _run_with_daily(250)
    assert not decision.get("error"), decision.get("error")
    assert decision["lineage"]["inputs"]["macro"]["rows"] == 200, (
        decision["lineage"]["inputs"]["macro"])
    # What the fetcher said of the series survives the cut.
    assert decision["provenance"]["decision_candles"]["macro"]["basis"] == "pinned"


def test_the_cut_keeps_the_newest_and_leaves_a_shorter_frame_alone():
    _skip_without_pandas_ta()
    import pandas as pd
    from core.engine_core import Phase7Engine
    frame = pd.DataFrame({"close": [1.0, 2.0, 3.0]})
    frame.attrs["candles"] = {"basis": "live"}
    cut = Phase7Engine._last_closed(frame, 2)
    assert cut["close"].tolist() == [2.0, 3.0] and cut.attrs == frame.attrs
    assert Phase7Engine._last_closed(frame, 3) is frame
    assert Phase7Engine._last_closed(None, 3) is None


def test_a_shorter_series_is_read_whole():
    _skip_without_pandas_ta()
    decision = _run_with_daily(120)
    assert not decision.get("error"), decision.get("error")
    assert decision["lineage"]["inputs"]["macro"]["rows"] == 120, (
        decision["lineage"]["inputs"]["macro"])
