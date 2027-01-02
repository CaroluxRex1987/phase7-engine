"""
The rules read a second time, in plain arithmetic, decide as the engine does.

29 December 2026, for question 8 of 28 September. What the second reading is, and
what it cannot catch, is said where it stands: second_reading.py.

The recorded runs hold the readings. Then a run is drawn across each line that
decides: the second reading finds where its answer turns, and the engine has to
turn there too, to one part in ten million.
"""

import os
import sys
from unittest.mock import patch

import pytest

pytest.importorskip("pandas_ta")

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import second_reading
import test_each_deciding_part_changes_an_outcome as parts
from core import engine_core


# --- the two readings of one run ----------------------------------------------

def _read(frames):
    four = {name: frames["TESTUSDT_4h"][name].tolist()
            for name in ("open", "high", "low", "close", "volume", "quote_volume")}
    return second_reading.decide(four, frames["TESTUSDT_1d"]["close"].tolist(),
                                 four["quote_volume"][-1])


def _engine(frames):
    with patch.object(engine_core, "plot_engine_chart", lambda **k: None):
        return second_reading.said(parts.entry2._route(frames))


def _differences(frames):
    return second_reading.differences(_read(frames), _engine(frames))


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
EXTREME = parts.AERO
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


def test_a_risk_refusal_names_the_side_where_its_signal_did_not_hold_either():
    """2 January 2027, 10:05: NEAR rose in EXTREME volatility against a BEARISH daily trend. The
    record told both refusals, as R9 has it, and this reading had expected the risk's alone."""
    told = {}
    for turned in (False, True):
        for name, move in (("neither", None), ("day", (DAY, 0.3)),
                           ("thin", (_times(None, *VOLUME), 1e-6))):
            frames = parts._frames(EXTREME)
            if turned:
                _upside_down(frames)
            if move:
                move[0](frames, move[1])
            read = _read(frames)
            assert read["action"] == "NO-TRADE (RISK TOO HIGH)"
            assert not _differences(frames), (turned, name)
            told[turned, name] = read["told"]
    assert told == {(False, "neither"): "", (False, "day"): "", (False, "thin"): "SHORT",
                    (True, "neither"): "", (True, "day"): "LONG", (True, "thin"): "LONG"}
