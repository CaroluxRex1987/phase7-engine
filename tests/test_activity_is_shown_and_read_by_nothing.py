"""
The ACTIVITY line: how much the decision candle traded, from 1 to 10.

Viktor's ruling of 31 December 2026 (docs/PHASE7_DECISIONS.md, "Ruling, 31 December 2026 -- the
panel shows how much the decision candle traded ..."). Two things are held here. The number is the
rule's, worked out a second time in other arithmetic. And it is shown only: the engine decides the
same with any number, with none, and when working it out fails.
"""

import contextlib
import io
import os
import sys
from unittest.mock import patch

import numpy as np
import pandas as pd
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]

from core.panel_render import _activity_line, render_panel
from indicators import activity
from indicators.activity import ACTIVITY_DAYS, activity_word, read_activity


def _candles(volumes, end="2027-01-01 16:00"):
    index = pd.date_range(end=end, periods=len(volumes), freq="4h")
    return pd.DataFrame({"volume": np.asarray(volumes, dtype=float)}, index=index)


def _ranked(now, before=range(1, 31), other=1000.0):
    """181 candles: those of the decision candle's hour hold `before`, oldest first, and the rest `other`."""
    volumes = [other] * 181
    volumes[:-1:6] = list(before)
    volumes[-1] = now
    return _candles(volumes)


def test_the_number_is_the_candles_place_among_the_thirty():
    # By hand: over 15 of the 30 is the middle, 5; 10 begins at 28; 1 ends at 3.
    for over, number in ((0, 1), (3, 1), (4, 2), (12, 4), (15, 5), (16, 6), (27, 9), (28, 10), (30, 10)):
        assert read_activity(_ranked(over + 0.5)) == {
            "number": number, "above": over, "compared_with": 30, "problem": None}, over
    # Equal ones count as half: a coin that always trades the same is ordinary, and not quiet.
    assert read_activity(_ranked(7.0, [7.0] * 30))["number"] == 5
    # So 10 does not say that 28 were lower.
    assert read_activity(_ranked(50.0, list(range(25)) + [50.0] * 5)) == {
        "number": 10, "above": 25, "compared_with": 30, "problem": None}
    assert ACTIVITY_DAYS == 30


def test_only_the_same_hour_of_the_thirty_days_before_counts():
    want = read_activity(_ranked(20.5))
    # The other hours can hold anything, and so can what is older than 30 days.
    assert read_activity(_ranked(20.5, other=0.001)) == want
    older = pd.concat([_candles([9e9] * 60, end="2026-12-02 12:00"), _ranked(20.5)])
    assert older.index.is_monotonic_increasing and read_activity(older) == want
    # Found by the clock and not by counting rows: with a candle of another hour gone, the same answer.
    assert read_activity(_ranked(20.5).drop(pd.Timestamp("2026-12-20 08:00"))) == want


def test_with_too_little_history_there_is_no_number():
    none = {"number": None, "above": None}
    short = read_activity(_ranked(20.5).iloc[1:])
    assert short == dict(none, compared_with=29, problem=(
        "too little history, 29 of the 30 days before have a candle to compare with"))
    for unreadable in (float("nan"), float("inf"), -1.0):
        assert read_activity(_ranked(20.5, [unreadable] + list(range(2, 31))))["compared_with"] == 29
        assert read_activity(_ranked(unreadable)) == dict(
            none, compared_with=30, problem="the decision candle's volume could not be read")


def test_it_never_raises():
    for broken in (None, pd.DataFrame(), pd.DataFrame({"close": [1.0]}), _ranked(1.0).reset_index(drop=True)):
        out = read_activity(broken)
        assert out["number"] is None and out["problem"] == "it could not be worked out", out


def test_the_word_is_made_from_the_number():
    assert [activity_word(n) for n in range(1, 11)] == ["LOW"] * 3 + ["MEDIUM"] * 4 + ["HIGH"] * 3
    assert [activity_word(n) for n in (0, 11, None, True, 5.0, "5")] == [None] * 6


