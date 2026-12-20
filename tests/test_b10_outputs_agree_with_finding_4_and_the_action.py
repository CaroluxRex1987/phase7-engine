"""
B10 -- two outputs agree with finding 4 and the action.

The self-review of 5 October 2026 (outside the repository; B10, Minor) named
two outputs that contradicted finding 4 or the action:

1. The simulated order (live_trading.py) recorded the band between the two
   EMAs as "entry_zone" and had no field called the entry. Finding 4
   (27 September) ruled that the plan's single entry is the close of the
   decision candle and the band a reference; the panel labels it EMA BAND,
   "a reference, not the entry".
2. On a WAIT run, Exit Watch still advised "If you're already in this
   trade ... moving your stop to breakeven once price reaches Target 1",
   naming the target of a plan the engine did not suggest.

Viktor's ruling, 15 October 2026, by agreeing to Claude's suggestions
(DECISIONS, "Ruling, 15 October 2026 -- B10: two outputs agree with finding 4
and the action"):

1. The order's key is "ema_band", the panel's label; its values are the same.
   The order's entry stays "current_price", the name the decision log gives
   the decision close (exit.current_price) -- not renamed, and not copied
   under a second name.
2. The panel prints the note only on a run whose action names a side (LONG
   or SHORT), the test decision_model makes of its own action. WAIT, every
   NO-TRADE and an absent action withhold it. Panel only, as for finding 5:
   the decision object and the log keep the note, and under a leaning bias
   the plan's stop and targets still print.

WHAT THESE TESTS HOLD
1. Every action models/decision_model.py writes is a side, WAIT or a
   NO-TRADE, and no WAIT or NO-TRADE names a side -- the premise the panel's
   rule rests on.
2. No action that names no side prints the note, under either leaning bias;
   the other Exit Watch flags still print, and with the note alone the
   section says no flag is active.
3. An absent action (the DECISION line reads UNKNOWN) prints no note.
4. On the golden decision object the real note prints as built (CONSERVATIVE
   LONG) and is withheld when its action is WAIT, while the object keeps it.
5. Negative controls: every action that names a side prints the note under
   its side's bias; a WAIT under a leaning bias still prints the plan's stop,
   its three targets and the decision close as the plan's entry; rendering
   leaves the decision object as it was.
6. The order records the band as "ema_band", and no key in it is called an
   entry; built from the golden decision object, it carries that decision's
   band and decision close.
7. Negative control: the order's current_price is the decision close.

Fixture-free, per run_tests.py. The order tests need pandas_ta (live_trading
imports the router, which imports the engine) and skip without it; the panel
tests do not.
"""

import ast
import copy
import json
import os
import re

import pytest

from core.panel_render import render_panel
from models.exit_model import TARGET1_NOTE_PREFIX

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOLDEN = os.path.join(REPO, "tests", "fixtures", "golden_decision.json")

HVN_NOTE = ("Price is close to a high-volume node ($0.8010) -- a level where "
            "price has often reacted before.")

SIDES = {"LONG", "SHORT", "AGGRESSIVE LONG", "AGGRESSIVE SHORT",
         "CONSERVATIVE LONG", "CONSERVATIVE SHORT"}
# The two words a tier's f-string can be completed with (stage 4; see
# _actions_decision_model_writes).
SIDE_WORDS = {"LONG", "SHORT"}
ACTION_SHAPE = re.compile(
    r"^(WAIT|NO-TRADE( \([A-Z ]+\))?|((AGGRESSIVE|CONSERVATIVE) )?(LONG|SHORT))$")


