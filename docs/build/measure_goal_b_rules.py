"""
How often Goal B's rules are passed by luck, on made-up markets.

Written 25 December 2026, for "Ruling, 25 December 2026 -- Goal B for ten pairs ..." in
PHASE7_DECISIONS.md, before any backtest exists. It reads no price and runs no engine.

THE MARKETS. Ten coins move with one market, in eight steps a 4h candle, with volatility
that wanders. "bitcoin": each quarter of the market ends where Bitcoin's did, by the public
table of quarterly returns; inside it the path is random, so there are trends. "no trend":
the same total, and the quarters are whatever chance makes them. DRAG: how far a coin falls
behind the market over the window, as a logarithm.

THE ENGINE is a stand-in: a LONG is possible on a rising candle over the 300-candle average,
and some of those are taken at random. "no skill": the choice knows nothing. "60%": trades
are picked with knowledge of their end, so that about 60% reach Target 1 before the stop.
Two versions: today's takes a third of the signals, the other takes all of them, as the one
without the structure gate would.

THE TRADE, by the rulings of 28 September, 29 October and 25 December 2026: bought at the
next open; a candle that reaches the stop and Target 1 is the stop; at Target 1 half is
sold, and from the next candle on the stop is the entry; a quarter goes at Target 2, a
quarter at Target 3; a candle that reaches the entry and a target is the entry. Fee 0.10%.

THE LUCK TEST is luck() on edges(): every trade against the average random long of the same
coin over the same data, added up by calendar month; the months are redrawn with
replacement; the answer is the share of draws in which the sum is above zero.

    python docs/build/measure_goal_b_rules.py [worlds]     (1000 worlds: 25 minutes, two cores)
"""

import multiprocessing
import sys

import numpy as np

try:
    from numba import njit
except ImportError:                     # slower, same answers
    def njit(function):
        return function

# Bitcoin's quarterly returns, % (cryptorank.io, read 25 December 2026; 2020 from phemex.com;
# the last is April and May 2026 only, set at -9).
OLDER = (-10.8, 42.3, 17.9, 168.0, 103.2, -40.8, 25.5, 5.6, -1.6, -56.7, -2.1, -14.9, 72.3, 7.0, -11.4, 56.6)
VERDICT = (68.7, -12.0, 0.8, 47.6, -11.7, 29.9, 6.4, -23.2, -24.2, -9.0)
QUARTER, MONTH, STEPS, YEAR = 546, 182, 8, 2190         # candles; steps in a candle
FEE = 0.10
# The candle at which each of ten coins can first be decided on (measure_candle_checks.json).
OLDER_START = (0, 2334, 0, 0, 0, 78, 0, 4812, 8502, None)
VERDICT_START = (0,) * 9 + (3282,)


@njit
def walk(o, h, l, c, i, d, marks):
    """The long bought at o[i + 1] with its stop d% away: its net %, its last candle, and
    whether Target 1 came first. `marks` takes its worth in % at each close, if it is long
    enough."""
    entry, r, n = o[i + 1], d / 100.0, len(c)
    got, left, stage = -FEE, 1.0, 0
    for j in range(i + 1, n):
        if stage == 0:
            if l[j] <= entry * (1 - r):
                got -= d
                left = 0.0
            elif h[j] >= entry * (1 + r):
                got += 0.5 * d
                left, stage = 0.5, 1
        elif l[j] <= entry:
            left = 0.0
        if stage == 1 and left > 0 and h[j] >= entry * (1 + 2 * r):
            got += 0.25 * 2 * d
            left, stage = 0.25, 2
        if stage == 2 and left > 0 and h[j] >= entry * (1 + 3 * r):
            got += 0.25 * 3 * d
            left = 0.0
        if len(marks) == n:
            marks[j] = got + left * 100.0 * (c[j] / entry - 1)
        if left == 0.0:
            return got, j, stage > 0
    return got + left * 100.0 * (c[n - 1] / entry - 1), n - 1, stage > 0


