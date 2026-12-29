"""
Work order F, 21 September 2026 -- the entry signals CONFIRM the side the
decision ladder chooses.

Finding 11 of the 21 September pre-backtest review: long_signal and
short_signal were computed every run, recorded in the decision object, the
log and the simulated order, and read by nothing that decides. Viktor ruled
that they confirm (option 2 of three), wrote the conditions first, and
delegated the remaining adjustments. The rule is documented above
generate_entry_signals in models/entry_model.py; the gate is
DecisionModel._apply_signal_gate.

Fix 2, 5 October 2026: the exhaustion flag left the gate and ADX under 20
blocks both sides in its place (round 8's triage, point 4). The helpers below
pass a trending ADX of 30 unless a test sets it; the fix's own cases are in
tests/test_no_trend_no_trade.py.

The redesign's stage 3, 15 November 2026: gates 6 and 7 join the signal --
no LONG under a bearish daily trend (Viktor's ruling of 25 October, point 3)
and the liquidity floor (his ruling of 31 October) -- and gate 8, the
trigger, follows it. The helpers below pass a NEUTRAL daily trend, a turnover
over the floor and a trigger that holds unless a test sets them, so each
test here still moves only what it names; the three gates' own cases are in
tests/test_gates_6_to_8.py. test_an_opposing_macro_does_not_block_a_confirmed_trade
held work order G's removal of macro from the signal and is turned round
(the draft's section 14, one of its two X): it is now
test_an_opposing_macro_blocks_a_long_and_not_a_short.

28 December 2026: the structure gate is out (DECISIONS, "Ruling, 28 December
2026 -- the structure gate is taken out ..."), so ADX under 20 is what refuses
a side in the tests here that need one refused. That the regime itself moves
nothing is held on whole runs by
tests/test_a_reading_no_gate_uses_refuses_nothing.py.

Every test here is fixture-free on purpose: run_tests.py calls each test_*
function with no arguments, and a test with a fixture would not run there.

The entry records in the decision tests are built by the engine's own
generate_entry_signals, not written by hand, so the two modules are tested
together: a record shape one produces and the other misreads would fail here.
"""

# Entries 9 and 4, 20 December 2026: every run the decision model reads now
# carries Target 1's distance after fees (risk.t1_net_pct) and whether the
# HVN lies in the way (entry.hvn_before_t1), and a reading that is absent
# refuses the side. The inputs below give both, set to pass -- 4.0%, over
# the floor of 3%, and a clear way -- so the gates these tests are about
# are still the ones that decide.

import inspect
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.decision_model import DecisionModel
from models.entry_model import generate_entry_signals, signal_blockers

UNCONFIRMED = "NO-TRADE (SIGNAL UNCONFIRMED)"


# Gates 6 and 7 passing, for the direct calls below that test gates 3 to 5.
PASSES = {"macro_bias": "NEUTRAL", "floor_turnover": 50_000.0}

# Gate 8 passing: a resumption candle with volume over its median.
TRIGGERED = {"trigger": True, "trigger_volume": 2.0, "trigger_volume_median": 1.0}


LOW_ADX = ("ADX is 15.0, under the 20 the engine requires to treat the market "
           "as trending")


def _signals(adx=30.0, disagreement=False, disagreement_direction="NONE",
             macro="NEUTRAL", floor_turnover=50_000.0):
    return generate_entry_signals(
        price_rsi_disagreement=disagreement,
        disagreement_direction=disagreement_direction,
        adx=adx,
        macro_bias=macro,
        floor_turnover=floor_turnover,
    )


