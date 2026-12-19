"""
docs/build/measure_entries_16_25.py -- entries 16 and 25, measured.

Written 19 December 2026 with the script, for "Decision, 19 December 2026 --
entries 16 and 25 ..." in PHASE7_DECISIONS.md. Synthetic series only; no test
reads the archives. Expected values are worked by hand from the script's
docstring, not taken from its output.

No fixtures: run_tests.py calls every test with no arguments.
"""

import importlib.util
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
TOOL_PATH = os.path.join(REPO, "docs", "build", "measure_entries_16_25.py")


def _tool():
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    spec = importlib.util.spec_from_file_location("phase7_measure_16_25", TOOL_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _skip_without_pandas_ta():
    try:
        import pandas_ta  # noqa: F401
    except ImportError:
        pytest.skip("pandas_ta not installed")


def _frame(start, closes, quote=None):
    import pandas as pd
    index = pd.date_range(start, periods=len(closes), freq="4h")
    data = {"open": closes, "high": closes, "low": closes, "close": closes,
            "volume": [1.0] * len(closes)}
    if quote is not None:
        data["quote_volume"] = quote
    return pd.DataFrame(data, index=index)


def test_one_spike_degrades_twenty_runs_as_built_and_449_with_the_frames_window():
    # 568 candles at 100, the one at index 500 at 2000. The first candle with a
    # full frame and 19 more behind it is 448 + 19 = 467, so 101 runs are read.
    tool = _tool()
    volume = [100.0] * 568
    volume[500] = 2000.0
    counts, largest = tool.spike_counts(volume, window=20, ratio=10.0)
    assert counts["bars"] == 101
    assert counts["W20"] == 20      # the spike in the last 20: runs 500 to 519
    assert counts["W449"] == 68     # in the last 449: runs 500 to 567
    assert counts["own20"] == 68    # 20 times its own median, in the last 449
    assert largest == 20.0


def test_a_busy_stretch_is_a_spike_only_against_the_frames_median():
    # 100 until index 480, 900 until 520, 1100 after. No candle is over ten
    # times the median of the 20 ending at it, and none over ten times the
    # median of the last 20; but the frame's median stays 100 while under half
    # its candles are busy, so 1100 is over ten times it from run 520 on.
    tool = _tool()
    volume = [100.0] * 480 + [900.0] * 40 + [1100.0] * 48
    counts, _ = tool.spike_counts(volume, window=20, ratio=10.0)
    assert counts["bars"] == 101
    assert counts["W20"] == 0
    assert counts["own20"] == 0
    assert counts["W449"] == 48


def test_the_stitch_compares_prices_and_volume_and_not_quote_volume():
    tool = _tool()
    older = _frame("2026-12-01 00:00", [1.0, 2.0, 3.0])                   # no quote_volume
    newer = _frame("2026-12-01 04:00", [2.0, 3.0, 4.0], quote=[9.0, 9.0, 9.0])
    series, disagree, gaps = tool.stitch([older, newer])
    assert (len(series), disagree, gaps) == (4, 0, 0)
    moved = _frame("2026-12-01 04:00", [2.5, 3.0, 4.0], quote=[9.0, 9.0, 9.0])
    series, disagree, gaps = tool.stitch([older, moved])
    assert disagree == 1
    assert series["close"].iloc[1] == 2.5   # the newer archive's candle is kept
    late = _frame("2026-12-01 16:00", [5.0])
    assert tool.stitch([older, late])[2] == 1


def test_the_engines_ema50_on_99_candles_keeps_a_seventh_of_its_seed():
    # pandas_ta starts EMA_50 from the mean of the first 50 closes. Fifty at 2
    # and then 49 at 1 leave (49/51)**49 of the step, about 0.14; with 150 at
    # 1 after them, (49/51)**150, about 0.0025. What entry 25's ruling rests on.
    _skip_without_pandas_ta()
    import pandas as pd
    import pandas_ta as ta
    short = ta.ema(pd.Series([2.0] * 50 + [1.0] * 49), length=50).iloc[-1]
    long = ta.ema(pd.Series([2.0] * 50 + [1.0] * 150), length=50).iloc[-1]
    assert short == pytest.approx(1 + (49 / 51) ** 49, abs=1e-12)
    assert long == pytest.approx(1 + (49 / 51) ** 150, abs=1e-12)
    assert 0.14 < short - 1 < 0.15 and long - 1 < 0.003


def test_a_close_between_the_two_averages_is_a_side_that_differs():
    # 149 closes: 50 at 2, 98 at 1, the last 1.01. The engine's 99 candles are
    # the last 98 at 1 and 1.01, so its EMA_50 is about 1.0004 and the close is
    # above it; over all 149 the seed of 2 still holds about 0.02, so the close
    # is below. One candle compared, one side that differs.
    _skip_without_pandas_ta()
    tool = _tool()
    compared, flips, apart = tool.macro_comparison([2.0] * 50 + [1.0] * 98 + [1.01])
    assert (compared, flips) == (1, 1)
    assert 1.5 < apart[0] < 2.5
    compared, flips, _ = tool.macro_comparison([1.0] * 148 + [1.01])
    assert (compared, flips) == (1, 0)
