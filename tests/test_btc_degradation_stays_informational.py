"""
BTC context must stay informational -- Viktor's ruling, 12 September 2026.

WHAT WAS WRONG

SWEEP ITEM 11 (8 September 2026, c3b0d43, GLM F-6) fixed "BTC-side trend
degradations were computed and discarded" by appending them, as `f"BTC {d}"`,
into the SAME `degradation` list `DecisionModel.evaluate()` reads to cap
`confidence_score` at `DEGRADED_CONFIDENCE_CEILING` (50.0) and gate
`trading_authorized`. (Confidence and the cap left the engine at the
redesign's stage 5, 15 November 2026; `degradation` still gates
`trading_authorized`, which is the half of the ruling that always mattered.) Requested-run 4 (GPT-6 Astra's round-5 report) found
this empirically on 12 September: mocking BTC's own `ta.adx` call to fail --
AERO's own indicators, structure and trend left completely real -- dropped
AERO's `confidence_score` from 78.70 to exactly 50.0 and flipped
`trading_authorized` from true to false, with `missing_inputs` reading only
`["BTC ADX (column absent)"]`. Nothing about AERO's own analysis was
incomplete; the BTC-only context block did that on its own.

That is the opposite of `engine_core.py`'s own comment at the BTC context
assembly: "This NEVER changes BIAS, DECISION, entry, risk, or targets above
... BTC context is additive, never a replacement or distortion of the
AERO-only analysis." Viktor ruled: BTC context is informational, a bonus to
consider, and must never gate AERO's own confidence or trading
authorization -- the same relationship `btc_adjusted_confidence` already has
with the main `confidence_score` (a separate, clearly-labelled number, never
a gate). (N5, 9 October 2026: `btc_adjusted_confidence` is gone, by Viktor's
ruling of 5 October; the BTC block is reference only, and still never a
gate.)

Item 11's own motivation was real, though: a BTC indicator failure should not
be silently dropped with nothing but a log line. So the fix keeps it
recorded -- inside `btc_context["degraded_inputs"]`, which reaches the
decision log -- and stops it from reaching the shared `degradation` list or
the live panel (panel_render.py does not read this field).

This file is the regression guard for both halves: AERO's confidence and
trading_authorized must not move when only BTC's own indicators are
incomplete (the gate removed), and the BTC failure must still be visible
somewhere in the returned decision object (the record item 11 was protecting
kept).
"""

import os
import shutil
import tempfile

import pytest

from conftest import fixture, REPO_ROOT, write_floor_series

SYMBOL = "TESTUSDT"
TIMEFRAME = "4h"
MACRO_TIMEFRAME = "1d"


def _engine_available():
    try:
        import pandas_ta  # noqa: F401
        return True
    except Exception:
        return False


def _write_pinned_set(directory):
    import pandas as pd

    base = pd.read_csv(fixture("ohlcv_clean_4h.csv"))
    # The redesign's stage 3, 15 November 2026: gate 7 reads a turnover, since
    # 27 December 2026 the USDC series', and a run without one is degraded.
    # These tests compare a run with a BTC-only failure against a control
    # that must NOT be degraded, so the series carries the column, by the
    # golden test's rule (volume x close, four decimals), and the USDC series
    # is made from it.
    struct = base.copy()
    struct["quote_volume"] = [round(float(v) * float(c), 4)
                              for v, c in zip(base["volume"], base["close"])]
    struct.to_csv(os.path.join(directory, f"{SYMBOL}_{TIMEFRAME}.csv"), index=False)
    write_floor_series(directory, SYMBOL)

    groups = base.index // 6
    daily = base.groupby(groups).agg(
        timestamp=("timestamp", "first"),
        open=("open", "first"),
        high=("high", "max"),
        low=("low", "min"),
        close=("close", "last"),
        volume=("volume", "sum"),
    ).reset_index(drop=True)
    daily.to_csv(os.path.join(directory, f"{SYMBOL}_{MACRO_TIMEFRAME}.csv"), index=False)

    btc = base.copy()
    for col in ("open", "high", "low", "close"):
        btc[col] = btc[col].to_numpy()[::-1] * 137_000.0
    btc["volume"] = btc["volume"].to_numpy()[::-1] * 3.0
    btc.to_csv(os.path.join(directory, f"BTCUSDT_{TIMEFRAME}.csv"), index=False)


