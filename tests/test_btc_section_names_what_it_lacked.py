"""
Entry 47 -- BTC's section names the readings its own lines went without.

THE DEFECT, read and run at b4c5bce on 16 December 2026, on the pinned set
with one of BTC's readings failing at a time:

- BTC's structure regime failing printed BTC REGIME : UNKNOWN STRUCTURE, which
  is right, and recorded btc_context["degraded_inputs"] as []. Nothing was
  logged either: core/engine_core.py never read that list from BTC's structure.
- BTC's ATR failing printed Vol: UNKNOWN, which is right, beside BROAD MARKET
  STRESS: No. classify_stress answered False for every state but the two
  elevated ones, so a volatility nobody measured was a calm market. The list
  was [] again.
- BTC's ADX failing was named, though no line of the section reads ADX. The
  list was compute_trend_readings's, ADX and RSI, kept for the list alone
  since the redesign's stage 5.

THE RULING (Viktor, 16 December 2026, shape B): the list names what the
section's printed lines lacked, and nothing else; a stress nobody could
classify is recorded as None and prints UNKNOWN; ADX and RSI leave the list
with the call that read them for BTC.

Bitcoin is reference only (the ruling of 5 October 2026, point 7), so every
failure here must leave the asset's own analysis as it was.

No fixtures, so `python run_tests.py` runs every test here as pytest does.
"""

import ast
import io
import json
import logging
import os

import pytest

# Importing conftest points config.LOG_DIR at the suite's own temporary
# directory, under run_tests.py as well as pytest, so these runs write no
# record where the engine keeps its real one.
from conftest import REPO_ROOT

PINNED_DIR = os.path.join(REPO_ROOT, "tests", "fixtures", "pinned")
UNREACHABLE = "http://127.0.0.1:9"

# Between the two pinned series: BTCUSDT_4h closes 53,584.77 to 62,338.69,
# AEROUSDT_4h 0.49 to 0.81.
BTC_PRICE_FLOOR = 1000.0

REGIME = "structure regime (BTC REGIME not measured)"
ATR = "ATR (BTC's volatility and BROAD MARKET STRESS not measured)"
PAIRED = "paired returns (CORRELATION and BTC SENSITIVITY not measured)"

# Entry 75: the kind of consequence add_technical_indicators writes for the
# asset's run, which BTC's frame does not have.
ASSET_CONSEQUENCE = ("the confirmation gate refuses both sides, since no trade "
                     "is taken without an ADX reading")

# As in tests/test_b9_btc_supertrend_is_read_directly.py: exit_watch compares
# against the previous run's state file, and provenance and lineage carry run
# times, so none of the three is compared.
ASSET_SECTIONS = ("bias", "degradation", "entry", "exit", "macro_bias",
                  "risk", "structure", "trend")

# The four structure readings no line of BTC's section prints.
UNPRINTED = ("_detect_sequence", "_detect_hvn_lvn", "_detect_swing_structure",
             "_volume_sentiment_simple")


def _needs_pandas_ta():
    try:
        import pandas_ta  # noqa: F401
    except Exception:
        pytest.skip("pandas_ta not installed")


def _is_btc(frame):
    return float(frame["close"].iloc[-1]) > BTC_PRICE_FLOOR


class _Warnings(logging.Handler):
    def __init__(self):
        super().__init__(level=logging.WARNING)
        self.lines = []

    def emit(self, record):
        self.lines.append(record.getMessage())


