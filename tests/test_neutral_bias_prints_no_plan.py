"""
Finding 5 -- a NEUTRAL bias prints no plan.

Review of 21 September 2026, finding 5: the plan's direction is the sign of
bias_score (models/risk_model.py, calculate_stop_targets, since work order C),
so a score inside +/-20 -- a NEUTRAL bias, with no direction box -- still
printed a long- or short-shaped stop, three targets and their R:R, and a score
of exactly 0 printed a long.

Viktor's ruling, 27 September 2026 (DECISIONS, "Ruling, 27 September 2026 --
a NEUTRAL bias prints no plan (finding 5)"), panel only: under a NEUTRAL bias
the panel prints no stop, targets or R:R, and one line saying there is no plan
because the bias is NEUTRAL (the score, inside +/-20), so there is no
direction to measure a stop from. The engine still computes and logs the
plan, because the risk check needs a stop.

WHAT THESE TESTS HOLD
1. Under a NEUTRAL bias: no STOP LOSS line, no TARGET line, no R:R anywhere,
   and exactly one PLAN line naming the bias. It named the score and the
   threshold until the redesign's stage 2, which made the side the
   direction's; stage 5 (15 November 2026) removed the weighted sum
   altogether, so there is no score for the line to name and none in the
   record for these tests to set.
2. Under a NEUTRAL bias the DECISION CLOSE line still prints the price, and
   does not call itself the plan's entry.
3. Under a NEUTRAL bias the Exit Watch note naming Target 1 is not printed;
   every other Exit Watch flag still is.
4. A NEUTRAL bias whose score was not computed says so, not "nan".
5. Negative controls: BULLISH and BEARISH print the plan exactly as before,
   and so does a raw bias the engine never emits (absent) -- the ruling is
   about NEUTRAL only. Since B10 (15 October 2026) the Exit Watch note naming
   Target 1 prints only on a run whose action names a side, so under BULLISH
   and BEARISH it is checked on the side's own trade.
6. The panel withholds; it does not remove. Rendering leaves the decision
   object -- which carries the plan and is what gets logged -- unchanged.
7. The claim the ruling rests on: the decision ladder never returns LONG or
   SHORT under a NEUTRAL bias, checked over a grid of inputs, with a
   negative control showing the same grid does reach a side under BULLISH
   and BEARISH.

All fixture-free, so run_tests.py runs them too.

THE REDESIGN'S STAGE 2, 14 November 2026. NEUTRAL no longer comes from the
weighted sum (Viktor's ruling of 7 November 2026: the direction is EMA50's
slope and the EMAs' order; NEUTRAL is the two disagreeing). So the PLAN line
keeps the ruling's sentence and loses "(score X, inside +/-20)", which would
now give a reason that is not the reason; point 1 above reads "naming the
bias" and no more, and point 4 is held by the line not reading the score at
all. Of the four tests on that parenthesis one is rewritten and three become
one, which holds what they held that is still true: whatever the sum says,
zero and not-computed included, the line is the same and no long is
printed. The grid in point 7 still passes a score with every bias; nothing
in the ladder reads it now, and it stays in the grid until stage 5 removes
the score.
"""

# Entries 9 and 4, 20 December 2026: every run the decision model reads now
# carries Target 1's distance after fees (risk.t1_net_pct) and whether the
# HVN lies in the way (entry.hvn_before_t1), and a reading that is absent
# refuses the side. The inputs below give both, set to pass -- 4.0%, over
# the floor of 3%, and a clear way -- so the gates these tests are about
# are still the ones that decide.

import copy
import itertools
import math

from core.panel_render import render_panel
from models.decision_model import DecisionModel
from models.exit_model import TARGET1_NOTE_PREFIX

NAN = float("nan")

T1_NOTE = (f"{TARGET1_NOTE_PREFIX}, a common approach is moving your stop to "
           f"breakeven once price reaches Target 1 ($0.8500).")
