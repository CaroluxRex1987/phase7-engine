"""
Entry 33 of the list for after the audit -- the fallback sweep's leftovers --
5 December 2026 (DECISIONS, "Ruling, 5 December 2026 -- entry 33 ...").

The fallback sweep of 13 October 2026 found three defaults it did not change,
each a value standing for "not measured" on a path a healthy run never takes:

1. SignalRouter._build_decision_object read a missing exit_watch,
   degradation, provenance or lineage_record as [] or {}. The engine passes
   all four by subscript, so this served direct callers only, which are tests;
   there an absent degradation told the decision model the run was complete.
   They have no defaults now, and a value of the wrong type is refused.
2. core/engine_core.py read the structure's, the trend readings' and BTC's
   trend readings' "degraded_inputs" with .get(..., []): "nothing degraded"
   when the key was absent. Every return of both functions carries the key,
   so none could fire. They are read directly now, and a return without the
   key ends the run (structure, trend) or the BTC section (BTC), named.
   (Entry 47, 16 December 2026: BTC's is its structure's list now; the
   engine no longer takes BTC's trend readings.)
3. A failed SuperTrend's direction was read as 0.0 and saved as the next
   run's prior state. It is None now, saved as null, and Exit Watch compares
   neither side when either is absent. The failure's recorded consequence
   said "bias loses its SuperTrend factor", a factor gone since the
   redesign's stage 5 (15 November 2026); it no longer does.

No test takes a fixture: run_tests.py calls each with no arguments, and its
not-run count is watched. The engine runs are pinned, need pandas_ta, and write
only under the suite's log directory (tests/conftest.py); the state file one
of them changes is put back as it was.
"""

import ast
import inspect
import io
import json
import os

import pytest

from conftest import REPO_ROOT

ENGINE_CORE = os.path.join(REPO_ROOT, "core", "engine_core.py")
PINNED_DIR = os.path.join(REPO_ROOT, "tests", "fixtures", "pinned")
UNREACHABLE = "http://127.0.0.1:9"
FOUR = (("exit_watch", list), ("degradation", list),
        ("provenance", dict), ("lineage_record", dict))


def _engine_available():
    try:
        import pandas_ta  # noqa: F401
        return True
    except Exception:
        return False


def _pinned_run():
    import core.engine_core as ec
    from data.data_fetcher import DataFetcher, data_fetcher
    original = data_fetcher.base_url
    try:
        data_fetcher.base_url = UNREACHABLE
        DataFetcher.set_pinned_source(PINNED_DIR)
        return ec.Phase7Engine().run(symbol="AEROUSDT", timeframe="4h",
                                     save_chart=False)
    finally:
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original


def _router_call(**overrides):
    from models.signal_router import SignalRouter
    kwargs = dict(
        symbol="TESTUSDT", timeframe="4h",
        bias={}, trend={}, structure={}, entry={}, risk={}, exit_data={},
        macro_bias="NEUTRAL", macro_note="The higher timeframe is neutral.",
        chart_path="",
        exit_watch=[], degradation=[], provenance={}, lineage_record={},
    )
    kwargs.update(overrides)
    return SignalRouter(engine_core=object())._build_decision_object(**kwargs)


# ============================================================
# 1. The router's four inputs have no defaults
# ============================================================

def test_the_four_inputs_have_no_default():
    from models.signal_router import SignalRouter
    params = inspect.signature(SignalRouter._build_decision_object).parameters
    for name, _ in FOUR:
        assert params[name].default is inspect.Parameter.empty, (
            f"{name} has a default again ({params[name].default!r}); an absent "
            f"one would be assembled into the record as if it were measured"
        )


def test_a_value_of_the_wrong_type_is_refused_not_coerced():
    # The control first: the same call with every input of its type
    # assembles (the empty inputs end in the method's own error handling,
    # which returns a dict rather than raising).
    assert isinstance(_router_call(), dict)

    for name, kind in FOUR:
        for wrong in (None, "x", ({} if kind is list else [])):
            try:
                _router_call(**{name: wrong})
            except TypeError as e:
                assert name in str(e), (
                    f"the refusal of {name}={wrong!r} does not name it: {e}")
            else:
                raise AssertionError(
                    f"{name}={wrong!r} was accepted; until entry 33 it was "
                    f"recorded as an empty {kind.__name__}")


# ============================================================
# 2. engine_core reads "degraded_inputs" directly
# ============================================================

def test_engine_core_reads_no_degraded_inputs_with_a_default():
    """Read from the parse tree, so the answer is the same on every platform."""
    with io.open(ENGINE_CORE, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    found = []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == "get" and node.args
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == "degraded_inputs"):
            found.append(node.lineno)
    assert not found, (
        f"core/engine_core.py reads degraded_inputs with .get at line(s) "
        f"{found}: an absent list would read as nothing degraded"
    )


def _without_the_key(real, which_calls):
    calls = []

    def wrapper(*args, **kwargs):
        out = real(*args, **kwargs)
        calls.append(1)
        if len(calls) in which_calls and isinstance(out, dict):
            out = {k: v for k, v in out.items() if k != "degraded_inputs"}
        return out
    return wrapper, calls


