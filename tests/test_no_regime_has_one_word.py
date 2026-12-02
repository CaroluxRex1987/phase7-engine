"""
Entry 20 -- one word where no risk regime was read.

PHASE7_NEXT.md, "Found after 22 September", "Two words for a regime that was
not read" (found filing B7, 15 October 2026), sorted on 19 October as entry
20: label, Viktor (shape), S, wave 2 (DECISIONS, "Ruling, 19 October 2026 --
the list for after the audit, sorted ..."). Its shape was ruled on
27 November 2026, by Viktor agreeing to Claude's suggestion (DECISIONS,
"Ruling, 27 November 2026 -- entry 20 ...").

WHAT WAS WRONG

validate_risk_parameters returned "UNKNOWN" as the regime in the branches
where it computed none. classify_risk_regime returns "UNKNOWN RISK" for a
volatility state it does not know, and the router, decision_model and the
panel default an absent regime to "UNKNOWN RISK". Two words for one meaning,
F8's class.

And one of those branches could compute a regime. A stop at or below zero
under a positive price is a distance of 100% or more, which is EXTREME RISK
by REGIME_EXTREME_STOP_PCT -- B7's class, a regime computable and the record
saying UNKNOWN, though B7's docstring listed it among the cases where no
regime can be computed.

THE FIX

(a) "UNKNOWN RISK" in every branch that computes no regime: a price or stop
    that is not a finite number, a price at or below zero, the except branch.
(b) A stop at or below zero under a positive price is refused after the
    regime is classified, and records EXTREME RISK. Its message, "Invalid
    price or stop levels.", and its place before the two distance limits are
    unchanged.

Neither changes a verdict or a reason. Every one of these branches fails
risk_valid, as before, so the action is NO-TRADE (RISK TOO HIGH) either way;
and AGGRESSIVE is allowed only at NORMAL RISK or LOW RISK, so neither word can
change a tier.

WHAT THESE TESTS HOLD

1. Every regime validate_risk_parameters returns, on every branch, is a word
   classify_risk_regime can return.
2. The same, read from the parse tree: every string validate_risk_parameters
   returns as its regime, and every default for "risk_regime" in the files
   code_hash reads, is one of classify_risk_regime's return values -- so a
   branch or a default the inputs of 1 do not reach cannot bring a second
   word back.
3. A stop at or below zero under a positive price records EXTREME RISK, with
   the message it had, in every volatility state.
4. On every number given as a price or stop, the verdict and the reason are
   what they were before this entry -- checked against an inline copy of the
   order it had.

All fixture-free, so run_tests.py runs them too.
"""

import ast
import math
import os

from core.code_fingerprint import iter_source_files
from models import risk_model as rm
from models.risk_model import RiskModel


REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RISK_MODEL = os.path.join(REPO_ROOT, "models", "risk_model.py")

# What classify_risk_regime can return, written out so that test 2 also
# notices the vocabulary itself changing.
WORDS = {"EXTREME RISK", "HIGH VOLATILITY RISK", "NORMAL RISK", "LOW RISK",
         "UNKNOWN RISK"}

INVALID = "Invalid price or stop levels."
NOT_FINITE = "Price or stop level is not a finite number."
FIFTEEN = "Stop distance exceeds maximum allowable threshold (15%)."
TIGHT = "Stop distance too tight (risk of market noise liquidation)."
EXTREME = "Risk regime classified as EXTREME RISK."

STATES = ["LOW VOLATILITY", "MEDIUM VOLATILITY", "HIGH VOLATILITY",
          "EXTREME VOLATILITY", "UNKNOWN", "NORMAL", None]
PRICES = [100.0, 0.5, 0.0, -5.0, float("nan"), float("inf")]
STOPS = [99.9, 97.0, 93.0, 91.0, 84.0, 100.0, 103.0, 0.0, -0.0001, -5.0,
         float("nan"), float("-inf")]