HVN_NOTE = ("Price is close to a high-volume node ($0.8010) -- a level where "
            "price has often reacted before.")


def _decision(raw="NEUTRAL", exit_watch=None, bias=None):
    # Stage 5, 15 November 2026: this took a `score` and put it in the bias
    # block. bias.score is gone from the record, so the parameter is gone
    # too -- a panel test that sets a field the engine cannot write is
    # testing a shape that does not occur.
    if bias is None:
        bias = {"raw": raw, "detailed": raw}
    return {
        "symbol": "TESTUSDT", "timeframe": "4h",
        "macro_note": "The higher timeframe is neutral.",
        "bias": bias,
        "risk": {"atr_stop": 0.72, "targets": (0.85, 0.90, 0.95)},
        "exit": {"action": "WAIT", "current_price": 0.80},
        "exit_watch": list(exit_watch) if exit_watch is not None else [T1_NOTE],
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


# ============================================================
# 1-4. Under a NEUTRAL bias
# ============================================================

def test_a_neutral_bias_prints_no_stop_no_targets_and_no_rr():
    panel = render_panel(_decision())
    assert panel is not None, "the panel failed to render"
    assert _lines(panel, "STOP LOSS") == [], _lines(panel, "STOP LOSS")
    assert _lines(panel, "TARGET") == [], _lines(panel, "TARGET")
    assert "R:R" not in panel, [ln for ln in panel.splitlines() if "R:R" in ln]
    for price in ("$0.7200", "$0.8500", "$0.9000", "$0.9500"):
        assert price not in panel, f"a plan price {price} was printed"


def test_a_neutral_bias_prints_one_line_saying_why():
    panel = render_panel(_decision())
    plan = _lines(panel, "PLAN")
    assert len(plan) == 1, plan
    line = plan[0]
    assert "the bias is NEUTRAL" in line, line
    assert "no direction to measure a stop from" in line, line
    # Stage 2: the weighted sum is not the reason, so it is not printed as
    # it. Stage 5: there is no sum to print.
    assert "score" not in line and "±" not in line, line


def test_the_plan_line_reads_no_score_at_all():
    """
    Until stage 2 three tests stood here, on the score in the line: a
    negative one printed with its sign, exactly 0 printed and no long drawn
    (the finding's sharpest case), and a score not computed said so, not
    "nan".

    Stage 5, 15 November 2026: the sum is gone from the record, so the
    question is no longer "which score does the line print" but "does the
    line survive a bias block that carries no score at all, and print no
    number". A stale bias block carrying one -- a record written before this
    stage, or a hand-built one -- must change nothing either, which is the
    second half.
    """
    want = _lines(render_panel(_decision()), "PLAN")
    assert len(want) == 1, want
    assert "nan" not in want[0].lower(), want
    assert not any(ch.isdigit() for ch in want[0]), want

    for stale in (-17.8, 0.0, 100.0, NAN, None):
        panel = render_panel(_decision(
            bias={"raw": "NEUTRAL", "detailed": "NEUTRAL", "score": stale}))
        assert _lines(panel, "PLAN") == want, (stale, _lines(panel, "PLAN"))
        assert _lines(panel, "STOP LOSS") == [], stale


def test_the_decision_close_is_printed_but_not_called_the_plans_entry():
    panel = render_panel(_decision())
    close = _lines(panel, "DECISION CLOSE")
    assert len(close) == 1, close
    assert "$0.8000" in close[0], close[0]
    assert "plan's entry" not in close[0], close[0]


def test_the_target_1_note_is_not_printed_but_other_flags_are():
    panel = render_panel(_decision(exit_watch=[HVN_NOTE, T1_NOTE]))
    section = _exit_watch_section(panel)
    assert "Target 1" not in section, section
    assert TARGET1_NOTE_PREFIX not in section, section
    assert "high-volume node" in section, section


def test_with_only_the_target_1_note_exit_watch_says_nothing_is_active():
    section = _exit_watch_section(render_panel(_decision(exit_watch=[T1_NOTE])))
    assert "No exit-watch flags are active right now." in section, section


def test_on_a_real_decision_object_the_real_target_1_note_is_withheld():
    """
    The golden decision object, as the engine built it, with only its bias
    turned NEUTRAL. Its exit_watch holds the note exit_model really writes,
    so this checks the prefix against the real text, not a copy of it.
    """
    import json
    import os
    fixture = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "fixtures", "golden_decision.json")
    with open(fixture, encoding="utf-8") as fh:
        decision = json.load(fh)
    notes = [f for f in decision["exit_watch"] if "Target 1" in f]
    assert len(notes) == 1 and notes[0].startswith(TARGET1_NOTE_PREFIX), notes

    # Since the redesign's stage 3 (15 November 2026) the golden decision is
    # a WAIT at gate 8, on which the panel withholds the note (B10). The
    # control that the note prints at all is therefore made on the same
    # record naming the side its plan is for.
    # 20 December 2026: refused one gate earlier, by entry 9's floor under
    # Target 1; the note is withheld on that NO-TRADE as on the WAIT.
    trading = json.loads(json.dumps(decision))
    assert trading["exit"]["action"] == "NO-TRADE (TARGET TOO CLOSE)", trading["exit"]
    trading["exit"]["action"] = "CONSERVATIVE LONG"
    as_built = render_panel(trading)
    assert "Target 1" in _exit_watch_section(as_built)
    assert len(_lines(as_built, "STOP LOSS")) == 1

    decision["bias"]["raw"] = "NEUTRAL"
    panel = render_panel(decision)
    assert _lines(panel, "STOP LOSS") == [] and _lines(panel, "TARGET") == []
    assert "Target 1" not in _exit_watch_section(panel)
    assert len(_lines(panel, "PLAN")) == 1


