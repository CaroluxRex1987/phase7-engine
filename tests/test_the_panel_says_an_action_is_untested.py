"""
Entry 78 -- the panel says that an action is untested; and so do the process
log's line, the simulated order and the chart of a run with a plan.

Found on 20 December 2026, putting entry 23's C2 (DECISIONS, "Ruling,
20 December 2026 -- entry 23, C2 ..."): the panel printed nothing saying that a
LONG or SHORT is untested. "Expected value (illustrative, not backtested)" was
its only such line, and it went with the EV line at the redesign's stage 5,
f6fff24. Viktor ruled at 01:11 on 21 December 2026 that the line goes as a patch
of its own, rather than waiting for one that moves code_hash for another reason
(DECISIONS, "Ruling, 21 December 2026 -- entry 78 goes as a patch of its own
...").

WHAT THESE TESTS HOLD
1. One UNTESTED line on every panel, LONG, SHORT, WAIT and NO-TRADE, under
   each bias: after the DECISION line and the SETUP DIRECTION box, which stays
   directly under the DECISION line (tests/test_setup_direction_box.py), and
   before Decision Reasoning. The box names LONG or SHORT on a NO-TRADE too, so
   the line is not kept for trades.
2. It says what C2's sentence says: an action is a prediction that price
   reaches T1 before the stop, and it is untested.
3. It fits the panel's width.

Version 1.1 of the Constitution, 24 December 2026, asks the same of every panel,
chart, message or file that shows a person an action or a trade side (Item 7).
Three places did not say it (DECISIONS, "Decision, 24 December 2026 -- v1.1 is
built ..."):
4. The router's line in the process log, which names the action.
5. The simulated order, which names it too, and the file it is written to.
6. The chart of a run with a plan: its stop and targets show the side. A chart
   without a plan shows none and says nothing. A chart that cannot say it draws
   no stop and no target.
Each uses the panel's own words, UNTESTED_TEXT.

Negative controls, run in the Linux sandbox when each part was written and not
kept as tests: with the line taken out of render_panel, point 1 fails on every
case; with the words taken out of one of the three places, that place's test
fails; with the chart's words written after the stop and targets, the last test
fails.

All fixture-free, so run_tests.py runs them too.
"""

import contextlib
import io
import json
import logging
import os
import shutil
import sys
import tempfile

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from core.panel_render import MAX_LINE_WIDTH, UNTESTED_TEXT, render_panel

LINE = f"UNTESTED      : {UNTESTED_TEXT}"


def _decision(action, raw):
    return {
        "symbol": "TESTUSDT", "timeframe": "4h",
        "macro_note": "The higher timeframe is neutral.",
        "bias": {"raw": raw, "detailed": raw},
        "risk": {"atr_stop": 0.72, "targets": (0.85, 0.90, 0.95)},
        "exit": {"action": action, "current_price": 0.80},
        "exit_watch": [],
    }


def _lines(decision):
    with contextlib.redirect_stdout(io.StringIO()):
        panel = render_panel(decision)
    assert panel, "render_panel returned nothing"
    # ANSI colour codes are left in; the two lines read here carry none
    # before their text.
    return panel.splitlines()


CASES = [("LONG", "BULLISH"), ("SHORT", "BEARISH"), ("WAIT", "NEUTRAL"),
         ("NO-TRADE (RISK TOO HIGH)", "BULLISH"),
         ("NO-TRADE (RISK TOO HIGH)", "BEARISH"),
         ("NO-TRADE (SIGNAL UNCONFIRMED)", "NEUTRAL")]


def test_every_panel_prints_one_untested_line_under_the_decision():
    for action, raw in CASES:
        lines = _lines(_decision(action, raw))
        at = [i for i, line in enumerate(lines) if line.startswith("UNTESTED")]
        assert len(at) == 1, (action, raw, at)
        assert lines[at[0]] == LINE, (action, raw, lines[at[0]])
        decision = [i for i, line in enumerate(lines)
                    if line.startswith("DECISION      : ")]
        reasoning = [i for i, line in enumerate(lines)
                     if line.startswith("Decision Reasoning:")]
        assert len(decision) == 1 and len(reasoning) == 1, (decision, reasoning)
        assert decision[0] < at[0] < reasoning[0], (action, raw, decision, at, reasoning)
        # Nothing but the direction box, or nothing at all, stands between
        # the DECISION line and this one.
        between = [line for line in lines[decision[0] + 1:at[0]] if line.strip()]
        assert all("THIS ANALYSIS IS FOR A" in line or "SETUP DIRECTION" in line
                   or set(line.strip("\x1b[0123456789;m")) <= set("=")
                   for line in between), (action, raw, between)


