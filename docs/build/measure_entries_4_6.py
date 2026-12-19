"""
Entries 4 and 6 of PHASE7_NEXT.md's list, measured on the decision records and
the archived candles.

Written 19 December 2026 for "Decision, 19 December 2026 -- entries 4 and 6
..." in PHASE7_DECISIONS.md, which files what it printed and what Claude
ruled from it under Viktor's delegation of 23:01 on 18 December. Where this
script and that entry differ, the entry holds.

Entry 4 -- nothing refuses a trade for the high-volume node in its way. It
reads every record in the decision logs in the first folder given
(phase7_decision_log_*.jsonl; the repository's decision_log_backups at
d428b6f's tree, or the engine's logs) that carries the redesign's fields
(lineage.direction and entry.hvn_pts) and whose decision candle is no later
than LAST_CANDLE, so that later records do not change what it prints. It
keeps one record per pair and decision candle, the one logged last: two runs
inside one 4h candle read the same closed candles. For each record with a
side it asks whether the HVN lies between the close and T1 on that side --
above the close and at or below T1 for BULLISH, below the close and at or
above T1 for BEARISH -- and whether entry quality's HVN part alone lifted the
score over one of the two tier lines, read from models/decision_model.py.
Every trade is listed with the same readings. The close, ATR and HVN are the
record's lineage.indicators_at_decision_bar; T1 is risk.targets[0].

Entry 6 -- a side that must hold for N closed candles. It reads the ten
archives named in ARCHIVES from the second folder given (the engine's
logs/archive): the newest run of each of the scheduled task's ten pairs in
the backups at d428b6f, each a 449-candle 4h frame ending 12:00 UTC on
18 December. It rebuilds each frame with core.lineage.rebuild_frame, adds the
indicators with indicators.add_technical_indicators, and reads the direction
of every candle from WARM on with models.bias_engine.direction_from_emas --
the engine's own functions. The first WARM candles are dropped because the
EMAs on them still lean on the frame's first closes, where the engine's own
frame for that candle started earlier; the direction is checked against
every record of entry 4 whose candle falls in the window, and the count that
agrees and disagrees is printed. A side's age on a candle is how many
candles in a row, that one included, have had that side; it is known only
when the side's first candle is after the window's start. A rule that a side
must hold for N candles refuses a candle whose side is younger than N.

    python docs/build/measure_entries_4_6.py decision_log_backups logs\\archive

Needs pandas_ta for entry 6. Reads nothing but the logs and the archives,
writes nothing. tests/test_measure_entries_4_6.py checks the counting
functions on made-up values only.
"""

import collections
import gzip
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

LAST_CANDLE = "2026-12-18 12:00:00"
WARM = 200
SIDES = ("BULLISH", "BEARISH")
TRADES = ("LONG", "SHORT", "CONSERVATIVE LONG", "CONSERVATIVE SHORT")
HOLDS = (2, 3, 4, 5, 6)

ARCHIVES = (
    "adausdt_4h_bada20813ba2aba4.json.gz",
    "aerousdt_4h_5d89ffd754a0d5b3.json.gz",
    "avaxusdt_4h_5af2fa8df95d1f88.json.gz",
    "bnbusdt_4h_f5a1b23dd6df5f73.json.gz",
    "dogeusdt_4h_dc35cf9270a33b99.json.gz",
    "ethusdt_4h_2896639206c4339d.json.gz",
    "linkusdt_4h_5d5bfccd1f853f68.json.gz",
    "solusdt_4h_8e590f93487c1f08.json.gz",
    "suiusdt_4h_32cc865ecb0a5973.json.gz",
    "xrpusdt_4h_aa10cdc7a0021c4d.json.gz",
)


def hvn_in_path(side, close, hvn, t1):
    """True when the HVN lies between the close and T1 on the side."""
    if side == "BULLISH":
        return close < hvn <= t1
    if side == "BEARISH":
        return t1 <= hvn < close
    return False


def lifted_over(score, hvn_pts, lines):
    """True when the score reaches a line that it would miss without the HVN part."""
    return any(score >= line > score - hvn_pts for line in lines)


def one_per_candle(records):
    """The record logged last for each (pair, decision candle), in that key's order."""
    kept = {}
    for r in records:
        key = (r["pair"], r["candle"])
        if key not in kept or r["logged"] >= kept[key]["logged"]:
            kept[key] = r
    return [kept[k] for k in sorted(kept)]


def side_ages(directions):
    """For each candle: (its side's age in candles, whether the side's first candle was seen)."""
    out, age, seen, prev = [], 0, False, object()
    for i, d in enumerate(directions):
        if d == prev:
            age += 1
        else:
            age, seen, prev = 1, i > 0, d
        out.append((age, seen))
    return out


def closed_side_runs(directions):
    """Lengths of the runs of one side whose first and last candles were both seen."""
    runs, start = [], 0
    for i in range(1, len(directions) + 1):
        if i == len(directions) or directions[i] != directions[start]:
            if start > 0 and i < len(directions) and directions[start] in SIDES:
                runs.append(i - start)
            start = i
    return runs