@njit
def every_long(o, h, l, c, d):
    """walk() for a long on every candle but the last."""
    n = len(c)
    net, last, won = np.zeros(n), np.zeros(n, np.int64), np.zeros(n, np.bool_)
    for i in range(n - 1):
        net[i], last[i], won[i] = walk(o, h, l, c, i, d[i], np.zeros(0))
    return net, last, won


def one_at_a_time(signals, last):
    taken, free = [], 0
    for i in signals:
        if i >= free:
            taken.append(i)
            free = last[i]
    return np.array(taken, dtype=np.int64)


def coins(quarters, starts, trends, drag, rng):
    """Ten made-up coins, each with every long that could be opened on it."""
    n = len(quarters) * QUARTER * STEPS
    calm = np.zeros(n // (6 * STEPS) + 1)
    for k in range(1, len(calm)):
        calm[k] = 0.95 * calm[k - 1] + rng.normal(0, 0.13)
    vol = np.exp(np.repeat(calm, 6 * STEPS)[:n])
    market = rng.normal(0, 0.013 / np.sqrt(STEPS), n) * vol
    total = np.log1p(np.array(quarters) / 100.0)
    if not trends:
        total = total.mean() + rng.normal(0, 0.013 * np.sqrt(QUARTER), len(quarters))
    for k, want in enumerate(total):
        part = slice(k * QUARTER * STEPS, (k + 1) * QUARTER * STEPS)
        market[part] += (want - market[part].sum()) / (QUARTER * STEPS)
    out = []
    for start in starts:
        own = rng.normal(0, 0.012 / np.sqrt(STEPS), n) * vol
        path = np.exp(np.concatenate([[0.0], np.cumsum(1.15 * market + own - drag / n)]))
        inside = np.stack([path[k:n - STEPS + k + 1:STEPS] for k in range(STEPS + 1)])
        o, h, l, c = path[:-1:STEPS], inside.max(0), inside.min(0), path[STEPS::STEPS]
        d = np.clip(4.3 * vol[::STEPS] * rng.uniform(0.85, 1.15, len(c)), 3.24, 6.5)
        net, last, won = every_long(o, h, l, c, d)
        average, a = np.empty(len(c)), 2.0 / 301
        average[0] = c[0]
        for i in range(1, len(c)):
            average[i] = average[i - 1] + a * (c[i] - average[i - 1])
        live = np.arange(len(c)) >= (len(c) if start is None else start)
        live[-1] = False
        out.append({"o": o, "h": h, "l": l, "c": c, "d": d, "net": net, "last": last, "won": won,
                    "live": live, "signal": live & (c > average) & (c > o)})
    return out


def pick(coin, rate, let_by, refused, rng):
    """(today's trades, the other version's). `let_by` and `refused`: the share that reaches
    Target 1 among the signals today's engine takes and refuses; None is no skill."""
    signals = np.flatnonzero(coin["signal"])
    takes = rng.random(len(signals)) < 1 / 3
    keep = np.zeros(len(signals), bool)
    for group, share in ((takes, let_by), (~takes, refused)):
        at = np.flatnonzero(group)
        won = coin["won"][signals[at]]
        chance = np.full(len(at), rate)
        if share is not None and won.any() and not won.all():
            chance *= np.where(won, share / won.mean(), (1 - share) / (1 - won.mean()))
        keep[at] = rng.random(len(at)) < chance
    return (one_at_a_time(signals[keep & takes], coin["last"]),
            one_at_a_time(signals[keep], coin["last"]))


def edges(market, trades, months):
    """By calendar month: each trade's net % less the average random long's on that coin."""
    out = np.zeros(months)
    for coin, taken in zip(market, trades):
        if len(taken):
            np.add.at(out, taken // MONTH, coin["net"][taken] - coin["net"][coin["live"]].mean())
    return out


def luck(by_month, rng, draws=10000):
    at = rng.integers(0, len(by_month), (draws, len(by_month)))
    return float((by_month[at].sum(axis=1) > 0).mean())


def accounts(market, trades):
    """Ten equal slices at every close: the engine's, and bought at the start and held."""
    n = len(market[0]["c"])
    engine, held = np.zeros(n), np.zeros(n)
    for coin, taken in zip(market, trades):
        worth, cash, done = np.ones(n), 1.0, 0
        for i in taken:
            marks = np.full(n, np.nan)
            net, last, _ = walk(coin["o"], coin["h"], coin["l"], coin["c"], i, coin["d"][i], marks)
            worth[done:i + 1] = cash
            worth[i + 1:last + 1] = cash * (1 + marks[i + 1:last + 1] / 100)
            cash *= 1 + net / 100
            worth[last:], done = cash, last
        engine += worth
        hold = np.ones(n)
        if coin["live"].any():
            start = int(coin["live"].argmax())
            hold[start:] = coin["c"][start:] / coin["o"][start] * (1 - FEE / 200)
        held += hold
    return engine / len(market), held / len(market)


def sharpe(worth):
    change = worth[1:] / worth[:-1] - 1
    return change.mean() / change.std() * np.sqrt(YEAR) if change.std() > 0 else 0.0


def deepest_fall(worth):
    return float((1 - worth / np.maximum.accumulate(worth)).max())


def versions(job):
    """One world on the older data: is the other version taken over today's?"""
    seed, trends, rate, let_by, refused = job
    rng = np.random.default_rng(seed)
    market = coins(OLDER, OLDER_START, trends, 0.0, rng)
    today, other = zip(*(pick(coin, rate, let_by, refused, rng) for coin in market))
    net = np.concatenate([coin["net"][t] for coin, t in zip(market, other)])
    by_month = edges(market, other, 48) - edges(market, today, 48)
    by_sharpe = sharpe(accounts(market, other)[0]) - sharpe(accounts(market, today)[0]) >= 0.30
    return (sum(map(len, today)), len(net), by_sharpe,
            len(net) >= 100 and net.mean() > 0 and luck(by_month, rng) >= 0.975)


def verdict(job):
    """One world on the verdict data: is the engine graded POSITIVE, before and now?"""
    seed, trends, drag, rate, share = job
    rng = np.random.default_rng(10 ** 6 + seed)
    market = coins(VERDICT, VERDICT_START, trends, drag, rng)
    trades = [pick(coin, rate, share, share, rng)[1] for coin in market]
    engine, held = accounts(market, trades)
    count = sum(map(len, trades))
    before = count >= 30 and sharpe(engine) - sharpe(held) >= 0.30 and deepest_fall(engine) <= deepest_fall(held)
    return count, sharpe(held), before, before and count >= 100 and luck(edges(market, trades, 30), rng) >= 0.95


def main(worlds):
    named = lambda x: "no skill" if x is None else f"{x:.0%}"
    with multiprocessing.Pool() as pool:
        print("A VERSION IN THE PLACE OF TODAY'S. Share of worlds in which it is taken.")
        print("market    today's / the refused   trades       by Sharpe +0.30   by the rule")
        for trends in (False, True):
            for rate, a, b in ((.045, None, None), (.045, .60, None), (.045, .60, .60), (.045, .63, .63),
                               (.045, .66, .66), (.014, None, None), (.014, .60, .60), (.014, .66, .66)):
                r = np.array(pool.map(versions, [(s, trends, rate, a, b) for s in range(worlds)], 8), float).mean(0)
                print(f"{'bitcoin' if trends else 'no trend':9} {named(a):>8} / {named(b):8}  "
                      f"{r[0]:5.0f} /{r[1]:5.0f}   {r[2]:15.3f}   {r[3]:11.3f}", flush=True)
        print("\nPOSITIVE. Share of worlds graded so.")
        print("market    drag   engine    trades   held Sharpe   as ratified in September   now")
        for trends in (False, True):
            for drag in (0.0, 1.0):
                for rate, share in ((.016, None), (.045, None), (.016, .60), (.045, .60), (.016, .65)):
                    r = np.array(pool.map(verdict, [(s, trends, drag, rate, share) for s in range(worlds)], 8), float).mean(0)
                    print(f"{'bitcoin' if trends else 'no trend':9} {drag:4.1f}   {named(share):8} {r[0]:6.0f}   "
                          f"{r[1]:11.2f}   {r[2]:24.3f}   {r[3]:.3f}", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1000)
