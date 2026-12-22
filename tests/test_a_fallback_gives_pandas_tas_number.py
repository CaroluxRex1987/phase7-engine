"""
A fallback gives pandas_ta's number, on a short frame too (entry 80, 22 December 2026).

GPT-6 ASTRA'S REVIEW, PART 5, POINT 3: when ta.ema fails, the engine computes
the average itself, and the docstring said the two give the same number. They
started in different places -- ta.ema from the mean of the first `length`
closes, the fallback from the first close -- so they agreed only once the start
had faded: on 450 candles, not on 50. The ATR fallback had the same fault, and
the RSI fallback started its averages from a change of zero that the first
candle does not have.

test_no_fabricated_fallbacks.py compares RSI and ATR at the last of 450
candles, where the fault cannot show. A pair listed 20 days ago has 120.

What these tests hold: with ta.ema, ta.rsi and ta.atr raising, all four columns
are pandas_ta's own on every candle of frames of 50 to 120, the empty rows at
the start included; and the frames are ones the old start was wrong on, or the
first would show nothing.

Fixture-free, per run_tests.py. Needs pandas_ta.
"""

import os
import sys

import numpy as np
import pandas as pd
import pytest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO_ROOT)

LENGTHS = (50, 75, 120)
SEEDS = range(5)
COLUMNS = ("EMA_20", "EMA_50", "RSI", "ATR")


def _engine_available():
    try:
        import pandas_ta  # noqa: F401
        return True
    except Exception:
        return False


def _frame(candles, seed):
    """A random walk of 3% a candle, opening each candle at the last close."""
    rng = np.random.default_rng(seed)
    close = 100 * np.exp(np.cumsum(rng.normal(0, 0.03, candles)))
    open_ = np.concatenate([[100.0], close[:-1]])
    high = np.maximum(open_, close) * (1 + np.abs(rng.normal(0, 0.01, candles)))
    low = np.minimum(open_, close) * (1 - np.abs(rng.normal(0, 0.01, candles)))
    return pd.DataFrame({"open": open_, "high": high, "low": low, "close": close,
                         "volume": rng.uniform(1.0, 2.0, candles)})


def _with_pandas_ta_failing(df):
    """The frame, with each function that has a fallback raising."""
    import indicators.indicators as ind

    raised = []

    def failing(name):
        def explode(*args, **kwargs):
            raised.append(name)
            raise RuntimeError(f"simulated {name} failure")
        return explode

    saved = {name: getattr(ind.ta, name) for name in ("ema", "rsi", "atr")}
    try:
        for name in saved:
            setattr(ind.ta, name, failing(name))
        frame, failures = ind.add_technical_indicators(df)
    finally:
        for name, function in saved.items():
            setattr(ind.ta, name, function)
    assert sorted(set(raised)) == ["atr", "ema", "rsi"], (
        f"the fallbacks did not all run, so this shows nothing: {raised}")
    assert not [f for f in failures if f.indicator in COLUMNS], failures
    return frame


def test_each_fallback_is_pandas_tas_number_on_every_candle():
    if not _engine_available():
        pytest.skip("pandas_ta not installed")
    import indicators.indicators as ind

    for candles in LENGTHS:
        for seed in SEEDS:
            df = _frame(candles, seed)
            own, _ = ind.add_technical_indicators(df)
            fallback = _with_pandas_ta_failing(df)
            for column in COLUMNS:
                want = own[column].to_numpy(dtype=float)
                got = fallback[column].to_numpy(dtype=float)
                where = f"{column}, {candles} candles, seed {seed}"
                assert np.isfinite(want[-1]), where
                assert np.array_equal(np.isnan(want), np.isnan(got)), (
                    f"{where}: the fallback has a value on a candle where "
                    f"pandas_ta has none, or the reverse")
                assert np.allclose(want, got, rtol=1e-9, atol=1e-9, equal_nan=True), (
                    f"{where}: {got[-1]!r} at the last candle, where "
                    f"pandas_ta gives {want[-1]!r}")


def test_negative_control_the_old_start_is_wrong_on_these_frames():
    """Computed here as the fallbacks computed it until entry 80."""
    if not _engine_available():
        pytest.skip("pandas_ta not installed")
    import indicators.indicators as ind
    from core import config

    ema, atr, rsi = [], [], []
    for seed in SEEDS:
        df = _frame(50, seed)
        own, _ = ind.add_technical_indicators(df)
        close = df["close"]
        old = close.ewm(span=50, adjust=False).mean().iloc[-1]
        ema.append(abs(old / own["EMA_50"].iloc[-1] - 1))

        true_range = pd.concat([df["high"] - df["low"],
                                (df["high"] - close.shift(1)).abs(),
                                (df["low"] - close.shift(1)).abs()],
                               axis=1).max(axis=1)
        alpha = 1.0 / config.ATR_LENGTH
        old = true_range.ewm(alpha=alpha, adjust=False).mean().iloc[-1]
        atr.append(abs(old / own["ATR"].iloc[-1] - 1))

        delta = close.diff()
        alpha = 1.0 / config.RSI_LENGTH
        gain = delta.where(delta > 0, 0).ewm(alpha=alpha, adjust=False).mean().iloc[-1]
        loss = (-delta.where(delta < 0, 0)).ewm(alpha=alpha, adjust=False).mean().iloc[-1]
        rsi.append(abs(100 * gain / (gain + loss) - own["RSI"].iloc[-1]))

    for name, differences, floor in (("EMA_50", ema, 1e-3), ("ATR", atr, 1e-3),
                                     ("RSI", rsi, 0.1)):
        assert max(differences) > floor, (
            f"{name}: the old start is right on these frames, so the test "
            f"above could not have caught it: {differences}")
