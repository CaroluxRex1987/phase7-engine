"""
Entry 77 -- the chart's candle bodies can be told from the wicks.

Found on 17 December 2026: `utils/plotting.py` drew each body with a bar of
width 0.0008, and on a date axis the unit is a day, so a body was 69 seconds
wide on candles four hours apart, narrower than the high-to-low line it lay
on. Each candle showed its range and colour, and not its open or close.
Fixed on 21 December 2026 with entry 78's patch (DECISIONS, "Ruling,
21 December 2026 -- entry 78 goes as a patch of its own ...").

WHAT THESE TESTS HOLD
1. Each body is BODY_WIDTH_SHARE of the candles' spacing: 0.6 of four hours on
   a 4h frame, read off the bars the chart drew.
2. The width follows the spacing, not a number for 4h: a 1h frame gets a
   quarter of the 4h width.
3. Fewer than two candles has no spacing; `_body_width` says what it returns.
4. Negative control: with the old fixed width the bars drawn are narrower than
   a tenth of the spacing, and point 1 fails.

All fixture-free, so run_tests.py runs them too.
"""

import logging
import os
import shutil
import tempfile

import pandas as pd

FOUR_HOURS = 4 / 24


def _frame(freq="4h", n=60, close=0.12664):
    index = pd.date_range("2026-12-07 20:00", periods=n, freq=freq)
    df = pd.DataFrame({"open": close * 0.99, "high": close * 1.02,
                       "low": close * 0.97, "close": close}, index=index)
    # Half the candles fall, so both colours are drawn.
    df.iloc[::2, df.columns.get_loc("open")] = close * 1.01
    df["EMA_20"], df["EMA_50"] = close * 0.98, close * 0.95
    return df


def _bar_widths(df):
    import matplotlib
    matplotlib.use("Agg")
    import utils.plotting as plotting

    figures, problems = [], []

    class _Collect(logging.Handler):
        def emit(self, record):
            problems.append(record.getMessage())

    handler = _Collect(level=logging.WARNING)
    work = tempfile.mkdtemp(prefix="phase7_body_width_")
    original = plotting.plt.savefig

    def savefig(*args, **kw):
        figures.append(plotting.plt.gcf())
        return original(*args, **kw)

    path = os.path.join(work, "chart.png")
    plotting.logger.addHandler(handler)
    plotting.plt.savefig = savefig
    try:
        saved = plotting.plot_engine_chart(
            df=df,
            entry_data={"entry_zone_lower": 0.1209, "entry_zone_upper": 0.1310},
            risk_data={"atr_stop": 0.0764, "targets": (0.1769, 0.2272, 0.2775)},
            save_path=path)
        assert saved == path, saved
    finally:
        plotting.plt.savefig = original
        plotting.logger.removeHandler(handler)
        shutil.rmtree(work, ignore_errors=True)
    assert len(figures) == 1, figures
    assert problems == [], problems
    ax = figures[0].axes[0]
    return [patch.get_width() for container in ax.containers for patch in container]


def test_each_body_is_its_share_of_the_spacing():
    from utils.plotting import BODY_WIDTH_SHARE
    widths = _bar_widths(_frame())
    assert len(widths) == 60, len(widths)
    for width in widths:
        assert abs(width - BODY_WIDTH_SHARE * FOUR_HOURS) < 1e-9, width


def test_the_width_follows_the_spacing():
    four = _bar_widths(_frame("4h"))
    one = _bar_widths(_frame("1h"))
    assert abs(one[0] * 4 - four[0]) < 1e-9, (one[0], four[0])


def test_fewer_than_two_candles_get_one_days_share():
    from utils.plotting import BODY_WIDTH_SHARE, _body_width
    one = pd.date_range("2026-12-07 20:00", periods=1, freq="4h")
    assert _body_width(one) == BODY_WIDTH_SHARE
    assert _body_width(one[:0]) == BODY_WIDTH_SHARE


def test_negative_control_the_old_width_fails():
    import utils.plotting as plotting
    original = plotting._body_width
    plotting._body_width = lambda index: 0.0008
    try:
        widths = _bar_widths(_frame())
    finally:
        plotting._body_width = original
    assert max(widths) < FOUR_HOURS / 10, max(widths)
