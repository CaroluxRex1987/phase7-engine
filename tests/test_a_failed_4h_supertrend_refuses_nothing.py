"""
Entry 71 -- DECISIONS, "Ruling, 18 December 2026 -- entry 71: the 4h
SuperTrend's refusal is fixed in the next patch that moves code_hash ...".

THE 4H SUPERTREND IS READ BY EXIT WATCH ALONE: its flip check, and the state
the next run compares against. Nothing that decides reads it. So when it
fails, the run records the failure in `lineage.struct_unread`, with the
failure's own sentence, and the run's degradation is not touched -- entry
67's shape for the daily frame (`lineage.macro_unread`). Until this patch a
run whose 4h SuperTrend failed alone was NO-TRADE (DEGRADED INPUT).

The failure is forced by making pandas_ta's supertrend raise, which reaches
every frame the indicator pass sees: the daily frame records its own in
macro_unread (entries 61 and 67), and BTC's section names its own.

No fixtures and no pytest import outside the skip: run_tests.py calls each
test with no arguments (entry 35).
"""

import os
import sys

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


def _decision(frames, supertrend_fails):
    import indicators.indicators as indicators_module

    original = indicators_module.ta.supertrend

    def raising(*args, **kwargs):
        raise RuntimeError("forced by the test")

    try:
        if supertrend_fails:
            indicators_module.ta.supertrend = raising
        decision = entry2._route(frames)
    finally:
        indicators_module.ta.supertrend = original
    assert not decision.get("error"), decision.get("error")
    return decision


def test_the_control_records_nothing_unread_on_the_4h_frame():
    _skip_without_pandas_ta()
    decision = _decision(entry2._trade_set(), supertrend_fails=False)
    assert decision["lineage"]["struct_unread"] == []
    assert decision["degradation"]["degraded"] is False, decision["degradation"]


def test_a_failed_supertrend_is_recorded_and_the_trade_stands():
    _skip_without_pandas_ta()
    control = _decision(entry2._trade_set(), supertrend_fails=False)
    decision = _decision(entry2._trade_set(), supertrend_fails=True)

    assert decision["degradation"]["degraded"] is False, decision["degradation"]
    assert decision["degradation"]["trading_authorized"] is True
    assert decision["exit"]["action"] == control["exit"]["action"], (
        decision["exit"]["action"], control["exit"]["action"])
    assert "LONG" in decision["exit"]["action"]
    assert not decision["exit"]["action"].startswith("NO-TRADE")

    unread = decision["lineage"]["struct_unread"]
    assert len(unread) == 1 and unread[0].startswith("SuperTrend: "), unread
    # the failure's own consequence is kept: it is still true of it
    assert "Exit Watch cannot detect a SuperTrend flip" in unread[0], unread
    assert not any(m.startswith("SuperTrend")
                   for m in decision["degradation"]["missing_inputs"])
    # the daily frame's own failure goes where entries 61 and 67 put it
    assert any(m.startswith("macro SuperTrend: ")
               for m in decision["lineage"]["macro_unread"]), (
        decision["lineage"]["macro_unread"])


def test_its_direction_is_absent_so_exit_watch_compares_nothing():
    _skip_without_pandas_ta()
    decision = _decision(entry2._trade_set(), supertrend_fails=True)
    assert "ST_Direction" not in decision["lineage"]["indicators_at_decision_bar"] or (
        decision["lineage"]["indicators_at_decision_bar"]["ST_Direction"] is None)
    assert not any("SuperTrend flipped" in flag for flag in decision["exit_watch"])


def test_the_names_routed_are_the_two_the_indicator_pass_gives():
    _skip_without_pandas_ta()   # core.engine_core imports pandas_ta
    from core.engine_core import STRUCT_SUPERTREND_COLUMNS
    assert STRUCT_SUPERTREND_COLUMNS == ("SuperTrend", "ST_Direction")
