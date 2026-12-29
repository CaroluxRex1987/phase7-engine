"""
The rules read a second time, in plain arithmetic, decide as the engine does.

29 December 2026, for question 8 of 28 September: would the tests catch a change
that is wrong but consistent? With a number moved in the code and the golden
snapshot taken anew, every record agrees with itself. The reading below shares no
code with the engine and takes no number from it. Each is written out from the
requirement it belongs to (R1 to R32 in the audit instruction, Section 4a), so a
rule that changes has to change here too. The same hand wrote both: this catches a
slip in the code, not a rule that was misread.

The recorded runs hold the readings. Then a run is drawn across each line that
decides: the second reading finds where its answer turns, and the engine has to
turn there too, to one part in ten million.
"""

import math
import os
import sys
from unittest.mock import patch

import pytest

pytest.importorskip("pandas_ta")

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import test_each_deciding_part_changes_an_outcome as parts
from core import engine_core


# --- the second reading -------------------------------------------------------

def _average(values, n, share):
    """The mean of the first n, then `share` of the way to each value after them."""
    out = [sum(values[:n]) / n]
    for value in values[n:]:
        out.append(out[-1] + (value - out[-1]) * share)
    return out


def _median(values):
    values = sorted(values)
    half = len(values) // 2
    return values[half] if len(values) % 2 else (values[half - 1] + values[half]) / 2


def _most_traded(high, low, volume):
    """The middle of the fullest of 50 equal price bins, each candle's volume spread over its range."""
    bottom, width = min(low), (max(high) - min(low)) / 50
    bins = [0.0] * 50
    for h, l, v in zip(high, low, volume):
        for i in range(50):
            shared = min(h, bottom + width * (i + 1)) - max(l, bottom + width * i)
            if shared > 0:
                bins[i] += v * shared / (h - l)
    return bottom + width * (bins.index(max(bins)) + 0.5)


def _read(frames):
    s = {name: frames["TESTUSDT_4h"][name].tolist()[-449:]
         for name in ("open", "high", "low", "close", "volume", "quote_volume")}
    o, h, l, c, v = (s[name] for name in ("open", "high", "low", "close", "volume"))
    daily = frames["TESTUSDT_1d"]["close"].tolist()[-200:]
    close, steps = c[-1], range(1, len(c))
    out = {"close": close}

    fast, slow = (_average(c, n, 2 / (n + 1)) for n in (20, 50))
    gains = _average([max(c[i] - c[i - 1], 0.0) for i in steps], 14, 1 / 14)
    falls = _average([max(c[i - 1] - c[i], 0.0) for i in steps], 14, 1 / 14)
    rsi = [100 * g / (g + f) for g, f in zip(gains, falls)]
    true_range = [h[0] - l[0]] + [max(h[i], c[i - 1]) - min(l[i], c[i - 1]) for i in steps]
    atr = _average(true_range, 14, 1 / 14)[-1]
    up = [h[i] - h[i - 1] for i in steps]
    down = [l[i - 1] - l[i] for i in steps]
    plus = _average([u if u > d and u > 0 else 0.0 for u, d in zip(up, down)], 14, 1 / 14)
    minus = _average([d if d > u and d > 0 else 0.0 for u, d in zip(up, down)], 14, 1 / 14)
    adx = _average([100 * abs(p - m) / (p + m) for p, m in zip(plus, minus)], 14, 1 / 14)[-1]
    hvn = _most_traded(h, l, v)
    out.update(EMA_20=fast[-1], EMA_50=slow[-1], RSI=rsi[-1], ATR=atr, ADX=adx, hvn=hvn)

    # R6: the slow average's way, with the fast one on that side of it.
    side = ("LONG" if slow[-1] > slow[-2] and fast[-1] > slow[-1]
            else "SHORT" if slow[-1] < slow[-2] and fast[-1] < slow[-1] else None)
    way = -1 if side == "SHORT" else 1
    # R23, R24: the stop, and the targets one, two and three times as far.
    move = atr / close
    out["volatility"], factor = (("EXTREME", 1.60) if move > 0.04 else ("HIGH", 1.35) if move > 0.02
                                 else ("MEDIUM", 1.0) if move > 0.01 else ("LOW", 0.85))
    away = atr * 1.2 * factor
    if side:
        out.update(stop=close - way * away, t1=close + way * away, t2=close + way * 2 * away,
                   t3=close + way * 3 * away)
        # R16: what Target 1 is worth after 0.40% of fees.
        out["net"] = away / close * 100 - 0.40
    # R12: over four candles.
    against = ((c[-1] > c[-5] and rsi[-1] < rsi[-5]) if side == "LONG"
               else (c[-1] < c[-5] and rsi[-1] > rsi[-5]))
    # R14: the daily close against its 50 day average.
    day = _average(daily, 50, 2 / 51)[-1]
    # R18: the trigger candle, and its volume.
    beyond = (close > max(o[-1], c[-2]) if side == "LONG" else close < min(o[-1], c[-2]))
    out["usual"] = _median(v[-21:-1])
    # R19: entry quality.
    out["distance"] = 80 * max(0.0, 1 - abs(close - (fast[-1] + slow[-1]) / 2) / atr / 3)
    out["nearness"] = 20 * max(0.0, 1 - abs(close - hvn) / atr / 2)
    out["score"] = score = out["distance"] + out["nearness"]
    # R3, R4: a wide candle on ordinary volume, and one volume over ten times the usual.
    wide = any(true_range[i] > 5 * _median(true_range[i - 20:i]) and v[i] < 2 * _median(v[i - 20:i])
               for i in range(len(c) - 20, len(c)))
    unsure = wide or max(v[-20:]) > 10 * _median(v[-20:])

    # R8: the gates in their order; the first that refuses gives the action.
    out["action"] = (
        "NO-TRADE (RISK TOO HIGH)" if move > 0.04 or not 0.2 <= away / close * 100 <= 8
        else "WAIT" if side is None
        else "NO-TRADE (SIGNAL UNCONFIRMED)" if adx < 20 or against
        else "NO-TRADE (MACRO AGAINST)" if side == "LONG" and daily[-1] < day
        else "NO-TRADE (THIN MARKET)" if s["quote_volume"][-1] < 10000
        else "NO-TRADE (TARGET TOO CLOSE)" if out["net"] < 3
        else "NO-TRADE (HVN IN THE WAY)" if 0 < way * (hvn - close) <= away
        else "WAIT" if not beyond or not v[-1] > out["usual"] or score < 50
        else "NO-TRADE (DEGRADED INPUT)" if unsure
        else side if score >= 70 else f"CONSERVATIVE {side}")
    # The sentences speak of this side alone; with none, of what each would need.
    out["told"] = ("" if "RISK" in out["action"] else side or "LONG SHORT")
    return out


