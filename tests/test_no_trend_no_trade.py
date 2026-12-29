"""
Fix 2 -- no trend, no trade.

Round 8's triage, point 4 (docs/PHASE7_DECISIONS.md, "Ruling, 5 October 2026
-- round 8 triaged ..."; the review's B3), ruled by Viktor on the night of 4 to
5 October by agreeing to Claude's suggestion. It implements point 9 of the
ruling of 28 September, "trends only, for now".

WHAT CHANGED

The confirmation gate (models/entry_model.py, signal_blockers) blocked both
sides on the exhaustion flag, which in practice asked whether the last candle
was wider than the one before it in a low-ADX market. The flag leaves the
gate. In its place, ADX under MIN_TREND_ADX (20) blocks both sides and says
so; an ADX with no valid reading blocks both sides too, failing safe -- the
part the ruling left to the patch. The flag itself is still computed and
still read by trend health's reversal reading, the trend-regime label, Exit
Watch and the record; only the gate stops reading it.

WHAT THESE TESTS HOLD

1. The threshold is 20, and it is in the run-hash payload.
2. 20.0 confirms and anything under it blocks, on both sides.
3. The printed ADX is rounded down, so a value just under 20 never prints as
   "20.0, under the 20".
4. An ADX with no valid reading -- None, NaN, an infinity, a bool, a string,
   a value outside 0-100 -- blocks both sides with its own reason; numpy's
   number types are valid readings.
5. A call in the shape before fix 2 is refused rather than misbound, and adx
   has no default.
6. engine_core hands the gate trend health's ADX and not the flag (read from
   the parse tree, so this runs without pandas_ta).
7. Through DecisionModel.evaluate(): a low ADX refuses a trade the ladder
   chose, with the reason in the reasoning and the summary; a confirmed trade
   says ADX is 20 or more; on a degraded run an unreadable ADX makes the label
   NO-TRADE (SIGNAL UNCONFIRMED), where it was NO-TRADE (DEGRADED INPUT).
8. On the engine path (pandas_ta), with the pinned fixture: the control run
   confirms its long; the same run with trend health's ADX set to 15 refuses
   it and records the ADX reason on both sides; and with ADX's computation
   broken, both sides record the no-reading reason.

All fixture-free, so run_tests.py runs them too.
"""

# Entries 9 and 4, 20 December 2026: every run the decision model reads now
# carries Target 1's distance after fees (risk.t1_net_pct) and whether the
# HVN lies in the way (entry.hvn_before_t1), and a reading that is absent
# refuses the side. The inputs below give both, set to pass -- 4.0%, over
# the floor of 3%, and a clear way -- so the gates these tests are about
# are still the ones that decide.

import ast
import math
import os

import numpy as np
import pytest

from conftest import REPO_ROOT
from core.decision_log import FINGERPRINTED_MODULES, module_snapshot
from models.decision_model import DecisionModel
from models.entry_model import (MIN_TREND_ADX, generate_entry_signals,
                                signal_blockers)

PINNED_DIR = os.path.join(REPO_ROOT, "tests", "fixtures", "pinned")
UNREACHABLE = "http://127.0.0.1:9"

UNCONFIRMED = "NO-TRADE (SIGNAL UNCONFIRMED)"
LOW = ("under the 20 the engine requires to treat the market as trending")
NO_READING = ("ADX has no valid reading on this run, so the market cannot be "
              "shown to be trending")
SIDES = ("LONG", "SHORT")


# The redesign's stage 3, 15 November 2026: the signal also reads the daily
# trend (gate 6) and the candle's turnover (gate 7), and the trigger (gate 8)
# follows it. Every test here gives a NEUTRAL daily trend, a turnover over
# the floor and a trigger that holds, so ADX is still the one thing each
# moves. Those gates' own cases are in tests/test_gates_6_to_8.py.
PASSES = {"macro_bias": "NEUTRAL", "floor_turnover": 50_000.0}
TRIGGERED = {"trigger": True, "trigger_volume": 2.0, "trigger_volume_median": 1.0}


def _blockers(side, adx):
    return signal_blockers(side, False, "NONE", adx=adx, **PASSES)


def _signals(adx):
    return generate_entry_signals(price_rsi_disagreement=False,
                                  disagreement_direction="NONE", adx=adx,
                                  **PASSES)


