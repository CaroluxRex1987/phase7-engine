"""
The two scripts behind "Ruling, 25 December 2026 -- Goal B for ten pairs ..." in
PHASE7_DECISIONS.md: docs/build/measure_candle_checks.py, held to the engine's own
functions on made-up candles, and docs/build/measure_goal_b_rules.py, whose trade and luck
test are worked by hand from the ruling. No test asks MEXC, and none reads a real price.
The first script read MEXC's candles, and the engine reads OKX's since 27 December 2026, so
its chain count is held to the exact rule of that time, written out below.

No fixtures: run_tests.py calls every test with no arguments.
"""

import gzip
import importlib.util
import json
import os
import sys

import numpy as np
import pandas as pd
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from data.validation import ROUNDING_STEP, validate_ohlcv

COLUMNS = ["open", "high", "low", "close", "volume", "quote_volume"]


def _tool(name):
    path = os.path.join(REPO, "docs", "build", name + ".py")
    spec = importlib.util.spec_from_file_location("phase7_" + name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _candles(rng, count):
    close = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, count)))
    opened = np.concatenate([[100.0], close[:-1]])
    high = np.maximum(opened, close) * (1 + rng.uniform(0, 0.01, count))
    low = np.minimum(opened, close) * (1 - rng.uniform(0, 0.01, count))
    volume = np.round(np.exp(rng.normal(8, 0.6, count)), 2)
    turnover = np.round(volume * (opened + high + low + close) / 4, 2)
    return pd.DataFrame(dict(zip(COLUMNS, (opened, high, low, close, volume, turnover))))