def _route(structure_method=None, drop=None, no_correlation=False):
    """
    Route the pinned AEROUSDT set with one of BTC's readings failing.

    structure_method: that method of StructureEngine raises on BTC's frame.
    drop: BTC's frame loses that indicator column and the failure is listed,
    which is what add_technical_indicators returns when every route to it
    failed. no_correlation: the pairing answers "not measured".

    Returns (decision, the warnings core/engine_core.py logged). Everything is
    restored in a finally.
    """
    import core.engine_core as ec
    from data.data_fetcher import DataFetcher, data_fetcher
    from models.signal_router import SignalRouter
    from structure.structure import StructureEngine

    undo = []

    def patch(owner, name, value):
        undo.append((owner, name, getattr(owner, name)))
        setattr(owner, name, value)

    heard = _Warnings()
    log = logging.getLogger("core.engine_core")
    original_url = data_fetcher.base_url
    log.addHandler(heard)
    try:
        if structure_method:
            real_method = getattr(StructureEngine, structure_method)

            def method(self, df, *args, **kwargs):
                if _is_btc(df):
                    raise RuntimeError(f"simulated {structure_method} failure")
                return real_method(self, df, *args, **kwargs)

            patch(StructureEngine, structure_method, method)
        if drop:
            # Imported here: indicators.indicators needs pandas_ta, which
            # these tests skip without, and an import at the top would stop
            # the module's collection instead.
            from indicators.indicators import IndicatorFailure
            real_indicators = ec.add_technical_indicators

            def indicators(df):
                out, failures = real_indicators(df)
                if _is_btc(out):
                    assert drop in out.columns, f"BTC's frame has no {drop}"
                    out = out.drop(columns=[drop])
                    # Entry 75, 21 December 2026: an IndicatorFailure, as
                    # add_technical_indicators returns, carrying the asset's
                    # consequence, which BTC's log line must leave out. It
                    # was a plain string here until then.
                    failures = list(failures) + [IndicatorFailure(
                        drop, "simulated failure", ASSET_CONSEQUENCE)]
                return out, failures

            patch(ec, "add_technical_indicators", indicators)
        if no_correlation:
            patch(ec, "compute_correlation_beta",
                  lambda *a, **k: (float("nan"), float("nan"), 0))
        data_fetcher.base_url = UNREACHABLE
        DataFetcher.set_pinned_source(PINNED_DIR)
        decision = SignalRouter().route(symbol="AEROUSDT", timeframe="4h")
    finally:
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original_url
        log.removeHandler(heard)
        for owner, name, value in reversed(undo):
            setattr(owner, name, value)
    assert "error" not in decision, decision.get("error")
    assert decision["btc_context"]["available"] is True, decision["btc_context"]
    return decision, heard.lines


def _panel_line(decision, prefix):
    from core.panel_render import render_panel
    import re

    panel = re.sub(r"\x1b\[[0-9;]*m", "", render_panel(decision))
    lines = [ln for ln in panel.splitlines() if ln.startswith(prefix)]
    assert len(lines) == 1, f"{prefix!r} is printed {len(lines)} time(s)"
    return lines[0]


def _assert_the_asset_did_not_move(decision, healthy):
    for section in ASSET_SECTIONS:
        # As text: NaN compares unequal to itself.
        a, b = (json.dumps(d[section], sort_keys=True, default=str)
                for d in (decision, healthy))
        assert a == b, f"a BTC-only failure moved the asset's own {section}"


# ======================================================================
# 1. The two functions
# ======================================================================

def test_a_stress_nobody_could_classify_is_not_calm():
    from models.btc_context import classify_stress

    assert classify_stress("EXTREME VOLATILITY") is True
    assert classify_stress("HIGH VOLATILITY") is True
    assert classify_stress("MEDIUM VOLATILITY") is False
    assert classify_stress("LOW VOLATILITY") is False
    for unmeasured in ("UNKNOWN", "", None, "NORMAL"):
        assert classify_stress(unmeasured) is None, (
            f"{unmeasured!r} was classified as {classify_stress(unmeasured)!r}")


def test_every_volatility_the_engine_can_measure_is_classified():
    """
    The four names above are calculate_dynamic_regime's. Were one of its tiers
    renamed, or a fifth added, the stress would quietly read as not measured;
    this walks the ratio across every tier and fails instead.
    """
    import pandas as pd
    from models.bias_engine import calculate_dynamic_regime
    from models.btc_context import classify_stress

    states = set()
    for per_mille in range(1, 101):
        frame = pd.DataFrame({"close": [1000.0], "ATR": [float(per_mille)]})
        state = calculate_dynamic_regime(frame)[1]
        states.add(state)
        assert isinstance(classify_stress(state), bool), (
            f"{state!r} is measured and classify_stress does not know it")
    assert len(states) == 4, sorted(states)

    unmeasured = calculate_dynamic_regime(pd.DataFrame({"close": [1000.0]}))[1]
    assert classify_stress(unmeasured) is None, unmeasured


def test_each_reading_is_named_when_it_is_missing_and_only_then():
    from models.btc_context import name_missing_readings

    measured = ("BEARISH TREND", "LOW VOLATILITY", 0.4)
    assert name_missing_readings(*measured) == []
    # Zero is a correlation a market can have, not an absent one.
    assert name_missing_readings("NEUTRAL STRUCTURE", "HIGH VOLATILITY", 0.0) == []

    nan = float("nan")
    assert name_missing_readings("UNKNOWN STRUCTURE", *measured[1:]) == [REGIME]
    assert name_missing_readings("BEARISH TREND", "UNKNOWN", 0.4) == [ATR]
    assert name_missing_readings(*measured[:2], nan) == [PAIRED]
    assert name_missing_readings("UNKNOWN STRUCTURE", "UNKNOWN", nan) == [
        REGIME, ATR, PAIRED]