def _evaluate(signals, degradation=None):
    """
    An AGGRESSIVE LONG when every gate passes; the signal gate decides the
    rest.

    Stage 4, 15 November 2026: the tier is gate 9's, and AGGRESSIVE reads
    entry.close_inside_band rather than the STATUS word "ACTIVE ENTRY ZONE"
    this record carried (Viktor's ruling of 7 November). The quality of 80
    is over the upper tiers' line of 70.
    """
    entry = {"score": 80.0, "hvn_before_t1": False, "close_inside_band": True,
             "entry_status": "INSIDE THE BAND", **TRIGGERED,
             **signals}
    return DecisionModel().evaluate(
        # The redesign's stage 5, 15 November 2026: `trend` was the second
        # positional parameter and is gone -- _compute_trade_quality was
        # its last reader in the decision model. The `score` this bias
        # dict carried and the `validation_state` in the risk dict are
        # gone with it: neither is a field the engine writes now.
        bias={"raw": "BULLISH"},
        entry=entry,
        risk={"risk_valid": True, "risk_reason": "OK",
              "t1_net_pct": 4.0, "risk_regime": "NORMAL RISK",
              "targets": [1.1, 1.2, 1.3]},
        degradation=degradation,
    )


# ============================================================
# 1. The threshold
# ============================================================

def test_the_threshold_is_20_and_in_the_run_hash():
    assert MIN_TREND_ADX == 20.0
    assert "MIN_TREND_ADX" in FINGERPRINTED_MODULES["models.entry_model"], (
        "the gate's threshold decides which runs may trade and must be in "
        "the run-hash payload")
    assert module_snapshot()["models.entry_model"]["MIN_TREND_ADX"] == 20.0


# ============================================================
# 2. The boundary
# ============================================================

def test_20_confirms_and_anything_under_it_blocks_both_sides():
    for side in SIDES:
        assert _blockers(side, 20.0) == [], side
        assert _blockers(side, 55.0) == [], side
        for low in (19.999, 15.0, 0.0):
            got = _blockers(side, low)
            assert len(got) == 1 and got[0].startswith("ADX is ") and LOW in got[0], (
                side, low, got)


def test_low_adx_is_recorded_against_both_sides_and_alone():
    """
    ADX has no side. Until 28 December 2026 the side that the structure
    regime contradicted carried that reason first.
    """
    out = _signals(15.0)
    for side in ("long", "short"):
        assert out[f"{side}_signal"] is False, out
        assert out[f"{side}_signal_blockers"] == [f"ADX is 15.0, {LOW}"], out


# ============================================================
# 3. The printed value
# ============================================================

def test_the_printed_adx_never_reads_as_the_threshold():
    """
    19.96 rounded to one decimal is 20.0, and "ADX is 20.0, under the 20" is
    a sentence that contradicts itself. The value is rounded down instead.
    """
    for value, shown in ((19.96, "19.9"), (19.95, "19.9"), (19.9999999, "19.9"),
                         (18.43, "18.4"), (18.4, "18.4"), (0.0, "0.0")):
        got = _blockers("LONG", value)
        assert got == [f"ADX is {shown}, {LOW}"], (value, got)


# ============================================================
# 4. No valid reading
# ============================================================

def test_an_adx_with_no_valid_reading_blocks_both_sides():
    for bad in (None, float("nan"), float("inf"), float("-inf"), True, False,
                "25", -0.5, 100.5):
        for side in SIDES:
            assert _blockers(side, bad) == [NO_READING], (side, bad)


def test_numpy_numbers_are_valid_readings():
    """The control for the test above: a refusal of every type is not a rule."""
    for good in (np.float64(30.0), np.float32(30.0), np.int64(30), 30, 100.0):
        for side in SIDES:
            assert _blockers(side, good) == [], (side, good)


# ============================================================
# 5. The old call shape
# ============================================================