def test_the_candle_check_refuses_what_the_engine_refuses():
    pytest.importorskip("pandas_ta")
    from indicators import indicators
    tool = _tool("measure_candle_checks")
    tool.END = tool.ms(2020, 8, 1)
    bars = tool.BAR
    rng = np.random.default_rng(7)
    made = {}
    for name in bars:
        df = _candles(rng, (tool.END - tool.FETCH) // bars[name])
        df.index = tool.FETCH + np.arange(len(df)) * bars[name]
        made[name] = df
    four, daily = made["4h"], made["1d"]

    def fit(df, i):
        df.iloc[i, 5] = df.iloc[i, 4] * df.iloc[i, :4].mean()

    # The first decision is on candle 1469. No fault lies where another one refuses already.
    four.iloc[1500, 1] *= 1.4                   # a wide candle on ordinary volume
    fit(four, 1500)
    four.iloc[1530, 4:] *= 40                   # a volume spike
    four.iloc[1560, 0] = (four.iloc[1560, 1] + four.iloc[1560, 2]) / 2     # the chain only
    fit(four, 1560)
    four.iloc[2050, 5] *= 1.5                   # turnover that does not fit
    daily.iloc[420, 2] = daily.iloc[420, 1] * 1.1       # an impossible daily candle
    made["4h"] = four = four.drop(four.index[1030])     # a hole

    def ask(symbol, interval, start, end):
        df = made[interval].loc[start:end]
        return [[t, *map(repr, map(float, r[:5])), 0, repr(float(r[5]))]
                for t, r in zip(df.index, df.to_numpy())], None

    tool.ask = ask
    got = tool.look("TESTUSDT", ROUNDING_STEP, indicators)["years"]["2020"]

    want = dict.fromkeys(("decisions", "refused", "guard_only", "accepted",
                          "would_break_the_chain_check"), 0)
    for t in range(tool.FIRST, tool.END, bars["4h"]):
        day = t - t % bars["1d"]
        # As MEXC answers: the last so many candles there are, so past a hole one more old one.
        frames = {"4h": four.loc[:t - 1].iloc[-449:], "1d": daily.loc[:day - 1].iloc[-200:]}
        frames = {k: f.set_axis(pd.to_datetime(f.index, unit="ms")) for k, f in frames.items()}
        now = pd.Timestamp(t + 90_000, unit="ms")
        want["decisions"] += 1
        if any(validate_ohlcv(f, timeframe=k, now=now) for k, f in frames.items()):
            want["refused"] += 1
            continue
        last = frames["4h"]["volume"].iloc[-20:]
        guard = (indicators.unbacked_candle(frames["4h"]) is not None
                 or bool((last > indicators.SPIKE_RATIO * last.median()).any()))
        want["guard_only" if guard else "accepted"] += 1
        # As the engine asked it of MEXC's candles, whose open was the last close to the digit.
        want["would_break_the_chain_check"] += any(
            bool((f["open"].to_numpy()[1:] != f["close"].to_numpy()[:-1]).any())
            for f in frames.values())
    assert {k: got[k] for k in want} == want
    assert min(want.values()) > 0, want         # every kind of fault was met


def test_the_candle_check_uses_the_frames_a_live_run_reads():
    tool = _tool("measure_candle_checks")
    path = os.path.join(HERE, "fixtures", "recorded_runs", "avaxusdt_4h_91b7385c1738e1d9.json.gz")
    with gzip.open(path) as fh:
        frames = json.load(fh)["frames"]
    rows = {k: len(frames[k]["canonical"].strip().split("\n")) - 2 for k in ("struct", "macro")}
    assert tool.FRAME == {"4h": rows["struct"], "1d": rows["macro"]}


def _long(candles, stop=4.0):
    """walk() for a long bought at 100 on the candle after the first. A candle: high, low, close."""
    tool = _tool("measure_goal_b_rules")
    high, low, close = (np.array([100.0] + [c[k] for c in candles]) for k in range(3))
    opened = np.concatenate([[100.0], close[:-1]])
    marks = np.full(len(close), np.nan)
    net, last, won = tool.walk(opened, high, low, close, 0, stop, marks)
    assert abs(marks[last] - net) < 1e-9        # the account ends where the trade does
    return round(net, 6), last, won


def test_a_trade_ends_as_ruled():
    # Bought at 100: the stop 96, the targets 104, 108 and 112. The fee is 0.10.
    assert _long([(103, 95, 97)]) == (-4.1, 1, False)
    # A candle that reaches the stop and Target 1 is the stop.
    assert _long([(105, 95, 104)]) == (-4.1, 1, False)
    # Target 1's own candle reached the entry: the rest runs on, and the next one ends it.
    assert _long([(105, 99, 104), (105, 100, 101)]) == (1.9, 2, True)
    # A quarter at Target 2, a quarter at Target 3.
    assert _long([(105, 99, 104), (109, 103, 108), (113, 107, 112)]) == (6.9, 3, True)
    assert _long([(105, 99, 104), (109, 103, 108), (109, 99, 101)]) == (3.9, 3, True)
    # A candle that reaches the entry and Target 2 is the entry.
    assert _long([(105, 99, 104), (109, 100, 108)]) == (1.9, 2, True)
    # Still open at the end: what is left is worth the last close.
    assert _long([(105, 99, 104), (107, 103, 106)]) == (4.9, 2, True)


def test_the_luck_test_reads_the_months():
    tool = _tool("measure_goal_b_rules")
    rng = np.random.default_rng(1)
    assert tool.luck(np.ones(30), rng) == 1.0
    assert tool.luck(-np.ones(30), rng) == 0.0
    assert abs(tool.luck(np.tile([1.0, -1.0], 24) + 1e-9, rng) - 0.5) < 0.08
    # One lucky month out of thirty is drawn at least once in 64% of draws, and does not pass.
    assert tool.luck(np.array([100.0] + [-1.0] * 29), rng) < 0.7
    coin = {"net": np.array([3.0] * 200 + [1.0] * 200), "live": np.ones(400, bool)}
    # The average long made 2: a trade in the first month is +1, one in the third is -1.
    assert list(tool.edges([coin], [np.array([10, 380])], 4)) == [1.0, 0.0, -1.0, 0.0]