def _method(name):
    with open(RISK_MODEL, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and node.name == "RiskModel":
            for item in node.body:
                if isinstance(item, ast.FunctionDef) and item.name == name:
                    return item
    raise AssertionError(f"RiskModel.{name} not found in {RISK_MODEL}")


def _before_entry_20(price, stop, state):
    """The order validate_risk_parameters had until entry 20, verdict and
    reason only (B7's order). The regime is left out: that is the one thing
    entry 20 changes."""
    if not (math.isfinite(price) and math.isfinite(stop)):
        return False, NOT_FINITE
    if price <= 0 or stop <= 0:
        return False, INVALID
    pct = abs(price - stop) / price * 100.0
    if pct > rm.MAX_STOP_DISTANCE_PCT:
        return False, FIFTEEN
    if pct < rm.MIN_STOP_DISTANCE_PCT:
        return False, TIGHT
    if state == "EXTREME VOLATILITY" or pct > rm.REGIME_EXTREME_STOP_PCT:
        return False, EXTREME
    return True, "OK"


def test_every_regime_returned_is_a_word_the_classifier_can_return():
    model = RiskModel()
    reasons = set()
    for state in STATES:
        for price in PRICES + [None]:
            for stop in STOPS + [None]:
                ok, reason, regime = model.validate_risk_parameters(
                    current_price=price, atr_stop=stop, volatility_state=state)
                assert regime in WORDS, (price, stop, state, ok, reason, regime)
                reasons.add(reason if not reason.startswith("Risk validation error")
                            else "except")
    # Every branch was reached, the except branch included (None is not a
    # number np.isfinite takes), so the check above covered each one.
    assert reasons == {"OK", INVALID, NOT_FINITE, FIFTEEN, TIGHT, EXTREME,
                       "except"}, reasons


def test_no_second_word_in_the_source():
    classify = _method("classify_risk_regime")
    returned = {n.value.value for n in ast.walk(classify)
                if isinstance(n, ast.Return) and isinstance(n.value, ast.Constant)}
    assert returned == WORDS, returned

    validate = _method("validate_risk_parameters")
    constants, names = [], []
    for n in ast.walk(validate):
        if isinstance(n, ast.Return):
            assert isinstance(n.value, ast.Tuple) and len(n.value.elts) == 3, (
                ast.dump(n))
            third = n.value.elts[2]
            if isinstance(third, ast.Constant):
                constants.append(third.value)
            else:
                assert isinstance(third, ast.Name) and third.id == "risk_regime", (
                    ast.dump(third))
                names.append(third.id)
    # Three branches compute no regime; five return the one computed.
    assert constants == ["UNKNOWN RISK"] * 3, constants
    assert len(names) == 5, names

    defaults = []
    for rel in iter_source_files(REPO_ROOT):
        with open(os.path.join(REPO_ROOT, rel), encoding="utf-8") as f:
            tree = ast.parse(f.read())
        for n in ast.walk(tree):
            if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                    and n.func.attr == "get" and len(n.args) == 2
                    and isinstance(n.args[0], ast.Constant)
                    and n.args[0].value == "risk_regime"):
                default = n.args[1]
                assert isinstance(default, ast.Constant), (rel, ast.dump(default))
                defaults.append((rel, default.value))
    assert {rel for rel, _ in defaults} == {
        "core/panel_render.py", "models/decision_model.py",
        "models/signal_router.py"}, defaults
    for rel, value in defaults:
        assert value in WORDS, (rel, value)


def test_a_stop_at_or_below_zero_records_extreme_risk():
    model = RiskModel()
    for state in STATES:
        for price in (100.0, 0.5):
            for stop in (0.0, -0.0001, -5.0, -100.0):
                got = model.validate_risk_parameters(
                    current_price=price, atr_stop=stop, volatility_state=state)
                assert got == (False, INVALID, "EXTREME RISK"), (
                    price, stop, state, got)


def test_the_verdict_and_reason_are_unchanged_on_every_number():
    model = RiskModel()
    seen = set()
    for state in STATES:
        for price in PRICES:
            for stop in STOPS:
                ok, reason, _ = model.validate_risk_parameters(
                    current_price=price, atr_stop=stop, volatility_state=state)
                assert (ok, reason) == _before_entry_20(price, stop, state), (
                    price, stop, state, ok, reason)
                seen.add(reason)
    assert seen == {"OK", INVALID, NOT_FINITE, FIFTEEN, TIGHT, EXTREME}, seen
