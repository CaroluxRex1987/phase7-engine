"""
Entry 3 of PHASE7_NEXT.md's list, measured on the decision records and the
archived candles: would a limit order at the EMA band have filled, and what
then?

Written 20 December 2026 for "Decision, 20 December 2026 -- entry 3 ..." in
PHASE7_DECISIONS.md, which files what it printed and what Claude ruled from it
under Viktor's delegation of 23:01 on 18 December. Where this script and that
entry differ, the entry holds.

Option B of finding 4 (DECISIONS, "Ruling, 27 September 2026 -- the plan is
measured from the decision close (finding 4)"): the plan becomes a limit order
at the band's edge, with the stop and targets measured from there and an
expiry. The risk model puts T1, T2 and T3 at one, two and three times the stop
distance from whatever price it is given (models/risk_model.py,
calculate_stop_targets), so the R:R is the same from any entry; what an entry
at the band changes is whether the order fills and how the trade ends. This
script measures those two.

It reads every record in the decision logs in the first folder given
(phase7_decision_log_*.jsonl; the repository's decision_log_backups at
c432ea5's tree) that carries the redesign's fields, keeps one per pair and
decision candle (measure_entries_4_6.one_per_candle), and takes those whose
action is WAIT with a side. For each it reads the band (entry.zone_lower and
zone_upper, the two EMAs), the close, and the stop distance (the close to
risk.atr_stop: ATR x 1.2 x the volatility factor). The near edge is the band's
top for BULLISH and its bottom for BEARISH. A close beyond the near edge, away
from the band, is a pullback a limit order can wait for; a close inside the
band or through it makes the order marketable at once, so those are counted
and not simulated as limit orders.

The candles after each record come from the ten archives named in
measure_entries_4_6.ARCHIVES in the second folder given (the engine's
logs/archive), each a 4h frame ending 12:00 UTC on 18 December, rebuilt with
core.lineage.rebuild_frame. Each record's close is checked against the
archive's close at its candle; the count that differs is printed and must be 0.

A limit order at the near edge fills on the first of the next N candles whose
low reaches it (BULLISH; the high, BEARISH), at the edge, or at that candle's
open when the open is already through it. From the fill, the stop and T1 sit
one stop distance either side. A candle that reaches the stop ends the trade
at the stop, also when it reaches T1 too (Viktor's ruling of 29 October). On
the fill candle T1 counts only if the open is the fill: otherwise the high
(BULLISH) may have come before the fill, and the trade is counted as
"T1 on the fill candle, order unknown". A trade the archive ends before is
open. The same records are also entered at the next candle's open, the rule a
backtest fills at (finding 4's point 3), for comparison; so are the trades.

    python docs/build/measure_entry_3.py decision_log_backups logs\\archive

Reads nothing but the logs and the archives, writes nothing.
tests/test_measure_entry_3.py checks the functions on made-up candles only.
"""

import collections
import gzip
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

EXPIRIES = (1, 2, 3, 6)
FLOOR_PCT = 3.0
ENDS = ("T1", "STOP", "T1 ON FILL CANDLE", "OPEN")


def near_edge(side, lower, upper):
    """The band's edge price meets first on a pullback: its top for BULLISH, bottom for BEARISH."""
    return upper if side == "BULLISH" else lower


def place(side, close, lower, upper):
    """Where the close stands: AWAY (a pullback to wait for), INSIDE the band, or THROUGH it."""
    if lower <= close <= upper:
        return "INSIDE"
    if side == "BULLISH":
        return "AWAY" if close > upper else "THROUGH"
    return "AWAY" if close < lower else "THROUGH"


def fill(side, limit, candles, n):
    """(k, price) of the first of the next n candles that reaches the limit, or None.

    candles are (open, high, low, close) after the record's candle; k counts from 0.
    """
    for k, (o, h, l, _) in enumerate(candles[:n]):
        if side == "BULLISH" and l <= limit:
            return k, min(o, limit)
        if side == "BEARISH" and h >= limit:
            return k, max(o, limit)
    return None


def outcome(side, entry, distance, candles, at_open):
    """How a trade entered at entry ends, on candles starting with the entry's own.

    at_open: the entry is the first candle's open, so all of that candle came after it.
    Returns (end, candles held), end one of ENDS.
    """
    up = side == "BULLISH"
    stop = entry - distance if up else entry + distance
    t1 = entry + distance if up else entry - distance
    for k, (o, h, l, _) in enumerate(candles):
        if (l <= stop) if up else (h >= stop):
            return "STOP", k
        if (h >= t1) if up else (l <= t1):
            if k == 0 and not at_open:
                return "T1 ON FILL CANDLE", k
            return "T1", k
    return "OPEN", len(candles)


def runs(records):
    """The records that start a run: the first of consecutive candles of one pair on one side."""
    seen, first = {}, []
    for r in sorted(records, key=lambda r: (r["pair"], r["candle"])):
        prev = seen.get(r["pair"])
        if prev is None or prev["side"] != r["side"] or prev["next"] != r["candle"]:
            first.append(r)
        seen[r["pair"]] = {"side": r["side"], "next": r["after"]}
    return first


def read_records(folder):
    """The records measure_entries_4_6 reads, one per pair and candle, and that module."""
    sys.path.insert(0, HERE)
    import measure_entries_4_6 as m
    return m.one_per_candle(m.read_records(folder)), m


