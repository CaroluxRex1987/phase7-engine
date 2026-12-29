"""
The scheduled runs, read: what each decided, and whether each is as it should be.

Written 29 December 2026, so that no session writes this reading again. It prints one line for each
start of the timer after the time given, then every LONG and SHORT, then what is to be looked at, and
ends with 1 when there is any of that. It writes nothing. Python 3.10 with pandas is enough.

    python3 -B docs/build/read_forward_runs.py logs --after "2026-12-29 18:05"

The time is Swedish, as every time printed: the last run that was read, which the report ends with.

WHAT IS LOOKED AT. A run is what its pairs logged live in the five minutes from its start, by
count_forward_measurement.py's clock and for its ten pairs.

  - Each pair has one record. One with none is named, with the error its run returned.
  - It was decided on the last candle closed, of each of the four series, and OKX had marked it.
  - No reading was missing from it (`degraded`).
  - Its archive holds the candles and the settings it names, by their hashes.
  - The rules read a second time from those candles, in plain arithmetic (tests/second_reading.py),
    give what it says: the action, the stop and the targets, the indicators they rest on, entry
    quality, and the side that its sentences speak of.
  - The process log has no warning and no error from those five minutes.

WHAT IT CANNOT SAY. Why a start made no run: the logs do not hold it, and "not made" is all that is
printed. Whether a rule is right: the second reading is by the same hand as the engine. And it is
today's: a run of an earlier `code_hash` whose rules were others is read by that commit's script.

tests/test_read_forward_runs.py checks it on a run made there and never reads the live logs.
Documentation tooling, under docs/, which the code fingerprint does not read.
"""

import argparse
import collections
import datetime as dt
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
if REPO not in sys.path:
    sys.path.insert(0, REPO)


