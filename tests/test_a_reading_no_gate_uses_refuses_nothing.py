"""
Entry 83 -- DECISIONS, "Ruling, 23 December 2026 -- entry 83: a failed reading
no gate uses is recorded and refuses no trade".

FOUR OF THE FIVE STRUCTURE READINGS DECIDE NOTHING: the swing sequence, the
swing level, the volume sentiment, and, since the structure gate was taken out
on 28 December 2026 (DECISIONS, the ruling of that date), the regime. Until
entry 83 a run in which one of them failed was NO-TRADE (DEGRADED INPUT). It
trades now, and the failure is in lineage.struct_unread, where entry 71 put the
4h SuperTrend's. The fifth, the volume nodes, is read by gates and still
refuses.

 1. Each of the four, failing alone, changes no part of the decision but its
    own reading, the record of the failure, and Exit Watch's line.
 2. The volume nodes, failing alone, refuse the trade.
 3. Exit Watch says which of its checks it could not make: the swing sequence
    (this entry) and the SuperTrend (entry 71, which left it unsaid).
 4. Nothing that decides reads any of the first three, read from the parse
    tree. A new reader fails this, and has to move its reading back to
    degraded_inputs in structure/structure.py. "Regime" is a word that other
    readings carry too, so that nothing reads the structure's is held by a run
    instead: whatever it says, the decision is the same.
 5. A structure result without the list ends the run, as entry 33 has it for
    degraded_inputs.

The failures are forced by making the method raise, which reaches BTC's frame
too: BTC's are warned of, as entry 47 has it, and touch nothing.

No fixtures: run_tests.py calls each test with no arguments (entry 35).
"""

import ast
import copy
import io
import logging
import math
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from conftest import REPO_ROOT
import test_wrong_candles_are_read_for as entry2

# method, the failure's words, its field in the record's structure block
UNREAD = (("_detect_regime", "structure regime", "regime"),
          ("_detect_sequence", "structure sequence", "sequence"),
          ("_detect_swing_structure", "swing structure", "swing_struct"),
          ("_volume_sentiment_simple", "volume sentiment", "volume_sentiment"))
READ_BY_A_GATE = (("_detect_hvn_lvn", "volume node"),)
FORCED = "forced by the test"


class _Warnings(logging.Handler):
    def __init__(self):
        super().__init__(level=logging.WARNING)
        self.lines = []

    def emit(self, record):
        self.lines.append(record.getMessage())


def _decision(method=None):
    """The second pinned decision with one structure method raising."""
    from structure.structure import StructureEngine

    def raising(*args, **kwargs):
        raise RuntimeError(FORCED)

    heard, log = _Warnings(), logging.getLogger("core.engine_core")
    original = getattr(StructureEngine, method) if method else None
    log.addHandler(heard)
    try:
        if method:
            setattr(StructureEngine, method, raising)
        decision = entry2._route(entry2._trade_set())
    finally:
        if method:
            setattr(StructureEngine, method, original)
        log.removeHandler(heard)
    assert not decision.get("error"), decision.get("error")
    return decision, heard.lines


def _what_decides(decision, field):
    """
    The decision without one structure reading and what records it. The regime
    is recorded twice, and is the one of the five that Bitcoin's section prints.
    """
    out = {k: copy.deepcopy(decision[k]) for k in
           ("bias", "macro_bias", "trend", "structure", "entry", "risk", "exit",
            "degradation", "explanation", "btc_context")}
    out["structure"].pop(field)
    if field == "regime":
        out["bias"].pop(field)
        for key in (field, "degraded_inputs"):
            out["btc_context"].pop(key)
    return repr(out)


def test_each_of_the_four_is_recorded_and_the_trade_stands():
    pytest.importorskip("pandas_ta")
    control, heard = _decision()
    assert control["exit"]["action"] == "CONSERVATIVE LONG", control["exit"]
    assert control["lineage"]["struct_unread"] == [], control["lineage"]
    assert not [line for line in heard if "tructure" in line], heard

    for method, words, field in UNREAD:
        decision, heard = _decision(method)
        line = f"{words} detection failed: {FORCED}"
        assert decision["lineage"]["struct_unread"] == [line], (
            method, decision["lineage"]["struct_unread"])
        assert decision["degradation"]["degraded"] is False, (
            method, decision["degradation"])
        assert decision["degradation"]["trading_authorized"] is True, method
        assert _what_decides(decision, field) == _what_decides(control, field), method

        reading = decision["structure"][field]
        absent = (math.isnan(reading) if field == "swing_struct"
                  else reading.startswith("UNKNOWN"))
        assert absent, (method, reading)

        assert [x for x in heard if "tructure" in x] == [
            f"Structure reading failed; no gate uses it, so it refuses nothing: {line}",
            f"BTC context structure failure: {line}"], (method, heard)


