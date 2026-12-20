"""
Entries 61 and 67, one patch -- DECISIONS, "Ruling, 17 December 2026 --
entries 61 and 67 are fixed right after entry 2, not after the audit".

THE DAILY FRAME IS READ FOR TWO NUMBERS, its last close and its EMA_50, and
gate 6 compares them (core/engine_core.py, the macro block). Nothing else in
the frame reaches a decision: after the indicator pass the processed frame is
read at those two places and no other, and every later use of the daily frame
reads the copy taken before it.

1. So a daily problem refuses a trade only if it is in what the frame is read
   for. A daily volume spike, or a daily RSI, ADX, SuperTrend or ATR that
   cannot be read, no longer does; it is recorded, in `lineage.macro_unread`,
   and the run's degradation is not touched.
2. A frame shorter than an average's length has no such average.
   `ta.ema` returns None on one, and the `ewm` fallback used to compute an
   average over the candles there were and store it under the name of the
   longer one: a 39-day average named EMA_50, with nothing marked. Now the
   column is absent and the failure is named, for every frame the function
   sees; on the daily frame it is a missing input, so no trade.

No fixtures and no pytest import outside the skips: run_tests.py calls each
test with no arguments (entry 35).
"""

import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import test_wrong_candles_are_read_for as entry2


def _skip_without_pandas_ta():
    try:
        import pandas_ta  # noqa: F401
    except ImportError:
        import pytest
        pytest.skip("pandas_ta not installed")


def _spike(frame, back=3, times=100.0):
    """One candle with `times` the median volume, turnover scaled with it."""
    row = frame.index[-back]
    scale = frame["volume"].median() * times / frame.loc[row, "volume"]
    frame.loc[row, "volume"] = frame.loc[row, "volume"] * scale
    if "quote_volume" in frame.columns:
        frame.loc[row, "quote_volume"] = frame.loc[row, "quote_volume"] * scale


def _decision(frames):
    decision = entry2._route(frames)
    assert not decision.get("error"), decision.get("error")
    return decision


# --- the function: a frame shorter than the average ------------------------------

def _closes(n):
    rng = np.random.RandomState(7)
    close = 100.0 + np.cumsum(rng.normal(0.0, 1.0, n))
    frame = pd.DataFrame({
        "open": close, "high": close + 1.0, "low": close - 1.0, "close": close,
        "volume": np.full(n, 1000.0),
    })
    return frame


def test_a_frame_shorter_than_the_average_has_no_such_average():
    _skip_without_pandas_ta()
    from indicators.indicators import add_technical_indicators

    for rows, has_slow in ((49, False), (50, True)):
        out, failures = add_technical_indicators(_closes(rows))
        named = [f.indicator for f in failures]
        assert ("EMA_50" in out.columns) is has_slow, (rows, sorted(out.columns))
        assert ("EMA_50" in named) is (not has_slow), (rows, named)
        assert "EMA_20" in out.columns and "EMA_20" not in named, (rows, named)
        assert ("EMA50_Slope" in out.columns) is has_slow, (rows, sorted(out.columns))


def test_the_failure_says_how_many_candles_there_were():
    _skip_without_pandas_ta()
    from indicators.indicators import add_technical_indicators

    _, failures = add_technical_indicators(_closes(39))
    slow = [f for f in failures if f.indicator == "EMA_50"]
    assert len(slow) == 1, failures
    assert "39" in slow[0].reason and "50" in slow[0].reason, slow[0].reason


# --- the engine path: the daily frame -------------------------------------------

def test_the_control_a_daily_frame_of_75_candles_trades_and_records_nothing_unread():
    _skip_without_pandas_ta()
    decision = _decision(entry2._trade_set())
    assert decision["degradation"]["degraded"] is False, decision["degradation"]
    assert decision["exit"]["action"] == "CONSERVATIVE LONG"
    assert decision["lineage"]["macro_unread"] == []


