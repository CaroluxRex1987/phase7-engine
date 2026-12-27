"""
Entry 9 -- DECISIONS, "Ruling, 18 December 2026 -- entry 9: T1 nets at least
3% after fees, on both sides ...", with OKX Europe's fee, 0.20% a fill and
0.40% the round trip, since 27 December 2026 (the rulings of 26 December). From
20 December until then it was MEXC's, 0.10%.

NO TRADE IS ISSUED WHOSE TARGET 1 NETS UNDER 3% AFTER THE ROUND TRIP FEE, on
either side. models/risk_model.py's t1_net_percent reads the distance for
the side the run takes, less the fee; engine_core records it in
risk.t1_net_pct; models/decision_model.py's floor gate refuses under the
floor, after gate 7 and before gate 8, with NO-TRADE (TARGET TOO CLOSE).

No fixtures and no pytest import outside the skips: run_tests.py calls each
test with no arguments (entry 35).
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

from models import risk_model
from models.decision_model import DecisionModel

TOO_CLOSE = "NO-TRADE (TARGET TOO CLOSE)"


def _skip_without_pandas_ta():
    try:
        import pandas_ta  # noqa: F401
    except ImportError:
        import pytest
        pytest.skip("pandas_ta not installed")


# --- the numbers --------------------------------------------------------------

def test_the_floor_and_the_fee_are_the_ruled_numbers():
    assert risk_model.T1_NET_FLOOR_PCT == 3.0
    assert risk_model.ROUND_TRIP_FEE_PCT == 0.40


def test_both_are_in_the_run_hash_payload():
    from core.decision_log import FINGERPRINTED_MODULES
    names = FINGERPRINTED_MODULES["models.risk_model"]
    assert "T1_NET_FLOOR_PCT" in names and "ROUND_TRIP_FEE_PCT" in names, names


# --- the distance --------------------------------------------------------------

def test_a_long_reads_the_target_above_the_price_less_the_fee():
    net = risk_model.t1_net_percent("LONG", 100.0, 104.0)
    assert math.isclose(net, 4.0 - 0.40), net


def test_a_short_reads_the_target_below_the_price_less_the_same_fee():
    net = risk_model.t1_net_percent("SHORT", 100.0, 96.0)
    assert math.isclose(net, 4.0 - 0.40), net


def test_a_target_on_the_wrong_side_reads_negative():
    assert risk_model.t1_net_percent("LONG", 100.0, 99.0) < 0.0
    assert risk_model.t1_net_percent("SHORT", 100.0, 101.0) < 0.0


def test_there_is_nothing_to_read_without_a_side_or_a_number():
    for side, price, target in (
            ("NEUTRAL", 100.0, 104.0), (None, 100.0, 104.0),
            ("LONG", float("nan"), 104.0), ("LONG", 100.0, float("inf")),
            ("LONG", 0.0, 104.0), ("LONG", -1.0, 104.0),
            ("LONG", True, 104.0), ("LONG", 100.0, False),
            ("LONG", None, 104.0), ("LONG", "100", 104.0)):
        assert risk_model.t1_net_percent(side, price, target) is None, (
            side, price, target)


# --- the gate -------------------------------------------------------------------

def _gate(action, net):
    reasons = []
    out = DecisionModel()._apply_target_floor_gate(action, {"t1_net_pct": net}, reasons)
    return out, reasons


def test_under_the_floor_the_side_is_refused_with_the_distance_printed():
    out, reasons = _gate("LONG", 2.95)
    assert out == TOO_CLOSE, out
    assert len(reasons) == 1 and "under the floor of 3%" in reasons[0], reasons
    # entry 58's rule: 2.95 against 3 prints under it, not as "3"
    assert "nets 2.9" in reasons[0], reasons


def test_at_the_floor_exactly_the_side_passes():
    out, reasons = _gate("SHORT", 3.0)
    assert out == "SHORT", out
    assert len(reasons) == 1 and "at or over the floor" in reasons[0], reasons


def test_a_distance_not_measured_is_refused_in_its_own_words():
    for net in (None, float("nan"), True, "3.5"):
        out, reasons = _gate("CONSERVATIVE LONG", net)
        assert out == TOO_CLOSE, (net, out)
        assert "was not measured" in reasons[0], (net, reasons)


def test_an_action_naming_no_side_is_left_alone():
    for action in ("WAIT", "NO-TRADE (THIN MARKET)", "NO-TRADE (RISK TOO HIGH)"):
        out, reasons = _gate(action, 0.5)
        assert out == action and reasons == [], (action, out, reasons)


# --- the engine path ----------------------------------------------------------------

def test_the_first_pinned_decision_is_refused_by_the_floor():
    """
    Its last candle passed gates 1 to 7 and was a WAIT at gate 8 until
    20 December 2026; its Target 1 lies 1.58% above the close, 1.18% net, so the
    floor refuses it first.
    """
    _skip_without_pandas_ta()
    import test_golden_path as golden
    decision = golden._run()
    assert decision["exit"]["action"] == TOO_CLOSE, decision["exit"]["action"]
    net = decision["risk"]["t1_net_pct"]
    assert 1.1 < net < 1.2, net
    assert decision["risk"]["t1_net_floor_pct"] == 3.0
    assert decision["risk"]["round_trip_fee_pct"] == 0.40


def test_the_second_pinned_decision_clears_the_floor():
    _skip_without_pandas_ta()
    import test_golden_path as golden
    decision = golden._run(base_name=golden.TRADE_4H)
    assert decision["risk"]["t1_net_pct"] >= 3.0, decision["risk"]["t1_net_pct"]
    assert any("at or over the floor of 3%" in r
               for r in decision["explanation"]["reasons"]), (
        decision["explanation"]["reasons"])