def test_the_decision_is_the_same_whatever_the_regime_says():
    """
    28 December 2026: a LONG is taken under a structure that reads as the other
    side's trend, which is what a pullback looks like. Until that day three of
    these four made it NO-TRADE (SIGNAL UNCONFIRMED).
    """
    pytest.importorskip("pandas_ta")
    from structure.structure import StructureEngine

    decided = {}
    original = StructureEngine._detect_regime
    try:
        for says in ("BULLISH TREND", "BEARISH TREND", "NEUTRAL STRUCTURE", "UNKNOWN STRUCTURE"):
            StructureEngine._detect_regime = lambda self, df, says=says: says
            decision, _ = _decision()
            assert decision["structure"]["regime"] == says, decision["structure"]
            assert decision["exit"]["action"] == "CONSERVATIVE LONG", (says, decision["exit"])
            assert decision["entry"]["long_signal_blockers"] == [], (says, decision["entry"])
            decided[says] = _what_decides(decision, "regime")
    finally:
        StructureEngine._detect_regime = original
    assert len(set(decided.values())) == 1, decided


def test_the_volume_nodes_still_refuse_the_trade():
    pytest.importorskip("pandas_ta")
    for method, words in READ_BY_A_GATE:
        decision, _ = _decision(method)
        line = f"{words} detection failed: {FORCED}"
        assert line in decision["degradation"]["missing_inputs"], (
            method, decision["degradation"])
        assert decision["degradation"]["trading_authorized"] is False, method
        assert decision["lineage"]["struct_unread"] == [], (
            method, decision["lineage"]["struct_unread"])
        assert not any(side in decision["exit"]["action"]
                       for side in ("LONG", "SHORT")), (method, decision["exit"])


def test_all_four_at_once_are_four_lines():
    from structure.structure import StructureEngine
    import test_structure_fallbacks as fallbacks

    engine = StructureEngine()
    for method, _, _ in UNREAD:
        setattr(engine, method, fallbacks._boom)
    out = engine.analyze(fallbacks._frame(), current_price=100.0)
    assert out["degraded_inputs"] == [], out["degraded_inputs"]
    assert [line.split(" detection")[0] for line in out["unread"]] == [
        words for _, words, _ in UNREAD], out["unread"]


# --- 3. Exit Watch -----------------------------------------------------------

def _flags(sequence="NONE", supertrend=1.0, prior=None):
    from models.exit_model import build_exit_watch
    return build_exit_watch({}, {"sequence": sequence}, {"raw": "BULLISH"}, 1.0,
                            supertrend, 1.1, prior_state=prior)


def test_exit_watch_names_the_check_it_could_not_make():
    from models.exit_model import SEQUENCE_NOT_READ, SUPERTREND_NOT_READ

    both = {SEQUENCE_NOT_READ, SUPERTREND_NOT_READ}
    # every sequence that is a reading, "NONE" included, says nothing of it
    for sequence in ("NONE", "BULLISH SWING SEQUENCE (HH-HL)",
                     "CHOCH BEARISH (POSSIBLE REVERSAL)"):
        assert not both & set(_flags(sequence)), (sequence, _flags(sequence))
    assert both & set(_flags("UNKNOWN")) == {SEQUENCE_NOT_READ}, _flags("UNKNOWN")
    for prior in (None, {}, {"supertrend_direction": -1.0}):
        flags = _flags(supertrend=None, prior=prior)
        assert both & set(flags) == {SUPERTREND_NOT_READ}, (prior, flags)
        assert not any("flipped" in flag for flag in flags), (prior, flags)
    # a prior run's failure is not this run's
    assert not both & set(_flags(prior={"supertrend_direction": None}))