def _run():
    from data.data_fetcher import DataFetcher, data_fetcher
    from models.signal_router import SignalRouter

    tmp = tempfile.mkdtemp(prefix="phase7_btc_isolation_")
    original_url = data_fetcher.base_url
    try:
        _write_pinned_set(tmp)
        data_fetcher.base_url = "http://127.0.0.1:9"
        DataFetcher.set_pinned_source(tmp)
        return SignalRouter().route(symbol=SYMBOL, timeframe=TIMEFRAME)
    finally:
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original_url
        shutil.rmtree(tmp, ignore_errors=True)


def _fail_only_the_btc_regime(monkeypatch):
    """
    BTC's structure regime raises, and the asset's does not: the two frames
    are told apart by price, the synthetic BTC closing above 60,000 and the
    asset below one dollar.

    ENTRY 47, 16 December 2026. This patched compute_trend_readings to report
    a missing ADX on its second call, which was BTC's. The engine no longer
    makes that call: BTC's degraded_inputs names what the section's printed
    lines lacked, and none of them reads ADX. Left as it was, the first test
    below would have passed with nothing failing, so each test now also checks
    that the failure happened.
    """
    from structure.structure import StructureEngine

    real = StructureEngine._detect_regime

    def _inner(self, df):
        if float(df["close"].iloc[-1]) > 1000.0:
            raise RuntimeError("simulated BTC regime failure")
        return real(self, df)

    monkeypatch.setattr(StructureEngine, "_detect_regime", _inner)


NAMED = "structure regime (BTC REGIME not measured)"


def test_a_btc_only_indicator_failure_does_not_move_aeros_confidence_or_gate(monkeypatch):
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    control = _run()
    assert "error" not in control, control.get("error")

    _fail_only_the_btc_regime(monkeypatch)
    degraded_run = _run()
    assert "error" not in degraded_run, degraded_run.get("error")
    assert degraded_run["btc_context"]["degraded_inputs"] == [NAMED], (
        "the BTC failure this test is about did not happen: "
        f"{degraded_run['btc_context']!r}"
    )

    # THE REDESIGN'S STAGE 5, 15 November 2026: this compared AERO's own
    # risk.confidence_score across the two runs, which was the number
    # SWEEP ITEM 11 had let a BTC-only ADX failure drop from 78.70 to exactly
    # 50.0 -- the case that found the defect. Confidence is gone, so what the
    # ruling protects is asserted on the blocks that are left and on all of
    # them at once: a BTC-only failure must change nothing about AERO's own
    # analysis.
    for block in ("bias", "trend", "entry", "risk"):
        assert degraded_run[block] == control[block], (
            f"a BTC-only indicator failure changed AERO's own {block} block. "
            f"BTC context is informational and must never gate it -- "
            f"Viktor's ruling, 12 September 2026.\n"
            f"{degraded_run[block]!r}\nvs control\n{control[block]!r}"
        )
    assert degraded_run["exit"]["action"] == control["exit"]["action"], (
        "a BTC-only indicator failure changed AERO's own action."
    )
    assert degraded_run["degradation"] == control["degradation"], (
        "a BTC-only indicator failure leaked into AERO's own degradation block: "
        f"{degraded_run['degradation']!r} vs control {control['degradation']!r}. "
        "It must not appear in the shared `degradation` list or move "
        "`trading_authorized`."
    )


def test_the_btc_only_failure_is_still_visible_in_the_record(monkeypatch):
    """
    The other half of the ruling: not gating AERO must not mean going back to
    fully silent (the problem SWEEP ITEM 11 existed to fix). It has to show
    up somewhere in the returned decision object, even though nowhere that
    gates AERO or reaches the live panel.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    _fail_only_the_btc_regime(monkeypatch)
    degraded_run = _run()
    assert "error" not in degraded_run, degraded_run.get("error")

    btc = degraded_run["btc_context"]
    assert btc["available"] is True
    assert btc["degraded_inputs"] == [NAMED], (
        "the BTC failure was not recorded anywhere -- silently "
        "dropped again, the exact problem SWEEP ITEM 11 was meant to fix."
    )


def test_the_negative_control_has_no_degraded_inputs():
    """
    A healthy BTC run must report an empty degraded_inputs list, not a
    missing key -- so a consumer can rely on the field always being present
    when btc_context is available.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    control = _run()
    assert "error" not in control, control.get("error")
    assert control["btc_context"]["degraded_inputs"] == []
