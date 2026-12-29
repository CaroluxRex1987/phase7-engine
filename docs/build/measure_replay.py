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
                             [--part 0/2] [--seconds 160] [--days 200] [--longs]
    python docs/build/measure_replay.py report <candles.json.gz> <quote> <results.jsonl>
                             [--without ADX,quality]

A second run goes on where the first stopped. Needs pandas_ta. The two candle files of 26 December,
MEXC's as the engine's runs had archived them and OKX's from docs/build/measure_okx_candles.py, and the
rows it wrote are in Viktor's folder outside the repository, okx_measurements_2026-12-26. What it
found is in the ruling of that day on the ten pairs. tests/test_measure_okx.py holds a decision here
to the engine's own on the pinned candles, and the count of trades to one made by hand.

SINCE 27 DECEMBER 2026 a row also holds the daily trend, the 4h direction and every gate that refuses
the side ("Decision, 27 December 2026 -- LONG is too rare ..."), and the report says how often the
engine says LONG while the daily trend rises, and which gates refuse it there. For the years before
2024, --days asks for that many closed daily candles behind a decision, as Goal B does, and --longs
decides in full only where the 4h direction rises, since nothing else can be a LONG, and leaves
Bitcoin's candles out, which decide nothing. A frame that data/validation.py refuses is refused here
too. One with a candle that opens more than 1% from the last close, which a live run would refuse and
the backtest will not, is marked.

