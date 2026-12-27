#!/usr/bin/env python3
"""
Generates the pinned dataset for sequence item 3.

Four series, because the engine fetches four and pinning only one leaves the
rest of a run still dependent on the network (core/engine_core.py, run()):

    AEROUSDT_4h.csv   the base series
    AEROUSDT_1d.csv   the macro series, on MACRO_TIMEFRAME
    BTCUSDT_4h.csv    the BTC context
    AEROUSDC_4h.csv   the liquidity floor's, since 27 December 2026

SYNTHETIC, NOT CAPTURED — and that is a decision rather than a shortcut.

A pinned dataset exists to make runs comparable. A real market capture would be
more representative today and would raise, forever after, the question of
whether it still is: markets move, and a snapshot from August 2026 becomes a
snapshot of August 2026. This data only ever has to be *stable*. Regenerating
it from the seeds below produces byte-identical files indefinitely, with no
network, no exchange, no vendor and no expiry.

If a real capture is wanted later, drop it into the same directory under the
same filenames. The mechanism does not care where the numbers came from — which
is why the manifest records origin explicitly rather than assuming.

The base series is the harness's existing ohlcv_clean_4h.csv with one column
added (stage 1 of the redesign, 14 November 2026; draft section 5):
quote_volume, the candle's turnover in USDT. The pinned candles are synthetic,
so the column is too: it is volume x close, candle by candle, rounded to four
decimals as volume is. The five columns the file had are unchanged. The macro
and BTC series do not carry the column; nothing reads it on them.

The floor's series is the coin against USDC, whose turnover the liquidity floor
reads (27 December 2026; until then it read the base series'). It is the base
series' last forty candles at the same prices, with a quarter of the volume, so
that its turnover is another number than the base series' and a reader of the
wrong one shows.
"""

import csv
import hashlib
import json
import os
import random
from datetime import datetime, timezone

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "tests", "fixtures", "pinned")
SOURCE_4H = os.path.join(os.path.dirname(OUT), "ohlcv_clean_4h.csv")
# THE SECOND PINNED DECISION (the redesign's stage 4, 15 November 2026; the
# draft's section 10.1). A base series beside ohlcv_clean_4h.csv whose last
# candle passes every gate of the redesign's ladder, so the golden snapshot
# still covers a trade's plan once the first fixture becomes a WAIT at gate
# 8. Written here, not in tests/fixtures/pinned: like ohlcv_clean_4h.csv it
# is a base series the golden harness derives its three from, and it is not
# part of the pinned dataset the manifest below covers.
TRADE_4H = os.path.join(os.path.dirname(OUT), "ohlcv_trade_4h.csv")

FOUR_HOURS_MS = 4 * 60 * 60 * 1000
ONE_DAY_MS = 24 * 60 * 60 * 1000


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


COLUMNS = ["timestamp", "open", "high", "low", "close", "volume"]


def write_csv(path, rows, extra=()):
    """`extra` names columns written after the six every series has."""
    columns = COLUMNS + list(extra)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(columns)
        for r in rows:
            w.writerow([r[c] for c in columns])


def with_quote_volume(rows):
    """
    The rows with quote_volume = volume x close, to four decimals.

    The cells are read as the file wrote them and written back untouched; only
    the new cell is computed. repr() of the rounded float is Python's shortest
    round-trip form, the same on every platform.
    """
    out = []
    for r in rows:
        r = dict(r)
        r["quote_volume"] = repr(round(float(r["volume"]) * float(r["close"]), 4))
        out.append(r)
    return out


def floor_rows(rows):
    """The last forty rows with a quarter of the volume, as the USDC pair's."""
    return with_quote_volume([dict(r, volume=repr(round(float(r["volume"]) / 4, 4)))
                              for r in rows[-40:]])


def synth(seed, start_ms, step_ms, count, start_price, drift, vol, vol_base):
    """
    A deterministic OHLCV walk. Same seed, same numbers, forever.

    Constraints enforced so the series is clean by the engine's own standards:
    high >= max(open, close), low <= min(open, close), all prices positive,
    volume positive, timestamps strictly increasing on an exact grid, and the
    last candle closed (the caller picks start_ms so it lands in the past).
    """
    rng = random.Random(seed)
    rows = []
    price = start_price
    ts = start_ms
    for _ in range(count):
        o = price
        move = o * (drift + rng.gauss(0.0, vol))
        c = max(o + move, o * 0.5)
        hi = max(o, c) * (1.0 + abs(rng.gauss(0.0, vol * 0.6)))
        lo = min(o, c) * (1.0 - abs(rng.gauss(0.0, vol * 0.6)))
        v = vol_base * (0.5 + rng.random() * 1.5)
        rows.append({
            "timestamp": ts,
            "open": round(o, 8),
            "high": round(hi, 8),
            "low": round(lo, 8),
            "close": round(c, 8),
            "volume": round(v, 4),
        })
        price = c
        ts += step_ms
    return rows