def _extra(folder, kept):
    """The band and the stop for each kept record, read from the same lines."""
    want = {(r["pair"], r["logged"]) for r in kept}
    extra = {}
    for name in sorted(n for n in os.listdir(folder)
                       if n.startswith("phase7_decision_log_") and n.endswith(".jsonl")):
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                rec = json.loads(line)
                d = rec["decision"]
                key = (d["symbol"], rec["logged_at"])
                if key in want:
                    extra[key] = (d["entry"].get("zone_lower"), d["entry"].get("zone_upper"),
                                  d["risk"].get("atr_stop"))
    return extra


def candles_after(folder, archives):
    sys.path.insert(0, REPO)
    from core.lineage import rebuild_frame
    frames = {}
    for name in archives:
        with gzip.open(os.path.join(folder, name), "rt", encoding="utf-8") as f:
            a = json.load(f)
        df = rebuild_frame(a["frames"]["struct"]["canonical"])
        frames[a["symbol"]] = (
            [str(t) for t in df.index],
            [(float(r.open), float(r.high), float(r.low), float(r.close)) for r in df.itertuples()],
        )
    return frames


def tally(rows):
    c = collections.Counter(rows)
    return "  ".join(f"{e} {c[e]}" for e in ENDS)


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    kept, m = read_records(argv[1])
    kept = [r for r in kept if r["candle"] <= m.LAST_CANDLE]
    extra = _extra(argv[1], kept)
    frames = candles_after(argv[2], m.ARCHIVES)

    waits, trades, mismatch, nostop = [], [], 0, 0
    for r in kept:
        if r["side"] not in m.SIDES or r["pair"] not in frames:
            continue
        times, bars = frames[r["pair"]]
        if r["candle"] not in times:
            continue
        i = times.index(r["candle"])
        if abs(bars[i][3] - r["close"]) > 1e-12 * max(1.0, abs(r["close"])):
            mismatch += 1
        lower, upper, atr_stop = extra[(r["pair"], r["logged"])]
        if atr_stop is None or lower is None or upper is None:
            nostop += 1
            continue
        row = dict(r, lower=lower, upper=upper, distance=abs(r["close"] - atr_stop),
                   later=bars[i + 1:], after=times[i + 1] if i + 1 < len(times) else None)
        if r["action"] == "WAIT":
            waits.append(row)
        elif r["action"] in m.TRADES:
            trades.append(row)

    print(f"Records kept (one per pair and candle, up to {m.LAST_CANDLE}): {len(kept)}")
    print(f"WAIT with a side: {len(waits)}; trades: {len(trades)}; "
          f"close differing from the archive: {mismatch}; no stop or band: {nostop}")
    where = collections.Counter(place(r["side"], r["close"], r["lower"], r["upper"]) for r in waits)
    print(f"Where the close stood: AWAY {where['AWAY']}  INSIDE {where['INSIDE']}  "
          f"THROUGH {where['THROUGH']}")
    away = [r for r in waits if place(r["side"], r["close"], r["lower"], r["upper"]) == "AWAY"]
    first = {(r["pair"], r["candle"]) for r in runs(waits)}
    print(f"Runs (consecutive candles of one pair on one side): {len(first)}; "
          f"AWAY records that start one: {sum((r['pair'], r['candle']) in first for r in away)}")
    print()
    print("Limit order at the near edge, AWAY records:")
    for n in EXPIRIES:
        ends, ends_first, unfilled, short, floor = [], [], 0, 0, 0
        for r in away:
            if len(r["later"]) < n:
                short += 1
            got = fill(r["side"], near_edge(r["side"], r["lower"], r["upper"]), r["later"], n)
            if got is None:
                unfilled += 1
                continue
            k, price = got
            o = r["later"][k][0]
            end, _ = outcome(r["side"], price, r["distance"], r["later"][k:], at_open=(price == o))
            ends.append(end)
            floor += 100.0 * r["distance"] / price >= FLOOR_PCT
            if (r["pair"], r["candle"]) in first:
                ends_first.append(end)
        print(f"  expiry {n} candle(s): filled {len(ends)}, not filled {unfilled} "
              f"(fewer than {n} candles after: {short}); T1 at {FLOOR_PCT:g}% or more gross: {floor}")
        print(f"    all filled:      {tally(ends)}")
        print(f"    first of a run:  {tally(ends_first)}")
        cross = collections.Counter()
        for r in away:
            market = outcome(r["side"], r["later"][0][0], r["distance"], r["later"], at_open=True)[0]
            got = fill(r["side"], near_edge(r["side"], r["lower"], r["upper"]), r["later"], n)
            if got is None:
                cross[("NOT FILLED", market)] += 1
            else:
                k, price = got
                end = outcome(r["side"], price, r["distance"], r["later"][k:],
                              at_open=(price == r["later"][k][0]))[0]
                cross[(end, market)] += 1
        print("    against the next open's ending (limit / next open): " + "  ".join(
            f"{a}/{b} {cross[(a, b)]}" for a in ("NOT FILLED",) + ENDS for b in ("T1", "STOP", "OPEN")
            if cross[(a, b)]))
    print()
    print("Entered at the next candle's open instead (finding 4's point 3):")
    for label, rows in (("AWAY records", away), ("all WAIT records", waits), ("trades", trades)):
        ends = [outcome(r["side"], r["later"][0][0], r["distance"], r["later"], at_open=True)[0]
                for r in rows if r["later"]]
        print(f"  {label} ({len(ends)} with a candle after): {tally(ends)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
