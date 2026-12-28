"""
OKX Europe's public candles: how far back they go, what is missing or bad, and how they stand
against the engine's liquidity floor and its two candle guards.

Written by Claude on 26 December 2026 for "Ruling, 26 December 2026 -- the engine's prices come
from OKX Europe ..." in PHASE7_DECISIONS.md, point 3. It asks eea.okx.com's public candle endpoint,
needs no account, and changes nothing. What a bad candle is, what the guards hold back and which of
Goal B's decisions would be refused are counted by docs/build/measure_candle_checks.py, the script
that counted MEXC's on 25 December; only the asking is new.

Both kinds of pair are asked for: USDC, which OKX trades in Europe, and USDT, which its exchange
outside Europe trades and whose candles the same address gives.

    python docs/build/measure_okx_candles.py [folder]        (eight minutes)
    python docs/build/measure_okx_candles.py older <folder>  (about five)

It writes measure_okx_candles.json beside itself: counts and turnovers and NO PRICE, so nothing
about how a trade would have gone in the backtest's years can be known from it. Into the folder,
when one is named, go the closed candles themselves, okx_candles.json.gz, from 1 June 2026 only, the
day after the backtest's last, for docs/build/measure_replay.py.

The file here is the run of 26 December, by this script in Viktor's folder outside the repository,
okx_measurements_2026-12-26, where its candles are; that copy differs in this text, in REPO's line
and in how the counts are laid out. tests/test_measure_okx.py holds it to counts made another way.

SINCE 27 DECEMBER 2026, `older` fetches the ten pairs' USDT candles and Bitcoin's from 1 May 2019 to
31 December 2023 into the folder, okx_candles_2019-2023.json.gz, for docs/build/measure_replay.py to
count the LONGs of the backtest's older years (Viktor's yes of that day to these years, for that
count). Its first request is for candles opened before 1 January 2024 and every later one for older
ones, so nothing of the verdict's years is asked for. It prints no price.
"""

import gzip
import json
import os
import statistics
import sys
import time
from unittest.mock import patch

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, REPO)

import numpy as np
import pandas as pd
import requests

import measure_candle_checks as checks
from data import validation
from indicators import indicators
from models import entry_model

URL = "https://eea.okx.com/api/v5/market/history-candles"
TEN = ["ETH", "SOL", "XRP", "BNB", "DOGE", "ADA", "LINK", "AVAX", "SUI", "AERO"]    # until 26 December
OTHERS = ["NEAR", "UNI", "PEPE", "HBAR"]        # could take the place of one that fell away
COINS = TEN + OTHERS + ["BTC"]
NOW = [c for c in TEN + OTHERS[:3] if c not in ("AERO", "AVAX", "BNB")]     # the ten pairs since 26 December
QUOTES = ["USDC", "USDT"]
OKX_BAR = {"4h": "4H", "1d": "1Dutc"}           # OKX's plain "1D" opens at midnight in Hong Kong
KEPT_FROM = checks.END                          # 1 June 2026
OLDER_END = checks.ms(2024)                     # the verdict's years begin here
LAST = 90 * 6                                   # closed 4h candles: ninety days
PAGE, PAUSE = 300, 0.12                         # OKX allows 20 requests in two seconds
COLUMNS = ["open", "high", "low", "close", "volume", "quote_volume"]


def ask(pair, bar, before):
    """Up to 300 candles opened before `before`, newest first; the error text after six tries."""
    said = ""
    for wait in (0, 1, 2, 5, 10, 20):
        time.sleep(wait or PAUSE)
        try:
            got = requests.get(URL, timeout=20, params={
                "instId": pair, "bar": bar, "after": before, "limit": PAGE})
            body = got.json()
            if got.status_code == 200 and body.get("code") == "0":
                return body["data"], None
            said = f"{got.status_code} {body.get('code')} {body.get('msg')}"
            if body.get("code") == "51001":     # no such pair: asking again changes nothing
                break
        except (requests.RequestException, ValueError) as error:
            said = repr(error)[:160]
    return [], said