def test_the_router_carries_an_unmeasured_stress_as_none():
    from models.signal_router import SignalRouter

    block = {"available": True, "raw": "BULLISH", "detailed": "BULLISH",
             "regime": "BULLISH TREND", "volatility": "UNKNOWN",
             "correlation": 0.4, "correlation_label": "MODERATE POSITIVE",
             "beta": 1.0, "n_observations": 30, "degraded_inputs": [ATR]}
    for stress in (None, True, False):
        merged = SignalRouter(engine_core=object())._merge_btc_context(
            dict(block, broad_market_stress=stress))
        assert merged["broad_market_stress"] is stress, (stress, merged)
        assert merged["degraded_inputs"] == [ATR]


def test_the_trend_readings_are_taken_for_the_asset_alone():
    """
    Read from the parse tree, so the answer is the same on every platform.
    The second call was BTC's, kept for a list of two inputs no line of BTC's
    section reads.
    """
    with io.open(os.path.join(REPO_ROOT, "core", "engine_core.py"),
                 encoding="utf-8") as f:
        tree = ast.parse(f.read())
    calls = [n.lineno for n in ast.walk(tree)
             if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
             and n.func.id == "compute_trend_readings"]
    assert len(calls) == 1, f"compute_trend_readings is called at {calls}"


# ======================================================================
# 2. On the engine's path, one BTC reading failing at a time
# ======================================================================

def test_control_a_healthy_run_names_nothing_and_classifies_the_stress():
    _needs_pandas_ta()
    decision, warned = _route()
    btc = decision["btc_context"]
    assert btc["degraded_inputs"] == [], btc
    assert isinstance(btc["broad_market_stress"], bool), btc
    assert not [w for w in warned if "BTC" in w], warned


def test_a_failed_btc_regime_is_named_in_the_record_and_the_log():
    _needs_pandas_ta()
    healthy, _ = _route()
    decision, warned = _route(structure_method="_detect_regime")
    btc = decision["btc_context"]
    assert btc["regime"] == "UNKNOWN STRUCTURE", btc
    assert btc["degraded_inputs"] == [REGIME], btc
    assert [w for w in warned if w.startswith("BTC context structure failure: ")
            and "simulated _detect_regime failure" in w], warned
    assert "UNKNOWN STRUCTURE" in _panel_line(decision, "BTC REGIME")
    _assert_the_asset_did_not_move(decision, healthy)


def test_a_failed_btc_atr_is_named_and_the_stress_is_not_no():
    _needs_pandas_ta()
    healthy, _ = _route()
    decision, warned = _route(drop="ATR")
    btc = decision["btc_context"]
    assert btc["volatility"] == "UNKNOWN", btc
    assert btc["broad_market_stress"] is None, btc
    assert btc["degraded_inputs"] == [ATR], btc
    assert [w for w in warned if w.startswith("BTC context indicator failure: ATR")], warned
    assert _panel_line(decision, "BROAD MARKET STRESS") == "BROAD MARKET STRESS: UNKNOWN"
    _assert_the_asset_did_not_move(decision, healthy)


def test_an_unpaired_correlation_is_named():
    _needs_pandas_ta()
    decision, _ = _route(no_correlation=True)
    btc = decision["btc_context"]
    assert btc["correlation"] is None and btc["n_observations"] == 0, btc
    assert btc["degraded_inputs"] == [PAIRED], btc


def test_a_failure_no_btc_line_reads_is_logged_and_not_named():
    _needs_pandas_ta()
    healthy, _ = _route()
    for column in ("ADX", "RSI"):
        decision, warned = _route(drop=column)
        assert decision["btc_context"] == healthy["btc_context"], column
        assert [w for w in warned
                if w.startswith(f"BTC context indicator failure: {column}")], warned
    for method in UNPRINTED:
        decision, warned = _route(structure_method=method)
        assert decision["btc_context"] == healthy["btc_context"], method
        assert [w for w in warned if w.startswith("BTC context structure failure: ")
                and f"simulated {method} failure" in w], (method, warned)


# ======================================================================
# 3. Entry 75, 21 December 2026: BTC's warning names no consequence
# ======================================================================

def test_a_btc_indicator_warning_names_the_failure_and_not_the_assets_consequence():
    """
    add_technical_indicators ends each failure with what the ASSET's run loses
    by it, and the BTC block logged that text for BTC's frame: "... the
    confirmation gate refuses both sides ..." on a run whose gate had read the
    asset's ADX and refused nothing for it. The line now names the indicator
    and the reason only.
    """
    _needs_pandas_ta()
    for column in ("ADX", "RSI", "ATR"):
        decision, warned = _route(drop=column)
        lines = [w for w in warned
                 if w.startswith(f"BTC context indicator failure: {column}")]
        assert lines == [f"BTC context indicator failure: {column}: simulated failure"], (
            column, warned)
        assert not [w for w in warned if ASSET_CONSEQUENCE in w], (column, warned)