def test_a_call_in_the_shape_before_fix_2_is_refused():
    # Before fix 2 the flag was the third positional argument of five.
    with pytest.raises(TypeError):
        signal_blockers("LONG", "BULLISH TREND", False, False, "NONE", adx=30.0, **PASSES)
    with pytest.raises(TypeError):
        generate_entry_signals(trend_exhaustion=False,
                               price_rsi_disagreement=False,
                               disagreement_direction="NONE", adx=30.0, **PASSES)
    # And adx has no default: forgetting it is an error, not a reading.
    # (Gates 6 and 7's inputs are given, so each TypeError here is ADX's.)
    with pytest.raises(TypeError):
        signal_blockers("LONG", False, "NONE", **PASSES)
    with pytest.raises(TypeError):
        generate_entry_signals(price_rsi_disagreement=False,
                               disagreement_direction="NONE", **PASSES)
    # The control: with adx given too, the same calls are accepted.
    signal_blockers("LONG", False, "NONE", adx=30.0, **PASSES)
    generate_entry_signals(price_rsi_disagreement=False,
                           disagreement_direction="NONE", adx=30.0, **PASSES)


def test_a_call_in_the_shape_with_the_structure_regime_is_refused():
    """The shape until 28 December 2026: a regime is never read as another input."""
    for regime in ("BULLISH TREND", "BEARISH TREND"):
        with pytest.raises(TypeError):
            signal_blockers("LONG", regime, False, "NONE", adx=30.0, **PASSES)
        with pytest.raises(TypeError):
            generate_entry_signals(structure_regime=regime,
                                   price_rsi_disagreement=False,
                                   disagreement_direction="NONE", adx=30.0, **PASSES)


# ============================================================
# 6. engine_core's call
# ============================================================

def test_engine_core_hands_the_gate_adx_and_not_the_flag():
    path = os.path.join(REPO_ROOT, "core", "engine_core.py")
    with open(path, "rb") as fh:
        tree = ast.parse(fh.read().decode("utf-8"))
    calls = [node for node in ast.walk(tree)
             if isinstance(node, ast.Call)
             and isinstance(node.func, ast.Name)
             and node.func.id == "generate_entry_signals"]
    assert len(calls) == 1, f"expected one call to generate_entry_signals, found {len(calls)}"
    call = calls[0]
    assert not call.args, "the call passes arguments by position"
    keywords = {kw.arg: kw.value for kw in call.keywords}
    assert "trend_exhaustion" not in keywords, sorted(keywords)
    adx = keywords.get("adx")
    assert (isinstance(adx, ast.Subscript)
            and isinstance(adx.value, ast.Name) and adx.value.id == "trend"
            and isinstance(adx.slice, ast.Constant) and adx.slice.value == "adx"), (
        "the gate's adx is not trend health's own reading, trend[\"adx\"]")
    strings = {n.value for n in ast.walk(call) if isinstance(n, ast.Constant)}
    assert "trend_exhaustion" not in strings, (
        "the exhaustion flag reaches the confirmation gate again; since fix 2 "
        "ADX does instead")


# ============================================================
# 7. Through the decision model
# ============================================================

def test_a_low_adx_refuses_a_trade_the_ladder_chose_and_says_why():
    out = _evaluate(_signals(15.0))
    assert out["final_action"] == UNCONFIRMED, out["explanation"]
    # Stage 4: the refusal names no tier -- the tier is derived at gate 9,
    # after this gate.
    reason = ("No earlier gate refused the long, but the bullish bias lacks "
              f"confirmation (ADX is 15.0, {LOW}), so no trade is taken.")
    assert reason in out["explanation"]["reasons"]
    assert out["explanation"]["summary"] == f"{UNCONFIRMED} — {reason}"


def test_a_confirmed_trade_says_adx_is_20_or_more():
    out = _evaluate(_signals(30.0))
    assert out["final_action"] == "AGGRESSIVE LONG", out["explanation"]
    # B4's labels, 14 October 2026: "no momentum divergence" became what
    # is compared.
    assert ("Confirmation holds for the long: ADX is 20 or more, and no "
            "price/RSI disagreement over four candles points against it."
            ) in out["explanation"]["reasons"]
    assert not any("exhausted" in r for r in out["explanation"]["reasons"])