def test_a_daily_volume_spike_is_recorded_and_refuses_nothing():
    _skip_without_pandas_ta()
    frames = entry2._trade_set()
    _spike(frames["TESTUSDT_1d"])
    decision = _decision(frames)
    assert decision["degradation"]["degraded"] is False, decision["degradation"]
    assert decision["degradation"]["trading_authorized"] is True
    assert decision["exit"]["action"] == "CONSERVATIVE LONG", decision["exit"]["action"]
    unread = decision["lineage"]["macro_unread"]
    assert len(unread) == 1 and unread[0].startswith("macro volume: "), unread
    # the record names what was seen, not the refusal it used to cause
    assert "no trade is authorised" not in unread[0], unread


def test_the_same_spike_in_the_4h_frame_still_refuses():
    _skip_without_pandas_ta()
    frames = entry2._trade_set()
    _spike(frames["TESTUSDT_4h"])
    decision = _decision(frames)
    assert decision["degradation"]["degraded"] is True, decision["degradation"]
    assert decision["degradation"]["trading_authorized"] is False
    # 20 December 2026: on seed 296's series (the trade fixture since entry
    # 9's floor refused seed 32's) the spiked candle is one of the twenty
    # gate 8's median is taken over, and lifts that median over the decision
    # candle's volume, so gate 8 refuses with a WAIT before the degradation
    # is applied; a WAIT names no side, so it stays the label. It was
    # NO-TRADE (DEGRADED INPUT) on seed 32's. Either way no trade.
    assert decision["exit"]["action"] == "WAIT", decision["exit"]["action"]
    assert "no resumption candle yet" in decision["explanation"]["summary"]
    assert any(m.startswith("volume: ")
               for m in decision["degradation"]["missing_inputs"]), (
        decision["degradation"])


def test_a_daily_frame_of_49_candles_has_no_ema50_and_the_run_takes_no_trade():
    _skip_without_pandas_ta()
    frames = entry2._trade_set()
    frames["TESTUSDT_1d"] = frames["TESTUSDT_1d"].tail(49).reset_index(drop=True)
    decision = _decision(frames)
    assert decision["degradation"]["degraded"] is True, decision["degradation"]
    assert decision["degradation"]["trading_authorized"] is False
    assert decision["exit"]["action"] == "NO-TRADE (DEGRADED INPUT)"
    missing = decision["degradation"]["missing_inputs"]
    assert any(m.startswith("macro EMA_50: ") for m in missing), missing
    assert decision["lineage"]["macro_unread"] == [], decision["lineage"]


def test_a_daily_frame_of_50_candles_is_read_and_trades():
    _skip_without_pandas_ta()
    frames = entry2._trade_set()
    frames["TESTUSDT_1d"] = frames["TESTUSDT_1d"].tail(50).reset_index(drop=True)
    decision = _decision(frames)
    assert decision["degradation"]["degraded"] is False, decision["degradation"]
    assert decision["lineage"]["macro_unread"] == []


# --- the engine path: the other two frames, short ---------------------------------

def test_a_4h_frame_of_49_candles_has_no_ema50_and_the_run_is_degraded():
    _skip_without_pandas_ta()
    frames = entry2._trade_set()
    frames["TESTUSDT_4h"] = frames["TESTUSDT_4h"].tail(49).reset_index(drop=True)
    decision = _decision(frames)
    assert decision["degradation"]["degraded"] is True, decision["degradation"]
    assert decision["degradation"]["trading_authorized"] is False
    missing = decision["degradation"]["missing_inputs"]
    assert any(m.startswith("EMA_50: ") for m in missing), missing
    assert decision["lineage"]["macro_unread"] == []


def test_a_btc_frame_of_49_candles_costs_btcs_section_and_nothing_else():
    _skip_without_pandas_ta()
    frames = entry2._trade_set()
    frames["BTCUSDT_4h"] = frames["BTCUSDT_4h"].tail(49).reset_index(drop=True)
    decision = _decision(frames)
    assert decision["btc_context"]["available"] is False, decision["btc_context"]
    assert decision["degradation"]["degraded"] is False, decision["degradation"]
    assert decision["exit"]["action"] == "CONSERVATIVE LONG", decision["exit"]["action"]