def test_the_line_says_what_c2_says():
    for words in ("LONG or SHORT", "prediction", "price reaches T1 before the stop",
                  "no backtest has tested it", "Goal B"):
        assert words in UNTESTED_TEXT, words


def test_the_line_fits_the_panel():
    assert len(LINE) <= MAX_LINE_WIDTH, len(LINE)


# --- 4. the process log ------------------------------------------------------

def _router_lines(run):
    """What `run` returned, and the lines the router logged that name an action."""
    from models import signal_router

    lines = []

    class _Collect(logging.Handler):
        def emit(self, record):
            lines.append(record.getMessage())

    handler, level = _Collect(level=logging.INFO), signal_router.logger.level
    signal_router.logger.addHandler(handler)
    signal_router.logger.setLevel(logging.INFO)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            result = run()
    finally:
        signal_router.logger.setLevel(level)
        signal_router.logger.removeHandler(handler)
    return result, [line for line in lines if "Action:" in line]


def test_the_process_logs_line_says_it_beside_the_action():
    pytest.importorskip("pandas_ta")
    import test_a_neutral_chart_draws_no_plan as entry82

    for override, action in ((None, "CONSERVATIVE LONG"),
                             ({"EMA50_Slope": -0.1}, "WAIT")):
        (decision, _), lines = _router_lines(lambda: entry82._run(override))
        assert decision["exit"]["action"] == action, decision["exit"]
        assert len(lines) == 1, lines
        assert lines[0].endswith(
            f"-> Action: {action}; UNTESTED: {UNTESTED_TEXT}"), lines[0]


# --- 5. the simulated order --------------------------------------------------

def test_the_simulated_order_says_it_and_so_does_its_file():
    pytest.importorskip("pandas_ta")
    from live_trading import LiveTradingSimulator

    work = tempfile.mkdtemp(prefix="phase7_untested_")
    try:
        simulator = LiveTradingSimulator(log_dir=work)
        for action, raw in (("LONG", "BULLISH"), ("SHORT", "BEARISH")):
            order = simulator._build_simulated_order(_decision(action, raw))
            assert order["decision"] == action, order
            assert order["untested"] == UNTESTED_TEXT, order
            with open(simulator._log_simulated_trade(order), encoding="utf-8") as fh:
                assert json.load(fh)["untested"] == UNTESTED_TEXT, action
    finally:
        shutil.rmtree(work, ignore_errors=True)


# --- 6. the chart ------------------------------------------------------------

PLAN_LINES = {"ATR Stop", "T1", "T2", "T3"}


def _chart(risk_data):
    """What the chart says under its dates, its plan's lines, what it logged."""
    import test_the_current_price_is_shown as current_price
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
    return (ax.get_xlabel(),
            {line.get_label() for line in ax.get_lines()} & PLAN_LINES, problems)


PLAN = {"atr_stop": 0.0764, "targets": (0.1769, 0.2272, 0.2775)}


def test_the_chart_says_it_when_it_draws_a_plan_and_only_then():
    said, drawn, problems = _chart(PLAN)
    assert said == f"UNTESTED: {UNTESTED_TEXT}", said
    assert drawn == PLAN_LINES and problems == [], (drawn, problems)
    said, drawn, problems = _chart(None)
    assert (said, drawn, problems) == ("", set(), []), (said, drawn, problems)


def test_a_chart_that_cannot_say_it_draws_no_plan():
    from matplotlib.axes import Axes

    original = Axes.set_xlabel

    def refuses(self, *args, **kwargs):
        raise RuntimeError("forced by the test")

    Axes.set_xlabel = refuses
    try:
        said, drawn, problems = _chart(PLAN)
    finally:
        Axes.set_xlabel = original
    assert (said, drawn) == ("", set()), (said, drawn)
    assert problems == ["Failed to process risk levels: forced by the test"], problems