def test_an_unreadable_adx_on_a_degraded_run_takes_the_signal_label():
    """
    Predicted in the commit: such a run is degraded, and the gate runs before
    the degradation override, so the label is the gate's, with the
    degradation notes appended. Before fix 2 the gate confirmed it and the
    label was NO-TRADE (DEGRADED INPUT).
    """
    out = _evaluate(_signals(None), degradation=["ADX (column absent)"])
    assert out["final_action"] == UNCONFIRMED, out["explanation"]
    reasons = out["explanation"]["reasons"]
    assert any(NO_READING in r for r in reasons), reasons
    assert any(r.startswith("This run is DEGRADED: ADX (column absent)")
               for r in reasons), reasons


# ============================================================
# 8. The engine path
# ============================================================

def _run_pinned():
    from data.data_fetcher import DataFetcher, data_fetcher
    from models.signal_router import SignalRouter

    original = data_fetcher.base_url
    try:
        data_fetcher.base_url = UNREACHABLE
        DataFetcher.set_pinned_source(PINNED_DIR)
        return SignalRouter().route(symbol="AEROUSDT", timeframe="4h")
    finally:
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original


def _run_pinned_with_trend_adx(value):
    """
    The pinned run, with the ADX in the pair's own trend-health result set to
    `value`. Only the first call is changed, which is the pair's, and since
    entry 47 (16 December 2026) the only one: engine_core called
    compute_trend_readings for BTC second until then. Restored in a finally.
    """
    import core.engine_core as ec

    real = ec.compute_trend_readings
    calls = {"n": 0}

    def first_call_patched(*a, **k):
        calls["n"] += 1
        out = real(*a, **k)
        if calls["n"] == 1:
            out = dict(out, adx=value)
        return out

    try:
        ec.compute_trend_readings = first_call_patched
        return _run_pinned()
    finally:
        ec.compute_trend_readings = real


def _run_pinned_with_adx_broken():
    import indicators.indicators as ind

    def explode(*a, **k):
        raise RuntimeError("simulated adx failure")

    original = ind.ta.adx
    try:
        ind.ta.adx = explode
        return _run_pinned()
    finally:
        ind.ta.adx = original


def test_on_the_engine_path_a_low_adx_refuses_the_pinned_long():
    pytest.importorskip("pandas_ta")

    control = _run_pinned()
    adx = float(control["lineage"]["indicators_at_decision_bar"]["ADX"])
    assert adx >= MIN_TREND_ADX, (
        f"the pinned fixture's ADX is {adx}; the control needs a trending one")
    assert control["entry"]["long_signal"] is True, control["entry"]
    # Until the redesign's stage 3 the control was a CONSERVATIVE LONG. The
    # pinned decision candle is not a resumption candle, so gate 8 now makes
    # it a WAIT -- after the signal confirmed the long, which is what this
    # control is for: the low ADX below is refused by the signal, the gate
    # before the trigger, and takes the signal's label, not the WAIT.
    # 20 December 2026 (entry 9): the floor under Target 1 comes after the
    # signal and before gate 8, and the pinned plan's Target 1 nets 1.48%
    # after the fee, so the control is that floor's refusal now, one gate
    # earlier than the WAIT -- still after the signal confirmed the long,
    # which is what the control is for.
    assert control["exit"]["action"] == "NO-TRADE (TARGET TOO CLOSE)", (
        control["exit"]["action"])
    assert any(r.startswith("Confirmation holds for the long")
               for r in control["explanation"]["reasons"]), control["explanation"]
    assert "under the floor of 3%" in control["explanation"]["summary"], (
        control["explanation"])

    low = _run_pinned_with_trend_adx(15.0)
    for side in ("long", "short"):
        assert f"ADX is 15.0, {LOW}" in low["entry"][f"{side}_signal_blockers"], (
            side, low["entry"])
    assert low["exit"]["action"] == UNCONFIRMED, low["exit"]["action"]
    assert any(f"ADX is 15.0, {LOW}" in r
               for r in low["explanation"]["reasons"]), low["explanation"]


def test_on_the_engine_path_an_unreadable_adx_blocks_both_sides():
    pytest.importorskip("pandas_ta")

    decision = _run_pinned_with_adx_broken()
    assert decision["degradation"]["degraded"] is True, decision["degradation"]
    for side in ("long", "short"):
        assert NO_READING in decision["entry"][f"{side}_signal_blockers"], (
            side, decision["entry"])
    action = decision["exit"]["action"]
    assert not any(s in action for s in ("LONG", "SHORT")), action