def _evaluate(raw="BULLISH", score=78.0, health=90.0, entry_score=80.0,
              inside=True, risk_valid=True,
              signals=None, degradation=None, trend_divergence=False):
    """
    A full DecisionModel.evaluate() -- the ladder AND the gates after it.
    `trend_divergence` set the trend block's own flag, so that a divergence
    test showed the same fact to the ladder and to the gate, as the engine
    did. Since the redesign's stage 5 evaluate() takes no trend block, and
    nothing here reads it.

    Stage 4, 15 November 2026: the `status` parameter was the STATUS word,
    "ACTIVE ENTRY ZONE", which is how the AGGRESSIVE tier used to be
    reached. AGGRESSIVE reads entry.close_inside_band now (Viktor's ruling
    of 7 November), so the parameter is the field, and the word beside it is
    the one the field prints as. With entry_score at 80, over the upper
    tiers' line of 70, the default is still an AGGRESSIVE trade.
    """
    entry = {"score": entry_score, "hvn_before_t1": False, "close_inside_band": inside,
             "entry_status": "INSIDE THE BAND" if inside else "ABOVE THE BAND",
             **TRIGGERED}
    if signals is not None:
        entry.update(signals)
    long_plan = raw != "BEARISH"
    return DecisionModel().evaluate(
        # The redesign's stage 5, 15 November 2026: `trend` was the second
        # positional parameter and is gone -- _compute_trade_quality was
        # its last reader in the decision model. The `score` this bias
        # dict carried and the `validation_state` in the risk dict are
        # gone with it: neither is a field the engine writes now.
        bias={"raw": raw},
        entry=entry,
        risk={"risk_valid": risk_valid,
              "risk_reason": "Stop distance exceeds maximum allowable threshold (15%).",
              "t1_net_pct": 4.0, "risk_regime": "NORMAL RISK",
              "targets": [1.1, 1.2, 1.3] if long_plan else [0.9, 0.8, 0.7]},
        # Work order G, 27 September 2026: evaluate() no longer takes
        # macro_bias; the `macro` parameter this helper had is gone with it.
        degradation=degradation,
    )


# --- the signal itself ----------------------------------------------------

def test_the_signal_no_longer_takes_the_inputs_that_were_ruled_out():
    """
    CONFIRMED (a second bias threshold), trend health (decided nothing) and
    the reversal NUMBER (replaced by its parts) are not inputs any more --
    nor, since fix 2, the exhaustion flag (ADX replaced it), nor, since
    28 December 2026, the structure regime. Re-adding one as a parameter
    fails here, before it can quietly start vetoing trades again.

    Macro was on this list from work order F until the redesign's stage 3:
    it was counted twice then, inside bias_score and in the signal. The
    direction no longer reads it (stage 2), and Viktor's ruling of
    25 October, point 3, makes it a gate on LONG, so it is an input again --
    keyword-only and with no default, like the turnover gate 7 reads, so a
    call that leaves either out is refused.
    """
    for fn in (signal_blockers, generate_entry_signals):
        signature = inspect.signature(fn)
        params = set(signature.parameters)
        for gone in ("detailed_bias", "trend_health",
                     "reversal_strength", "trend_exhaustion"):
            assert gone not in params, (
                f"{fn.__name__} takes {gone} again. Work order F removed it; "
                f"see the comment above generate_entry_signals.")
        assert not any("structure" in name for name in params), (
            f"{fn.__name__} takes a structure reading again: {sorted(params)}. "
            f"See the comment above _signal_refusals.")
        for required in ("macro_bias", "floor_turnover"):
            parameter = signature.parameters[required]
            assert parameter.kind is inspect.Parameter.KEYWORD_ONLY, required
            assert parameter.default is inspect.Parameter.empty, required


def test_a_clean_setup_confirms_both_sides_and_the_direction_alone_picks_one():
    """
    Until 28 December 2026 the structure regime was the one thing here that
    could not suit both sides, so no run confirmed both. Now a run can, and
    neither signal says which side to take.
    """
    out = _signals()
    for side in ("long", "short"):
        assert out[f"{side}_signal"] is True, out
        assert out[f"{side}_signal_blockers"] == [], out
        assert out[f"{side}_signal_refusal"] is None, out
    for raw, action in (("BULLISH", "AGGRESSIVE LONG"), ("BEARISH", "AGGRESSIVE SHORT"),
                        ("NEUTRAL", "WAIT")):
        got = _evaluate(raw=raw, signals=out)
        assert got["final_action"] == action, (raw, got["explanation"])


