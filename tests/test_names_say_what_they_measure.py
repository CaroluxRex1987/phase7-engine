"""
Wave 3, 17 December 2026 -- four names say what the engine measures.

WHAT WAS THERE

- StructureEngine.REGIME_HYSTERESIS_THRESHOLD is a dead band. The regime has
  no memory of the run before, so there is nothing for hysteresis to hold
  (round 8's F9(1), 12 October 2026; entry 32 of the list).
- trend.momentum_divergence and trend.divergence_direction compare this
  candle's close and RSI with the close and RSI four candles back: two
  points, not highs against highs (B4, 14 October 2026; entry 18).
- config.VWMA_LENGTH is the volume-spike guard's window. The engine has
  computed no VWMA since the redesign's stage 7, 21 November 2026, which
  recorded the name and did not change it.

THE RULING

Viktor's, 00:18 on 17 December 2026, by agreeing to Claude's suggestion
(DECISIONS, "Ruling, 17 December 2026 -- wave 3 ..."): REGIME_DEAD_BAND,
price_rsi_disagreement, disagreement_direction and VOLUME_SPIKE_WINDOW. No
value, score or action moves. Records written before that day keep the old
names and are not edited.

WHY THIS FILE

A rename can go wrong in two ways that nothing else here would name. An old
name can survive in one place, so that a dict is written under one key and
read under another: models/exit_model.py and models/signal_router.py read
the trend block with .get, so a missed key there is a default and not an
error. And a constant renamed where it is declared but not where it is read
leaves a setting that sets nothing. So the old names are searched for in the
parse tree, and each renamed setting is changed and its reader watched.

No fixtures, so run_tests.py runs every test here; only the spike guard's
needs pandas_ta.
"""

import ast
import os
import sys

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

RENAMED = {
    "REGIME_HYSTERESIS_THRESHOLD": "REGIME_DEAD_BAND",
    "momentum_divergence": "price_rsi_disagreement",
    "divergence_direction": "disagreement_direction",
    "VWMA_LENGTH": "VOLUME_SPIKE_WINDOW",
}


def _engine_available():
    try:
        import pandas_ta  # noqa: F401
        return True
    except Exception:
        return False


# --- 1. no old name is left -------------------------------------------------

def _docstrings(tree):
    """The ids of the string nodes that are docstrings, which may name history."""
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef,
                             ast.AsyncFunctionDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                out.add(id(first.value))
    return out


