"""
Every named numeric constant in a fingerprinted module is in the readable
fingerprint.

FOUND 21 SEPTEMBER 2026, in the deferred read of core/decision_log.py
(docs/PHASE7_NEXT.md, "Review findings", 22). FINGERPRINTED_MODULES listed
DecisionModel.BTC_ADJUSTMENT_CAP and not its sibling
DecisionModel.BTC_STRESS_PENALTY -- the two together bound the BTC-adjusted
confidence -- nor DecisionModel.AVG_REWARD_R and
DecisionModel.EV_BREAKEVEN_BAND_R, which set the illustrative EV sentence.
All three were inside code_hash, so a change to them was detected; the record
could not say which value a run used.

This list has fallen behind the code before, and each time the fix added the
missing names (sequence item 14's seven dead config constants, Kimi Finding 3,
round 6 F1). Adding names does not stop the next one being missed. So the test
below does not name the three: it reads every module the dict covers, finds
every module-level and class-level constant that is UPPER_CASE, numeric and
finite, and fails on any the dict does not list. A constant added tomorrow
fails it the day it is written.

What it deliberately does not count, each for a stated reason:

  - bool, str and other non-numeric constants (SIGNAL_UNCONFIRMED is a label,
    not a knob);
  - non-finite numbers (btc_context.NOT_MEASURED is NaN, a sentinel meaning
    "no value", not a setting);
  - constants of classes imported into a module rather than defined in it.

Without pandas_ta the scan is skipped, not narrowed -- see the test.

N5, 9 October 2026: BTC_ADJUSTMENT_CAP and BTC_STRESS_PENALTY left the code
and the list with the BTC-adjusted confidence (Viktor's ruling of 5 October,
point 7). The two of the three found on 21 September that remain are checked
below; the scanner's own control now reads DEGRADED_CONFIDENCE_CEILING.

Fixture-free, per run_tests.py.
"""

import ast
import importlib
import inspect
import math
import numbers
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

_UPPER = re.compile(r"^[A-Z][A-Z0-9_]*$")


def _is_knob(value):
    return (isinstance(value, numbers.Real) and not isinstance(value, bool)
            and math.isfinite(float(value)))


def _named_constants(module):
    found = set()
    for name, value in vars(module).items():
        if _UPPER.match(name) and _is_knob(value):
            found.add(name)
        if inspect.isclass(value) and value.__module__ == module.__name__:
            for attr, inner in vars(value).items():
                if _UPPER.match(attr) and _is_knob(inner):
                    found.add(f"{name}.{attr}")
    return found


def test_every_numeric_constant_in_a_fingerprinted_module_is_listed():
    # indicators.indicators imports pandas_ta at module scope, so without it
    # one of the modules cannot be read at all. Skipped whole rather than
    # checking the modules that do import: a pass that silently left one out
    # would look like full coverage.
    import pytest
    pytest.importorskip("pandas_ta")
    from core import decision_log

    missing = {}
    for module_name, listed in decision_log.FINGERPRINTED_MODULES.items():
        module = importlib.import_module(module_name)
        gap = sorted(_named_constants(module) - set(listed))
        if gap:
            missing[module_name] = gap
    assert not missing, (
        "named constants that decide numbers but are not in "
        "FINGERPRINTED_MODULES, so the record cannot say which value a run "
        f"used: {missing}"
    )


def test_the_constants_the_class_still_holds_are_recorded_with_their_values():
    """
    THE REDESIGN'S STAGE 5, 15 November 2026. This was
    test_the_two_found_on_21_september_that_remain_are_recorded_with_their_values,
    and the two were AVG_REWARD_R (2.0) and EV_BREAKEVEN_BAND_R (0.3) --
    found in finding 22's deferred read, added to FINGERPRINTED_MODULES that
    day because the record could not otherwise say which value a run used.
    Both set the illustrative EV sentence, which is gone (ruling 6,
    25 October 2026), and BTC_STRESS_PENALTY, the third of the three, left
    with N5 on 9 October. None of finding 22's three is left.

    The two the class holds now are gate 9's tier lines, and the property is
    the same: each is recorded with the value the class actually holds, so
    the record can say which line a run was judged against.
    """
    from core import decision_log
    from models.decision_model import DecisionModel

    snap = decision_log.module_snapshot()["models.decision_model"]
    assert snap["DecisionModel.UPPER_TIER_ENTRY_QUALITY_MIN"] == 70.0
    assert snap["DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN"] == 50.0
    assert snap["DecisionModel.UPPER_TIER_ENTRY_QUALITY_MIN"] == (
        DecisionModel.UPPER_TIER_ENTRY_QUALITY_MIN)
    assert snap["DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN"] == (
        DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN)
    for gone in ("AVG_REWARD_R", "EV_BREAKEVEN_BAND_R",
                 "DEGRADED_CONFIDENCE_CEILING"):
        assert f"DecisionModel.{gone}" not in snap, gone


def test_the_scan_sees_class_constants_and_skips_sentinels():
    """
    Negative control for the scanner itself: a scan that found nothing would
    pass the first test on any list.
    """
    from models import btc_context, decision_model

    found = _named_constants(decision_model)
    # THE REDESIGN'S STAGE 2, 14 November 2026: "MIN_ACTION_BIAS" was
    # asserted found here, the module's one module-level knob. It left the
    # code with the weighted sum's floor. The module-level half of this
    # control now reads models.risk_model, below.
    assert "MIN_ACTION_BIAS" not in found
    # Stage 5, 15 November 2026: DEGRADED_CONFIDENCE_CEILING was the class
    # constant this control read; it left with the cap it set.
    assert "DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN" in found
    assert "DecisionModel.SIGNAL_UNCONFIRMED" not in found   # a label
    assert "NOT_MEASURED" not in _named_constants(btc_context)  # NaN sentinel
    assert "CORRELATION_WINDOW" in _named_constants(btc_context)
    from models import risk_model
    assert "ATR_STOP_MULT" in _named_constants(risk_model)


# The modules whose numbers can change whether a run trades, or on what levels.
_DECIDING = ("core/engine_core.py", "data/data_fetcher.py", "data/validation.py",
             "indicators/indicators.py", "indicators/trend_readings.py",
             "indicators/volume_profile.py", "models/bias_engine.py",
             "models/decision_model.py", "models/entry_model.py", "models/risk_model.py")


def _bare_comparisons(source):
    """
    The comparisons that hold a number with no name: not 0 or 1, nor 100, a
    percentage's end. A length is left out: too few candles is no reading.
    """
    out = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Compare):
            text = ast.unparse(node)
            held = [n.value for n in ast.walk(node)
                    if isinstance(n, ast.Constant) and _is_knob(n.value)]
            if set(held) - {0, 1, 100} and not text.startswith(("len(", "window ")):
                out.append(text)
    return out


def test_no_comparison_that_decides_holds_a_bare_number():
    """
    29 December 2026. The scan above reads names, so it could not see the three
    lines of the volatility state, written into models/bias_engine.py's
    comparisons since August, nor the four candles of the price/RSI
    disagreement. Round 8's first run had reported the three on 4 October 2026.
    """
    found = {}
    for path in _DECIDING:
        with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
            found[path] = _bare_comparisons(fh.read())
    assert not any(found.values()), {p: c for p, c in found.items() if c}
    # The scan sees what it is for.
    assert _bare_comparisons("if r > 0.04 or s[-1] < s[-5] or len(d) < 20: x") == [
        "r > 0.04", "s[-1] < s[-5]"]
