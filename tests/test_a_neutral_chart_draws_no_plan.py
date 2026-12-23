"""
Entry 82 -- DECISIONS, "Ruling, 23 December 2026 -- entry 83 ...", which files
the three.

THE CHART SHOWS A PLAN WHERE THE PANEL SHOWS ONE. Under a NEUTRAL direction the
panel prints "PLAN : none" (finding 5, Viktor's ruling of 27 September 2026),
and until this patch the chart of the same run drew a stop and three targets:
those of the stand-in long the engine computes because its risk check needs a
stop. The panel and the engine now ask one function, plan_is_withheld, and the
chart is given None where the answer is yes.

 1. The chart, given no plan, draws none of the four and logs nothing, and
    warns of nothing when that leaves it without a legend.
 2. The rule is the panel's, word for word of what a direction can be.
 3. The engine path: a measured NEUTRAL and an unmeasured direction give the
    chart no plan, and the record keeps it; a LONG gives it the record's own.

No fixtures: run_tests.py calls each test with no arguments (entry 35).
"""

import os
import shutil
import sys
import tempfile
import warnings

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import test_the_current_price_is_shown as current_price
import test_wrong_candles_are_read_for as entry2

PLAN_LINES = {"ATR Stop", "T1", "T2", "T3"}
STOP_AND_TARGETS = {"atr_stop": 0.0764, "targets": (0.1769, 0.2272, 0.2775)}


def _chart(risk_data):
    """The labels of the lines on the chart, its legend's, and what it logged."""
    import utils.plotting as plotting
    original = plotting.plot_engine_chart

    def with_this_plan(**kwargs):
        kwargs["risk_data"] = risk_data
        return original(**kwargs)

    plotting.plot_engine_chart = with_this_plan
    try:
        ax, problems = current_price._axes(live_price=0.12719)
    finally:
        plotting.plot_engine_chart = original
    return ({line.get_label() for line in ax.get_lines()},
            {text.get_text() for text in ax.get_legend().get_texts()}, problems)


def test_a_chart_with_no_plan_draws_no_stop_and_no_target_and_reports_nothing():
    drawn, legend, problems = _chart(None)
    assert not drawn & PLAN_LINES, drawn
    assert not legend & PLAN_LINES, legend
    assert problems == [], problems
    # and only those four are gone
    control, control_legend, _ = _chart(STOP_AND_TARGETS)
    assert control - drawn == PLAN_LINES, (control, drawn)
    assert control_legend - legend == PLAN_LINES, (control_legend, legend)


def test_a_plan_that_is_there_and_broken_is_still_reported():
    """None is "no plan". A plan without its numbers is a fault, as before."""
    drawn, _, problems = _chart({})
    assert not drawn & PLAN_LINES, drawn
    assert len(problems) == 4, problems


def test_a_chart_with_nothing_named_on_it_warns_of_nothing():
    """No plan, no EMAs, no band and no current price: no legend, no warning."""
    import matplotlib
    matplotlib.use("Agg")
    import utils.plotting as plotting

    work = tempfile.mkdtemp(prefix="phase7_entry82_")
    path = os.path.join(work, "chart.png")
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            saved = plotting.plot_engine_chart(
                df=current_price._frame().drop(columns=["EMA_20", "EMA_50"]),
                entry_data={}, risk_data=None, save_path=path)
        assert saved == path and os.path.getsize(path) > 1024, saved
    finally:
        shutil.rmtree(work, ignore_errors=True)
    assert [str(w.message) for w in caught if "legend" in str(w.message)] == []


def test_the_chart_and_the_panel_ask_one_rule():
    from core.panel_render import plan_is_withheld
    for raw in ("NEUTRAL", "BULLISH", "BEARISH", "UNKNOWN"):
        panel = current_price._panel(raw=raw)
        assert ("PLAN          : none" in panel) is plan_is_withheld(raw), (raw, panel)
    assert [plan_is_withheld(raw) for raw in
            ("NEUTRAL", "BULLISH", "BEARISH", "UNKNOWN", None)] == [
        True, False, False, False, False]


def _run(override=None):
    """
    The second pinned decision, with what the direction reads at the decision
    candle replaced for the length of the run. The decision object, and what
    the chart was given.
    """
    import core.engine_core as engine_core
    engine = engine_core.Phase7Engine
    real = engine.__dict__["_decision_bar_value"]

    def patched(df, column):
        if override and column in override:
            return override[column]
        return real.__func__(df, column)

    given = []
    original = engine_core.plot_engine_chart
    engine._decision_bar_value = staticmethod(patched)
    engine_core.plot_engine_chart = lambda **kwargs: given.append(kwargs)
    try:
        decision = entry2._route(entry2._trade_set())
    finally:
        engine._decision_bar_value = real
        engine_core.plot_engine_chart = original
    assert not decision.get("error"), decision.get("error")
    assert len(given) == 1, given
    return decision, given[0]


def test_on_the_engine_path_a_trade_gives_the_chart_the_records_plan():
    pytest.importorskip("pandas_ta")
    decision, given = _run()
    assert decision["exit"]["action"] == "CONSERVATIVE LONG", decision["exit"]
    risk = decision["risk"]
    assert given["risk_data"]["atr_stop"] == risk["atr_stop"], (given, risk)
    assert list(given["risk_data"]["targets"]) == list(risk["targets"]), (given, risk)


def test_on_the_engine_path_a_neutral_run_gives_the_chart_no_plan():
    """Measured NEUTRAL, the slope against the averages; and not measured."""
    pytest.importorskip("pandas_ta")
    for slope, measured in ((-0.1, "NEUTRAL"), (None, None)):
        decision, given = _run({"EMA50_Slope": slope})
        assert decision["bias"]["raw"] == "NEUTRAL", decision["bias"]
        assert decision["lineage"]["direction"]["result"] == measured, (
            decision["lineage"]["direction"])
        assert given["risk_data"] is None, given["risk_data"]
        # the plan is still computed and recorded, as the ruling has it
        assert decision["risk"]["atr_stop"] > 0, decision["risk"]
        assert all(t > 0 for t in decision["risk"]["targets"]), decision["risk"]
