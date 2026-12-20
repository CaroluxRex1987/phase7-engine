"""
Finding 3 — Item 13: partially invalid indicator columns can pass without
degradation.

THE FINDING, AND WHY IT SURVIVED FOUR MONTHS OF REMEDIATION

This was one of the independent audit's five Criticals and the only one never
worked on. It was not in PHASE7_NEXT.md's sequence (that record moved to
docs/PHASE7_HISTORY.md on 18 September 2026), it had no ruling recorded
against it, and the roadmap's claim that "remediation of the audit's five
Criticals is complete" was wrong from 31 August until 1 September 2026. It was
found by reading the audit report itself rather than the roadmap written from
it.

WHAT THE AUDIT QUOTED

    atr = clean_series(ta.atr(...), method="forward_fill")
    if atr is None or atr.isna().all():
        raise ValueError("pandas_ta returned no usable ATR")

"The guard detects only an entirely NaN series. A series with a valid prefix
and a NaN at the decision bar is accepted."

WHAT MADE IT INVISIBLE

`clean_series(method="forward_fill")` runs `.ffill()`, which fills every gap
after the first valid value — including a gap at the last row. So the guard
could not fire even in principle for the case that matters: by the time it
ran, the missing decision-bar value had already been replaced by the previous
bar's number. `.isna().all()` on a series with 299 good values is False no
matter what happened at row 300.

The engine then read `.iloc[-1]` and got a real number, computed from a real
bar — the wrong bar. No failure recorded, no degradation, no cap on
confidence, a full risk plan printed.

THE CLASS, WHICH IS LARGER THAN THE TWO INSTANCES THE AUDIT NAMED

The audit named ATR and SuperTrend direction. Injecting a trailing NaN into
each indicator in turn, before the fix:

    indicator    failure recorded?    decision row == prior bar
    atr          []                   YES (stale)
    rsi          []                   YES (stale)
    adx          []                   YES (stale)
    supertrend   []                   YES (stale)
    ema          []                   YES (stale)

Every one. It was a property of the guard, not of any indicator, so the guard
is now one function — indicators.unusable_reason — and every caller asks it.
Two indicators had no guard at all to fix: the SuperTrend LEVEL (only its
direction was checked) and both EMAs.

The same trailing fill was also running on the raw OHLCV columns, one layer
further up, turning a truncated final candle into a synthetic bar that
repeated the previous close. data/validation.py rejects NaN OHLCV before the
production path reaches that loop — verified, see
test_a_missing_final_candle_is_not_forward_filled — so that half was defence
in depth rather than a live hole.

AND THE CONSUMERS, WHICH WERE FABRICATING WHAT ITEM 9a REMOVED

Item 9a deleted the invented constants from the producer and left them in the
readers. Two of them awarded the MAXIMUM score for a measurement never taken:

    entry_model.py  rsi = safe_float(df["RSI"].iloc[-1], 50.0)
                    50 is inside the 40-60 band -> 15 of 15, top marks
    entry_model.py  hvn = safe_float(df["HVN"].iloc[-1], close)
                    close makes |close-hvn|/close exactly 0 -> 12 of 12

The second is byte-for-byte the defect item 3 fixed for VWMA, sitting
untouched forty lines below the fix. Rule 22 of docs/PHASE7_DECISIONS.md's
list ("Fixing the instance you found does not close the item"), applied to the
item that wrote it. Cited here as rule 18 until 20 September 2026: the same
commit that wrote this docstring, 108cc9f, renumbered the list.
"""

import os
import numpy as np
import pandas as pd
import pytest

PINNED_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "fixtures", "pinned")
UNREACHABLE = "http://127.0.0.1:1"


def _engine_available():
    try:
        import pandas_ta  # noqa: F401
        return True
    except Exception:
        return False


def _pinned_frame():
    from data.data_fetcher import DataFetcher, data_fetcher
    original = data_fetcher.base_url
    try:
        data_fetcher.base_url = UNREACHABLE
        DataFetcher.set_pinned_source(PINNED_DIR)
        return data_fetcher.get_tf("AEROUSDT", "4h", limit=300)
    finally:
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original


def _trailing_nan(real):
    """Wrap a pandas_ta function so its output has no value at the last bar."""
    def wrapped(*a, **k):
        out = real(*a, **k)
        if out is None:
            return out
        out = out.copy()
        if hasattr(out, "columns"):
            out.iloc[-1, :] = np.nan
        else:
            out.iloc[-1] = np.nan
        return out
    return wrapped


