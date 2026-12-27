"""
Today's engine on every closed 4h candle of a window, at one or more round-trip fees. Counts only.

Written by Claude on 26 December 2026 for "Ruling, 26 December 2026 -- the engine's prices come
from OKX Europe ..." in PHASE7_DECISIONS.md, point 3: how many of the archived signals are left at
OKX's fee. It decides each candle as a live run would have, on the 449 closed 4h candles and up to
200 daily ones before it, with the engine's own code. The shortcuts are docs/build/measure_parts.py's:
the indicators of a frame are computed once, and nothing is hashed, archived, logged or drawn.
The liquidity floor is read from the coin's USDC candles, as in a live run, when the file has them,
and from the candles decided on when it has not.

A trade here is a signal taken while no earlier one of the pair is open. It is open until a later
candle touches its stop or its Target 1, that candle included. WHICH OF THE TWO IS NOT LOOKED AT, and
nothing here says how a trade would have gone.

    python docs/build/measure_replay.py run <candles.json.gz> <quote> <results.jsonl>
                             [--from 2026-10-17T08:00] [--fees 0.10,0.40] [--pairs ETH,SOL]
                             [--part 0/2] [--seconds 160]
    python docs/build/measure_replay.py report <candles.json.gz> <quote> <results.jsonl>

A second run goes on where the first stopped. Needs pandas_ta. The two candle files of 26 December,
MEXC's as the engine's runs had archived them and OKX's from docs/build/measure_okx_candles.py, and the
rows it wrote are in Viktor's folder outside the repository, okx_measurements_2026-12-26. What it
found is in the ruling of that day on the ten pairs. tests/test_measure_okx.py holds a decision here
to the engine's own on the pinned candles, and the count of trades to one made by hand.
"""

import argparse
import collections
import gzip
import json
import logging
import os
import sys
import tempfile
import time
from unittest.mock import patch

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO)

import pandas as pd

H4, DAY = pd.Timedelta(hours=4), pd.Timedelta(days=1)
COLUMNS = ["open", "high", "low", "close", "volume", "quote_volume"]


def is_trade(action):
    return action.split()[0] in ("LONG", "SHORT", "CONSERVATIVE", "AGGRESSIVE")


def load(path):
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        return json.load(fh)


def frame(body, pair, bar):
    """One series as the engine's frames have it. A turnover no run kept is volume x close."""
    rows = body["candles"][pair][bar]
    df = pd.DataFrame([[None if x is None else float(x) for x in r[1:7]] for r in rows], columns=COLUMNS,
                      index=pd.to_datetime([int(r[0]) for r in rows], unit="ms")).astype(float)
    none = df["quote_volume"].isna()
    df.loc[none, "quote_volume"] = df["volume"][none] * df["close"][none]
    return df


def run(args):
    import measure_parts as mp
    from core import config, engine_core, lineage
    from data import data_fetcher as fetcher
    from models import risk_model, signal_router

    body, fees = load(args.candles), [float(f) for f in args.fees.split(",")]
    part, parts = map(int, args.part.split("/"))
    first = pd.Timestamp(getattr(args, "from"))
    pairs = args.pairs.split(",") if args.pairs else sorted(
        p.split("-")[0] for p in body["candles"] if p.endswith("-" + args.quote) and not p.startswith("BTC-"))
    done = set()
    if os.path.exists(args.results):
        with open(args.results, encoding="utf-8") as fh:
            done = {(r["pair"], r["open"]) for r in map(json.loads, fh)}
    started, new, left, n = time.time(), 0, 0, 0
    with tempfile.TemporaryDirectory(prefix="phase7_replay_") as folder, \
            patch.object(config, "LOG_DIR", folder), \
            patch.object(fetcher.DataFetcher, "_pinned_dir", folder), \
            patch.object(fetcher.DataFetcher, "_load_pinned", mp._load), \
            patch.object(engine_core, "add_technical_indicators", mp.ONCE_INDICATORS), \
            patch.object(engine_core, "calculate_structure", mp.ONCE_STRUCTURE), \
            patch.object(engine_core, "plot_engine_chart", lambda **k: None), \
            patch.object(lineage, "frame_hash", lambda df: "not taken"), \
            patch.object(lineage, "write_archive", lambda *a, **k: None), \
            patch.object(engine_core.code_fingerprint, "code_fingerprint",
                         lambda *a, **k: {"format": 1, "code_hash": None, "files": {}}), \
            patch.object(signal_router.decision_log, "write", lambda *a, **k: None), \
            patch.object(signal_router.decision_log, "write_failure", lambda *a, **k: None), \
            open(args.results, "a", encoding="utf-8") as out:
        router, btc = signal_router.SignalRouter(), frame(body, "BTC-" + args.quote, "4H")
        for pair in pairs:
            name = f"{pair}-{args.quote}"
            four, daily = frame(body, name, "4H"), frame(body, name, "1Dutc")
            floor = frame(body, f"{pair}-USDC", "4H") if f"{pair}-USDC" in body["candles"] else four
            for i in range(len(four)):
                opened = four.index[i]
                if opened < first or i + 1 < 449:
                    continue
                n += 1
                if n % parts != part or (pair, str(opened)) in done:
                    continue
                if time.time() - started > args.seconds:
                    left += 1
                    continue
                mp.FRAMES.clear()
                mp.MEMO.clear()
                mp.FRAMES.update(symbol=pair + "USDT", struct=four.iloc[i - 448:i + 1],
                                 btc=btc[btc.index <= opened].iloc[-449:],
                                 floor=floor[floor.index <= opened].iloc[-30:],
                                 macro=daily[daily.index + DAY <= opened + H4].iloc[-200:])
                row = {"pair": pair, "open": str(opened), "days": len(mp.FRAMES["macro"]), "action": {}}
                for fee in fees:
                    with patch.object(risk_model, "ROUND_TRIP_FEE_PCT", fee):
                        got = mp._decide(router)
                    row["action"][f"{fee:.2f}"] = got.get("action", "ERROR " + str(got.get("error")))
                    if "action" in got:
                        row.update(close=got["entry"][0], stop=got["stop"], t1=got["targets"][0],
                                   volatility=got["volatility"])
                out.write(json.dumps(row) + "\n")
                out.flush()
                new += 1
    print(f"{new} new, {left} left")


