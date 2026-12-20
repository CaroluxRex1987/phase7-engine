"""
The panel and the chart show the current price.

RULED 17 DECEMBER 2026 (Viktor's, by agreeing to Claude's suggestion;
docs/PHASE7_DECISIONS.md, "Ruling, 17 December 2026 -- the panel and the chart
show the current price"). The engine decides on the last closed candle (finding
16), so the price it decides on can be four hours old. The price when main.py
runs was on the panel, on a line named LIVE PRICE under DECISION CLOSE, and not
on the chart at all. What these tests hold:

  1. the line is named CURRENT PRICE, is the first of the price block, and its
     price is highlighted where the panel has colour;
  2. the chart draws a line at that price, names it in the legend and writes
     the price at its right end, with the panel's decimals; with no price it
     draws nothing and reports no error;
  3. the chart is given the number the record holds as live_price, and no
     decision reads it: two runs that differ in it alone differ in nothing
     else (needs pandas_ta).

No fixtures, per run_tests.py.
"""

import contextlib
import copy
import io
import logging
import os
import shutil
import sys
import tempfile

import pandas as pd
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import core.panel_render as panel_render


# --- 1. the panel ------------------------------------------------------------

def _panel(live_price=0.12719, basis="live", raw="BULLISH", close=0.12664):
    with contextlib.redirect_stdout(io.StringIO()):
        return panel_render.render_panel({
            "symbol": "TESTUSDT", "timeframe": "4h",
            "bias": {"raw": raw}, "trend": {}, "structure": {}, "entry": {},
            "risk": {"atr_stop": 0.0764, "targets": [0.1769, 0.2272, 0.2775]},
            "exit": {"current_price": close},
            "provenance": {"decision_candles": {"struct": {
                "open_time": "2026-12-17 16:00:00", "live_price": live_price,
                "basis": basis}}},
        })


def _first_price_lines(panel):
    """The two lines after the divider that follows MACRO NOTE."""
    lines = panel.splitlines()
    note = [i for i, ln in enumerate(lines) if ln.startswith("MACRO NOTE")]
    assert len(note) == 1, note
    divider = next(i for i in range(note[0], len(lines)) if "-----" in lines[i])
    return lines[divider + 1], lines[divider + 2]


def test_the_current_price_is_the_first_line_of_the_price_block():
    for panel in (_panel(), _panel(raw="NEUTRAL"),
                  _panel(live_price=None), _panel(live_price=None, basis="pinned"),
                  _panel(close=float("nan"))):
        first, second = _first_price_lines(panel)
        assert first.startswith("CURRENT PRICE : "), first
        assert second.startswith("DECISION CLOSE: "), second
        named = [ln for ln in panel.splitlines() if ln.startswith("CURRENT PRICE")]
        assert len(named) == 1, named
        assert "LIVE PRICE" not in panel, "the old name is still printed"


def test_the_current_price_line_says_what_it_is_and_what_it_is_not():
    line, _ = _first_price_lines(_panel())
    assert "$0.1272" in line, line
    assert "information only, used by no decision" in line, line
    assert "+0.43% from the decision close" in line, line


def test_the_price_is_highlighted_where_the_panel_has_colour():
    if not panel_render.COLORAMA_AVAILABLE:
        pytest.skip("colorama not installed")
    line, decision = _first_price_lines(_panel())
    ground = f"{panel_render.Back.YELLOW}{panel_render.Fore.BLACK}"
    assert f"{ground}$0.1272{panel_render.Style.RESET_ALL} -- " in line, repr(line)
    assert panel_render.Back.YELLOW not in decision, (
        "two highlighted prices, so neither stands out", decision)


def test_without_colour_the_line_is_plain_text():
    original = panel_render.COLORAMA_AVAILABLE
    panel_render.COLORAMA_AVAILABLE = False
    try:
        line, _ = _first_price_lines(_panel())
    finally:
        panel_render.COLORAMA_AVAILABLE = original
    assert line == ("CURRENT PRICE : $0.1272 -- information only, used by no "
                    "decision; +0.43% from the decision close"), repr(line)


def test_a_line_without_a_price_is_not_highlighted():
    line, _ = _first_price_lines(_panel(live_price=None))
    assert "\033" not in line, repr(line)


# --- 2. the chart ------------------------------------------------------------

def _frame(close=0.12664, n=60):
    index = pd.date_range("2026-12-07 20:00", periods=n, freq="4h")
    df = pd.DataFrame({"open": close * 0.99, "high": close * 1.02,
                       "low": close * 0.97, "close": close}, index=index)
    df["EMA_20"], df["EMA_50"] = close * 0.98, close * 0.95
    return df


def _axes(**kwargs):
    """The axes plot_engine_chart drew on, and what it logged at WARNING or over."""
    import matplotlib
    matplotlib.use("Agg")
    import utils.plotting as plotting

    figures, problems = [], []

    class _Collect(logging.Handler):
        def emit(self, record):
            problems.append(record.getMessage())

    handler = _Collect(level=logging.WARNING)
    work = tempfile.mkdtemp(prefix="phase7_current_price_")
    original = plotting.plt.savefig

    def savefig(*args, **kw):
        figures.append(plotting.plt.gcf())
        return original(*args, **kw)

    path = os.path.join(work, "chart.png")
    plotting.logger.addHandler(handler)
    plotting.plt.savefig = savefig
    try:
        saved = plotting.plot_engine_chart(
            df=kwargs.pop("df", _frame()),
            entry_data={"entry_zone_lower": 0.1209, "entry_zone_upper": 0.1310},
            risk_data={"atr_stop": 0.0764, "targets": (0.1769, 0.2272, 0.2775)},
            save_path=path, **kwargs)
        assert saved == path and os.path.getsize(path) > 1024, saved
    finally:
        plotting.plt.savefig = original
        plotting.logger.removeHandler(handler)
        shutil.rmtree(work, ignore_errors=True)
    assert len(figures) == 1, figures
    return figures[0].axes[0], problems