# ============================================================
# clean_series: the trailing edge
# ============================================================

def test_clean_series_no_longer_fills_the_decision_bar():
    """
    The mechanism the whole finding rests on.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    from indicators.indicators import clean_series

    s = pd.Series([1.0] * 10 + [np.nan])
    out = clean_series(s, method="forward_fill")

    assert pd.isna(out.iloc[-1]), (
        f"a trailing NaN was filled with {out.iloc[-1]!r}.\n"
        "That value is the previous bar's, standing in for the bar the "
        "decision is made on, and every guard downstream tests isna().all(), "
        "which such a series can never satisfy."
    )


def test_clean_series_still_fills_interior_gaps():
    """
    The control, and the limit of the change.

    An interior gap filled forward is the last real observation carried across
    it, and a real value follows. Nothing follows the trailing edge — that is
    the whole distinction.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    from indicators.indicators import clean_series

    s = pd.Series([1.0, np.nan, np.nan, 4.0, 5.0])
    out = clean_series(s, method="forward_fill")

    assert out.tolist() == [1.0, 1.0, 1.0, 4.0, 5.0], out.tolist()


def test_clean_series_still_leaves_leading_warmup_alone():
    """Sequence item 15's rule, unchanged by this one."""
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    from indicators.indicators import clean_series

    s = pd.Series([np.nan, np.nan, 3.0, 4.0])
    out = clean_series(s, method="forward_fill")

    assert pd.isna(out.iloc[0]) and pd.isna(out.iloc[1]), out.tolist()
    assert out.iloc[2] == 3.0 and out.iloc[3] == 4.0, out.tolist()


# ============================================================
# The shared guard
# ============================================================

def test_unusable_reason_names_each_way_a_series_fails():
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    from indicators.indicators import unusable_reason

    assert unusable_reason(None, "X") is not None
    assert unusable_reason(pd.Series(dtype=float), "X") is not None
    assert unusable_reason(pd.Series([np.nan, np.nan]), "X") is not None

    trailing = unusable_reason(pd.Series([1.0, 2.0, np.nan]), "X")
    assert trailing is not None, (
        "a series with a valid prefix and no value at the decision bar was "
        "reported usable — this is the finding itself"
    )
    assert "decision bar" in trailing, trailing

    assert unusable_reason(pd.Series([1.0, 2.0, 3.0]), "X") is None


def test_unusable_reason_rejects_a_non_finite_decision_bar():
    """Infinity is not a reading either, and isna() does not catch it."""
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    from indicators.indicators import unusable_reason

    assert unusable_reason(pd.Series([1.0, 2.0, np.inf]), "X") is not None


# ============================================================
# The producers
# ============================================================

def test_an_indicator_with_no_fallback_reports_a_missing_decision_bar():
    """
    ADX and SuperTrend have no second computation route, so a missing value at
    the decision bar is a real loss and must be reported as one.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    import indicators.indicators as ind

    base = _pinned_frame()
    for fn_name, column in (("adx", "ADX"), ("supertrend", "ST_Direction")):
        real = getattr(ind.ta, fn_name)
        setattr(ind.ta, fn_name, _trailing_nan(real))
        try:
            out, failures = ind.add_technical_indicators(base.copy())
        finally:
            setattr(ind.ta, fn_name, real)

        assert failures, (
            f"{fn_name} had no value at the decision bar and nothing was "
            f"recorded. Before this fix the column kept the previous bar's "
            f"number and the run reported itself clean."
        )
        assert column not in out.columns, (
            f"{column} survived with no usable value at the decision bar; a "
            f"consumer reading .iloc[-1] would get a stale number"
        )


def test_a_recoverable_indicator_still_recovers_rather_than_degrading():
    """
    The control that keeps this fix honest, and the distinction item 9a rests
    on: a fallback that recomputes the same quantity by another route is not a
    fabrication.

    ATR, RSI and the EMAs each have a real second path. Breaking the pandas_ta
    call must still produce a genuine recomputed value at the decision bar —
    not a stale one, and not a degradation.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    import indicators.indicators as ind

    base = _pinned_frame()
    for fn_name, column in (("atr", "ATR"), ("rsi", "RSI"), ("ema", "EMA_50")):
        real = getattr(ind.ta, fn_name)
        setattr(ind.ta, fn_name, _trailing_nan(real))
        try:
            out, failures = ind.add_technical_indicators(base.copy())
        finally:
            setattr(ind.ta, fn_name, real)

        assert column in out.columns, (
            f"{column} was dropped even though its fallback path can compute "
            f"the same quantity. Failures: {[f.indicator for f in failures]}"
        )
        value = float(out[column].iloc[-1])
        prior = float(out[column].iloc[-2])
        assert np.isfinite(value), f"{column} recovered to a non-finite value"
        assert value != prior, (
            f"{column} at the decision bar equals the previous bar exactly "
            f"({value}); that is the stale-carry-forward this fix removes, not "
            f"a recomputation"
        )