SINCE 28 DECEMBER 2026 the engine has no structure gate ("Ruling, 28 December 2026 -- the structure
gate is taken out ..."). A row holds the structure regime, which that gate read, so the report still
says how many trades there would be with it. Rows made before that day have no regime and name the
gate among those that refuse: the script of 6cb8b50 reads them.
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


# The gates in the ladder's order, each with the action a run has when it is the first to refuse
# (models/decision_model.py). Those of the confirmation signal are known by how their sentence in the
# record begins (models/entry_model.py); any other sentence is one that says what was not measured.
LADDER = {
    "risk": "NO-TRADE (RISK TOO HIGH)", "direction": "WAIT", "ADX": "NO-TRADE (SIGNAL UNCONFIRMED)",
    "price/RSI": "NO-TRADE (SIGNAL UNCONFIRMED)", "daily trend": "NO-TRADE (MACRO AGAINST)",
    "liquidity": "NO-TRADE (THIN MARKET)", "not measured": "NO-TRADE (SIGNAL UNCONFIRMED)",
    "target": "NO-TRADE (TARGET TOO CLOSE)", "HVN": "NO-TRADE (HVN IN THE WAY)", "trigger": "WAIT",
    "trigger volume": "WAIT", "quality": "WAIT", "degraded": "NO-TRADE (DEGRADED INPUT)"}
SENTENCES = {"ADX is ": "ADX", "a bullish price/RSI ": "price/RSI", "a bearish price/RSI ": "price/RSI",
             "the daily trend is BEARISH": "daily trend", "the USDC pair's turnover ": "liquidity"}


def is_trade(action):
    return action.split()[0] in ("LONG", "SHORT", "CONSERVATIVE", "AGGRESSIVE")


def refused_by(record, quality_line):
    """
    Every gate that refuses the side the 4h direction gives, in the ladder's order, read off the
    engine's record. The first is the one the action names; none is a trade. An answer that does not
    fit the action the engine gave stops the count.
    """
    entry, risk, action = record["entry"], record["risk"], record["exit"]["action"]
    side = {"BULLISH": "long", "BEARISH": "short"}.get(record["bias"]["raw"])
    out = [] if risk["risk_valid"] else ["risk"]
    if side is None:
        out.append("direction")
    else:
        for said in entry[side + "_signal_blockers"]:
            out.append(next((gate for start, gate in SENTENCES.items() if said.startswith(start)), "not measured"))
        # None is a reading nobody took, and each of these gates refuses on one.
        volume, median = entry["trigger_volume"], entry["trigger_volume_median"]
        out += [gate for gate, passes in (
            ("target", (risk["t1_net_pct"] or 0) >= risk["t1_net_floor_pct"]),
            ("HVN", entry["hvn_before_t1"] is False),
            ("trigger", entry["trigger"] is True),
            ("trigger volume", None not in (volume, median) and volume > median),
            ("quality", (entry["score"] or 0) >= quality_line),
            ("degraded", not record["degradation"]["degraded"])) if not passes]
    if (LADDER[out[0]] != action) if out else not is_trade(action):
        raise AssertionError(f"the engine said {action}, and the gates that refuse are read as {out}")
    return out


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


def readings(mp, engine_core, struct, macro):
    """The daily trend and the 4h direction by the engine's own functions, before anything else is decided."""
    day, four = mp.ONCE_INDICATORS(macro)[0].iloc[-1], mp.ONCE_INDICATORS(struct)[0].iloc[-1]
    daily = "BULLISH" if day["close"] > day["EMA_50"] else "BEARISH" if day["close"] < day["EMA_50"] else "NEUTRAL"
    return daily, engine_core.direction_from_emas(four["EMA50_Slope"], four["EMA_20"], four["EMA_50"])


def run(args):
    import measure_parts as mp
    from core import config, engine_core, lineage
    from data import data_fetcher as fetcher, validation
    from models import risk_model, signal_router
    from models.decision_model import DecisionModel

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
                if opened < first or i + 1 < 449 or args.days > daily.index.searchsorted(opened + H4 - DAY, "right"):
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
                                 btc=None if args.longs else btc[btc.index <= opened].iloc[-449:],
                                 floor=floor[floor.index <= opened].iloc[-30:],
                                 macro=daily[daily.index + DAY <= opened + H4].iloc[-200:])
                struct, macro = mp.FRAMES["struct"], mp.FRAMES["macro"]
                row = {"pair": pair, "open": str(opened), "days": len(macro), "action": {}, "refused_by": {}}
                if any(fetcher.DataFetcher._broken_chain(df, df.iloc[:0]) for df in (struct, macro)):
                    row["opens_off"] = True
                bad = validation.validate_ohlcv(struct, "4h") or validation.validate_ohlcv(macro, "1d")
                if bad:
                    row["action"] = {f"{fee:.2f}": "ERROR refused: " + bad[:80] for fee in fees}
                elif args.longs:
                    row["daily"], row["direction"] = readings(mp, engine_core, struct, macro)
                    row["action"] = {f"{fee:.2f}": "NOT DECIDED, THE 4H DIRECTION DOES NOT RISE" for fee in fees}
                for fee in fees if not bad and row.get("direction", "BULLISH") == "BULLISH" else ():
                    with patch.object(risk_model, "ROUND_TRIP_FEE_PCT", fee):
                        record = mp._record(router)
                    got = mp._outcome(record)
                    row["action"][f"{fee:.2f}"] = got.get("action", "ERROR " + str(got.get("error")))
                    if "action" in got:
                        row["refused_by"][f"{fee:.2f}"] = refused_by(
                            record, DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN)
                        said = {"daily": record["macro_bias"], "direction": record["bias"]["raw"]}
                        if args.longs and said != {k: row[k] for k in said}:
                            raise AssertionError(f"{pair} {opened}: read as {row}, and the engine says {said}")
                        row.update(said, close=got["entry"][0], stop=got["stop"], t1=got["targets"][0],
                                   volatility=got["volatility"], quality=record["entry"]["score"],
                                   distance=record["entry"]["distance_atr"],
                                   structure=record["structure"]["regime"])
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


def quarters(btc):
    """Every whole calendar quarter by Bitcoin's own change in it, as Goal B has them (PHASE7_DECISIONS.md)."""
    out = {}
    for quarter, df in btc.groupby(btc.index.to_period("Q")):
        if df.index[0] == quarter.start_time and df.index[-1] + H4 > quarter.end_time:
            change = round(df["close"].iloc[-1] / df["open"].iloc[0] - 1, 9)
            out[str(quarter)] = "rising" if change >= 0.15 else "falling" if change <= -0.15 else "sideways"
    return out


