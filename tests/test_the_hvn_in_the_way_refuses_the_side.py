"""
Entry 4 -- DECISIONS, "Decision, 19 December 2026 -- entries 4 and 6: a side
is refused when the HVN lies between the close and T1 ..." (Claude's, under
Viktor's delegation of 23:01 on 18 December, his to reverse).

A SIDE IS REFUSED WHEN THE HVN LIES ON ITS WAY FROM THE CLOSE TO TARGET 1:
above the close and at or below T1 for a LONG, below the close and at or
above T1 for a SHORT. models/entry_model.py's hvn_before_t1 reads it;
engine_core records it in entry.hvn_before_t1; models/decision_model.py's
HVN gate refuses with NO-TRADE (HVN IN THE WAY), after the floor under
Target 1 and before gate 8.

No fixtures and no pytest import: run_tests.py calls each test with no
arguments (entry 35).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.entry_model import hvn_before_t1
from models.decision_model import DecisionModel

IN_THE_WAY = "NO-TRADE (HVN IN THE WAY)"
TOO_CLOSE = "NO-TRADE (TARGET TOO CLOSE)"


# --- the reading ----------------------------------------------------------------

def test_a_long_is_blocked_by_a_node_above_the_close_up_to_and_at_t1():
    assert hvn_before_t1("LONG", 100.0, 104.0, 102.0) is True
    assert hvn_before_t1("LONG", 100.0, 104.0, 104.0) is True


def test_a_long_is_not_blocked_by_a_node_at_the_close_below_it_or_past_t1():
    assert hvn_before_t1("LONG", 100.0, 104.0, 100.0) is False
    assert hvn_before_t1("LONG", 100.0, 104.0, 99.0) is False
    assert hvn_before_t1("LONG", 100.0, 104.0, 104.5) is False


def test_a_short_is_the_mirror():
    assert hvn_before_t1("SHORT", 100.0, 96.0, 98.0) is True
    assert hvn_before_t1("SHORT", 100.0, 96.0, 96.0) is True
    assert hvn_before_t1("SHORT", 100.0, 96.0, 100.0) is False
    assert hvn_before_t1("SHORT", 100.0, 96.0, 101.0) is False
    assert hvn_before_t1("SHORT", 100.0, 96.0, 95.5) is False


def test_there_is_nothing_to_read_without_a_side_or_three_prices():
    for args in (("NEUTRAL", 100.0, 104.0, 102.0), (None, 100.0, 104.0, 102.0),
                 ("LONG", 100.0, 104.0, float("nan")), ("LONG", 100.0, 104.0, None),
                 ("LONG", float("inf"), 104.0, 102.0), ("LONG", 100.0, 104.0, 0.0),
                 ("LONG", 100.0, True, 102.0), ("LONG", "100", 104.0, 102.0)):
        assert hvn_before_t1(*args) is None, args


# --- the gate -------------------------------------------------------------------

def _gate(action, flag):
    reasons = []
    out = DecisionModel()._apply_hvn_gate(action, {"hvn_before_t1": flag}, reasons)
    return out, reasons


def test_a_node_in_the_way_refuses_the_side():
    out, reasons = _gate("AGGRESSIVE LONG", True)
    assert out == IN_THE_WAY, out
    assert "lies between the close and Target 1" in reasons[0], reasons


def test_a_clear_way_passes_and_says_so():
    out, reasons = _gate("SHORT", False)
    assert out == "SHORT", out
    assert "does not lie between" in reasons[0], reasons


def test_an_answer_not_measured_is_refused_in_its_own_words():
    for flag in (None, 1, "False"):
        out, reasons = _gate("LONG", flag)
        assert out == IN_THE_WAY, (flag, out)
        assert "was not measured" in reasons[0], (flag, reasons)


def test_an_action_naming_no_side_is_left_alone():
    out, reasons = _gate("WAIT", True)
    assert out == "WAIT" and reasons == [], (out, reasons)


# --- the ladder: the floor first --------------------------------------------------

def _evaluate(net, flag):
    """A run every earlier gate passes, through evaluate()."""
    bias = {"raw": "BULLISH", "detailed": "BULLISH", "regime": "TRENDING",
            "volatility": "MEDIUM VOLATILITY"}
    entry = {"long_signal": True, "short_signal": False,
             "long_signal_blockers": [], "short_signal_blockers": ["x"],
             "long_signal_refusal": None, "short_signal_refusal": None,
             "trigger": True, "trigger_volume": 2.0, "trigger_volume_median": 1.0,
             "score": 80.0, "close_inside_band": True, "hvn_before_t1": flag}
    risk = {"atr_stop": 95.0, "targets": (104.0, 108.0, 112.0),
            "risk_valid": True, "risk_reason": "ok", "risk_regime": "NORMAL RISK",
            "t1_net_pct": net}
    return DecisionModel().evaluate(bias, entry, risk)["final_action"]


def test_when_both_refuse_the_floor_is_the_label():
    assert _evaluate(2.0, True) == TOO_CLOSE


def test_when_only_the_node_refuses_it_is_the_label():
    assert _evaluate(3.9, True) == IN_THE_WAY


def test_when_neither_refuses_the_run_reaches_its_tier():
    action = _evaluate(3.9, False)
    assert "LONG" in action, action