def _named(ax):
    return [line for line in ax.get_lines() if line.get_label() == "Current price"]


def test_the_chart_draws_a_labelled_line_at_the_current_price():
    ax, problems = _axes(live_price=0.12719)
    lines = _named(ax)
    assert len(lines) == 1, [line.get_label() for line in ax.get_lines()]
    assert list(lines[0].get_ydata()) == [0.12719, 0.12719], lines[0].get_ydata()
    assert "Current price" in [t.get_text() for t in ax.get_legend().get_texts()]
    written = [t for t in ax.texts if t.get_text() == "$0.1272"]
    assert len(written) == 1 and written[0].xy == (1.0, 0.12719), (
        [(t.get_text(), t.xy) for t in ax.texts])
    assert problems == [], problems


def test_the_line_is_told_apart_from_every_other_on_the_chart():
    import matplotlib.colors as colours
    ax, _ = _axes(live_price=0.12719)
    mine = _named(ax)[0]
    others = [line for line in ax.get_lines() if line is not mine]
    assert len(others) == 6, [line.get_label() for line in others]
    assert colours.to_hex(mine.get_color()) not in {
        colours.to_hex(line.get_color()) for line in others}


def test_the_chart_prints_the_price_with_the_panels_decimals():
    ax, _ = _axes(df=_frame(close=0.007405), live_price=0.007428)
    assert [t.get_text() for t in ax.texts] == ["$0.007428"]
    panel = _panel(live_price=0.007428, close=0.007405)
    assert "$0.007428" in _first_price_lines(panel)[0]


def test_a_chart_without_a_current_price_draws_none_and_reports_nothing():
    for absent in ({}, {"live_price": None}, {"live_price": float("nan")},
                   {"live_price": float("inf")}):
        ax, problems = _axes(**absent)
        assert _named(ax) == [] and len(ax.texts) == 0, absent
        assert len(ax.get_lines()) == 6, absent
        assert problems == [], (absent, problems)


# --- 3. the engine path ------------------------------------------------------

def _run(move):
    """
    One run through the live path on entry 2's frames, the forming candle's
    close `move` times the decision close. The decision object, and what the
    chart was given.
    """
    import core.engine_core as engine_core
    import test_wrong_candles_are_read_for as entry2

    def reply(rows):
        last = list(rows[-1])
        last[4] = last[1] * move
        last[2], last[3] = max(last[1], last[4]), min(last[1], last[4])
        return original_reply(rows[:-1] + [last])

    given = []
    original_reply, original_chart = entry2._Reply, engine_core.plot_engine_chart
    entry2._Reply = reply
    engine_core.plot_engine_chart = lambda **kwargs: given.append(kwargs)
    try:
        decision = entry2._route(entry2._trade_set())
    finally:
        entry2._Reply = original_reply
        engine_core.plot_engine_chart = original_chart
    assert "error" not in decision, decision
    assert len(given) == 1, given
    return decision, given[0]


def _without_the_live_price(decision):
    """
    The decision with its three live prices out, and its paths cut to the file's
    name: each run wrote to a temporary folder of its own.
    """
    out = copy.deepcopy(decision)
    for candle in out["provenance"]["decision_candles"].values():
        candle.pop("live_price")
    for holder, key in ((out, "decision_log_path"),
                        (out["provenance"], "archive_path"),
                        (out["lineage"]["archive"], "path")):
        assert holder[key], (key, holder[key])
        holder[key] = os.path.basename(holder[key])
    return out


def test_on_the_engine_path_the_chart_is_given_the_records_live_price():
    pytest.importorskip("pandas_ta")
    decision, given = _run(1.03)
    recorded = decision["provenance"]["decision_candles"]["struct"]["live_price"]
    close = decision["exit"]["current_price"]
    assert abs(recorded / close - 1.03) < 1e-9, (recorded, close)
    assert given["live_price"] == recorded, given["live_price"]
    assert given["df"]["close"].iloc[-1] == close, "the chart's candles end at the close"


def test_on_the_engine_path_no_decision_reads_the_current_price():
    pytest.importorskip("pandas_ta")
    up, _ = _run(1.30)
    down, _ = _run(0.70)
    assert up["exit"]["action"] == "CONSERVATIVE LONG", up["exit"]
    prices = [d["provenance"]["decision_candles"]["struct"]["live_price"]
              for d in (up, down)]
    assert prices[0] > 1.8 * prices[1], prices
    a, b = _without_the_live_price(up), _without_the_live_price(down)
    differ = sorted(k for k in set(a) | set(b) if repr(a.get(k)) != repr(b.get(k)))
    assert differ == [], {k: (a.get(k), b.get(k)) for k in differ}