def longs(rows, fee, candles, kinds, without):
    """How often the engine says LONG when the market rises, and which gates refuse it there. Counts only."""
    from models.decision_model import DecisionModel
    from models.entry_model import DISTANCE_ZERO_ATR

    def line(label, wanted):
        some, got = [r for r in rows if wanted(r["open"])], [r for r in took if wanted(r["open"])]
        rising = sum(r["daily"] == "BULLISH" for r in some) / 6
        if some:
            print(f"  {label:20} {len(some) / 6:7.0f} {rising:7.0f} {len(got):7} "
                  + (f"{100 * len(got) / rising:15.1f}" if rising else f"{'-':>15}")
                  + f" {365 * len(got) / (len(some) / 6):14.1f}")

    def trades_without(gone, near=lambda r: True):
        return len(trades([r for r in rows if r["direction"] == "BULLISH"
                           and not set(r["refused_by"][fee]) - set(gone) and near(r)], candles))

    def distance_alone(r):
        """Entry quality with all of its 100 points on the distance to the average, over the engine's line."""
        points = 0 if r["distance"] is None else 100 * max(0.0, 1 - r["distance"] / DISTANCE_ZERO_ATR)
        return points >= DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN

    rows = [r for r in rows if "daily" in r and not r["action"][fee].startswith("ERROR")]
    rising = [r for r in rows if r["daily"] == "BULLISH"]
    both = [r for r in rising if r["direction"] == "BULLISH"]
    said = [r for r in rows if "LONG" in r["action"][fee]]
    if any(r["daily"] == "BEARISH" or r["direction"] != "BULLISH" for r in said):
        raise AssertionError("a LONG where the daily trend falls or the 4h direction does not rise")
    took = trades(said, candles)
    print(f"\nLONG at a fee of {fee}%. A rising day is one whose daily trend is BULLISH; six candles are a day.")
    print(f"  {len(rising)} decisions on rising days; the 4h direction there:",
          dict(collections.Counter(r["direction"] for r in rising).most_common()))
    print(f"  {len(said)} signals, {len(took)} trades, on {len({r['open'][:10] for r in took})} days",
          dict(sorted(collections.Counter(r["pair"] for r in took).items())))
    off = [r for r in rows if r.get("opens_off")]
    if off:
        print(f"  {len(off)} decisions and {sum(r in off for r in took)} of the trades are on a frame a live run would "
              "refuse, for a candle that opens more than 1% from the last close")
    print("\n  pair-days                all  rising  trades  per 100 rising  a pair a year")
    line("all", lambda t: True)
    span = 4 if len({r["open"][:4] for r in rows}) > 1 else 7           # by year, or by month within one
    for period in sorted({r["open"][:span] for r in rows}):
        line(period, lambda t: t.startswith(period))
    for kind in ("rising", "sideways", "falling"):
        line(f"BTC's {kind} quarters", lambda t: kinds.get(str(pd.Timestamp(t).to_period("Q"))) == kind)
    print(f"\n  the {len(both)} decisions where both trends rise, by the gate that refuses a LONG")
    print("  gate            refuses   first   alone   trades without it")
    lists = [r["refused_by"][fee] for r in both]
    for gate in LADDER:
        if any(gate in g for g in lists):
            print(f"  {gate:15} {sum(gate in g for g in lists):7} {sum(g[:1] == [gate] for g in lists):7} "
                  f"{sum(g == [gate] for g in lists):7} {trades_without([gate]):19}")
    for gone in [["daily trend"], *without]:
        print(f"  {trades_without(gone)} trades without {' and '.join(gone)}")
    # "Ruling, 25 December 2026 -- the backtest comes first ...", points 4 and 5, as the ruling of
    # 28 December has them. The structure gate passed a LONG whose regime was BULLISH TREND.
    gated = len(trades([r for r in said if r["structure"] == "BULLISH TREND"], candles))
    third = trades_without(["price/RSI", "HVN", "quality"], distance_alone)
    print(f"  the backtest's three versions: {len(took)} trades as it is, {gated} with the structure gate, "
          f"{third} without price/RSI and all of the HVN")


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
    # A refusal's own text follows a colon, and no two may be alike: they are one line here.
    print("at the first fee:",
          dict(collections.Counter(r["action"][fees[0]].split(":")[0] for r in rows).most_common()))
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
    if any("refused_by" in r for r in rows):        # rows written before 27 December 2026 have none
        if any("close" in r and "structure" not in r for r in rows):
            sys.exit("\nThese rows were made while the engine had its structure gate: the script of 6cb8b50 reads on.")
        for fee in fees:
            longs(rows, fee, candles, quarters(frame(body, "BTC-" + args.quote, "4H")),
                  [gates.split(",") for gates in args.without])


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
    ask.add_argument("--days", type=int, default=0)
    ask.add_argument("--longs", action="store_true")
    ask.add_argument("--without", action="append", default=[], help="report: gates to take away, ADX,quality")
    args = ask.parse_args()
    logging.disable(logging.CRITICAL)
    (run if args.what == "run" else report)(args)


if __name__ == "__main__":
    main()