def fetch(pair, name, errors, now):
    """Every closed candle since 1 May 2019, oldest first, in OKX's own words (text, not numbers)."""
    rows, before = {}, now
    while before > checks.FETCH:
        got, said = ask(pair, OKX_BAR[name], before)
        if said:
            errors.append({"interval": name, "before": checks.when(before), "said": said})
            break
        oldest = min((int(r[0]) for r in got), default=before)
        if oldest >= before:
            break
        for r in got:
            if r[8] == "1" and int(r[0]) >= checks.FETCH:
                rows[int(r[0])] = r
        before = oldest
    return [rows[t] for t in sorted(rows)]


def numbers(rows):
    return pd.DataFrame([[float(x) for x in (*r[1:6], r[7])] for r in rows], columns=COLUMNS,
                        index=[int(r[0]) for r in rows])


def whole_history(rows, name):
    """First, last and missing candles, and by year how many are empty or under the floor."""
    if not rows:
        return {"candles": 0}
    bar, df = checks.BAR[name], numbers(rows)
    opens = list(df.index)
    holes = [(a, b) for a, b in zip(opens, opens[1:]) if b - a != bar]
    years = {}
    for t, volume, turnover in zip(opens, df["volume"], df["quote_volume"]):
        year = years.setdefault(checks.when(t)[:4], {"candles": 0, "nothing_traded": 0, "under_floor": 0})
        year["candles"] += 1
        year["nothing_traded"] += int(volume == 0)
        year["under_floor"] += int(turnover < entry_model.LIQUIDITY_FLOOR_USDC)
    return {"candles": len(opens), "first": checks.when(opens[0]), "last": checks.when(opens[-1]),
            "missing": sum(round((b - a) / bar) - 1 for a, b in holes),
            "holes": [[checks.when(a), checks.when(b)] for a, b in holes[:20]],
            "two_turnovers_differ": sum(r[6] != r[7] for r in rows), "years": years}


def last_days(rows):
    """The last ninety days as the engine would meet them: the floor, the guards and the checks."""
    df = numbers(rows).reset_index(drop=True)
    wide, spike = checks.guards(df, indicators)
    _, bad, chain = checks.judge(df, validation.ROUNDING_STEP)
    n = min(LAST, len(df) - 20)
    if n <= 0:
        return {"candles": 0}
    end = slice(len(df) - n, None)
    turnover = df["quote_volume"].to_numpy()[end]
    share = lambda flags: round(100 * float(np.mean(flags[end])), 1)
    return {"candles": n, "median_turnover": round(statistics.median(turnover)),
            "under_floor_pct": round(100 * float((turnover < entry_model.LIQUIDITY_FLOOR_USDC).mean()), 1),
            "volume_guard_pct": share(spike), "wide_candle_guard_pct": share(wide),
            "fail_a_check": int(np.logical_or.reduce(list(bad.values()))[end].sum()),
            "open_off_the_last_close_pct": share(chain)}