def test_each_side_signal_is_exactly_an_empty_blocker_list():
    for kwargs in ({}, {"adx": 15.0},
                   {"adx": None}, {"macro": "BEARISH"}, {"floor_turnover": 5.0},
                   {"disagreement": True, "disagreement_direction": "BEARISH"},
                   {"disagreement": True, "disagreement_direction": "BULLISH"}):
        out = _signals(**kwargs)
        for side in ("long", "short"):
            assert out[f"{side}_signal"] == (out[f"{side}_signal_blockers"] == []), kwargs


def test_adx_under_20_blocks_both_sides():
    """Fix 2: no trend, no trade. It replaced the exhaustion flag here."""
    for side in ("LONG", "SHORT"):
        assert signal_blockers(side, False, "NONE", adx=15.0, **PASSES) == [LOW_ADX]


def test_a_divergence_against_the_trade_blocks_it():
    # B4's labels, 14 October 2026: the sentence says what is compared.
    assert signal_blockers("LONG", True, "BEARISH", adx=30.0, **PASSES) == [
        "a bearish price/RSI disagreement over four candles points against "
        "the trade"]
    assert signal_blockers("SHORT", True, "BULLISH", adx=30.0, **PASSES) == [
        "a bullish price/RSI disagreement over four candles points against "
        "the trade"]


def test_a_divergence_pointing_with_the_trade_does_not_block_it():
    """Viktor's rule 2: only a counter-directional reversal is a threat."""
    assert signal_blockers("LONG", True, "BULLISH", adx=30.0, **PASSES) == []
    assert signal_blockers("SHORT", True, "BEARISH", adx=30.0, **PASSES) == []


def test_a_divergence_of_unrecorded_direction_is_not_a_confirmation():
    """It cannot be shown not to point against the trade."""
    for direction in ("NONE", "UNKNOWN", None):
        blockers = signal_blockers("LONG", True, direction, adx=30.0, **PASSES)
        assert len(blockers) == 1 and "cannot be shown" in blockers[0], direction


# --- the gate in DecisionModel.evaluate() -----------------------------------

def test_a_confirmed_long_is_still_taken():
    """The control: a gate that refused everything would pass the rest."""
    out = _evaluate(signals=_signals())
    assert out["final_action"] == "AGGRESSIVE LONG", out["explanation"]
    assert any(r.startswith("Confirmation holds for the long")
               for r in out["explanation"]["reasons"])


def test_a_confirmed_short_is_still_taken():
    out = _evaluate(raw="BEARISH", signals=_signals())
    assert out["final_action"] == "AGGRESSIVE SHORT", out["explanation"]
    assert any(r.startswith("Confirmation holds for the short")
               for r in out["explanation"]["reasons"])


def test_no_sentence_speaks_of_structure_any_more():
    """28 December 2026: what confirms a side is ADX and the price/RSI test."""
    for out, words in ((_evaluate(signals=_signals()), "Confirmation holds for the long: "),
                       (_evaluate(signals=_signals(adx=15.0)), "bias lacks confirmation ("),
                       (_evaluate(risk_valid=False, signals=_signals(adx=15.0)),
                        "bias also lacked confirmation (")):
        reasons = out["explanation"]["reasons"]
        assert any(words in reason for reason in reasons), (words, reasons)
        assert not any("structur" in reason.lower() for reason in reasons), reasons


def test_an_unconfirmed_long_becomes_no_trade_and_says_why():
    out = _evaluate(signals=_signals(adx=15.0))
    assert out["final_action"] == UNCONFIRMED
    # Stage 4: it read "This would have been AGGRESSIVE LONG, but the
    # bullish bias lacked ...". The tier is derived at gate 9, after this
    # gate, so there is no tier here to name.
    reason = (f"No earlier gate refused the long, but the bullish bias lacks "
              f"confirmation ({LOW_ADX}), so no trade is taken.")
    assert reason in out["explanation"]["reasons"]
    assert out["explanation"]["summary"] == f"{UNCONFIRMED} — {reason}", (
        "the summary must name the gate's reason, not the ladder's")


