"""
docs/build/measure_entry_3.py -- entry 3, measured.

Written 20 December 2026 with the script, for "Decision, 20 December 2026 --
entry 3 ..." in PHASE7_DECISIONS.md. Made-up candles only; no test reads the
logs or the archives, and none needs pandas_ta. Expected values are worked by
hand from the script's docstring, not taken from its output.

No fixtures: run_tests.py calls every test with no arguments.
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
TOOL_PATH = os.path.join(REPO, "docs", "build", "measure_entry_3.py")


def _tool():
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    spec = importlib.util.spec_from_file_location("phase7_measure_3", TOOL_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_near_edge_is_the_top_for_bullish_and_the_bottom_for_bearish():
    tool = _tool()
    assert tool.near_edge("BULLISH", 90.0, 100.0) == 100.0
    assert tool.near_edge("BEARISH", 90.0, 100.0) == 90.0
    # Band 90 to 100. BULLISH: above it AWAY, an edge or between INSIDE, below THROUGH.
    assert tool.place("BULLISH", 105.0, 90.0, 100.0) == "AWAY"
    assert tool.place("BULLISH", 100.0, 90.0, 100.0) == "INSIDE"
    assert tool.place("BULLISH", 95.0, 90.0, 100.0) == "INSIDE"
    assert tool.place("BULLISH", 85.0, 90.0, 100.0) == "THROUGH"
    # BEARISH: the mirror.
    assert tool.place("BEARISH", 85.0, 90.0, 100.0) == "AWAY"
    assert tool.place("BEARISH", 90.0, 90.0, 100.0) == "INSIDE"
    assert tool.place("BEARISH", 105.0, 90.0, 100.0) == "THROUGH"


def test_a_limit_fills_on_the_first_candle_that_reaches_it_at_the_limit_or_a_better_open():
    tool = _tool()
    # (open, high, low, close). BULLISH limit 100: the first candle's low is 101, the second's 100.
    candles = [(106.0, 107.0, 101.0, 105.0), (105.0, 106.0, 100.0, 104.0)]
    assert tool.fill("BULLISH", 100.0, candles, 2) == (1, 100.0)
    assert tool.fill("BULLISH", 100.0, candles, 1) is None          # expired first
    # The open already through the limit fills there, the better price.
    assert tool.fill("BULLISH", 100.0, [(99.0, 101.0, 98.0, 100.0)], 1) == (0, 99.0)
    # BEARISH limit 90: the high reaching it fills; an open above it fills at the open.
    assert tool.fill("BEARISH", 90.0, [(84.0, 90.0, 83.0, 85.0)], 1) == (0, 90.0)
    assert tool.fill("BEARISH", 90.0, [(91.0, 92.0, 89.0, 90.0)], 1) == (0, 91.0)
    assert tool.fill("BEARISH", 90.0, [(84.0, 89.0, 83.0, 85.0)], 1) is None


def test_a_candle_reaching_both_the_stop_and_t1_is_the_stop():
    tool = _tool()
    # BULLISH entry 100, distance 5: stop 95, T1 105. The second candle reaches both.
    candles = [(100.0, 101.0, 99.0, 100.0), (100.0, 106.0, 94.0, 100.0)]
    assert tool.outcome("BULLISH", 100.0, 5.0, candles, at_open=True) == ("STOP", 1)
    # BEARISH entry 100, distance 5: stop 105, T1 95.
    candles = [(100.0, 106.0, 94.0, 100.0)]
    assert tool.outcome("BEARISH", 100.0, 5.0, candles, at_open=True) == ("STOP", 0)


def test_t1_on_the_fill_candle_counts_only_when_the_open_was_the_fill():
    tool = _tool()
    # BULLISH entry 100 at the limit, the candle opening at 103: its high of 106 may
    # have come before the fill, so the order inside the candle is unknown.
    candles = [(103.0, 106.0, 100.0, 104.0)]
    assert tool.outcome("BULLISH", 100.0, 5.0, candles, at_open=False) == ("T1 ON FILL CANDLE", 0)
    assert tool.outcome("BULLISH", 100.0, 5.0, candles, at_open=True) == ("T1", 0)
    # The stop on the fill candle comes after the fill: the price passed the limit to reach it.
    assert tool.outcome("BULLISH", 100.0, 5.0, [(103.0, 104.0, 95.0, 96.0)], at_open=False) == ("STOP", 0)
    # T1 on a later candle counts.
    candles = [(103.0, 104.0, 100.0, 101.0), (101.0, 105.0, 99.0, 104.0)]
    assert tool.outcome("BULLISH", 100.0, 5.0, candles, at_open=False) == ("T1", 1)
    # BEARISH mirror at the open.
    assert tool.outcome("BEARISH", 100.0, 5.0, [(100.0, 101.0, 95.0, 96.0)], at_open=True) == ("T1", 0)
    # Neither reached: open, held for every candle there was.
    candles = [(100.0, 104.0, 96.0, 100.0)] * 3
    assert tool.outcome("BULLISH", 100.0, 5.0, candles, at_open=True) == ("OPEN", 3)


def test_a_run_starts_at_a_new_pair_a_new_side_or_a_missing_candle():
    tool = _tool()

    def rec(pair, candle, side, after):
        return {"pair": pair, "candle": candle, "side": side, "after": after}

    records = [
        rec("A", "c2", "BULLISH", "c3"),      # follows c1: same run
        rec("A", "c1", "BULLISH", "c2"),      # starts a run (order of input does not matter)
        rec("A", "c4", "BULLISH", "c5"),      # c3 missing: starts a run
        rec("A", "c5", "BEARISH", "c6"),      # the side changed: starts a run
        rec("B", "c1", "BULLISH", "c2"),      # another pair: starts a run
    ]
    first = [(r["pair"], r["candle"]) for r in tool.runs(records)]
    assert first == [("A", "c1"), ("A", "c4"), ("A", "c5"), ("B", "c1")]
