"""
Would the engine accept MEXC's old candles? Counts for Goal B's years.

Written by Claude and run by Viktor on 25 December 2026, for "Ruling, 25 December 2026 -- Goal B
for ten pairs ..." in PHASE7_DECISIONS.md. The engine refuses a run when one of its 449
4h candles, or of its 200 daily ones, is missing or fails a check, so one bad 4h candle
costs 75 days of decisions and one bad daily candle 200. This counts what the engine's
own checks (data/validation.py; the two guards of indicators/indicators.py; the chain
check of data/data_fetcher.py) would refuse, year by year.

It asks MEXC's public candle endpoint and needs no account. It runs no engine, KEEPS NO
PRICE and prints none, so nothing about how a trade would have gone can be known from its
answer. It writes measure_candle_checks.json beside itself; the one filed is the run of
25 December, by this script under its first name, mexc_candle_checks.py, in Viktor's
folder outside the repository, which differs in this text, that name and REPO's line.

    python docs/build/measure_candle_checks.py        (five minutes)

tests/test_goal_b_measurements.py holds its counts to the engine's own functions.
"""

import datetime
import json
import os
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import pandas as pd
import requests

URL = "https://api.mexc.com/api/v3/klines"
PAIRS = ["AEROUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "BNBUSDT", "DOGEUSDT",
         "ADAUSDT", "LINKUSDT", "AVAXUSDT", "SUIUSDT"]
HOUR = 3600 * 1000
BAR = {"4h": 4 * HOUR, "1d": 24 * HOUR}
FRAME = {"4h": 449, "1d": 200}          # the closed candles a live run reads
PAGE = 500


def ms(year, month=1, day=1):
    return int(datetime.datetime(year, month, day, tzinfo=datetime.timezone.utc).timestamp() * 1000)


# Fetched from here, so that the first decision has its whole frame behind it.
FETCH, FIRST, END = ms(2019, 5, 1), ms(2020), ms(2026, 6, 1)


def when(t):
    return datetime.datetime.fromtimestamp(t / 1000, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")


def ask(symbol, interval, start, end):
    """The candles that open in [start, end], or an error text after four tries."""
    said = ""
    for wait in (0, 2, 5, 15):
        time.sleep(wait or 0.1)
        try:
            got = requests.get(URL, timeout=20, params={
                "symbol": symbol, "interval": interval, "startTime": start,
                "endTime": end, "limit": PAGE})
            if got.status_code == 200 and isinstance(got.json(), list):
                return got.json(), None
            said = f"{got.status_code} {got.text[:120]}"
        except (requests.RequestException, ValueError) as error:
            said = repr(error)[:160]
    return [], said


def series(symbol, interval, errors):
    """Every slot from FETCH to END, one row each; a slot with no candle is all NaN."""
    bar, rows = BAR[interval], {}
    for start in range(FETCH, END, PAGE * bar):
        end = min(start + PAGE * bar, END) - 1
        got, said = ask(symbol, interval, start, end)
        if said:
            errors.append({"interval": interval, "from": when(start), "said": said})
        for r in got:
            t = int(r[0])
            if start <= t <= end and (t - FETCH) % bar == 0:
                rows[t] = [float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5]), float(r[7])]
    grid = range(FETCH, END, bar)
    return pd.DataFrame([rows.get(t, [np.nan] * 6) for t in grid],
                        columns=["open", "high", "low", "close", "volume", "quote_volume"])


def judge(df, step):
    """Slot by slot: is a candle there, and which of validation.py's checks does it fail?"""
    there = df["open"].notna().to_numpy()
    o, h, l, c, v, q = (df[k].to_numpy() for k in df.columns)
    with np.errstate(invalid="ignore"):
        finite = np.isfinite(df.to_numpy()).all(axis=1)
        bad = {
            "not a number": there & ~finite,
            "price zero or less": there & ((o <= 0) | (h <= 0) | (l <= 0) | (c <= 0)),
            "volume under zero": there & ((v < 0) | (q < 0)),
            "impossible candle": there & ((h < l) | (h < np.maximum(o, c)) | (l > np.minimum(o, c))),
            "turnover does not fit": there & ((q < l * (v - step) - step) | (q > h * (v + step) + step)),
        }
        chain = np.zeros(len(df), bool)
        chain[1:] = there[1:] & there[:-1] & (o[1:] != c[:-1])
    return there, bad, chain


