"""
Entry 84 -- DECISIONS, "Ruling, 23 December 2026 -- entry 83 ...", which files
the three.

A SLOPE THAT IS NOT A NUMBER IS MISSING, NOT FLAT. EMA50's slope is a division
by the average one candle back, so an average of zero gives infinity. Until
this patch infinity was replaced by 0.0, which direction_from_emas reads as
FLAT: the direction was NEUTRAL, a measurement nobody made, on the engine's one
source of direction, and no failure was recorded. It is a missing value now,
and no earlier candle's slope is carried into its place, so the run is degraded
and names the column.

It cannot happen while data/validation.py refuses prices at or below zero, so
it is forced here: ta.ema answers a 50-candle average whose last-but-one value
is zero.

No fixtures: run_tests.py calls each test with no arguments (entry 35).
"""

import math
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import test_wrong_candles_are_read_for as entry2


def _with_a_zero_average(back, run):
    """`run()` while every EMA_50 is zero `back` candles from the end."""
    import indicators.indicators as indicators_module
    original = indicators_module.ta.ema

    def ema(close, length=None, **kwargs):
        out = original(close, length=length, **kwargs)
        if length == 50 and out is not None and back is not None:
            out = out.copy()
            out.iloc[-back] = 0.0
        return out

    indicators_module.ta.ema = ema
    try:
        return run()
    finally:
        indicators_module.ta.ema = original


def _slopes(back):
    from indicators.indicators import add_technical_indicators
    frame = entry2._trade_set()["TESTUSDT_4h"].astype(float)
    out, failures = _with_a_zero_average(
        back, lambda: add_technical_indicators(frame))
    assert failures == [], [str(f) for f in failures]
    return out["EMA50_Slope"]


def test_a_slope_from_an_average_of_zero_is_missing():
    pytest.importorskip("pandas_ta")
    clean, forced = _slopes(None), _slopes(2)
    assert math.isfinite(clean.iloc[-1]) and clean.iloc[-1] != 0.0, clean.iloc[-1]
    assert math.isnan(forced.iloc[-1]), (
        f"{forced.iloc[-1]!r}: 0.0 is FLAT, a reading, and {clean.iloc[-3]!r} "
        f"would be an earlier candle's slope")
    # the zero itself is a fall of 100%, which is a number and is kept
    assert forced.iloc[-2] == -100.0, forced.iloc[-2]


def test_a_missing_slope_is_not_filled_from_the_candle_before():
    """The candle after a zero is the only one without a slope."""
    pytest.importorskip("pandas_ta")
    clean, forced = _slopes(None), _slopes(10)
    missing = forced.isna() & ~clean.isna()
    assert list(missing[missing].index) == [forced.index[-9]], missing[missing]
    assert forced.iloc[-1] == clean.iloc[-1], (forced.iloc[-1], clean.iloc[-1])


def test_on_the_engine_path_the_run_is_degraded_and_names_the_slope():
    pytest.importorskip("pandas_ta")
    route = lambda: entry2._route(entry2._trade_set())  # noqa: E731
    control = _with_a_zero_average(None, route)
    assert control["exit"]["action"] == "CONSERVATIVE LONG", control["exit"]

    decision = _with_a_zero_average(2, route)
    assert not decision.get("error"), decision.get("error")
    direction = decision["lineage"]["direction"]
    assert direction["ema50_slope"] is None and direction["result"] is None, direction
    named = [m for m in decision["degradation"]["missing_inputs"]
             if m.startswith("direction (EMA50_Slope not measured)")]
    assert len(named) == 1, decision["degradation"]
    assert decision["degradation"]["trading_authorized"] is False
    assert not any(side in decision["exit"]["action"] for side in ("LONG", "SHORT")), (
        decision["exit"])