def test_when_every_path_fails_the_indicator_is_reported():
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    import indicators.indicators as ind

    base = _pinned_frame()
    real_adx = ind.ta.adx

    def explode(*a, **k):
        raise RuntimeError("simulated total ADX failure")

    ind.ta.adx = explode
    try:
        out, failures = ind.add_technical_indicators(base.copy())
    finally:
        ind.ta.adx = real_adx

    assert any(f.indicator == "ADX" for f in failures), failures
    assert "ADX" not in out.columns


def test_the_supertrend_level_is_guarded_and_not_only_its_direction():
    """
    Before this fix only ST_Direction was checked, and only for all-NaN. The
    level is written to the frame and drawn on the chart.

    PART 4'S TEST SHAPES, 15 October 2026 (round 8's Part 4, shape 1, which
    names this test beside test_the_panel_never_prints_a_non_finite_number;
    Viktor's ruling of 15 October, by agreeing to Claude's suggestions). This
    asserted only that the text "SuperTrend's level" appeared in
    add_technical_indicators' source, so with the guard's raise deleted it
    stayed green. It now runs the guard. pandas_ta's SuperTrend is replaced
    for one call, the way the producer tests above replace it, by one whose
    level has no value at the decision bar while its direction keeps one --
    the case the direction's guard cannot see.

    The level itself is kept out of the frame twice: by its own guard, and by
    the final sweep at the end of add_technical_indicators, which drops any
    critical column with no value at the decision bar. With the level's guard
    deleted, the sweep still drops the level and records a SuperTrend
    failure, and ST_Direction stays in the frame -- bias reading the
    direction of an indicator the run records as failed. So the assertion
    that fails when the guard goes is the last one: SuperTrend fails whole,
    and neither column is written. Claude's suggestion of 15 October named
    only the level's absence, which the sweep holds as well; found building,
    and ruled again the same afternoon.

    Two controls. On the pinned frame with nothing replaced, SuperTrend's
    level has a value at the decision bar and no SuperTrend failure is
    recorded, so the failure below is the replaced call's doing, not a
    SuperTrend that never computes on this frame. And the replaced call's
    direction is checked to have a value at the decision bar, so the level is
    the only thing wrong with it.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    import indicators.indicators as ind

    base = _pinned_frame()

    control, control_failures = ind.add_technical_indicators(base.copy())
    assert "SuperTrend" in control.columns, (
        "the control failed: SuperTrend was not written on the pinned frame "
        f"with nothing replaced. Failures: {[str(f) for f in control_failures]}"
    )
    assert np.isfinite(float(control["SuperTrend"].iloc[-1])), (
        "the control failed: on the pinned frame, with nothing replaced, "
        "SuperTrend's level has no value at the decision bar"
    )
    assert not [f for f in control_failures if f.indicator == "SuperTrend"], (
        [str(f) for f in control_failures]
    )

    real = ind.ta.supertrend
    returned = []

    def level_missing_at_the_decision_bar(*a, **k):
        # Column 0 is the level and column 1 the direction, as
        # add_technical_indicators reads them.
        out = real(*a, **k).copy()
        out.iloc[-1, 0] = np.nan
        returned.append(out)
        return out

    ind.ta.supertrend = level_missing_at_the_decision_bar
    try:
        out, failures = ind.add_technical_indicators(base.copy())
    finally:
        ind.ta.supertrend = real

    assert len(returned) == 1, (
        f"add_technical_indicators called the replaced SuperTrend "
        f"{len(returned)} times, not once, so this test no longer reaches the "
        f"guard it is about"
    )
    assert np.isfinite(float(returned[0].iloc[-1, 1])), (
        "the replaced call's direction has no value at the decision bar either, "
        "so the direction's own guard would fire and this test could not tell "
        "the level's guard from it"
    )

    assert [f for f in failures if f.indicator == "SuperTrend"], (
        "SuperTrend's level had no value at the decision bar and no failure "
        "was recorded"
    )
    assert "SuperTrend" not in out.columns, (
        "the SuperTrend level was written to the frame with no value at the "
        "decision bar"
    )
    assert "ST_Direction" not in out.columns, (
        "SuperTrend's level had no value at the decision bar and its direction "
        "was still written, so bias would read the direction of an indicator "
        "the run records as failed. The level's own guard fails SuperTrend "
        "whole, before either column is written."
    )


def test_a_missing_final_candle_is_not_forward_filled():
    """
    The same trailing fill was running on the raw prices, so a truncated final
    candle became a synthetic bar repeating the previous close.

    Also pins the boundary: validation.py rejects this before the production
    path ever reaches the indicator layer, so the loop below is defence in
    depth. If validation ever stops rejecting it, the second assertion here is
    what still stands between a missing candle and a fabricated one.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    import indicators.indicators as ind
    from data.validation import validate_ohlcv

    base = _pinned_frame()
    truncated = base.copy()
    truncated.loc[truncated.index[-1], ["high", "low", "close"]] = np.nan

    assert validate_ohlcv(truncated) is not None, (
        "validation no longer rejects a frame whose final candle is missing"
    )

    out, _failures = ind.add_technical_indicators(truncated)
    assert pd.isna(out["close"].iloc[-1]), (
        f"the missing final close was filled with {out['close'].iloc[-1]!r}, "
        "which is the previous candle's price presented as this one's"
    )