def read_records(folder, last=LAST_CANDLE):
    names = sorted(n for n in os.listdir(folder)
                   if n.startswith("phase7_decision_log_") and n.endswith(".jsonl"))
    records = []
    for name in names:
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                r = json.loads(line)
                d = r["decision"]
                lineage = d.get("lineage") or {}
                if "direction" not in lineage or "hvn_pts" not in (d.get("entry") or {}):
                    continue
                candle = lineage["inputs"]["struct"]["last_candle"]
                if candle > last:
                    continue
                bar = lineage["indicators_at_decision_bar"]
                records.append({
                    "pair": d["symbol"], "candle": candle, "logged": r["logged_at"],
                    "side": lineage["direction"]["result"], "action": d["exit"]["action"],
                    "close": bar.get("close"), "atr": bar.get("ATR"), "hvn": bar.get("HVN"),
                    "targets": d["risk"].get("targets"), "score": d["entry"].get("score"),
                    "hvn_pts": d["entry"].get("hvn_pts"),
                })
    return one_per_candle(records)


def _engine():
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    from models.decision_model import DecisionModel
    return (DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN,
            DecisionModel.UPPER_TIER_ENTRY_QUALITY_MIN)


def entry4(records, lines):
    print(f"ENTRY 4 -- the HVN between the close and T1 (tier lines {lines[0]:g} and {lines[1]:g})")
    pairs = sorted({r["pair"] for r in records})
    print(f"records, one per pair and candle: {len(records)}, {len(pairs)} pairs, "
          f"candles {min(r['candle'] for r in records)} to {max(r['candle'] for r in records)}")
    with_side = in_path = scored = lifted = wrong_side_t1 = 0
    for r in records:
        if r["side"] not in SIDES or None in (r["close"], r["hvn"], r["score"], r["hvn_pts"]) \
                or not r["targets"]:
            continue
        with_side += 1
        t1 = r["targets"][0]
        if (t1 > r["close"]) != (r["side"] == "BULLISH"):
            wrong_side_t1 += 1
        if hvn_in_path(r["side"], r["close"], r["hvn"], t1):
            in_path += 1
            scored += r["hvn_pts"] > 0
            lifted += lifted_over(r["score"], r["hvn_pts"], lines)
    print(f"with a side: {with_side}; T1 on the other side of the close: {wrong_side_t1}")
    print(f"HVN between the close and T1: {in_path}; of those, HVN points > 0: {scored}; "
          f"lifted over a line by the HVN points alone: {lifted}")
    for r in records:
        if r["action"] in TRADES:
            t1 = r["targets"][0]
            print(f"  {r['pair']:9} {r['candle']} {r['action']:18} HVN in the way: "
                  f"{str(hvn_in_path(r['side'], r['close'], r['hvn'], t1)):5} "
                  f"h {abs(r['close'] - r['hvn']) / r['atr']:5.2f} ATR  HVN pts {r['hvn_pts']:4.1f}  "
                  f"score {r['score']:4.1f}, {r['score'] - r['hvn_pts']:4.1f} without them")


def entry6(folder, records):
    import logging
    import warnings
    warnings.simplefilter("ignore")
    logging.disable(logging.CRITICAL)
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    from core.lineage import rebuild_frame
    from indicators.indicators import add_technical_indicators
    from models.bias_engine import direction_from_emas
    series = {}
    for name in ARCHIVES:
        with gzip.open(os.path.join(folder, name)) as f:
            archive = json.load(f)
        df, _ = add_technical_indicators(rebuild_frame(archive["frames"]["struct"]["canonical"]))
        df = df.iloc[WARM:]
        series[archive["symbol"]] = [
            (str(t), direction_from_emas(row["EMA50_Slope"], row["EMA_20"], row["EMA_50"]))
            for t, row in df.iterrows()]
    print(f"ENTRY 6 -- how long a side had held ({len(series)} pairs, from candle {WARM} of each frame)")
    first = min(v[0][0] for v in series.values())
    last = max(v[-1][0] for v in series.values())
    print(f"window {first} to {last}, {sum(len(v) for v in series.values())} candles")
    by_candle = {(p, t): d for p, v in series.items() for t, d in v}
    agree = disagree = 0
    for r in records:
        d = by_candle.get((r["pair"], r["candle"]), "absent")
        if d == "absent":
            continue
        if d == r["side"]:
            agree += 1
        else:
            disagree += 1
    print(f"records whose candle is in the window: direction agrees {agree}, disagrees {disagree}")
    ages, runs = {}, []
    sided = 0
    for p, v in series.items():
        dirs = [d for _, d in v]
        for (t, d), a in zip(v, side_ages(dirs)):
            ages[(p, t)] = (a, d)
            sided += d in SIDES
        runs += closed_side_runs(dirs)
    print(f"candles with a side: {sided}; closed runs of one side: {len(runs)}, of which "
          + ", ".join(f"{sum(1 for n in runs if n <= k)} lasted {k} or fewer" for k in (1, 2, 3, 6)))
    for n in HOLDS:
        held = sum(1 for (a, seen), d in ages.values() if d in SIDES and seen and a < n)
        print(f"  a side must hold for {n}: {held} candles with a side refused")
    for r in records:
        if r["action"] in TRADES:
            (a, seen), _ = ages.get((r["pair"], r["candle"]), ((None, False), None))
            print(f"  {r['pair']:9} {r['candle']} {r['action']:18} side's age {a} candles"
                  + ("" if seen else " (its first candle is before the window)"))


def main(argv):
    if len(argv) != 3 or not all(os.path.isdir(a) for a in argv[1:]):
        print(__doc__)
        return 2
    records = read_records(argv[1])
    entry4(records, _engine())
    print()
    entry6(argv[2], records)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
