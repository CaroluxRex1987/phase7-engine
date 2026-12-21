"""
Entry 78 -- the panel says that an action is untested.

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

Negative control, run in the Linux sandbox when this was written and not kept
as a test: with the line taken out of render_panel, point 1 fails on every case.

All fixture-free, so run_tests.py runs them too.
"""

import contextlib
import io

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