def test_a_counter_divergence_now_blocks_a_conservative_trade():
    """
    Before work order F the CONSERVATIVE branch had no divergence check at
    all. A bearish divergence refuses the tier now, whatever it is.

    Stage 4, 15 November 2026: the CONSERVATIVE case was trend health 60
    with entry quality 40 -- trend health's own 50-to-75 band, with entry
    quality under the upper tiers' line. The tier comes from entry quality
    alone now, so the CONSERVATIVE case is an entry quality between the two
    lines; 40 is under the lower one and would wait at gate 9.
    """
    clean = _evaluate(entry_score=60.0, signals=_signals())
    assert clean["final_action"] == "CONSERVATIVE LONG", clean["explanation"]
    diverged = _evaluate(entry_score=60.0, trend_divergence=True,
                         signals=_signals(disagreement=True, disagreement_direction="BEARISH"))
    assert diverged["final_action"] == UNCONFIRMED


def test_a_counter_divergence_refuses_an_upper_tier_trade_instead_of_demoting_it():
    """
    Predicted consequence, recorded in the commit: the ladder's own
    direction-blind check used to demote this to CONSERVATIVE LONG. There is
    one divergence rule now, and it refuses.
    """
    out = _evaluate(trend_divergence=True,
                    signals=_signals(disagreement=True, disagreement_direction="BEARISH"))
    assert out["final_action"] == UNCONFIRMED


def test_a_divergence_pointing_with_the_trade_no_longer_demotes_it():
    """The other half of the same consequence."""
    out = _evaluate(trend_divergence=True,
                    signals=_signals(disagreement=True, disagreement_direction="BULLISH"))
    assert out["final_action"] == "AGGRESSIVE LONG", out["explanation"]


def test_the_ladder_no_longer_reads_divergence_at_all():
    """
    One rule, in one place. _determine_final_action alone -- no gate --
    returns the same action with and without a divergence flag in the trend.

    Stage 4, 15 November 2026: `trend` is no longer a parameter of that
    function, because nothing in it reads the trend block -- the tier comes
    from entry quality, at gate 9, after this. So the divergence flag the
    old call varied cannot reach it at all, which is this test's property
    held more strongly than it was: the flag is not merely unread, it
    cannot be passed. The action the function returns is the bare side now;
    the tier is gate 9's.
    """
    import inspect as _inspect
    dm = DecisionModel()
    params = _inspect.signature(dm._determine_final_action).parameters
    assert "trend" not in params, (
        f"_determine_final_action takes the trend block again: {list(params)}. "
        f"Divergence, trend health and momentum all live in it, and the "
        f"ladder reads none of them.")
    action = dm._determine_final_action(
        bias={"raw": "BULLISH", "score": 78.0},
        entry={"score": 80.0, "hvn_before_t1": False, "close_inside_band": True,
               "entry_status": "INSIDE THE BAND"},
        risk={"risk_valid": True, "t1_net_pct": 4.0, "risk_regime": "NORMAL RISK",
              "validation_state": "NEUTRAL"},
        reasons=[])
    assert action == "LONG", action