def _actions_decision_model_writes():
    """
    Every string literal shaped like an action in models/decision_model.py
    and, since the redesign's stage 3 (15 November 2026), in
    models/entry_model.py: the signal gate now returns the label that module
    recorded for the first gate a side did not pass, and the decision model
    believes only the three that module names (REFUSAL_LABELS;
    tests/test_gates_6_to_8.py holds that a label outside them is not
    returned). Scanning the decision model alone would no longer see every
    action it can write.
    """
    found = set()
    for name in ("decision_model.py", "entry_model.py"):
        with open(os.path.join(REPO, "models", name), encoding="utf-8") as fh:
            tree = ast.parse(fh.read())
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                if ACTION_SHAPE.match(node.value):
                    found.add(node.value)
            elif isinstance(node, ast.JoinedStr):
                # THE REDESIGN'S STAGE 4, 15 November 2026. Gate 9 builds
                # its tier from the side it was given -- f"AGGRESSIVE
                # {side}", f"CONSERVATIVE {side}" -- so the four tier
                # actions are no longer string literals and a scan for
                # literals alone stopped seeing them. That is exactly the
                # failure this test exists to prevent: an action the module
                # can write that nothing has looked at. The f-string's
                # literal parts are read as a template and the side filled
                # in, so the scan sees what the module can actually return.
                template = "".join(
                    part.value if isinstance(part, ast.Constant)
                    and isinstance(part.value, str) else "{}"
                    for part in node.values)
                for side in sorted(SIDE_WORDS):
                    candidate = template.replace("{}", side)
                    if ACTION_SHAPE.match(candidate):
                        found.add(candidate)
    return found


def _t1_note(t1):
    return (f"{TARGET1_NOTE_PREFIX}, a common approach is moving your stop to "
            f"breakeven once price reaches Target 1 (${t1:.4f}).")


def _decision(raw="BULLISH", action="WAIT", exit_watch=None):
    """A decision shaped as the router builds it, with a plan for its side."""
    if raw == "BEARISH":
        score, stop, targets = -55.0, 0.88, (0.75, 0.70, 0.65)
    else:
        score, stop, targets = 55.0, 0.72, (0.85, 0.90, 0.95)
    exit_data = {"current_price": 0.80}
    if action is not None:
        exit_data["action"] = action
    if exit_watch is None:
        exit_watch = [HVN_NOTE, _t1_note(targets[0])]
    return {
        "symbol": "TESTUSDT", "timeframe": "4h",
        "bias": {"raw": raw, "detailed": raw, "score": score},
        "risk": {"atr_stop": stop, "targets": targets},
        "exit": exit_data,
        "exit_watch": list(exit_watch),
    }


def _lines(panel, prefix):
    return [ln for ln in panel.splitlines() if ln.lstrip().startswith(prefix)]


def _exit_watch_section(panel):
    # Stage 5, 15 November 2026: the end marker was "Validation Notes:",
    # the section that printed the macro and volume notes at the foot of
    # the panel. That section is gone -- the macro note is on the MACRO
    # NOTE line near the top and the volume note went with
    # volume_agreement -- so the Exit Watch block now runs up to the BTC
    # section, which the panel prints on every run, available or not.
    start = panel.index("Exit Watch (advisory only")
    end = panel.index("BTC Market Context")
    return panel[start:end]


def _golden():
    with open(GOLDEN, encoding="utf-8") as fh:
        return json.load(fh)


# ============================================================
# 1. The premise
# ============================================================