def sha256(path):
    """
    sha256 of the file's content with CRLF line endings normalised to LF.

    Not the raw bytes. .gitattributes sets `* text=auto`, so git stores these
    CSVs with LF and checks them out with CRLF on Windows and LF on Linux and
    macOS: the same committed file has different raw bytes per platform. A
    raw-byte hash therefore matched only the platform that generated the
    manifest, and tests/test_pinned_source.py failed on every other one.
    Hashing the LF form gives one hash per content, on every checkout, and
    still changes the moment a value in the file does.

    tests/test_pinned_source.py carries its own copy of this function (it
    cannot import this module, which writes files when imported). The two must
    stay identical; test_manifest_hash_ignores_line_endings checks the test's
    copy.
    """
    with open(path, "rb") as f:
        data = f.read()
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


os.makedirs(OUT, exist_ok=True)

# --- the second pinned decision: a base series that reaches a trade -------
#
# THE SEED IS 5042 since 27 December 2026; it was 296 from 20 December and 32
# before that (both below). It was searched for rather than chosen (the draft's
# section 10.1, version 13, for seed 32). Method, stated before the search and run as
# stated: seeds from 1 upward, each series run through
# tests/test_golden_path.py's own harness with its fixture swapped -- so the
# macro and BTC series are _write_pinned_set's and the path is the
# production one -- and the redesign's gates applied to the resulting
# record; the first seed whose last candle passes every gate is taken, any
# tier counting. Seed 32 is the first. Seeds 1 to 31, by the first thing
# that stops each: gates 3 to 5 in 11, gate 2 in 7, gate 8 in 5, gate 9 in
# 4, and 4 whose draft side is not the risk plan's.
#
# A series searched for because it passes is chosen by construction. That is
# acceptable here: the golden snapshot's job is to be stable, not
# representative (this script's own docstring), and the first fixture stays
# the case where the gates fail.
#
# Start, step, count and start price are the first series'; drift and vol are
# the first series' own mean and standard deviation of close / open - 1
# (0.001105 and 0.010528), rounded; vol_base puts synth's mean volume,
# 1.25 x it, at the first series' mean of 181,999.
#
# HOW THIN IT IS, recorded because it decides when this seed has to be
# searched again: the decision candle's ADX is 21.59, 1.59 over the floor of
# 20, and its entry quality 79.83, 9.83 over the line of 70. A change to how
# ADX is computed, or an ADX floor tuned above 21.59 (the tunable list,
# ruled 12 November 2026), stops it being a trade.
#
# SEARCHED AGAIN, 20 December 2026, in the patch that carries entries 9, 71,
# 72, 25 and 4. Entry 9's floor refuses seed 32: its Target 1 lies 2.38%
# above the close, 2.28% after the 0.10% round trip fee, under the floor of
# 3%. So the seed was searched again, as the paragraph above says, rather
# than the snapshot re-baselined. Method, stated before the search and run
# as stated: the one above, unchanged -- every parameter but the seed is the
# one above, seeds from 1 upward, the first whose last candle passes every
# gate, any tier counting -- with the two gates the patch adds after gate 7,
# the floor under Target 1 and the HVN in the way. SEED 296 IS THE FIRST.
# Seeds 1 to 295, by the first gate that stops each on the patch's ladder:
# gates 3 to 5 in 135, the floor under Target 1 in 104, gate 2 in 43, gate 8
# in 10, gate 9 in 2 and gate 6 in 1; none by the HVN gate first, and none
# degraded. Linux sandbox, Python 3.12.3, through
# tests/test_golden_path.py's own harness. Seed 296 is a CONSERVATIVE LONG.
#
# HOW THIN SEED 296 IS: Target 1 nets 3.15% after the fee, 0.15 over the
# floor of 3%; its entry quality is 51.95, 1.95 over the line of 50, which
# makes it CONSERVATIVE, not LONG; its ADX is 21.11, 1.11 over the floor of
# 20. A floor or a fee raised by 0.15, an ADX floor tuned above 21.11, or a
# change to how entry quality or ADX is computed stops it being a trade, and
# the seed is then searched again.
#
# SEARCHED A THIRD TIME, 27 December 2026, with the fee of 0.40% a round trip
# ("Ruling, 26 December 2026 -- the engine's prices come from OKX Europe ...").
# Seed 296's Target 1 nets 2.85% at it. Method as above, unchanged, with one
# shortcut: from seed 1,601 on, a series whose average true range is under 2%
# of its last close was passed over without a run, since its Target 1 lies
# under 3.24% away. SEED 5042 IS THE FIRST. Of seeds 1 to 5,041, 2,976 were
# passed over so, and the first gate that stops each of the other 2,065 is:
# gates 3 to 5 in 1,016, the floor under Target 1 in 675, the direction, the
# trigger or the quality (a WAIT) in 369, gate 6 in 2, the HVN in 2, and the
# liquidity floor in 1. Linux sandbox, Python 3.12.10. Seed 5042 is a
# CONSERVATIVE LONG.
#
# HOW THIN SEED 5042 IS: Target 1 nets 3.002% after the fee, 0.002 over the
# floor of 3%; its entry quality is 50.63, 0.63 over the line of 50; its ADX is
# 20.52, 0.52 over the floor of 20. The candles of these seeds move about 1% a
# bar, so few of them carry a target 3.4% away. A fee raised by 0.01 stops it
# being a trade, and the seed is then searched again.
#
# The committed file is the source of truth, not this block: random.gauss is
# not promised to be stable across Python versions, and
# tests/test_second_pinned_decision.py pins the file's content by hash. This
# block is how it is reproduced, and the hash is how a drift is caught.
write_csv(TRADE_4H, synth(seed=5042, start_ms=1735689600000,
                          step_ms=FOUR_HOURS_MS, count=450,
                          start_price=0.5, drift=0.0011, vol=0.0105,
                          vol_base=145_000.0))