def trades(signals, candles):
    """The signals taken while no earlier one of the pair is open; what closed it is not looked at."""
    taken = []
    for pair, series in candles.items():
        until = None
        for r in sorted((r for r in signals if r["pair"] == pair), key=lambda r: r["open"]):
            opened = pd.Timestamp(r["open"])
            if until is not None and opened <= until:
                continue
            after = series[series.index > opened]
            low, high = sorted((r["stop"], r["t1"]))
            touched = after.index[(after["high"] >= high) | (after["low"] <= low)]
            until = touched[0] if len(touched) else pd.Timestamp.max
            taken.append(r)
    return taken


def report(args):
    body = load(args.candles)
    with open(args.results, encoding="utf-8") as fh:
        rows = [json.loads(line) for line in fh]
    pairs = sorted({r["pair"] for r in rows})
    candles = {p: frame(body, f"{p}-{args.quote}", "4H") for p in pairs}
    fees = list(rows[0]["action"])
    print(f"{len(rows)} decisions, {len({(r['pair'], r['open']) for r in rows})} different, {len(pairs)} pairs, "
          f"candles opened {min(r['open'] for r in rows)} to {max(r['open'] for r in rows)}; "
          f"{sum(a.startswith('ERROR') for r in rows for a in r['action'].values())} errors")
    print("at the first fee:", dict(collections.Counter(r["action"][fees[0]] for r in rows).most_common()))
    groups = {"every candle": rows}
    if body.get("runs"):
        # The scheduled runs, known by when their archive was written: minute 05 of 02, 06, 10 ... o'clock
        # in Sweden, which is 00, 04, 08 ... in UTC until 25 October and 01, 05, 09 ... since.
        when = {(p.split("-")[0], str(pd.to_datetime(ms, unit="ms"))) for p, runs in body["runs"].items()
                for at, ms, _ in runs if 5 <= int(at[14:16]) < 10
                and int(at[11:13]) % 4 == (1 if at >= "2026-10-25T01" else 0)}
        groups["the scheduled runs"] = [r for r in rows if (r["pair"], r["open"]) in when]
    for label, some in groups.items():
        print(f"\n{label}: {len(some)} decisions")
        for fee in fees:
            signals = [r for r in some if is_trade(r["action"][fee])]
            took = trades(signals, candles)
            print(f"  fee {fee}: {len(signals)} signals, {sum(r['stop'] < r['close'] for r in signals)} of them LONG; "
                  f"{len(took)} trades on {len({r['open'][:10] for r in took})} days",
                  dict(sorted(collections.Counter(r["pair"] for r in took).items())))
    first = [r for r in rows if is_trade(r["action"][fees[0]])]
    if first:
        far = sorted(abs(r["t1"] - r["close"]) / r["close"] * 100 for r in first)
        print(f"\nTarget 1 of the {len(far)} signals: {far[0]:.2f}% to {far[-1]:.2f}% away, the middle one "
              f"{far[len(far) // 2]:.2f}%")


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("what", choices=("run", "report"))
    ask.add_argument("candles")
    ask.add_argument("quote")
    ask.add_argument("results")
    ask.add_argument("--from", default="2026-10-17T08:00")
    ask.add_argument("--fees", default="0.10,0.40")
    ask.add_argument("--pairs")
    ask.add_argument("--part", default="0/1")
    ask.add_argument("--seconds", type=float, default=1e9)
    args = ask.parse_args()
    logging.disable(logging.CRITICAL)
    (run if args.what == "run" else report)(args)


if __name__ == "__main__":
    main()