def test_every_action_the_decision_model_writes_is_a_side_wait_or_a_no_trade():
    """
    The panel tells a trade by whether the action names a side. That is
    right only while no action that is not a trade names one. Read from the
    parse tree of models/decision_model.py, the one source of the action (the
    router records final_action as it gets it). An action of some other shape
    would not be seen here; the set is written out so that a new action of
    any of these shapes fails until someone has looked at it.
    """
    actions = _actions_decision_model_writes()
    no_side = sorted(a for a in actions if a not in SIDES)

    assert SIDES <= actions, sorted(SIDES - actions)
    assert all(a == "WAIT" or a.startswith("NO-TRADE") for a in no_side), no_side
    assert [a for a in no_side if "LONG" in a or "SHORT" in a] == [], no_side
    # THE REDESIGN'S STAGE 5, 15 November 2026: a bare "NO-TRADE" was in
    # this set, and it was never an action the decision model writes. It was
    # the argument of `final_action.startswith("NO-TRADE")` inside
    # _compute_confidence, which chose which qualifier to append to the
    # confidence sentence -- a PREFIX TEST that this scanner, which reads
    # string literals out of the parse tree, could not tell from an action.
    # The method went with confidence in this stage and the literal with it,
    # which is how the over-count surfaced. Nothing the engine decides
    # changed; the set was one entry too long and now is not.
    assert actions == SIDES | {
        "WAIT",
        "NO-TRADE (DEGRADED INPUT)", "NO-TRADE (PLAN CONTRADICTS ACTION)",
        "NO-TRADE (RISK NOT ASSESSED)", "NO-TRADE (RISK TOO HIGH)",
        "NO-TRADE (SIGNAL UNCONFIRMED)",
        # The redesign's stage 3: gates 6 and 7.
        "NO-TRADE (MACRO AGAINST)", "NO-TRADE (THIN MARKET)",
        # 20 December 2026: the two gates after gate 7, entry 9's floor
        # under Target 1 and entry 4's HVN in the way.
        "NO-TRADE (TARGET TOO CLOSE)", "NO-TRADE (HVN IN THE WAY)",
    }, sorted(actions)


# ============================================================
# 2-4. No trade, no note
# ============================================================

def test_no_action_that_names_no_side_prints_the_target_1_note():
    no_side = sorted(a for a in _actions_decision_model_writes() if a not in SIDES)
    # Stage 5, 15 November 2026: nine until the bare "NO-TRADE" left this
    # scanner's reach -- see the test above for why it was never an action.
    # 20 December 2026: ten, with the floor's and the HVN gate's labels.
    assert "WAIT" in no_side and len(no_side) == 10, no_side

    for raw in ("BULLISH", "BEARISH"):
        for action in no_side:
            section = _exit_watch_section(render_panel(_decision(raw, action)))
            assert TARGET1_NOTE_PREFIX not in section, (raw, action, section)
            assert "Target 1" not in section, (raw, action, section)
            assert "high-volume node" in section, (raw, action, section)

    alone = _decision("BULLISH", "WAIT", exit_watch=[_t1_note(0.85)])
    section = _exit_watch_section(render_panel(alone))
    assert "No exit-watch flags are active right now." in section, section


def test_an_absent_action_prints_no_target_1_note():
    panel = render_panel(_decision("BULLISH", action=None))
    decision_line = _lines(panel, "DECISION      :")
    assert len(decision_line) == 1 and "UNKNOWN" in decision_line[0], decision_line
    section = _exit_watch_section(panel)
    assert TARGET1_NOTE_PREFIX not in section, section
    assert "high-volume node" in section, section


def test_on_the_golden_decision_the_note_prints_on_a_trade_and_not_on_its_wait():
    """
    Until the redesign's stage 3 (15 November 2026) the golden decision was a
    CONSERVATIVE LONG, and this test turned a copy of it into a WAIT. Gate 8
    makes the golden decision itself the WAIT, so the copy is turned the
    other way: the real note the engine wrote is withheld on the record as
    built, and printed once the same record names a side. The half that
    reads a real trade as the engine built it returns with the second
    pinned decision, in stage 4 (the draft's section 14).

    20 December 2026: the golden decision is refused one gate earlier, by
    entry 9's floor under Target 1, so the record as built carries NO-TRADE
    (TARGET TOO CLOSE). It names no side either, and the note is withheld on
    it as on a WAIT.
    """
    decision = _golden()
    assert decision["exit"]["action"] == "NO-TRADE (TARGET TOO CLOSE)", decision["exit"]
    notes = [f for f in decision["exit_watch"] if f.startswith(TARGET1_NOTE_PREFIX)]
    assert len(notes) == 1, decision["exit_watch"]

    as_built = _exit_watch_section(render_panel(copy.deepcopy(decision)))
    assert TARGET1_NOTE_PREFIX not in as_built, as_built

    trading = copy.deepcopy(decision)
    trading["exit"]["action"] = "CONSERVATIVE LONG"
    section = _exit_watch_section(render_panel(trading))
    assert TARGET1_NOTE_PREFIX in section, section
    assert trading["exit_watch"] == decision["exit_watch"], trading["exit_watch"]