def test_the_line_says_the_number_or_why_there_is_none():
    assert _activity_line(read_activity(_ranked(5.5))) == (
        "ACTIVITY   : 2/10 (LOW) -- traded more than on 5 of the 30 days before, same hours; no gate reads it\n")
    assert _activity_line(read_activity(_ranked(20.5).iloc[1:])) == (
        "ACTIVITY   : no number -- too little history, 29 of the 30 days before have a candle to compare with\n")
    for nothing in (None, {}, {"number": 11}, {"number": None}):
        assert _activity_line(nothing) == "ACTIVITY   : no number -- it was not worked out\n"


def _second_reading(frame):
    """The same rule from the archived candles, by rows and with a sorted list."""
    volumes = frame["volume"].tolist()
    now, before = volumes[-1], sorted(volumes[-181:-1:6])
    place = (np.searchsorted(before, now, "left") + np.searchsorted(before, now, "right")) / 2
    return min(n for n in range(1, 11) if place <= 3 * n)


def test_the_engine_decides_the_same_whatever_the_number_is():
    pytest.importorskip("pandas_ta")
    import test_each_deciding_part_changes_an_outcome as parts
    from core import engine_core
    from models import signal_router

    def decided(frames):
        with patch.object(engine_core, "plot_engine_chart", lambda **k: None), \
                contextlib.redirect_stdout(io.StringIO()):
            out = parts.entry2._route(frames)
            panel = render_panel(out)
        shown = out.pop("activity")
        for block, key in ((out, "decision_log_path"), (out["provenance"], "archive_path"),
                           (out["lineage"]["archive"], "path")):
            block.pop(key)              # each run here has a folder of its own
        return repr(out), shown, panel

    def broken(*args):
        raise ValueError("planted")

    seen = set()
    for run in sorted(name[:-8] for name in os.listdir(parts.RUNS)):
        frames = parts._frames(run)
        whole, shown, panel = decided(frames)
        assert shown["number"] == _second_reading(frames["TESTUSDT_4h"]), run
        assert f"ACTIVITY   : {shown['number']}/10 (" in panel, run
        seen.add(shown["number"])
        for number in (1, 10):
            with patch.object(engine_core, "read_activity", lambda df: dict(shown, number=number)):
                assert decided(frames)[:2] == (whole, dict(shown, number=number)), run
        with patch.object(activity, "_readable", broken):
            again, none, panel = decided(frames)
        assert again == whole and none["number"] is None, run
        assert "ACTIVITY   : no number -- it could not be worked out" in panel, run
    assert len(seen) > 3, seen
    # A router that is handed none goes on too.
    real = signal_router.SignalRouter._build_decision_object
    with patch.object(signal_router.SignalRouter, "_build_decision_object",
                      lambda self, *a, **k: real(self, *a, **dict(k, activity=None))):
        assert decided(frames)[0] == whole


def test_nothing_but_the_panel_reads_it():
    """Every mention in the engine's code, by file: made, passed on, declared, printed."""
    from core import code_fingerprint
    import ast
    root, found = os.path.dirname(HERE), {}
    for path in code_fingerprint.iter_source_files(root):
        path = path if os.path.isabs(path) else os.path.join(root, path)
        with open(path, encoding="utf-8") as fh:
            tree = ast.parse(fh.read())
        names = sum("activity" in str(getattr(node, field, "")).lower()
                    for node in ast.walk(tree) for field in ("id", "attr", "arg", "name", "module")) + sum(
            isinstance(node, ast.Constant) and node.value == "activity" for node in ast.walk(tree))
        if names:
            found[os.path.relpath(path, root).replace(os.sep, "/")] = names
    assert set(found) == {"indicators/activity.py", "core/engine_core.py", "models/signal_router.py",
                          "core/decision_contract.py", "core/panel_render.py"}, found