# ============================================================
# The consumers
# ============================================================

# THE REDESIGN'S STAGE 4, 15 November 2026. Three tests stood here:
#
#     test_a_missing_rsi_no_longer_scores_full_marks
#     test_a_missing_hvn_no_longer_scores_full_marks
#     test_a_missing_atr_is_not_scored_against_a_fabricated_two_percent
#
# each holding that a missing indicator no longer scored its component's
# TOP band: a missing RSI had fallen back to 50.0, inside the 40-60 "not
# extended" band, and scored 15 of 15; a missing HVN had fallen back to
# `close`, making the distance exactly zero and scoring 12 of 12; a missing
# ATR had fallen back to close * 0.02, so the 25-point distance was scored
# against a constant nobody measured.
#
# RSI leaves entry quality with the design (the draft's section 3.2), so
# the first has nothing left to hold. The other two defects are the same
# defect, and the rule that replaces the fix is stronger than the fix was:
# a part whose input is missing is NOT MEASURED, and entry quality is not
# computed at all. The two tests below hold that for the HVN and the ATR,
# which is what the findings were about, and they hold it against the
# fabrications by name.

def test_a_missing_hvn_is_not_measured_rather_than_scored_against_the_close():
    """
    `close` as the fallback made abs(close - hvn) exactly zero, which was
    the tightest band: 12 of 12 for a high-volume node that was never
    located. Identical in shape to the VWMA defect item 3 fixed, and it was
    sitting forty lines below that fix.

    Rewritten at stage 4 from test_a_missing_hvn_no_longer_scores_full_marks,
    whose assertion was `struct_pts < 12`. Scoring it LOW would still be
    scoring it; the HVN part is not computed, and neither is the quality.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    import indicators.indicators as ind
    from models.entry_model import calculate_entry_quality

    frame, _ = ind.add_technical_indicators(_pinned_frame())
    close = float(frame["close"].iloc[-1])
    zone = (close * 0.97, close * 0.99)

    # add_technical_indicators does not produce HVN -- the volume profile
    # does, and engine_core merges it into the frame -- so the column is
    # put here explicitly, as the fixture it is. Read before writing this:
    # the frame comes back with 16 columns and HVN is not among them.
    missing = frame.copy()
    missing["HVN"] = np.nan
    result = calculate_entry_quality(missing, zone[0], zone[1])

    assert result["hvn_pts"] is None, (
        f"a missing HVN scored {result['hvn_pts']} of 20 for a high-volume "
        f"node that was never located"
    )
    assert result["hvn_distance_atr"] is None
    assert result["score"] is None, (
        "the quality was computed with one of its two parts unmeasured")
    assert any("HVN" in m for m in result["not_measured"]), result["not_measured"]
    # The control, on the same frame: with the HVN there, both parts are
    # measured and the quality is a number. Without it this test would pass
    # on a function that returned None for everything.
    located = frame.copy()
    located["HVN"] = close * 0.99
    present = calculate_entry_quality(located, zone[0], zone[1])
    assert present["hvn_pts"] is not None and present["score"] is not None
    assert present["not_measured"] == []


def test_a_missing_atr_is_not_scored_against_a_fabricated_two_percent():
    """
    The ATR fallback was close * 0.02 -- the flat 2%-of-price constant
    sequence item 9a removed from indicators.py, still living in the
    consumer that read the column.

    Stage 4: both parts are counted in ATRs now, so a missing ATR takes
    both out rather than one. The assertion is no longer "it does not score
    the same as the fabrication would" but "it does not score at all",
    which cannot be satisfied by a different number.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    import indicators.indicators as ind
    from models.entry_model import calculate_entry_quality

    frame, _ = ind.add_technical_indicators(_pinned_frame())
    close = float(frame["close"].iloc[-1])
    zone = (close * 0.90, close * 0.92)   # far from the band, so the ratio bites

    # The HVN is supplied here for the same reason as in the test above:
    # add_technical_indicators does not produce it, and without it the HVN
    # part would be unmeasured for a second reason and this test could not
    # tell which absence it was reading.
    with_hvn = frame.copy()
    with_hvn["HVN"] = close * 0.99

    missing = with_hvn.copy()
    missing["ATR"] = np.nan
    got = calculate_entry_quality(missing, zone[0], zone[1])

    assert got["distance_pts"] is None and got["hvn_pts"] is None, got
    assert got["distance_atr"] is None and got["hvn_distance_atr"] is None
    assert got["score"] is None
    assert any("ATR" in m for m in got["not_measured"]), got["not_measured"]

    # The fabrication the finding named, run for the control: it produces a
    # real number, which is exactly why substituting it was a defect.
    fabricated = with_hvn.copy()
    fabricated["ATR"] = close * 0.02
    old = calculate_entry_quality(fabricated, zone[0], zone[1])
    assert old["score"] is not None and old["distance_pts"] is not None

    # And the close's position against the band is still measured: it needs
    # no ATR, so the absence is confined to the parts that needed it.
    assert got["entry_status"] in ("INSIDE THE BAND", "ABOVE THE BAND",
                                  "BELOW THE BAND"), got["entry_status"]
    assert isinstance(got["close_inside_band"], bool)