def _module(*path):
    spec = importlib.util.spec_from_file_location("phase7_" + path[-1][:-3], os.path.join(REPO, *path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


counting = _module("docs", "build", "count_forward_measurement.py")
second_reading = _module("tests", "second_reading.py")
gaps = counting.gaps

from core import lineage  # noqa: E402

FORMAT = "%Y-%m-%d %H:%M"


def swedish(t):
    return counting.stockholm(t).strftime(FORMAT)


def starts(after, until):
    """{start of the timer: the open of the 4h candle it reads}, of those later than `after` whose five
    minutes are over at `until`. On the day the clocks go forward one start has two candles before it,
    and reads the later."""
    out, opened = {}, counting.floor_open(after) - 2 * gaps.BAR
    while gaps.task_start(opened + gaps.BAR) + gaps.TASK_WINDOW <= until:
        if gaps.task_start(opened + gaps.BAR) > after:
            out[gaps.task_start(opened + gaps.BAR)] = opened
        opened += gaps.BAR
    return out


def failures(log_dir, pair):
    """[(when, the error)] of the pair's live runs that returned one (core/decision_log.py)."""
    path = os.path.join(log_dir, f"phase7_failed_runs_{pair.lower()}.jsonl")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        rows = [json.loads(line) for line in fh if line.strip()]
    return [(gaps.parse_time(r["logged_at"]), r["error"]) for r in rows if r.get("live") is True]


def warnings(path):
    """[(when, level and words)] of the process log's warnings and errors, whose times are Swedish."""
    out = []
    if os.path.exists(path):
        with open(path, encoding="utf-8", errors="replace") as fh:
            for m in filter(None, map(counting.LINE.match, fh)):
                if m.group(3) in ("WARNING", "ERROR", "CRITICAL"):
                    local = dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S")
                    out += [(t, f"{m.group(3)} {m.group(4)}") for t in counting.local_to_utc(local)]
    return out


def look(decision, opened, start, log_dir):
    """(what is not as it should be in one record, in words; whether the second reading was made and
    agrees; the Python that ran)."""
    wrong, provenance = [], decision["provenance"]
    yesterday = start.replace(hour=0, minute=0, second=0, microsecond=0) - dt.timedelta(days=1)
    for name in ("struct", "macro", "btc", "floor"):
        candle = (provenance.get("decision_candles") or {}).get(name)
        if not candle:
            wrong.append(f"no {name} series")
            continue
        if gaps.parse_time(candle.get("open_time")) != (yesterday if name == "macro" else opened):
            wrong.append(f"{name} ends with the candle of {candle.get('open_time')} UTC, not the last closed")
        if candle.get("exchange_marked_closed") is not True:
            wrong.append(f"{name}'s last candle has no mark that it closed")
    state = decision.get("degradation") or {}
    if state.get("degraded") is not False:
        wrong.append("degraded: " + ("; ".join(state.get("missing_inputs") or []) or "and no reading named"))

    path = os.path.join(lineage.archive_dir(log_dir), os.path.basename(provenance.get("archive_path") or ""))
    held, archive = lineage.verify_against_record(path, decision), lineage.read_archive(path)
    if not held:
        return wrong + ["no archive to read it again from"], False, None
    other = [name for name, same in held["frames"].items() if not same] + ["run_hash"] * (not held["run_hash"])
    if other:
        wrong.append("the archive is not of this record: " + ", ".join(other))
    python = ((archive.get("meta") or {}).get("code") or {}).get("python")
    try:
        frames = {name: lineage.rebuild_frame(frame["canonical"]) for name, frame in archive["frames"].items()}
        four = {name: frames["struct"][name].tolist() for name in ("open", "high", "low", "close", "volume")}
        apart = second_reading.differences(
            second_reading.decide(four, frames["macro"]["close"].tolist(),
                                  frames["floor"]["quote_volume"].tolist()[-1]),
            second_reading.said(decision))
    except (ArithmeticError, LookupError, TypeError, ValueError, AttributeError) as exc:
        return wrong + [f"it could not be read again ({type(exc).__name__}: {exc})"], False, python
    wrong += [f"read again, {name} is {one}, and the record says {other}" for name, (one, other) in apart.items()]
    return wrong, not apart, python


def of_the_run(rows, start):
    """Those of rows, each (when, ...), that fall in the five minutes from the timer's start."""
    return [row for row in rows if start <= row[0] < start + gaps.TASK_WINDOW]


def read(log_dir, after, until, pairs=counting.PAIRS):
    """The runs, the trades, what is to be looked at and the versions, as plain values."""
    due = starts(after, until)
    logs = gaps.read_logs(log_dir)
    records = {pair: [(view[2], view[0]) for view in
                      filter(None, (counting._record_view(rec) for _, rec in logs.get(pair, ())))]
               for pair in pairs}
    failed = {pair: failures(log_dir, pair) for pair in pairs}
    noted = warnings(os.path.join(log_dir, "phase7_engine.log"))
    runs, trades, wrong, versions = [], [], [], collections.Counter()
    for start, opened in due.items():
        run = {"start": start, "made": False, "records": 0, "same": 0, "actions": collections.Counter()}
        found = {pair: of_the_run(records[pair], start) for pair in pairs}
        errors = {pair: of_the_run(failed[pair], start) for pair in pairs}
        said = [words for _, words in of_the_run(noted, start)]
        runs.append(run)
        if not any(found.values()) and not any(errors.values()) and not said:
            continue
        run["made"] = True
        for pair in pairs:
            if not found[pair]:
                wrong.append((start, f"{pair} has no record; " + (
                    f"its run returned: {errors[pair][-1][1]}" if errors[pair] else "nothing says why")))
                continue
            if len(found[pair]) > 1:
                wrong.append((start, f"{pair} has {len(found[pair])} records; the first is read"))
            decision = found[pair][0][1]
            not_right, same, python = look(decision, opened, start, log_dir)
            wrong += [(start, f"{pair}: {words}") for words in not_right]
            action = decision["exit"]["action"]
            run["records"] += 1
            run["same"] += same
            run["actions"][action] += 1
            versions[decision["provenance"].get("code_hash"), python] += 1
            if action in gaps.TRADE_ACTIONS:
                trades.append((start, pair, action, decision["exit"]["current_price"],
                               decision["risk"]["atr_stop"], (decision["risk"]["targets"] or [None])[0]))
        if said:
            wrong.append((start, f"{len(said)} warnings or errors in the process log, the first: {said[0]}"))
    return {"runs": runs, "trades": trades, "wrong": wrong, "versions": versions}


def report(res, after, until, pairs):
    if not res["runs"]:
        following = min(starts(after, max(after, until) + dt.timedelta(days=1)))
        return f"No start of the timer after {swedish(after)} is over yet. The next is {swedish(following)}."
    made = sum(r["made"] for r in res["runs"])
    out = [f"The timer's starts after {swedish(after)}, to {swedish(until)}, Swedish time: "
           f"{len(res['runs'])}, of which {made} made a run."]
    for r in res["runs"]:
        actions = ", ".join(f"{label.removeprefix('NO-TRADE ').strip('()')} {n}"
                            for label, n in r["actions"].most_common())
        out.append(f"  {swedish(r['start'])}  " + (
            f"{r['records']} of {len(pairs)} pairs, {r['same']} decided the same when read again; {actions}"
            if r["records"] else "no record of any pair" if r["made"] else "not made"))
    for (code_hash, python), n in res["versions"].most_common():
        out.append(f"code_hash {code_hash} under Python {python}: {n} records")
    out.append(f"LONG and SHORT: {len(res['trades']) or 'none'}")
    for start, pair, action, *prices in res["trades"]:
        price, stop, target = (f"{p:.6g}" if isinstance(p, float) else str(p) for p in prices)
        out.append(f"  {swedish(start)}  {pair} {action} at {price}, stop {stop}, Target 1 {target}")
    out.append(f"To look at: {len(res['wrong']) or 'nothing'}")
    out += [f"  {swedish(start)}  {words[:400]}" for start, words in res["wrong"]]
    out.append(f"The last start read: {swedish(res['runs'][-1]['start'])}")
    return "\n".join(out)


def _swedish_time(text):
    try:
        return counting.local_to_utc(dt.datetime.strptime(text, FORMAT))[0]
    except (ValueError, IndexError):
        raise argparse.ArgumentTypeError(f"not a Swedish time such as 2026-12-29 18:05: {text!r}") from None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("log_dir")
    ap.add_argument("--after", required=True, type=_swedish_time, help="the last run that was read, Swedish time")
    ap.add_argument("--until", type=_swedish_time, default=None, help="Swedish time; now, when not given")
    ap.add_argument("--pairs", nargs="+", default=counting.PAIRS, metavar="PAIR")
    args = ap.parse_args(argv)
    if not os.path.isdir(args.log_dir):
        ap.error(f"no such folder: {args.log_dir}")
    until = args.until or dt.datetime.now(dt.timezone.utc)
    res = read(args.log_dir, args.after, until, tuple(args.pairs))
    print(report(res, args.after, until, args.pairs))
    return 1 if res["wrong"] else 0


if __name__ == "__main__":
    sys.exit(main())