def _names_and_strings(tree):
    """(line, text) for every name and every string that is not a docstring."""
    docs = _docstrings(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            yield node.lineno, node.id
        elif isinstance(node, ast.Attribute):
            yield node.lineno, node.attr
        elif isinstance(node, ast.arg):
            yield node.lineno, node.arg
        elif isinstance(node, ast.keyword) and node.arg:
            yield node.value.lineno, node.arg
        elif (isinstance(node, ast.Constant) and isinstance(node.value, str)
              and id(node) not in docs):
            yield node.lineno, node.value


def _old_names(tree):
    return sorted((line, old) for line, text in _names_and_strings(tree)
                  for old in RENAMED if old in text)


def _engine_trees():
    from core.code_fingerprint import iter_source_files

    for path in iter_source_files():
        with open(path, "rb") as fh:
            yield path, ast.parse(fh.read().decode("utf-8"))


def test_no_engine_file_uses_an_old_name():
    """The files code_hash reads. Comments and docstrings may name history."""
    read, left = 0, []
    for path, tree in _engine_trees():
        read += 1
        left += [f"{path}:{line}: {old} (now {RENAMED[old]})"
                 for line, old in _old_names(tree)]
    assert read > 20, f"only {read} engine files were read"
    assert not left, "an old name is still in use:\n  " + "\n  ".join(left)


def test_the_search_for_old_names_can_fail():
    """The control: each way a name can be used, and the two that are history."""
    for old in RENAMED:
        for code in (f"{old} = 1", f"x = self.{old}", f"def f({old}): pass",
                     f"f({old}=1)", f"x = d['{old}']", f"x = ['StructureEngine.{old}']",
                     f"x = f'the {old} is {{y}}'", f"class C:\n    {old}: bool"):
            assert _old_names(ast.parse(code)), code
        for code in (f"# {old}", f'"""{old}"""', f'def f():\n    """{old}"""'):
            assert not _old_names(ast.parse(code)), code


def test_no_sentence_calls_the_disagreement_a_divergence():
    """
    What B4's ruling said of the sentences and one had escaped: the failure
    of RSI told the operator that "the momentum divergence cannot be read".
    A sentence that named a reading the record no longer has would send its
    reader looking for it.
    """
    said = [f"{path}:{line}: {text[:80]!r}"
            for path, tree in _engine_trees()
            for line, text in _names_and_strings(tree)
            if "divergence" in text.lower()]
    assert not said, "a name or a sentence still says divergence:\n  " + "\n  ".join(said)


# --- 2. the new names are what the record carries ---------------------------

def test_the_settings_are_recorded_under_the_new_names():
    from core import config
    from core.decision_log import config_snapshot, module_snapshot

    settings = config_snapshot(config, "TESTUSDT")
    assert settings["VOLUME_SPIKE_WINDOW"] == 20, settings
    assert "VWMA_LENGTH" not in settings

    structure = module_snapshot()["structure.structure"]
    assert structure == {"StructureEngine.REGIME_DEAD_BAND": 0.0015}, structure


def _frame(closes, rsis=None, volumes=None):
    closes = np.asarray(closes, dtype=float)
    frame = pd.DataFrame({
        "open": closes, "high": closes * 1.001, "low": closes * 0.999,
        "close": closes,
        "volume": np.full(len(closes), 1000.0) if volumes is None else volumes,
    })
    if rsis is not None:
        frame["RSI"] = np.asarray(rsis, dtype=float)
        frame["ADX"] = 30.0
    return frame


def test_every_return_of_the_trend_readings_carries_the_new_keys():
    """
    The three ways compute_trend_readings can return: a reading, no frame,
    and an exception. The contract declares the same two names.
    """
    from core.decision_contract import TrendBlock
    from indicators.trend_readings import compute_trend_readings

    closes = [100.0] * 25 + [100.0, 101.0, 102.0, 103.0, 104.0]
    rsis = [50.0] * 25 + [60.0, 58.0, 56.0, 54.0, 52.0]
    read = compute_trend_readings(_frame(closes, rsis))
    assert read["price_rsi_disagreement"] is True, read
    assert read["disagreement_direction"] == "BEARISH", read

    raised = compute_trend_readings(_frame(closes, rsis).drop(columns=["close"]))
    assert any("KeyError" in note for note in raised["degraded_inputs"]), raised

    keys = {"price_rsi_disagreement", "disagreement_direction"}
    for out in (read, compute_trend_readings(None), raised):
        assert set(out) == keys | {"adx", "degraded_inputs"}, out
    assert set(TrendBlock.__annotations__) == keys, TrendBlock.__annotations__


def test_the_gate_and_the_exit_watch_read_what_the_trend_readings_write():
    """
    The block compute_trend_readings returns, handed on as the engine hands
    it on. A reader left on an old key would take the default and find no
    disagreement here.
    """
    from indicators.trend_readings import compute_trend_readings
    from models.entry_model import generate_entry_signals
    from models.exit_model import build_exit_watch

    closes = [100.0] * 25 + [100.0, 101.0, 102.0, 103.0, 104.0]
    rsis = [50.0] * 25 + [60.0, 58.0, 56.0, 54.0, 52.0]
    trend = compute_trend_readings(_frame(closes, rsis))

    signals = generate_entry_signals(
        structure_regime="BULLISH TREND",
        price_rsi_disagreement=trend["price_rsi_disagreement"],
        disagreement_direction=trend["disagreement_direction"],
        adx=trend["adx"], macro_bias="NEUTRAL", floor_turnover=50_000.0)
    assert signals["long_signal_blockers"] == [
        "a bearish price/RSI disagreement over four candles points against "
        "the trade"], signals

    flags = build_exit_watch(trend, {}, {"raw": "BULLISH"}, 1.0, 1.0, 1.1)
    hits = [f for f in flags if f.startswith("Price and RSI disagree")]
    assert len(hits) == 1 and "(bearish)" in hits[0], flags


# --- 3. each renamed setting still sets something ---------------------------

def test_the_spike_guard_reads_the_window_under_its_new_name():
    """A spike ten candles back is inside 20 and outside 5."""
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    from core import config
    from indicators.indicators import add_technical_indicators

    volumes = np.full(120, 1000.0)
    volumes[-10] = 1_000_000.0
    closes = 100.0 + np.sin(np.arange(120) / 5.0)

    def spikes():
        _, failures = add_technical_indicators(
            _frame(closes, volumes=volumes), inplace=False)
        return [str(f) for f in failures if "carries volume" in str(f)]

    original = config.VOLUME_SPIKE_WINDOW
    try:
        assert original == 20 and len(spikes()) == 1, spikes()
        config.VOLUME_SPIKE_WINDOW = 5
        assert spikes() == []
    finally:
        config.VOLUME_SPIKE_WINDOW = original


def test_the_regime_reads_the_dead_band_under_its_new_name():
    """A gap of +0.30% is a trend at 0.15% and neutral at 0.50%."""
    from structure.structure import StructureEngine

    # Ten closes at 100, then five at x: the mean of the last five is x and
    # the mean of the last fifteen (1000 + 5x) / 15.
    gap = 0.0030
    x = 1000.0 * (1 + gap) / (15 - 5 * (1 + gap))
    frame = _frame([100.0] * 10 + [x] * 5)

    engine = StructureEngine()
    assert engine._detect_regime(frame) == "BULLISH TREND"
    engine.REGIME_DEAD_BAND = 0.0050
    assert engine._detect_regime(frame) == "NEUTRAL STRUCTURE"