# ============================================================
# 5. Negative controls
# ============================================================

def test_negative_control_every_action_that_names_a_side_prints_the_note():
    for action in sorted(SIDES):
        raw = "BULLISH" if "LONG" in action else "BEARISH"
        section = _exit_watch_section(render_panel(_decision(raw, action)))
        assert TARGET1_NOTE_PREFIX in section, (action, section)
        assert "high-volume node" in section, (action, section)


def test_negative_control_a_wait_under_a_leaning_bias_still_prints_the_plan():
    for raw, stop in (("BULLISH", "$0.7200"), ("BEARISH", "$0.8800")):
        panel = render_panel(_decision(raw, "WAIT"))
        assert _lines(panel, "PLAN") == [], (raw, _lines(panel, "PLAN"))
        stop_line = _lines(panel, "STOP LOSS")
        assert len(stop_line) == 1 and stop in stop_line[0], (raw, stop_line)
        assert len(_lines(panel, "TARGET")) == 3, (raw, _lines(panel, "TARGET"))
        assert "the plan's entry" in _lines(panel, "DECISION CLOSE")[0], raw


def test_negative_control_rendering_leaves_the_decision_object_as_it_was():
    decision = _decision("BULLISH", "WAIT")
    before = copy.deepcopy(decision)
    render_panel(decision)
    assert decision == before, "rendering changed the decision object"
    assert decision["exit_watch"][1].startswith(TARGET1_NOTE_PREFIX)


# ============================================================
# 6-7. The simulated order
# ============================================================

def _build_order(result):
    pytest.importorskip("pandas_ta")
    from live_trading import LiveTradingSimulator

    # _build_simulated_order reads nothing from self; called unbound so the
    # test does not construct a SignalRouter it does not need.
    return LiveTradingSimulator._build_simulated_order(None, result)


def _keys(obj):
    if isinstance(obj, dict):
        for key, value in obj.items():
            yield key
            yield from _keys(value)


def test_the_order_records_the_band_as_the_ema_band_and_calls_nothing_the_entry():
    order = _build_order({
        "symbol": "TESTUSDT", "timeframe": "4h",
        "entry": {"zone_lower": 0.61, "zone_upper": 0.64},
        "exit": {"action": "LONG", "current_price": 0.67},
    })
    assert "entry_zone" not in order, order
    assert order["ema_band"] == {"lower": 0.61, "upper": 0.64}, order
    called_entry = [k for k in _keys(order) if "entry" in str(k).lower()]
    assert called_entry == [], (
        "a key in the simulated order calls something the entry; the plan's "
        "entry is current_price, the decision close (finding 4)", called_entry)


def test_built_from_the_golden_decision_the_order_carries_its_band_and_close():
    decision = _golden()
    order = _build_order(decision)
    assert order["ema_band"] == {"lower": decision["entry"]["zone_lower"],
                                 "upper": decision["entry"]["zone_upper"]}, order
    assert order["current_price"] == decision["exit"]["current_price"], order
    # A WAIT since the redesign's stage 3 (gate 8), and the floor's NO-TRADE
    # since 20 December 2026 (entry 9); the band and the close this test is
    # about are carried on any action.
    assert order["decision"] == decision["exit"]["action"] == "NO-TRADE (TARGET TOO CLOSE)", order
    json.dumps(order)   # still writable as the file it is


def test_negative_control_the_orders_entry_is_the_decision_close():
    order = _build_order({"symbol": "TESTUSDT", "timeframe": "4h",
                          "exit": {"action": "WAIT", "current_price": 0.67}})
    assert order["current_price"] == 0.67, order
    assert order["decision"] == "WAIT", order
