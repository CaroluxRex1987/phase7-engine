"""
Entry 29 -- the stop's volatility state is named, never supplied by a default.

PHASE7_NEXT.md, "Found after 22 September", "`calculate_stop_targets` still
defaults `volatility_state` to `"NORMAL"`" (found by Claude scoping fix 3,
6 October 2026), sorted on 19 October as entry 29: unreachable default,
Viktor (shape), S, wave 2 (DECISIONS, "Ruling, 19 October 2026 -- the list
for after the audit, sorted ..."). Its shape was ruled at 10:11 on
3 December 2026, by Viktor agreeing to Claude's suggestion (DECISIONS,
"Ruling, 3 December 2026 -- entry 29 ...").

WHAT WAS WRONG

calculate_stop_targets defaulted volatility_state to "NORMAL", a state
calculate_dynamic_regime never produces, and gave every state but HIGH, LOW
and EXTREME VOLATILITY the factor 1.0: MEDIUM VOLATILITY by falling through,
and with it any word at all, so an unknown volatility got the medium stop.
Fix 3 (6 October) removed the same default from validate_risk_parameters;
the stop was not fix 3's to change.

THE FIX

volatility_state has no default. MEDIUM VOLATILITY's 1.0 is named, and any
other state is refused, after the checks on the price, the ATR and the side,
so their messages keep their precedence. The function's except turns the
refusal into "No risk plan can be produced".

On the engine's own path no decision moves: its one call passes
calculate_dynamic_regime's state, read from the same bar of the same frame as
the close and ATR, and that state is none of the four only where those are
not finite positive numbers, which the checks before it refuse first.

WHAT THESE TESTS HOLD

1. volatility_state is keyword-only with no default, and a call without it
   is refused by Python, naming it.
2. The control: each of the four states gets its own factor, MEDIUM
   VOLATILITY exactly 1.0, on both sides.
3. Any other state -- the old default, the engine's UNKNOWN, near-misses,
   None -- is refused on both sides, with the error that says no risk plan
   can be produced, naming the state.
4. A price, ATR or side the checks before it refuse keeps its own message
   when the state is unknown too.
5. Read from the parse tree: the states calculate_stop_targets names are
   exactly the ones calculate_dynamic_regime produces, less UNKNOWN. A new
   state there fails here, before it can end a live run with no plan.
6. Read from the parse tree: the engine's one call passes the state
   calculate_dynamic_regime returned for the frame its close and ATR come
   from.

All fixture-free, so run_tests.py runs them too. None needs pandas_ta.
"""

import ast
import inspect
import math
import os

import pytest

from models import risk_model as rm
from models.risk_model import RiskModel


REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PRICE = 100.0
ATR = 2.0

FACTOR = {
    "LOW VOLATILITY": rm.VOL_MULT_LOW,
    "MEDIUM VOLATILITY": 1.0,
    "HIGH VOLATILITY": rm.VOL_MULT_HIGH,
    "EXTREME VOLATILITY": rm.VOL_MULT_EXTREME,
}

NOT_STATES = ("NORMAL", "UNKNOWN", "MEDIUM", "medium volatility",
              "MEDIUM VOLATILITY ", "", None)


def _stop(side, state, price=PRICE, atr=ATR):
    return RiskModel().calculate_stop_targets(
        current_price=price, atr_val=atr, side=side, volatility_state=state)


def _raised(call):
    try:
        call()
    except Exception as exc:  # noqa: BLE001 -- the type is asserted
        return exc
    return None


def _tree(*parts):
    path = os.path.join(REPO_ROOT, *parts)
    with open(path, "rb") as f:
        return ast.parse(f.read().decode("utf-8"))


def _function(tree, name):
    found = [node for node in ast.walk(tree)
             if isinstance(node, ast.FunctionDef) and node.name == name]
    assert len(found) == 1, (name, len(found))
    return found[0]


# ======================================================================
# 1. No default
# ======================================================================

def test_the_volatility_state_has_no_default():
    """
    It defaulted to "NORMAL". The stop's one volatility input is never
    supplied by a default, as fix 3 ruled for validate_risk_parameters.
    """
    param = inspect.signature(
        RiskModel.calculate_stop_targets).parameters["volatility_state"]
    assert param.kind is inspect.Parameter.KEYWORD_ONLY, param.kind
    assert param.default is inspect.Parameter.empty, param.default

    exc = _raised(lambda: RiskModel().calculate_stop_targets(
        current_price=PRICE, atr_val=ATR, side="LONG"))
    assert isinstance(exc, TypeError), repr(exc)
    assert "volatility_state" in str(exc), str(exc)


# ======================================================================
# 2. The four states, each its own factor
# ======================================================================

def test_each_state_the_engine_produces_gets_its_own_factor():
    for state, factor in FACTOR.items():
        for side in ("LONG", "SHORT"):
            stop, _, _, _ = _stop(side, state)
            distance = ATR * rm.ATR_STOP_MULT * factor
            want = PRICE - distance if side == "LONG" else PRICE + distance
            assert math.isclose(stop, want, rel_tol=0, abs_tol=1e-12), (
                state, side, stop, want)
    # MEDIUM VOLATILITY is the base multiplier, unscaled.
    long_stop, _, _, _ = _stop("LONG", "MEDIUM VOLATILITY")
    assert math.isclose(PRICE - long_stop, ATR * rm.ATR_STOP_MULT,
                        rel_tol=0, abs_tol=1e-12), long_stop


# ======================================================================
# 3. Any other state is refused
# ======================================================================