def built_days(four):
    """UTC days made of their six 4h candles, for the years OKX's own daily candles do not reach."""
    day = checks.BAR["1d"]
    days = {}
    for r in four:
        days.setdefault(int(r[0]) // day * day, []).append(r)
    made = []
    for t, six in sorted(days.items()):
        if len(six) == 6:
            total = lambda k: repr(sum(float(r[k]) for r in six))
            made.append([str(t), six[0][1], max((r[2] for r in six), key=float),
                         min((r[3] for r in six), key=float), six[-1][4], total(5), total(6), total(7), "1"])
    return made


def goal_b(pair, series):
    """Goal B's decisions on these candles, year by year, by 25 December's own count."""
    def grid(symbol, interval, errors):
        df = numbers(series[interval]) if series[interval] else pd.DataFrame(columns=COLUMNS)
        return df.reindex(range(checks.FETCH, checks.END, checks.BAR[interval])).reset_index(drop=True).astype(float)
    with patch.object(checks, "series", grid):
        got = checks.look(pair, validation.ROUNDING_STEP, indicators)
    return {k: got.get(k) for k in ("first_decision", "years", "candles_that_fail")}


def write_counts(path, head, found):
    """JSON, a pair a line."""
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("{" + "".join(f"{json.dumps(k)}: {json.dumps(v)},\n " for k, v in head.items()) + '"pairs": [\n')
        fh.write(",\n".join(json.dumps(p) for p in found) + "\n]}\n")


def write_candles(folder, name, head, source, kept):
    path = os.path.join(folder, name)
    body = {**head, "source": source,
            "fields": ["open time, UTC ms", "open", "high", "low", "close", "volume", "turnover"], "candles": kept}
    with open(path, "wb") as fh, gzip.GzipFile(filename="", fileobj=fh, mode="wb", mtime=0) as z:
        z.write(json.dumps(body, separators=(",", ":")).encode())
    print(f"written: {path}")


def older(folder):
    """The ten pairs and Bitcoin against USDT, up to the last candle opened before OLDER_END; counts are printed."""
    os.makedirs(folder, exist_ok=True)
    kept, errors = {}, []
    for pair in [f"{coin}-USDT" for coin in (*NOW, "BTC")]:
        kept[pair] = {}
        for name, bar in OKX_BAR.items():
            rows = fetch(pair, name, errors, OLDER_END)
            if rows and int(rows[-1][0]) >= OLDER_END:
                raise SystemExit(f"{pair}: a candle of 2024 or later came back. Nothing is written.")
            kept[pair][bar] = [[int(r[0]), *r[1:6], r[7]] for r in rows]
            got = whole_history(rows, name)
            print(f"{pair:10} {name}  {got['candles']:6} candles, {got.get('first', 'none')} to "
                  f"{got.get('last', 'none')}, {got.get('missing', 0)} missing", flush=True)
    if errors:
        print(*(f"A REQUEST FAILED: {e}" for e in errors), "Nothing is written. Run it again.", sep="\n")
        return 1
    write_candles(folder, "okx_candles_2019-2023.json.gz",
                  {"asked": checks.when(int(time.time() * 1000)) + " UTC", "url": URL},
                  "OKX's candles as eea.okx.com gave them, closed ones only, opened 1 May 2019 to 31 December 2023", kept)
    print("DONE: every request was answered")
    return 0


def main(folder=None, into=None):
    if folder == "older":
        return older(into) if into else "older needs the folder to write into"
    now = int(time.time() * 1000)
    found, kept, failed = [], {}, 0
    print("pair        first 4h candle   first daily       missing  90 days: under 10,000  volume guard  "
          "median turnover   Goal B's first decision", flush=True)
    for quote in QUOTES:
        for coin in COINS:
            pair, errors = f"{coin}-{quote}", []
            series = {name: fetch(pair, name, errors, now) for name in ("4h", "1d")}
            out = {"pair": pair, "errors": errors, **{name: whole_history(rows, name) for name, rows in series.items()}}
            if series["4h"] and series["1d"]:
                out["last_90_days"] = last_days(series["4h"])
                out["goal_b"] = goal_b(pair, series)
                if quote == "USDT":
                    own = {int(r[0]) for r in series["1d"]}
                    earlier = [r for r in built_days(series["4h"]) if int(r[0]) < min(own)]
                    out["goal_b_with_earlier_days_built"] = goal_b(pair, dict(series, **{"1d": earlier + series["1d"]}))
            found.append(out)
            failed += len(errors)
            kept[pair] = {OKX_BAR[name]: [[int(r[0]), *r[1:6], r[7]] for r in rows if int(r[0]) >= KEPT_FROM]
                          for name, rows in series.items()}
            d, g = out.get("last_90_days", {}), out.get("goal_b", {})
            print(f"{pair:10}  {out['4h'].get('first', 'none'):16}  {out['1d'].get('first', 'none'):16}  "
                  f"{out['4h'].get('missing', 0) + out['1d'].get('missing', 0):7}  "
                  f"{d.get('under_floor_pct', '-'):>19}%  {d.get('volume_guard_pct', '-'):>11}%  "
                  f"{d.get('median_turnover', 0):15,}   {g.get('first_decision') or 'none before June 2026'}"
                  + (f"   {len(errors)} REQUEST(S) FAILED: {errors[0]['said']}" if errors else ""), flush=True)
    head = {"asked": checks.when(now) + " UTC", "url": URL}
    path = os.path.join(HERE, "measure_okx_candles.json")
    write_counts(path, dict(head, candles_from=checks.when(checks.FETCH), goal_b_decisions=[
        checks.when(checks.FIRST), checks.when(checks.END)]), found)
    print(f"written: {path}")
    if folder:
        write_candles(folder, "okx_candles.json.gz", head,
                      "OKX's candles as eea.okx.com gave them, closed ones only, from 1 June 2026", kept)
    print("every request was answered" if not failed else f"{failed} REQUEST(S) FAILED: the counts above are not whole")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