WORDS = {"LONG": ("rising", "is above it", "the long", "close above", "closed above", "bullish bias"),
         "SHORT": ("falling", "is below it", "the short", "close below", "closed below", "bearish bias")}


def _engine(frames):
    with patch.object(engine_core, "plot_engine_chart", lambda **k: None):
        d = parts.entry2._route(frames)
    risk, entry, bar = d["risk"], d["entry"], d["lineage"]["indicators_at_decision_bar"]
    said = " ".join(d["explanation"]["reasons"])
    out = {name: bar[name] for name in ("EMA_20", "EMA_50", "RSI", "ATR", "ADX")}
    out.update(close=d["exit"]["current_price"], hvn=d["structure"]["hvn"], action=d["exit"]["action"],
               volatility=d["bias"]["volatility"].split()[0], usual=entry["trigger_volume_median"],
               distance=entry["distance_pts"], nearness=entry["hvn_pts"], score=entry["score"],
               told=" ".join(side for side, words in WORDS.items() if any(w in said for w in words)))
    if d["bias"]["raw"] != "NEUTRAL":
        out.update(stop=risk["atr_stop"], net=risk["t1_net_pct"],
                   **dict(zip(("t1", "t2", "t3"), risk["targets"])))
    return out


def _differences(frames):
    want, got = _read(frames), _engine(frames)
    assert set(want) == set(got), set(want) ^ set(got)
    return {name: (want[name], got[name]) for name in want
            if want[name] != got[name] and (isinstance(want[name], str) or not math.isclose(
                want[name], got[name], rel_tol=1e-9, abs_tol=1e-12))}


# --- a run drawn across the lines ---------------------------------------------

def _all_prices(f, x):
    """Every price drawn toward the last close, or away from it."""
    parts._calm(x)(f["TESTUSDT_4h"])