def test_on_the_engine_path_the_panel_prints_the_line():
    pytest.importorskip("pandas_ta")
    import indicators.indicators as indicators_module
    from core.panel_render import render_panel
    from models.exit_model import SEQUENCE_NOT_READ, SUPERTREND_NOT_READ

    def one_line(decision):
        return " ".join(render_panel(decision).split())

    control, _ = _decision()
    assert "not checked" not in one_line(control)

    failed, _ = _decision("_detect_sequence")
    assert SEQUENCE_NOT_READ in failed["exit_watch"], failed["exit_watch"]
    assert SEQUENCE_NOT_READ in one_line(failed)
    assert SUPERTREND_NOT_READ not in failed["exit_watch"], failed["exit_watch"]

    def raising(*args, **kwargs):
        raise RuntimeError(FORCED)

    original = indicators_module.ta.supertrend
    indicators_module.ta.supertrend = raising
    try:
        failed, _ = _decision()
    finally:
        indicators_module.ta.supertrend = original
    assert SUPERTREND_NOT_READ in one_line(failed)
    assert SEQUENCE_NOT_READ not in failed["exit_watch"], failed["exit_watch"]


# --- 4. nothing that decides reads any of the first three ----------------------

# Who may name each field: the record and Exit Watch, which advises.
MAY_NAME = {"exit_model.py": {"sequence"},
            "signal_router.py": {"sequence", "swing_struct", "volume_sentiment"}}


def _tree(*parts):
    with io.open(os.path.join(REPO_ROOT, *parts), encoding="utf-8") as f:
        return ast.parse(f.read())


def _names_a_field(tree):
    """The three fields' names, as a string, a variable, an argument or an attribute."""
    fields = {field for _, _, field in UNREAD} - {"regime"}
    found = set()
    for node in ast.walk(tree):
        for word in (getattr(node, "value", None), getattr(node, "id", None),
                     getattr(node, "arg", None), getattr(node, "attr", None)):
            if isinstance(word, str) and word in fields:
                found.add(word)
    return found


def test_nothing_that_decides_reads_any_of_the_three():
    models = [f for f in sorted(os.listdir(os.path.join(REPO_ROOT, "models")))
              if f.endswith(".py")]
    assert {"decision_model.py", "entry_model.py", "risk_model.py",
            "bias_engine.py"} <= set(models), models
    for name in models:
        assert _names_a_field(_tree("models", name)) == MAY_NAME.get(name, set()), name

    # In engine_core each is read off the structure result into a name, and
    # that name is used once, in the record's structure block.
    tree = _tree("core", "engine_core.py")
    for variable in ("trend_sequence", "swing_struct", "volume_sentiment"):
        loads = [n for n in ast.walk(tree) if isinstance(n, ast.Name)
                 and n.id == variable and isinstance(n.ctx, ast.Load)]
        assert len(loads) == 1, (variable, [n.lineno for n in loads])


def test_the_scan_sees_a_reader():
    """The control for the scan: each way a model could name one."""
    for source in ('x = structure["sequence"]', 'x = structure.get("swing_struct")',
                   "def gate(volume_sentiment): pass", "gate(sequence=1)",
                   "x = structure.sequence"):
        assert len(_names_a_field(ast.parse(source))) == 1, source
    assert _names_a_field(ast.parse('x = structure["regime"]')) == set()


# --- 5. the list is read directly ----------------------------------------------

def test_a_structure_result_without_the_list_ends_the_run():
    pytest.importorskip("pandas_ta")
    import core.engine_core as engine_core
    real = engine_core.calculate_structure

    def without(*args, **kwargs):
        return {k: v for k, v in real(*args, **kwargs).items() if k != "unread"}

    engine_core.calculate_structure = without
    try:
        decision = entry2._route(entry2._trade_set())
    finally:
        engine_core.calculate_structure = real
    assert decision["error"].startswith("Structure analysis failed"), decision["error"]
    assert "unread" in decision["error"], decision["error"]


def test_an_empty_frame_carries_both_lists():
    import pandas as pd
    from structure.structure import calculate_structure
    out = calculate_structure(pd.DataFrame())
    assert out["unread"] == [] and len(out["degraded_inputs"]) == 1, out