def test_a_structure_result_without_degraded_inputs_ends_the_run():
    if not _engine_available():
        pytest.skip("pandas_ta not installed")
    import core.engine_core as ec
    real = ec.calculate_structure
    ec.calculate_structure, calls = _without_the_key(real, {1, 2})
    try:
        decision = _pinned_run()
    finally:
        ec.calculate_structure = real

    assert calls, "the run never reached the structure stage"
    assert "error" in decision, (
        "a structure result without degraded_inputs produced a run with no "
        "error, so it was read as nothing degraded")
    assert decision["error"].startswith("Structure analysis failed"), decision["error"]
    assert "degraded_inputs" in decision["error"], decision["error"]


def test_a_trend_result_without_degraded_inputs_ends_the_run():
    if not _engine_available():
        pytest.skip("pandas_ta not installed")
    import core.engine_core as ec
    real = ec.compute_trend_readings
    ec.compute_trend_readings, calls = _without_the_key(real, {1, 2})
    try:
        decision = _pinned_run()
    finally:
        ec.compute_trend_readings = real

    assert calls, "the run never reached the trend stage"
    assert "error" in decision, (
        "trend readings without degraded_inputs produced a run with no error, "
        "so they were read as nothing degraded")
    assert decision["error"].startswith("Trend readings failed"), decision["error"]


def test_a_btc_structure_result_without_degraded_inputs_makes_btc_unavailable():
    """
    The asset's structure is the first call and BTC's the second (the engine
    computes BTC's section after the asset's). Were that order to change, the
    asset's call would lose the key and the run would end in the structure
    error, which fails the first assertion below rather than passing for
    another reason.

    Entry 47, 16 December 2026: this was BTC's trend readings. The engine no
    longer takes them, and reads the list of BTC's structure, which it had
    read nowhere.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")
    import core.engine_core as ec
    real = ec.calculate_structure
    ec.calculate_structure, calls = _without_the_key(real, {2})
    try:
        decision = _pinned_run()
    finally:
        ec.calculate_structure = real

    assert "error" not in decision, decision.get("error")
    assert len(calls) == 2, f"calculate_structure was called {len(calls)} time(s)"
    assert decision["btc_context"]["available"] is False, (
        "BTC's structure without degraded_inputs left the section "
        "available, read as BTC with nothing degraded")


def test_the_btc_section_is_available_on_the_same_run_untouched():
    """The control for the test above: the pinned run's BTC section is there."""
    if not _engine_available():
        pytest.skip("pandas_ta not installed")
    decision = _pinned_run()
    assert "error" not in decision, decision.get("error")
    assert decision["btc_context"]["available"] is True


# ============================================================
# 3. A failed SuperTrend is not a direction
# ============================================================

def test_a_failed_supertrend_is_saved_as_null_and_its_consequence_is_true():
    if not _engine_available():
        pytest.skip("pandas_ta not installed")
    import core.engine_core as ec
    import indicators.indicators as ind
    from core import config, decision_log

    path = ec.Phase7Engine()._state_path(
        "AEROUSDT", "4h", decision_log.records_dir(config.LOG_DIR, False))
    before = None
    if os.path.exists(path):
        with open(path, "rb") as f:
            before = f.read()

    real = ind.ta.supertrend

    def fails(*args, **kwargs):
        raise RuntimeError("forced by the test")

    ind.ta.supertrend = fails
    try:
        decision = _pinned_run()
        with open(path) as f:
            saved = json.load(f)
    finally:
        ind.ta.supertrend = real
        if before is None:
            if os.path.exists(path):
                os.remove(path)
        else:
            with open(path, "wb") as f:
                f.write(before)

    assert "error" not in decision, decision.get("error")
    assert "supertrend_direction" in saved, sorted(saved)
    assert saved["supertrend_direction"] is None, (
        f"a failed SuperTrend saved {saved['supertrend_direction']!r} as the "
        f"next run's prior direction; until entry 33 it saved 0.0")

    # Entry 71, 20 December 2026: the failure is recorded in the lineage's
    # struct_unread, where it was in `degradation` -- the 4h SuperTrend is
    # read by Exit Watch alone and refuses nothing. Its sentence is the same.
    assert not any(x.startswith("SuperTrend:") for x in decision["degradation"]), (
        decision["degradation"])
    line = [x for x in decision["lineage"]["struct_unread"]
            if x.startswith("SuperTrend:")]
    assert len(line) == 1, decision["lineage"]["struct_unread"]
    assert "bias" not in line[0].lower(), (
        f"the failure's consequence names a bias factor, gone since the "
        f"redesign's stage 5: {line[0]!r}")
    assert "the next run cannot either" in line[0], line[0]


def test_exit_watch_compares_no_supertrend_that_was_not_measured():
    from models.exit_model import build_exit_watch

    def flags(current, prior):
        return [f for f in build_exit_watch(
            {"price_rsi_disagreement": False}, {}, {"raw": "BULLISH"}, 1.0,
            current, 1.1, prior_state={"supertrend_direction": prior})
            if "SuperTrend flipped" in f]

    # The control: two measured directions that differ are a flip.
    assert flags(-1.0, 1.0) == ["SuperTrend flipped from BULLISH to BEARISH since the last run."]
    # This run's SuperTrend failed, or the previous run's did.
    assert flags(None, 1.0) == []
    assert flags(-1.0, None) == []