# ============================================================
# The risk model
# ============================================================

def test_calculate_stop_targets_rejects_a_non_finite_atr():
    """
    NaN fails every comparison, so `atr_val <= 0` never fired.
    """
    from models.risk_model import RiskModel

    # FINDING 6, 27 September 2026: these calls were positional, with a
    # structural level (None) fourth. That parameter is gone, and a positional
    # call would now hand 60.0 to volatility_state and None to bias_score, so
    # the calls name their arguments.
    #
    # FIX 1, 5 October 2026: trend_health=80.0 stood first in this call, and
    # the assertion was pytest.raises(Exception). With the parameter gone, the
    # call would have raised TypeError before reaching the NaN guard, and
    # Exception would have accepted it -- a pass with the guard deleted. The
    # keyword is gone, and the assertion now names the error the guard raises.
    # THE REDESIGN'S STAGE 2, 14 November 2026: the same happened again.
    # bias_score=60.0 stood in both calls below, the parameter became `side`,
    # and this assertion failed on the TypeError rather than accept it.
    # ENTRY 29, 3 December 2026: a third time. volatility_state lost its
    # default, both calls below left it out, and the TypeError at the call
    # failed this assertion. It is passed now, the state the engine names
    # for a medium ATR.
    model = RiskModel()
    with pytest.raises(ValueError, match="Non-finite price or ATR"):
        model.calculate_stop_targets(current_price=100.0,
                                     atr_val=float("nan"), side="LONG",
                                     volatility_state="MEDIUM VOLATILITY")


# test_a_structural_level_no_longer_masks_a_missing_atr stood here: the
# dangerous half of the audit's scenario, where a structural level made the
# levels come out of the structural branch looking normal -- (98.0, 102.0,
# 104.0, 106.0) -- while a NaN ATR contributed nothing. Finding 6
# (27 September 2026) removed the structural branch, so nothing is left for a
# structural level to mask; the test above still holds a NaN ATR refused, and
# tests/test_stop_is_atr_only.py holds that no structural level is accepted.