# ============================================================
# 5. Negative controls -- a direction prints the plan as before
# ============================================================

def test_bullish_and_bearish_still_print_the_whole_plan():
    for raw in ("BULLISH", "BEARISH"):
        panel = render_panel(_decision(raw=raw))
        assert _lines(panel, "PLAN") == [], (raw, _lines(panel, "PLAN"))
        stop = _lines(panel, "STOP LOSS")
        targets = _lines(panel, "TARGET")
        assert len(stop) == 1 and "$0.7200" in stop[0], (raw, stop)
        assert len(targets) == 3, (raw, targets)
        assert all("R:R 1 : " in t for t in targets), (raw, targets)
        close = _lines(panel, "DECISION CLOSE")[0]
        assert "the plan's entry" in close, (raw, close)
        # B10, 15 October 2026: the note waits for a trade, and this fixture's
        # action is WAIT, so the note is checked on the side's own trade; the
        # plan lines above still print on the WAIT, as finding 5 left them.
        traded = _decision(raw=raw)
        traded["exit"]["action"] = "LONG" if raw == "BULLISH" else "SHORT"
        assert "Target 1 ($0.8500)" in _exit_watch_section(render_panel(traded)), raw


def test_a_raw_bias_the_engine_never_emits_prints_the_plan_as_before():
    """
    Scope, recorded: only NEUTRAL withholds the plan. An absent raw bias
    (the panel reads it as UNKNOWN) is not a reading of no lean, and the
    ruling does not cover it.
    """
    panel = render_panel(_decision(bias={}))
    assert _lines(panel, "PLAN") == []
    assert len(_lines(panel, "STOP LOSS")) == 1
    assert len(_lines(panel, "TARGET")) == 3


# ============================================================
# 6. The panel withholds; it does not remove
# ============================================================

def test_rendering_leaves_the_plan_in_the_decision_object():
    decision = _decision()
    before = copy.deepcopy(decision)
    render_panel(decision)
    assert decision == before, "rendering changed the decision object"
    assert decision["risk"]["atr_stop"] == 0.72
    assert decision["risk"]["targets"] == (0.85, 0.90, 0.95)
    assert decision["exit_watch"] == [T1_NOTE]


