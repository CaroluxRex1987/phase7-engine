"""
docs/build/read_forward_runs.py: the scheduled runs, read.

Written 29 December 2026 with the script. The run that is read here is the engine's own, on a recorded
run's candles by the live path with tests/made_up_okx.py for the exchange, and its log and its archive are
as it wrote them, but for the time it was logged at, which is set to the timer's. Then one thing at a time
is made wrong in it. No test reads the live logs.

No fixtures: run_tests.py calls every test with no arguments.
"""

import contextlib
import copy
import datetime as dt
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
from unittest.mock import patch

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
for folder in (os.path.dirname(HERE), HERE):
    if folder not in sys.path:
        sys.path.insert(0, folder)

UTC = dt.timezone.utc
LOG = "phase7_decision_log_testusdt.jsonl"


def _tool():
    path = os.path.join(os.path.dirname(HERE), "docs", "build", "read_forward_runs.py")
    spec = importlib.util.spec_from_file_location("phase7_read_forward_runs", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _t(text):
    return dt.datetime.fromisoformat(text).replace(tzinfo=UTC)


@contextlib.contextmanager
def _folder():
    path = tempfile.mkdtemp(prefix="phase7_read_forward_")
    try:
        yield path
    finally:
        shutil.rmtree(path, ignore_errors=True)


def _write(folder, name, *lines):
    with open(os.path.join(folder, name), "w", encoding="utf-8") as fh:
        fh.writelines((line if isinstance(line, str) else json.dumps(line)) + "\n" for line in lines)


def _command(tool, folder, after, until, *pairs):
    """(the exit code, what is printed) of the command, given two times in UTC."""
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        code = tool.main([folder, "--after", tool.swedish(after), "--until", tool.swedish(until), "--pairs", *pairs])
    return code, said.getvalue()


def _a_run_of_the_engine(tool, folder, thin=False):
    """(its record, the timer's start it is logged at): one run, its log and its archive left in `folder`.
    `thin`: hardly anything is traded on the USDC pair, whose candles are the pair's own otherwise."""
    import test_each_deciding_part_changes_an_outcome as parts

    frames, left = parts._frames(parts.TRADE), []
    frames["TESTUSDC_4h"] = frames["TESTUSDT_4h"].copy()
    if thin:
        parts._thin(frames["TESTUSDC_4h"])
    with patch.object(parts.engine_core, "plot_engine_chart", lambda **k: None), \
            patch.object(shutil, "rmtree", lambda work, **k: left.append(work)):
        parts.entry2._route(frames)
    shutil.copytree(os.path.join(left[0], "logs"), folder, dirs_exist_ok=True)
    for work in left:
        shutil.rmtree(work)
    with open(os.path.join(folder, LOG), encoding="utf-8") as fh:
        (record,) = map(json.loads, fh)
    candle = record["decision"]["provenance"]["decision_candles"]["struct"]
    start = tool.gaps.task_start(tool.gaps.parse_time(candle["close_time"]))
    record["logged_at"] = (start + dt.timedelta(seconds=10)).isoformat()
    _write(folder, LOG, record)
    return record, start


def test_a_run_of_the_engine_is_read_and_what_is_wrong_in_it_is_said():
    pytest.importorskip("pandas_ta")
    tool, minute = _tool(), dt.timedelta(minutes=1)
    with _folder() as folder:
        record, start = _a_run_of_the_engine(tool, folder)

        def contents():
            return {name: open(os.path.join(root, name), "rb").read()
                    for root, _, names in os.walk(folder) for name in names}

        def reading(*records, before=start - minute, end=start + 5 * minute):
            _write(folder, LOG, *records)
            held = contents()
            out = _command(tool, folder, before, end, "TESTUSDT")
            assert contents() == held                                # it writes nothing
            return out

        code, said = reading(record)
        assert code == 0, said
        assert "1 of 1 pairs, 1 decided the same when read again; CONSERVATIVE SHORT 1\n" in said, said
        price, stop = record["decision"]["exit"]["current_price"], record["decision"]["risk"]["atr_stop"]
        assert f"TESTUSDT CONSERVATIVE SHORT at {price:.6g}, stop {stop:.6g}, Target 1 " in said, said
        assert "To look at: nothing" in said and said.rstrip().endswith(tool.swedish(start)), said

        def of(*path):
            """Where in the record: ("risk", "atr_stop") gives its risk block and "atr_stop"."""
            def place(decision):
                for name in path[:-1]:
                    decision = decision[name]
                return decision, path[-1]
            return place

        candles = ("provenance", "decision_candles")
        for place, wrong, words, same in (
                (of("exit", "action"), "WAIT",
                 "read again, action is CONSERVATIVE SHORT, and the record says WAIT", 0),
                # Not to the last digit, which is another one on an ARM processor.
                (of("risk", "atr_stop"), stop * (1 + 1e-8), f"read again, stop is {str(stop)[:12]}", 0),
                (of("entry", "score"), None, "and the record says None", 0),
                (of("risk", "targets"), None, "it could not be read again (TypeError", 0),
                (of("provenance", "archive_path"), "logs/archive/gone.json.gz",
                 "no archive to read it again from", 0),
                (of("provenance", "input_hashes", "floor"), "0" * 64,
                 "the archive is not of this record: floor", 1),
                (of("provenance", "run_hash"), "0" * 64, "the archive is not of this record: run_hash", 1),
                (of(*candles, "btc", "exchange_marked_closed"), False,
                 "btc's last candle has no mark that it closed", 1),
                (of(*candles, "struct", "open_time"), "2026-01-01 00:00:00",
                 "struct ends with the candle of 2026-01-01 00:00:00 UTC, not the last closed", 1),
                (of(*candles, "macro", "open_time"), "2026-01-01 00:00:00",
                 "macro ends with the candle of 2026-01-01 00:00:00 UTC, not the last closed", 1),
                (of(*candles, "floor"), None, "no floor series", 1),
                (of("degradation"), {"degraded": True, "missing_inputs": ["macro: made up"]},
                 "degraded: macro: made up", 1)):
            altered = copy.deepcopy(record)
            block, name = place(altered["decision"])
            assert block[name] != wrong
            block[name] = wrong
            code, said = reading(altered)
            assert code == 1 and "To look at: 1\n" in said and words in said, (words, said)
            assert f"1 of 1 pairs, {same} decided the same" in said, (words, said)

        later = copy.deepcopy(record)
        later["logged_at"], later["decision"]["exit"]["action"] = (start + minute).isoformat(), "WAIT"
        code, said = reading(record, later)
        assert code == 1 and "To look at: 1\n" in said, said
        assert "TESTUSDT has 2 records; the first is read" in said, said

        # Read already, or its five minutes not over; and a run by hand is not the timer's.
        for before, end in ((start, start + 60 * minute), (start - minute, start + 4 * minute)):
            code, said = reading(record, before=before, end=end)
            assert code == 0 and said.startswith("No start of the timer after "), said
        by_hand = dict(record, logged_at=(start + 7 * minute).isoformat())
        code, said = reading(by_hand)
        assert code == 0 and f"{tool.swedish(start)}  not made\n" in said, said


def test_the_liquidity_floor_is_read_from_its_own_series():
    """The USDC pair is thin and the pair that is decided on is not: from its own turnover it would trade."""
    pytest.importorskip("pandas_ta")
    tool = _tool()
    with _folder() as folder:
        _, start = _a_run_of_the_engine(tool, folder, thin=True)
        code, said = _command(tool, folder, start - dt.timedelta(minutes=1), start + dt.timedelta(minutes=5),
                              "TESTUSDT")
    assert code == 0 and "1 decided the same when read again; THIN MARKET 1\n" in said, said


def test_a_wrong_stop_is_seen_at_pepes_price():
    """A fixed allowance beside the relative one would let it through."""
    differences = _tool().second_reading.differences
    assert differences({"stop": 3.8e-06}, {"stop": 3.8e-06 * (1 + 1e-8)})
    assert not differences({"stop": 3.8e-06, "nearness": 0.0}, {"stop": 3.8e-06 * (1 + 1e-10), "nearness": 1e-15})
    assert differences({"stop": 3.8e-06}, {}) == {"stop": (3.8e-06, None)}


def test_a_run_that_failed_is_named_and_one_that_was_not_made_is_counted():
    tool = _tool()
    first = _t("2026-12-29 21:05:00")                                # 22:05 in Sweden
    failure = {"logged_at": "2026-12-29T21:05:04+00:00", "live": True, "error": "Data fetch failed: made up"}
    with _folder() as folder:
        _write(folder, "phase7_failed_runs_ethusdt.jsonl", dict(failure, error="an earlier one", live=False), failure)
        _write(folder, "phase7_engine.log",
               "2026-12-29 21:05:04,100 - ERROR - an hour before the start",
               "2026-12-29 22:05:01,000 - INFO - Starting Phase-7 engine for ETHUSDT on 4h",
               "2026-12-29 22:05:04,100 - ERROR - Engine returned error for ETHUSDT: Data fetch failed: made up",
               "2026-12-29 22:05:05,200 - WARNING - another")
        code, said = _command(tool, folder, first - dt.timedelta(hours=1), first + dt.timedelta(hours=5),
                              "ETHUSDT", "SOLUSDT")
    lines = said.splitlines()
    assert code == 1, said
    assert lines[0].endswith("2, of which 1 made a run."), said
    assert lines[1:3] == ["  2026-12-29 22:05  no record of any pair", "  2026-12-30 02:05  not made"], said
    assert lines[-5:] == [
        "To look at: 3",
        "  2026-12-29 22:05  ETHUSDT has no record; its run returned: Data fetch failed: made up",
        "  2026-12-29 22:05  SOLUSDT has no record; nothing says why",
        "  2026-12-29 22:05  2 warnings or errors in the process log, the first: ERROR Engine returned error "
        "for ETHUSDT: Data fetch failed: made up",
        "The last start read: 2026-12-30 02:05"], said


def test_the_starts_are_the_timers_in_both_clocks():
    """Swedish time and the candle each reads, in UTC, worked out by hand."""
    tool = _tool()
    for after, until, expected in (
            # winter: 65 minutes after the close, and the last one's five minutes are not over
            ("2026-12-29 17:05", "2026-12-30 09:09",
             [("2026-12-29 22:05", "2026-12-29 16:00"), ("2026-12-30 02:05", "2026-12-29 20:00"),
              ("2026-12-30 06:05", "2026-12-30 00:00")]),
            # summer: five minutes after it
            ("2026-07-01 00:05", "2026-07-01 08:10",
             [("2026-07-01 06:05", "2026-07-01 00:00"), ("2026-07-01 10:05", "2026-07-01 04:00")]),
            # the night the clocks go back
            ("2026-10-24 20:05", "2026-10-25 05:10",
             [("2026-10-25 02:05", "2026-10-24 20:00"), ("2026-10-25 06:05", "2026-10-25 00:00")]),
            # the night they go forward has no 02:05: one start reads the later of two candles
            ("2027-03-27 21:05", "2027-03-28 08:10",
             [("2027-03-28 06:05", "2027-03-28 00:00"), ("2027-03-28 10:05", "2027-03-28 04:00")])):
        got = [(tool.swedish(start), opened.strftime(tool.FORMAT))
               for start, opened in tool.starts(_t(after), _t(until)).items()]
        assert got == expected, (after, got)