def guards(df, ind):
    """Slot by slot: would a run on it be degraded by the wide-candle or the volume guard?"""
    n = ind.UNBACKED_LOOKBACK
    before = df["close"].shift(1)
    rng = pd.concat([df["high"] - df["low"], (df["high"] - before).abs(),
                     (df["low"] - before).abs()], axis=1).max(axis=1)
    usual, volume = rng.shift(1).rolling(n).median(), df["volume"].shift(1).rolling(n).median()
    wide = ((rng > ind.UNBACKED_RANGE_RATIO * usual)
            & (df["volume"] < ind.UNBACKED_VOLUME_RATIO * volume) & (usual > 0))
    recent = df["volume"].rolling(20)
    middle = recent.median()
    return (wide.rolling(n, min_periods=1).max().to_numpy() > 0,
            ((middle > 0) & (recent.max() > ind.SPIKE_RATIO * middle)).to_numpy())


def within(flags, frame):
    """At each slot: is any flag up among the last `frame` slots, that one included?"""
    total = np.concatenate([[0], np.cumsum(flags.astype(np.int64))])
    at = np.arange(1, len(flags) + 1)
    return total[at] - total[np.maximum(at - frame, 0)] > 0


def look(symbol, step, ind):
    errors = []
    four, daily = series(symbol, "4h", errors), series(symbol, "1d", errors)
    out = {"symbol": symbol, "errors": errors, "candles_that_fail": {}, "years": {}}
    frame, start = {}, {}
    for name, df in (("4h", four), ("1d", daily)):
        there, bad, chain = judge(df, step)
        if not there.any():
            return out
        first = int(there.argmax())
        hole = ~there
        hole[:first] = False
        any_bad = np.logical_or.reduce(list(bad.values()))
        out["candles_that_fail"][name] = {
            why: {"candles": int(f.sum()), "first": [when(FETCH + int(i) * BAR[name]) for i in np.flatnonzero(f)[:5]]}
            for why, f in dict(bad, **{"does not open at the last close": chain}).items() if f.any()}
        frame[name] = {"hole": within(hole, FRAME[name]), "bad": within(any_bad, FRAME[name]),
                       "chain": within(chain, FRAME[name] - 1)}
        start[name] = first + FRAME[name] - 1       # the first slot with a whole frame
    wide, spike = guards(four, ind)
    begun = None
    for i in range(len(four)):
        t = FETCH + (i + 1) * BAR["4h"]             # the decision: candle i has just closed
        d = (t - FETCH) // BAR["1d"] - 1            # the last closed daily candle
        if not (FIRST <= t < END) or i < start["4h"] or d < start["1d"]:
            continue
        begun = begun or when(t)
        year = out["years"].setdefault(when(t)[:4], dict.fromkeys(
            ("decisions", "hole_4h", "bad_4h", "hole_or_bad_1d", "refused", "guard_only",
             "accepted", "would_break_the_chain_check"), 0))
        hole, bad = frame["4h"]["hole"][i], frame["4h"]["bad"][i]
        day = frame["1d"]["hole"][d] or frame["1d"]["bad"][d]
        refused = hole or bad or day
        guard = not refused and bool(wide[i] or spike[i])
        year["decisions"] += 1
        year["hole_4h"] += int(hole)
        year["bad_4h"] += int(bad)
        year["hole_or_bad_1d"] += int(day)
        year["refused"] += int(refused)
        year["guard_only"] += int(guard)
        year["accepted"] += int(not refused and not guard)
        year["would_break_the_chain_check"] += int(
            not refused and (frame["4h"]["chain"][i] or frame["1d"]["chain"][d]))
    out["first_decision"] = begun
    return out


def main():
    sys.path.insert(0, REPO)
    from data import validation
    from indicators import indicators as ind
    found = []
    print("pair       year  decisions  refused  (hole 4h, bad 4h, daily)  guards  accepted  chain", flush=True)
    for symbol in PAIRS:
        d = look(symbol, validation.ROUNDING_STEP, ind)
        found.append(d)
        for year, y in d["years"].items():
            print(f"{symbol:10} {year}  {y['decisions']:9}  {y['refused']:7}  "
                  f"({y['hole_4h']}, {y['bad_4h']}, {y['hole_or_bad_1d']})".ljust(58)
                  + f"{y['guard_only']:6}  {y['accepted']:8}  {y['would_break_the_chain_check']:5}", flush=True)
        if d["errors"]:
            print(f"{symbol:10} {len(d['errors'])} request(s) failed", flush=True)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "measure_candle_checks.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"asked": when(int(time.time() * 1000)) + " UTC", "url": URL,
                   "fetched_from": when(FETCH), "decisions_from": when(FIRST), "to": when(END),
                   "pairs": found}, fh, indent=1)
        fh.write("\n")
    print(f"written: {path}")
    return 1 if any(d["errors"] for d in found) else 0


if __name__ == "__main__":
    sys.exit(main())