# --- base series: the harness fixture, with quote_volume added ------------
base = read_csv(SOURCE_4H)
write_csv(os.path.join(OUT, "AEROUSDT_4h.csv"), with_quote_volume(base),
          extra=["quote_volume"])
write_csv(os.path.join(OUT, "AEROUSDC_4h.csv"), floor_rows(base),
          extra=["quote_volume"])

base_start = int(base[0]["timestamp"])
base_end = int(base[-1]["timestamp"])

# --- macro series: 1d, covering the same window ---------------------------
# 450 four-hour candles is 75 days; 120 daily candles covers it with headroom,
# starting earlier so the macro view has history before the base series opens.
macro_start = base_start - (45 * ONE_DAY_MS)
macro = synth(seed=20260829, start_ms=macro_start, step_ms=ONE_DAY_MS,
              count=120, start_price=0.48, drift=0.0012, vol=0.021,
              vol_base=1_450_000.0)
write_csv(os.path.join(OUT, "AEROUSDT_1d.csv"), macro)

# --- BTC context: 4h, same grid as the base series ------------------------
# Deliberately its own walk rather than a transform of the base series. The
# golden-path test's first version returned the same frame for every symbol,
# which made the asset perfectly correlated with itself and reported beta
# 1.00x — a number that said nothing. An independent series gives the BTC
# context something real to measure.
btc = synth(seed=20260830, start_ms=base_start, step_ms=FOUR_HOURS_MS,
            count=len(base), start_price=61_500.0, drift=-0.0004, vol=0.009,
            vol_base=880.0)
write_csv(os.path.join(OUT, "BTCUSDT_4h.csv"), btc)

# --- manifest: hashes and origin, per sequence item 3 ---------------------
files = sorted(f for f in os.listdir(OUT) if f.endswith(".csv"))
manifest = {
    "dataset": "phase7-pinned-v1",
    "generated_by": "docs/build/make_pinned.py",
    "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "origin": "synthetic — deterministic, generated from fixed seeds",
    "why_synthetic": (
        "A pinned dataset only has to be stable. A real capture would be more "
        "representative on the day it was taken and would afterwards raise the "
        "question of whether it still is. Regenerating from the seeds produces "
        "byte-identical files indefinitely."
    ),
    "reproduce": "python docs/build/make_pinned.py",
    "closed_candles_only": True,
    "sha256_over": "file content with CRLF normalised to LF, not raw bytes",
    "series": [],
}
for name in files:
    path = os.path.join(OUT, name)
    rows = read_csv(path)
    symbol, timeframe = name[:-4].split("_", 1)
    manifest["series"].append({
        "file": name,
        "symbol": symbol,
        "timeframe": timeframe,
        "candles": len(rows),
        "first_timestamp_ms": int(rows[0]["timestamp"]),
        "last_timestamp_ms": int(rows[-1]["timestamp"]),
        "sha256": sha256(path),
        "source": {
            "AEROUSDT_4h.csv": "tests/fixtures/ohlcv_clean_4h.csv, with quote_volume "
                               "= volume x close added",
            "AEROUSDC_4h.csv": "the last forty candles of AEROUSDT_4h.csv, with a "
                               "quarter of the volume",
        }.get(name, "generated by make_pinned.py"),
    })

with open(os.path.join(OUT, "MANIFEST.json"), "w") as f:
    json.dump(manifest, f, indent=2)
    f.write("\n")

print(f"wrote {len(files)} series to {OUT}")
for s in manifest["series"]:
    print(f"  {s['file']:<18} {s['candles']:>4} candles  {s['sha256'][:16]}…")