def test_valid_inputs_still_produce_levels():
    """The control. A guard that rejects everything is not a guard."""
    from models.risk_model import RiskModel

    # FIX 1, 5 October 2026: trend_health=80.0 stood first here; the
    # parameter is gone. ENTRY 29, 3 December 2026: volatility_state has no
    # default any more, and is passed.
    stop, t1, t2, t3 = RiskModel().calculate_stop_targets(
        current_price=100.0, atr_val=2.0, side="LONG",
        volatility_state="MEDIUM VOLATILITY")

    for value in (stop, t1, t2, t3):
        assert np.isfinite(value), (stop, t1, t2, t3)
    assert stop < 100.0 < t1 < t2 < t3, (stop, t1, t2, t3)


# ============================================================
# The panel
# ============================================================

def test_the_panel_never_prints_a_non_finite_number():
    """
    The audit's Observation 5. panel_render's safe_float converted NaN and
    infinity without checking, so "STOP LOSS : $nan" was reachable. The engine's
    three other safe_float implementations all check finiteness.

    PART 4'S TEST SHAPES, 15 October 2026 (round 8's Part 4, shape 1, which
    called this "the weakest in the suite"; Viktor's ruling of 15 October, by
    agreeing to Claude's suggestions). This asserted only that the text
    math.isfinite or np.isfinite appeared somewhere in panel_render.py. The
    name is on 22 lines there, so deleting safe_float's own check left it
    green. It now renders the panel and reads what it prints.

    It renders the golden decision, a CONSERVATIVE LONG, so the stop, the
    three targets and their R:R print -- the lines Observation 5 was about.
    Each of the decision's float fields is set to +inf, then -inf, then NaN,
    one field at a time, and every render must return a panel in which no
    word reads nan, inf or infinity. Every float field rather than a list of
    them, so a field a later re-baseline adds is covered without anyone
    adding it here: the reason test_no_number_on_the_panel_prints_as_nan, in
    tests/test_panel_prints_only_what_was_computed.py, is a sweep. That
    sweep's decision has a NEUTRAL bias, under which the panel prints no stop
    and no targets (finding 5), so it cannot see the plan's lines, and it
    feeds in no infinity.

    The golden decision is read from the stored fixture and the engine is not
    run, so this needs no pandas_ta. Integers are left as they are:
    n_observations is an int by contract (core/decision_contract.py) and the
    router converts it to one (models/signal_router.py).

    The precondition is asserted first: the golden decision's own panel
    prints a stop and three targets, each with a price, and no word this test
    looks for. A re-baseline that withheld the plan would otherwise leave this
    test checking less without failing.
    """
    import contextlib
    import copy
    import io
    import json
    import re
    from core.panel_render import render_panel

    golden = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "fixtures", "golden_decision.json")
    assert os.path.exists(golden), (
        "tests/fixtures/golden_decision.json is missing; it is committed, so "
        "restore it from git"
    )
    with open(golden, encoding="utf-8") as f:
        decision = json.load(f)

    # ENTRY 36 of the list for after the audit, 20 October 2026. The golden
    # run is on pinned data, so its live price is null, and the sweep below
    # sets float fields only: it never reached the live price's line (LIVE PRICE
    # until 17 December 2026, CURRENT PRICE since). With that
    # line's finiteness check removed for a present value, this test stayed
    # green (found landing Part 4's three test shapes, 15 October). A finite
    # live price goes in before anything renders, so the precondition sees
    # the line print a price, and the sweep sets it to +inf, -inf and NaN as
    # it does every other float. Any finite price would do. The panel reads
    # the struct candle's live price only (core/panel_render.py); the BTC and
    # macro candles' print nowhere.
    struct_candle = decision["provenance"]["decision_candles"]["struct"]
    assert struct_candle["live_price"] is None, (
        "the golden decision now carries a live price; this seed is no longer "
        "needed, and overwriting it would hide what the fixture holds"
    )
    struct_candle["live_price"] = 1.0

    non_finite_word = re.compile(r"\b(nan|inf|infinity)\b", re.IGNORECASE)

    def render(d):
        # render_panel prints the panel as well as returning it; 360 copies
        # are kept out of the captured output.
        with contextlib.redirect_stdout(io.StringIO()):
            return render_panel(d)

    as_stored = render(decision)
    assert isinstance(as_stored, str), (
        "render_panel returned no panel for the golden decision"
    )
    plan = [line for line in as_stored.splitlines()
            if line.startswith(("STOP LOSS", "TARGET "))]
    assert len(plan) == 4 and all("$" in line for line in plan), (
        "the precondition failed: the golden decision's panel does not print "
        "a stop and three targets, each with a price, so this test cannot see "
        "the lines Observation 5 was about. Lines found:\n" + "\n".join(plan)
    )
    live = [line for line in as_stored.splitlines() if line.startswith("CURRENT PRICE")]
    assert len(live) == 1 and "$" in live[0], (
        "the precondition failed: with a finite live price put in, the panel "
        "does not print one CURRENT PRICE line with a price, so the sweep cannot "
        "reach it. Lines found:\n" + "\n".join(live)
    )
    assert not non_finite_word.search(as_stored), (
        "the precondition failed: the golden decision's own panel already "
        "prints a word this test looks for:\n" + "\n".join(
            line for line in as_stored.splitlines()
            if non_finite_word.search(line))
    )

    def float_fields(obj, path=()):
        if isinstance(obj, dict):
            for key, value in obj.items():
                yield from float_fields(value, path + (key,))
        elif isinstance(obj, list):
            for index, value in enumerate(obj):
                yield from float_fields(value, path + (index,))
        elif isinstance(obj, float):
            yield path

    paths = list(float_fields(decision))
    assert paths, "the golden decision has no float fields to set"

    printed = []
    for value in (float("inf"), float("-inf"), float("nan")):
        for path in paths:
            altered = copy.deepcopy(decision)
            holder = altered
            for key in path[:-1]:
                holder = holder[key]
            holder[path[-1]] = value
            field = ".".join(str(key) for key in path)

            panel = render(altered)
            if not isinstance(panel, str):
                printed.append(f"{field} = {value}: render_panel returned no panel")
                continue
            printed.extend(f"{field} = {value}: {line.strip()}"
                           for line in panel.splitlines()
                           if non_finite_word.search(line))

    assert not printed, (
        f"{len(printed)} line(s) across {3 * len(paths)} renders printed a "
        f"non-finite number, or no panel was returned:\n"
        + "\n".join(printed[:20])
    )