# ============================================================
# 7. The ladder never takes a side under a NEUTRAL bias
# ============================================================

def _grid_actions(raw):
    # THE REDESIGN'S STAGE 5, 15 November 2026. Three of the grid's nine
    # dimensions are gone with the fields they set:
    #
    #   scores      seven values around +/-RAW_BIAS_THRESHOLD, read from
    #               bias_engine so the grid could not drift from the
    #               threshold. The sum and the threshold are gone, and
    #               bias.raw alone says what the direction is.
    #   health      six trend-health values. Trend health is gone.
    #   validation  STRONG / NEUTRAL / WEAK. The validation state is gone.
    #
    # None of the three could change an action by the time this stage
    # landed: stage 2 took the direction off the score, stage 4 took the
    # tiers off trend health, and H1's branch -- the one reader of the
    # validation state -- went with the ladder in stage 4. So the grid is a
    # fifth of the size and covers the same inputs the ladder reads.
    #
    # Both plan shapes, so that _refuse_incoherent_plan can never hide a side
    # the ladder chose behind NO-TRADE (PLAN CONTRADICTS ACTION).
    plans = (
        (0.72, (0.85, 0.90, 0.95)),   # long-shaped
        (0.88, (0.75, 0.70, 0.65)),   # short-shaped
    )
    actions = set()
    calls = [0]
    model = DecisionModel()
    # Work order G, 27 September 2026: the grid had a macro dimension
    # ("BULLISH", "BEARISH", "NEUTRAL"), passed as macro_bias. evaluate() no
    # longer takes it, so the dimension is gone and the grid is a third the
    # size; no remaining input is affected.
    for ((stop, targets), entry_score, status, risk_valid, regime,
         confirmed) in itertools.product(
            plans,
            (0.0, 69.0, 70.0, 100.0),
            ("ACTIVE ENTRY ZONE", "AWAY FROM ZONE"),
            (True, False),
            ("NORMAL RISK", "HIGH VOLATILITY RISK"),
            (True, False)):
        blockers = [] if confirmed else ["test blocker"]
        result = model.evaluate(
            bias={"raw": raw},
            entry={"score": entry_score, "entry_status": status,
                   "long_signal": confirmed, "long_signal_blockers": blockers,
                   "short_signal": confirmed, "short_signal_blockers": list(blockers),
                   # The redesign's stage 3, 15 November 2026: a trigger that
                   # holds, so gate 8 is not what keeps a side out below.
                   "trigger": True, "trigger_volume": 2.0,
                   "trigger_volume_median": 1.0, "hvn_before_t1": False},
            risk={"risk_valid": risk_valid, "risk_reason": "test",
                  "t1_net_pct": 4.0, "risk_regime": regime,
                  "atr_stop": stop, "targets": targets},
        )
        actions.add(result["final_action"])
        calls[0] += 1
    return actions, calls[0]


def test_a_neutral_bias_never_reaches_long_or_short():
    """
    Stronger than "no action names a side": SIGNAL UNCONFIRMED and PLAN
    CONTRADICTS ACTION are only ever produced from an action that named one,
    so under a NEUTRAL bias neither may appear either. What is left is the
    ladder's two answers that choose no side.
    """
    actions, calls = _grid_actions("NEUTRAL")
    assert calls == 2 * 4 * 2 * 2 * 2 * 2, calls
    assert actions == {"WAIT", "NO-TRADE (RISK TOO HIGH)"}, sorted(actions)


def test_negative_control_the_same_grid_reaches_a_side_under_a_direction():
    """Without this, the test above would pass on a grid that cannot trade."""
    bullish, _ = _grid_actions("BULLISH")
    bearish, _ = _grid_actions("BEARISH")
    assert any("LONG" in a for a in bullish), sorted(bullish)
    assert any("SHORT" in a for a in bearish), sorted(bearish)
