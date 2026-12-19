"""
docs/build/measure_entries_4_6.py -- entries 4 and 6, measured.

Written 19 December 2026 with the script, for "Decision, 19 December 2026 --
entries 4 and 6 ..." in PHASE7_DECISIONS.md. Made-up values only; no test
reads the logs or the archives, and none needs pandas_ta. Expected values are
worked by hand from the script's docstring, not taken from its output.

No fixtures: run_tests.py calls every test with no arguments.
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
TOOL_PATH = os.path.join(REPO, "docs", "build", "measure_entries_4_6.py")


def _tool():
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    spec = importlib.util.spec_from_file_location("phase7_measure_4_6", TOOL_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_hvn_is_in_the_way_only_between_the_close_and_t1_on_the_side():
    tool = _tool()
    # BULLISH, close 100, T1 110: above the close up to T1, T1 included.
    assert tool.hvn_in_path("BULLISH", 100.0, 105.0, 110.0)
    assert tool.hvn_in_path("BULLISH", 100.0, 110.0, 110.0)
    assert not tool.hvn_in_path("BULLISH", 100.0, 100.0, 110.0)   # at the close
    assert not tool.hvn_in_path("BULLISH", 100.0, 95.0, 110.0)    # behind it
    assert not tool.hvn_in_path("BULLISH", 100.0, 111.0, 110.0)   # past T1
    # BEARISH, close 100, T1 90: the mirror.
    assert tool.hvn_in_path("BEARISH", 100.0, 95.0, 90.0)
    assert tool.hvn_in_path("BEARISH", 100.0, 90.0, 90.0)
    assert not tool.hvn_in_path("BEARISH", 100.0, 100.0, 90.0)
    assert not tool.hvn_in_path("BEARISH", 100.0, 105.0, 90.0)
    assert not tool.hvn_in_path("BEARISH", 100.0, 89.0, 90.0)
    assert not tool.hvn_in_path("NEUTRAL", 100.0, 105.0, 110.0)


def test_the_hvn_points_lift_a_score_only_when_it_would_miss_the_line_without_them():
    tool = _tool()
    lines = (50.0, 70.0)
    assert tool.lifted_over(77.9, 17.8, lines)       # 60.1 without: misses 70
    assert tool.lifted_over(50.0, 0.5, lines)        # exactly on 50, 49.5 without
    assert not tool.lifted_over(69.9, 15.0, lines)   # reaches 50 either way, never 70
    assert not tool.lifted_over(55.0, 0.0, lines)
    assert not tool.lifted_over(45.0, 20.0, lines)   # misses both with them


def test_one_record_is_kept_per_pair_and_candle_the_one_logged_last():
    tool = _tool()
    rows = [
        {"pair": "B", "candle": "2026-12-01 04:00:00", "logged": "2026-12-01T08:01", "n": 1},
        {"pair": "A", "candle": "2026-12-01 04:00:00", "logged": "2026-12-01T08:05", "n": 2},
        {"pair": "A", "candle": "2026-12-01 04:00:00", "logged": "2026-12-01T09:30", "n": 3},
        {"pair": "A", "candle": "2026-12-01 00:00:00", "logged": "2026-12-01T09:40", "n": 4},
    ]
    kept = tool.one_per_candle(rows)
    assert [r["n"] for r in kept] == [4, 3, 1]


def test_a_sides_age_counts_the_candles_in_a_row_and_knows_when_its_start_was_seen():
    tool = _tool()
    dirs = ["BEARISH", "BEARISH", "NEUTRAL", "BEARISH", "BEARISH", "BEARISH", "BULLISH"]
    assert tool.side_ages(dirs) == [
        (1, False), (2, False),      # its first candle may be before the window
        (1, True),
        (1, True), (2, True), (3, True),
        (1, True),
    ]


def test_a_run_of_one_side_is_counted_only_when_both_its_ends_were_seen():
    tool = _tool()
    dirs = ["BEARISH", "NEUTRAL", "BEARISH", "BEARISH", "BULLISH", "NEUTRAL",
            "NEUTRAL", "BEARISH"]
    # The first BEARISH starts the window and the last ends it: neither counts.
    # NEUTRAL is not a side. Left: BEARISH for 2 and BULLISH for 1.
    assert tool.closed_side_runs(dirs) == [2, 1]
    assert tool.closed_side_runs(["BULLISH"] * 5) == []