# ============================================================
# End to end
# ============================================================

def test_a_stale_decision_bar_now_degrades_the_routed_run():
    """
    The finding, end to end, through the production path.

    Before: degraded False, missing_inputs [], full risk plan, entry quality
    moved from 45.18 to 45.25 — a different answer, produced from the previous
    bar's ADX, reported as a clean analysis.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    import indicators.indicators as ind
    from data.data_fetcher import DataFetcher, data_fetcher
    from models.signal_router import SignalRouter

    real_adx = ind.ta.adx
    original_url = data_fetcher.base_url
    try:
        ind.ta.adx = _trailing_nan(real_adx)
        data_fetcher.base_url = UNREACHABLE
        DataFetcher.set_pinned_source(PINNED_DIR)
        decision = SignalRouter().route(symbol="AEROUSDT", timeframe="4h")
    finally:
        ind.ta.adx = real_adx
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original_url

    block = decision.get("degradation", {})
    assert block.get("degraded") is True, (
        f"ADX had no value at the decision bar and the run reports itself "
        f"clean: {block}"
    )
    assert any("ADX" in m for m in block.get("missing_inputs", [])), (
        f"the degradation block does not name ADX: {block.get('missing_inputs')}"
    )
    assert block.get("trading_authorized") is False, (
        "a run whose indicator had no value at the decision bar still "
        "authorizes trading"
    )


# ============================================================
# F3, GPT-6 Astra round 5: the same finding, for VWMA -- and the redesign's
# stage 7, which stopped computing VWMA
# ============================================================
#
# Round 5's F3 found VWMA's own forward-fill carrying the previous bar's
# reading onto a decision bar with no usable volume window, and two tests
# here held the fix at the indicator (the trailing edge dropped and reported,
# an interior gap still filled forward), with a third holding it through the
# production path (the run degraded, VWMA named). THE REDESIGN'S STAGE 7,
# 21 November 2026: VWMA is no longer computed (Item 16 -- nothing has read
# it since stage 4 made entry quality D + H; Viktor's ruling of 17 November).
# The two indicator tests had no subject left and are replaced by one that
# holds the column's absence on the same frame; the third is turned round to
# hold what the same input does now, which is the one behaviour change stage
# 7 predicted: a decision window with no usable volume no longer degrades
# the run on VWMA's account. Their text is in git at the commit before stage
# 7's.

def test_a_zero_volume_decision_window_leaves_no_vwma_and_no_vwma_failure():
    """
    The frame round 5's F3 reproduced -- the decision bar's own twenty-candle
    window with no usable volume -- through add_technical_indicators: no
    VWMA column comes back, and no failure names VWMA. Before stage 7 the
    column was dropped and the failure recorded; neither can happen now,
    because the column is not computed at all.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    from core import config
    from indicators.indicators import add_technical_indicators

    n = 300
    rng = np.random.default_rng(42)
    close = 100 + np.cumsum(rng.normal(0, 0.3, n))
    df = pd.DataFrame({
        "open": close, "high": close + 0.5, "low": close - 0.5, "close": close,
        "volume": rng.uniform(1000, 2000, n),
    })
    df.loc[df.index[-config.VOLUME_SPIKE_WINDOW:], "volume"] = 0.0

    out, failures = add_technical_indicators(df, inplace=False)

    assert "VWMA" not in out.columns, (
        "a VWMA column came back from add_technical_indicators; stage 7 "
        "stopped computing it because nothing reads it (Item 16)")
    assert not any(f.indicator == "VWMA" for f in failures), (
        f"a failure names VWMA, which is not computed: "
        f"{[str(f) for f in failures]}")