def test_an_opposing_macro_blocks_a_long_and_not_a_short():
    """
    TURNED ROUND at the redesign's stage 3 (the draft's section 14, X). As
    test_an_opposing_macro_does_not_block_a_confirmed_trade this held work
    order G: macro was out of the signal and voted inside bias_score, so a
    bearish daily trend left an AGGRESSIVE LONG standing. Macro no longer
    votes in the direction, and by Viktor's ruling of 25 October, point 3,
    no LONG is taken while the daily trend is bearish. That is the ruling's
    consequence, not a new rule. A SHORT is not gated by macro.

    Through the router, as before, so the exact-action assertion cannot pass
    on the router's error record, which has no "exit".
    """
    from models.signal_router import SignalRouter

    def routed(raw, macro, targets):
        entry = {"score": 80.0, "hvn_before_t1": False, "close_inside_band": True,
                 "entry_status": "INSIDE THE BAND", **TRIGGERED,
                 **_signals(macro=macro)}
        sign = 1 if raw == "BULLISH" else -1
        return SignalRouter(engine_core=object())._build_decision_object(
            symbol="TESTUSDT", timeframe="4h",
            bias={"raw": raw, "score": 78.0 * sign},
            trend={"trend_health": 90.0, "trend_direction_sign": sign,
                   "trend_exhaustion": False, "price_rsi_disagreement": False},
            structure={}, entry=entry,
            risk={"risk_valid": True, "risk_reason": "OK",
                  "t1_net_pct": 4.0, "risk_regime": "NORMAL RISK", "validation_state": "NEUTRAL",
                  "targets": targets},
            exit_data={"current_price": 1.0},
            macro_bias=macro, macro_note="The higher timeframe is neutral.", chart_path="",
            # Entry 33, 5 December 2026: no defaults for these four any
            # more; a clean run says so.
            exit_watch=[], degradation=[], provenance={}, lineage_record={},
        )

    long_against = routed("BULLISH", "BEARISH", [1.1, 1.2, 1.3])
    assert long_against["exit"]["action"] == "NO-TRADE (MACRO AGAINST)", (
        long_against["explanation"])
    assert long_against["macro_bias"] == "BEARISH"
    assert long_against["entry"]["long_signal_refusal"] == "NO-TRADE (MACRO AGAINST)"

    # The controls: the same long under a daily trend that is not bearish,
    # and a short under a bullish one.
    for macro in ("BULLISH", "NEUTRAL"):
        out = routed("BULLISH", macro, [1.1, 1.2, 1.3])
        assert out["exit"]["action"] == "AGGRESSIVE LONG", (macro, out["explanation"])
    short = routed("BEARISH", "BULLISH", [0.9, 0.8, 0.7])
    assert short["exit"]["action"] == "AGGRESSIVE SHORT", short["explanation"]


def test_a_missing_signal_record_fails_safe():
    out = _evaluate(signals=None)
    assert out["final_action"] == UNCONFIRMED
    assert any("was not computed on this run" in r
               for r in out["explanation"]["reasons"])


def test_a_signal_contradicting_its_own_blockers_is_not_a_confirmation():
    bad = _signals()
    bad["long_signal_blockers"] = [LOW_ADX]
    out = _evaluate(signals=bad)
    assert out["final_action"] == UNCONFIRMED
    assert any("contradicts its own blocker list" in r
               for r in out["explanation"]["reasons"])


def test_risk_refusal_keeps_the_label_and_records_the_signal_failure_too():
    """Viktor's priority ruling: risk first, both failures in the log."""
    out = _evaluate(risk_valid=False, signals=_signals(adx=15.0))
    assert out["final_action"] == "NO-TRADE (RISK TOO HIGH)"
    reasons = out["explanation"]["reasons"]
    assert reasons[0].startswith("Risk check failed")
    assert reasons[1] == (
        f"Separately, the bullish bias also lacked confirmation ({LOW_ADX}). "
        f"The risk refusal is the label; this is recorded so the log shows "
        f"both failures.")
    assert out["explanation"]["summary"].startswith(
        "NO-TRADE (RISK TOO HIGH) — Risk check failed")


def test_risk_refusal_with_a_confirmed_signal_adds_nothing():
    out = _evaluate(risk_valid=False, signals=_signals())
    assert not any(r.startswith("Separately")
                   for r in out["explanation"]["reasons"])


def test_a_degraded_run_keeps_the_signal_refusal_as_its_label():
    """
    Degradation only overrides actions naming a side, so an unconfirmed
    trade on a degraded run stays NO-TRADE (SIGNAL UNCONFIRMED), with the
    degradation notes appended rather than replacing the label.
    """
    out = _evaluate(signals=_signals(adx=15.0),
                    degradation=["RSI unavailable"])
    assert out["final_action"] == UNCONFIRMED
    assert any("DEGRADED" in r for r in out["explanation"]["reasons"])