def _last_close(name):
    def move(f, x):
        last = f[name].iloc[-1]
        close = last["close"] * x
        f[name].loc[last.name, ["high", "low", "close"]] = (
            max(last["high"], close), min(last["low"], close), close)
    return move


def _times(back, *columns):
    """These columns of the 4h candle that is `back` from the end, or of every one."""
    def move(f, x):
        rows = f["TESTUSDT_4h"].index
        f["TESTUSDT_4h"].loc[rows[-back:][:1] if back else rows, list(columns)] *= x
    return move


def _upside_down(frames):
    """Every price turned over, so that what falls rises."""
    for name in ("TESTUSDT_4h", "TESTUSDT_1d"):
        df = frames[name]
        turned = {a: df["close"].iloc[-1] ** 2 / df[b] for a, b in
                  (("open", "open"), ("high", "low"), ("low", "high"), ("close", "close"))}
        frames[name] = df.assign(**turned, quote_volume=df["volume"] * turned["close"])
    return frames


def _long():
    frames = _upside_down(parts._frames(parts.TRADE))
    _all_prices(frames, 1.1)
    return frames


def _with_a_wick():
    frames = parts._frames(parts.TRADE)
    _times(19, "high")(frames, 1.25)
    return frames


CLOSE, DAY = _last_close("TESTUSDT_4h"), _last_close("TESTUSDT_1d")
VOLUME = ("volume", "quote_volume")
DIVERGED = "dogeusdt_4h_9cdc4f0b4f26dd76"
PATHS = (  # the run, and what is moved in it, from where to where
    (parts.TRADE, (_all_prices, 0.05, 2.0), (CLOSE, 0.985, 1.015),
     (_times(None, *VOLUME), 0.0001, 0.1), (_times(1, *VOLUME), 0.2, 1.0),
     (_times(10, *VOLUME), 1.0, 50.0), (_times(19, "high"), 1.0, 1.05)),
    (_with_a_wick, (_times(19, *VOLUME), 0.5, 5.0)),
    (_long, (_all_prices, 0.05, 2.0), (CLOSE, 0.985, 1.015), (_times(1, *VOLUME), 0.2, 1.0)),
    ("suiusdt_4h_ef826280fe6dcd35", (_times(1, "high"), 1.0, 1.05), (CLOSE, 0.96, 1.01)),
    (DIVERGED, (CLOSE, 0.96, 1.03)),
    ("dogeusdt_4h_3b7ace0e89b46727", (DAY, 1.0, 1.3), (CLOSE, 0.97, 1.03)),
    (parts.SOL, (CLOSE, 0.88, 1.06)),
)


def _turns(base, move, start, end):
    """Each place on the way where the second reading's answer turns: the last run before it, the first after."""
    def at(x):
        frames = {name: frame.copy() for name, frame in base.items()}
        move(frames, x)
        read = _read(frames)
        return (read["action"], read["volatility"]), frames

    here = start
    for step in range(1, 25):
        there = start + (end - start) * step / 24
        while at(here)[0] != at(there)[0]:
            low, high = here, there
            while high - low > 1e-7 * high:
                middle = (low + high) / 2
                low, high = (middle, high) if at(middle)[0] == at(here)[0] else (low, middle)
            yield at(low), at(high)
            here = high
        here = there


def test_the_recorded_runs_read_the_same():
    runs = sorted(name[:-8] for name in os.listdir(parts.RUNS))
    assert len(runs) == 13
    for run in runs:
        for frames in (parts._frames(run), _upside_down(parts._frames(run))):
            assert not _differences(frames), run
    # A close that stands where it stood four candles ago is no disagreement.
    for frames in (parts._frames(DIVERGED), _upside_down(parts._frames(DIVERGED))):
        df = frames["TESTUSDT_4h"]
        CLOSE(frames, df["close"].iloc[-5] / df["close"].iloc[-1])
        df.loc[df.index[-1], "close"] = df["close"].iloc[-5]
        assert _read(frames)["action"] != "NO-TRADE (SIGNAL UNCONFIRMED)"
        assert not _differences(frames)


def test_the_engine_turns_where_the_second_reading_does():
    met = set()
    for run, *moves in PATHS:
        base = run() if callable(run) else parts._frames(run)
        for move in moves:
            for turn in _turns(base, *move):
                for answer, frames in turn:
                    assert not _differences(frames), (run, move, answer)
                    met.update(answer)
    # Every action that a run of clean candles can end in, and the four volatility states.
    assert len(met) == 16, met