def _zeroed_trailing_volume(real_get_tf, n):
    """Wrap DataFetcher.get_tf so every returned frame's last n rows have
    zero volume -- the full-pipeline equivalent of _trailing_nan above,
    applied at the input rather than at a pandas_ta call.
    """
    def wrapped(symbol, timeframe, limit=300):
        out = real_get_tf(symbol, timeframe, limit=limit)
        if out is None or out.empty:
            return out
        out = out.copy()
        rows = min(n, len(out))
        out.loc[out.index[-rows:], "volume"] = 0.0
        return out
    return wrapped


def test_a_zero_volume_decision_window_no_longer_degrades_the_routed_run():
    """
    The behaviour change, end to end, through the production path.

    Before stage 7, with the last twenty candles' volume zeroed on every
    frame of the pinned series, the run was degraded with "VWMA" and
    "macro VWMA" named, trading not authorized, and a WAIT (measured on the
    tree before stage 7, Linux sandbox, 21 November 2026). VWMA is not
    computed now, so the same input degrades nothing on its account. What the
    zeroed volume still decides is gate 8: the decision candle's volume, 0.0,
    is not above the median of the twenty before it, so the action is WAIT,
    and the trigger records both numbers. Since 20 December 2026 the floor
    under Target 1 (entry 9) refuses the run before gate 8 is reached; the
    trigger still records both numbers.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    from core import config
    from data.data_fetcher import DataFetcher, data_fetcher
    from models.signal_router import SignalRouter

    real_get_tf = data_fetcher.get_tf
    original_url = data_fetcher.base_url
    try:
        data_fetcher.base_url = UNREACHABLE
        DataFetcher.set_pinned_source(PINNED_DIR)
        data_fetcher.get_tf = _zeroed_trailing_volume(real_get_tf, config.VOLUME_SPIKE_WINDOW)
        decision = SignalRouter().route(symbol="AEROUSDT", timeframe="4h")
    finally:
        data_fetcher.get_tf = real_get_tf
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original_url

    block = decision.get("degradation", {})
    assert not any("VWMA" in m for m in block.get("missing_inputs", [])), (
        f"the degradation block names VWMA, which is not computed: "
        f"{block.get('missing_inputs')}")
    assert block.get("degraded") is False, (
        f"nothing but VWMA degraded this input before stage 7, and the run "
        f"is still degraded: {block}")
    assert "VWMA" not in decision["lineage"]["indicators_at_decision_bar"]
    entry = decision["entry"]
    assert entry["trigger_volume"] == 0.0, entry["trigger_volume"]
    assert entry["trigger_volume_median"] == 0.0, entry["trigger_volume_median"]
    # 20 December 2026 (entry 9): the floor under Target 1 comes before gate
    # 8, and this plan's Target 1 nets 1.48% after the fee, so the run is
    # refused there, one gate before the WAIT the zeroed volume would give.
    # The trigger's two numbers are still read and recorded, above.
    assert decision["exit"]["action"] == "NO-TRADE (TARGET TOO CLOSE)", (
        decision["exit"]["action"])