def test_any_other_state_is_refused_on_both_sides():
    """
    Until entry 29 each of these got the medium stop. A stop distance is not
    invented for a volatility nobody measured, as none is invented for a
    missing ATR (sequence item 9a).
    """
    for state in NOT_STATES:
        for side in ("LONG", "SHORT"):
            exc = _raised(lambda: _stop(side, state))
            assert isinstance(exc, ValueError), (state, side, repr(exc))
            message = str(exc)
            assert "No risk plan can be produced" in message, (state, message)
            assert repr(state) in message, (state, message)


# ======================================================================
# 4. The checks before it keep their messages
# ======================================================================

def test_the_input_checks_keep_their_messages_when_the_state_is_unknown():
    """
    The refusal comes after the checks on the price, the ATR and the side,
    so an input they refuse is refused for its own reason. The engine's own
    UNKNOWN arises only from a close or ATR those checks refuse.
    """
    cases = (
        (dict(current_price=PRICE, atr_val=float("nan"), side="LONG"),
         "Non-finite price or ATR"),
        (dict(current_price=float("inf"), atr_val=ATR, side="SHORT"),
         "Non-finite price or ATR"),
        (dict(current_price=PRICE, atr_val=ATR, side="NEUTRAL"),
         "neither LONG nor SHORT"),
        (dict(current_price=0.0, atr_val=ATR, side="LONG"),
         "Invalid price or ATR values"),
        (dict(current_price=PRICE, atr_val=-1.0, side="SHORT"),
         "Invalid price or ATR values"),
    )
    for kwargs, expected in cases:
        for state in ("UNKNOWN", "NORMAL", None):
            exc = _raised(lambda: RiskModel().calculate_stop_targets(
                volatility_state=state, **kwargs))
            assert isinstance(exc, ValueError), (kwargs, state, repr(exc))
            assert expected in str(exc), (kwargs, state, str(exc))
            assert "volatility state" not in str(exc), (kwargs, state, str(exc))


# ======================================================================
# 5. The names match the engine's states
# ======================================================================

def _states_the_engine_produces():
    func = _function(_tree("models", "bias_engine.py"),
                     "calculate_dynamic_regime")
    states = set()
    for node in ast.walk(func):
        if isinstance(node, ast.Assign):
            if (any(isinstance(t, ast.Name) and t.id == "volatility_mode"
                    for t in node.targets)
                    and isinstance(node.value, ast.Constant)):
                states.add(node.value.value)
        elif isinstance(node, ast.Return) and isinstance(node.value, ast.Tuple):
            second = node.value.elts[1]
            if isinstance(second, ast.Constant):
                states.add(second.value)
    return states


def _states_the_stop_names():
    func = _function(_tree("models", "risk_model.py"), "calculate_stop_targets")
    names = set()
    for node in ast.walk(func):
        if (isinstance(node, ast.Compare)
                and isinstance(node.left, ast.Name)
                and node.left.id == "volatility_state"):
            assert all(isinstance(op, ast.Eq) for op in node.ops), ast.dump(node)
            for comparator in node.comparators:
                assert isinstance(comparator, ast.Constant), ast.dump(node)
                names.add(comparator.value)
    return names


def test_the_states_named_are_the_states_the_engine_produces():
    produced = _states_the_engine_produces()
    assert "UNKNOWN" in produced, produced
    assert len(produced) == 5, produced
    named = _states_the_stop_names()
    assert named == produced - {"UNKNOWN"}, (
        f"calculate_stop_targets names {sorted(named)}; "
        f"calculate_dynamic_regime produces {sorted(produced)}")
    assert named == set(FACTOR), (sorted(named), sorted(FACTOR))


# ======================================================================
# 6. The engine passes the state it read
# ======================================================================

def test_the_engine_passes_the_state_it_read_from_the_same_frame():
    run = _tree("core", "engine_core.py")

    calls = [node for node in ast.walk(run)
             if isinstance(node, ast.Call)
             and isinstance(node.func, ast.Attribute)
             and node.func.attr == "calculate_stop_targets"]
    assert len(calls) == 1, len(calls)
    keywords = {kw.arg: kw.value for kw in calls[0].keywords}
    state = keywords.get("volatility_state")
    assert isinstance(state, ast.Name) and state.id == "volatility_mode", (
        ast.dump(state) if state is not None else None)

    # volatility_mode is assigned once, the second of what
    # calculate_dynamic_regime returns for df_struct.
    sources = []
    for node in ast.walk(run):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if (isinstance(target, ast.Tuple)
                        and any(isinstance(e, ast.Name)
                                and e.id == "volatility_mode"
                                for e in target.elts)):
                    sources.append((target, node.value))
                elif isinstance(target, ast.Name) and target.id == "volatility_mode":
                    sources.append((target, node.value))
    assert len(sources) == 1, len(sources)
    target, value = sources[0]
    assert isinstance(target, ast.Tuple), ast.dump(target)
    assert [getattr(e, "id", None) for e in target.elts][1] == "volatility_mode"
    assert (isinstance(value, ast.Call)
            and isinstance(value.func, ast.Name)
            and value.func.id == "calculate_dynamic_regime"), ast.dump(value)
    assert [getattr(a, "id", None) for a in value.args] == ["df_struct"], (
        ast.dump(value))

    # The close and ATR passed with it come from df_struct's last row.
    for name, column in (("current_price", "close"), ("atr_val", "ATR")):
        assigned = [node.value for node in ast.walk(run)
                    if isinstance(node, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == name
                            for t in node.targets)]
        assert len(assigned) == 1, (name, len(assigned))
        text = ast.unparse(assigned[0])
        assert text == f"float(df_struct['{column}'].iloc[-1])", (name, text)
