"""
The rules read a second time, in plain arithmetic.

29 December 2026, for question 8 of 28 September: would the tests catch a change
that is wrong but consistent? With a number moved in the code and the golden
snapshot taken anew, every record agrees with itself. This reading shares no code
with the engine and takes no number from it. Each rule is written out from the
requirement it belongs to (R1 to R32 in the audit instruction, Section 4a), so a
rule that changes has to change here too. The same hand wrote both: this catches a
slip in the code, not a rule that was misread.

Two hold the engine to it: test_a_second_reading_of_the_rules_decides_the_same.py
on the recorded runs, and docs/build/read_forward_runs.py on every scheduled one.
The second runs wherever the logs are, so nothing but `math` is imported here. Not
a test module: neither runner collects it.
"""

import math


def _average(values, n, share):
    """The mean of the first n, then `share` of the way to each value after them."""
    out = [sum(values[:n]) / n]
    for value in values[n:]:
        out.append(out[-1] + (value - out[-1]) * share)
    return out


def _median(values):
    values = sorted(values)
    half = len(values) // 2
    return values[half] if len(values) % 2 else (values[half - 1] + values[half]) / 2


def _most_traded(high, low, volume):
    """The middle of the fullest of 50 equal price bins, each candle's volume spread over its range."""
    bottom, width = min(low), (max(high) - min(low)) / 50
    bins = [0.0] * 50
    for h, l, v in zip(high, low, volume):
        for i in range(50):
            shared = min(h, bottom + width * (i + 1)) - max(l, bottom + width * i)
            if shared > 0:
                bins[i] += v * shared / (h - l)
    return bottom + width * (bins.index(max(bins)) + 0.5)


def decide(four, daily, turnover):
    """
    What the rules make of a run's closed candles, oldest first. `four` has the 4h
    ones' open, high, low, close and volume, `daily` the days' closes, and `turnover`
    is that of the last 4h candle of the pair the liquidity floor is read from.
    """
    o, h, l, c, v = (list(four[name])[-449:] for name in ("open", "high", "low", "close", "volume"))
    daily = list(daily)[-200:]
    close, steps = c[-1], range(1, len(c))
    out = {"close": close}

    fast, slow = (_average(c, n, 2 / (n + 1)) for n in (20, 50))
    gains = _average([max(c[i] - c[i - 1], 0.0) for i in steps], 14, 1 / 14)
    falls = _average([max(c[i - 1] - c[i], 0.0) for i in steps], 14, 1 / 14)
    rsi = [100 * g / (g + f) for g, f in zip(gains, falls)]
    true_range = [h[0] - l[0]] + [max(h[i], c[i - 1]) - min(l[i], c[i - 1]) for i in steps]
    atr = _average(true_range, 14, 1 / 14)[-1]
    up = [h[i] - h[i - 1] for i in steps]
    down = [l[i - 1] - l[i] for i in steps]
    plus = _average([u if u > d and u > 0 else 0.0 for u, d in zip(up, down)], 14, 1 / 14)
    minus = _average([d if d > u and d > 0 else 0.0 for u, d in zip(up, down)], 14, 1 / 14)
    adx = _average([100 * abs(p - m) / (p + m) for p, m in zip(plus, minus)], 14, 1 / 14)[-1]
    hvn = _most_traded(h, l, v)
    out.update(EMA_20=fast[-1], EMA_50=slow[-1], RSI=rsi[-1], ATR=atr, ADX=adx, hvn=hvn)

    # R6: the slow average's way, with the fast one on that side of it.
    side = ("LONG" if slow[-1] > slow[-2] and fast[-1] > slow[-1]
            else "SHORT" if slow[-1] < slow[-2] and fast[-1] < slow[-1] else None)
    way = -1 if side == "SHORT" else 1
    # R23, R24: the stop, and the targets one, two and three times as far.
    move = atr / close
    out["volatility"], factor = (("EXTREME", 1.60) if move > 0.04 else ("HIGH", 1.35) if move > 0.02
                                 else ("MEDIUM", 1.0) if move > 0.01 else ("LOW", 0.85))
    away = atr * 1.2 * factor
    if side:
        out.update(stop=close - way * away, t1=close + way * away, t2=close + way * 2 * away,
                   t3=close + way * 3 * away)
        # R16: what Target 1 is worth after 0.40% of fees.
        out["net"] = away / close * 100 - 0.40
    # R12: over four candles.
    against = ((c[-1] > c[-5] and rsi[-1] < rsi[-5]) if side == "LONG"
               else (c[-1] < c[-5] and rsi[-1] > rsi[-5]))
    # R14: the daily close against its 50 day average.
    day = _average(daily, 50, 2 / 51)[-1]
    # R18: the trigger candle, and its volume.
    beyond = (close > max(o[-1], c[-2]) if side == "LONG" else close < min(o[-1], c[-2]))
    out["usual"] = _median(v[-21:-1])
    # R19: entry quality.
    out["distance"] = 80 * max(0.0, 1 - abs(close - (fast[-1] + slow[-1]) / 2) / atr / 3)
    out["nearness"] = 20 * max(0.0, 1 - abs(close - hvn) / atr / 2)
    out["score"] = score = out["distance"] + out["nearness"]
    # R3, R4: a wide candle on ordinary volume, and one volume over ten times the usual.
    wide = any(true_range[i] > 5 * _median(true_range[i - 20:i]) and v[i] < 2 * _median(v[i - 20:i])
               for i in range(len(c) - 20, len(c)))
    unsure = wide or max(v[-20:]) > 10 * _median(v[-20:])

    # R9: what keeps the side's signal from holding, whatever the risk verdict says.
    unheld = ("NO-TRADE (SIGNAL UNCONFIRMED)" if adx < 20 or against
              else "NO-TRADE (MACRO AGAINST)" if side == "LONG" and daily[-1] < day
              else "NO-TRADE (THIN MARKET)" if turnover < 10000 else None)
    # R8: the gates in their order; the first that refuses gives the action.
    out["action"] = (
        "NO-TRADE (RISK TOO HIGH)" if move > 0.04 or not 0.2 <= away / close * 100 <= 8
        else "WAIT" if side is None
        else unheld if unheld
        else "NO-TRADE (TARGET TOO CLOSE)" if out["net"] < 3
        else "NO-TRADE (HVN IN THE WAY)" if 0 < way * (hvn - close) <= away
        else "WAIT" if not beyond or not v[-1] > out["usual"] or score < 50
        else "NO-TRADE (DEGRADED INPUT)" if unsure
        else side if score >= 70 else f"CONSERVATIVE {side}")
    # The sentences speak of this side alone; with none, of what each would need. A risk
    # refusal names the side only where its signal did not hold either: R9 has both told.
    out["told"] = ((side if side and unheld else "") if "RISK" in out["action"] else side or "LONG SHORT")
    return out


WORDS = {"LONG": ("rising", "is above it", "the long", "close above", "closed above", "bullish bias"),
         "SHORT": ("falling", "is below it", "the short", "close below", "closed below", "bearish bias")}


def said(decision):
    """The same readings as the engine has them, in its answer or in its record in the log."""
    risk, entry, bar = (decision["risk"], decision["entry"],
                        decision["lineage"]["indicators_at_decision_bar"])
    text = " ".join(decision["explanation"]["reasons"])
    out = {name: bar[name] for name in ("EMA_20", "EMA_50", "RSI", "ATR", "ADX")}
    out.update(close=decision["exit"]["current_price"], hvn=decision["structure"]["hvn"],
               action=decision["exit"]["action"], volatility=decision["bias"]["volatility"].split()[0],
               usual=entry["trigger_volume_median"], distance=entry["distance_pts"],
               nearness=entry["hvn_pts"], score=entry["score"],
               told=" ".join(side for side, words in WORDS.items() if any(w in text for w in words)))
    if decision["bias"]["raw"] != "NEUTRAL":
        out.update(stop=risk["atr_stop"], net=risk["t1_net_pct"],
                   **dict(zip(("t1", "t2", "t3"), risk["targets"])))
    return out


def differences(read, engine):
    """
    {name: (this reading's, the engine's)} of what the two do not agree on, numbers to one
    part in a billion. Only the points can be zero, and only they are let off by an amount:
    at PEPE's price, 0.0000038, a fixed one would let a wrong stop through.
    """
    out = {}
    for name in sorted(set(read) | set(engine)):
        one, other = read.get(name), engine.get(name)
        if None in (one, other) or isinstance(one, str) or isinstance(other, str):
            same = one == other
        else:
            same = math.isclose(one, other, rel_tol=1e-9,
                                abs_tol=1e-12 if name in ("distance", "nearness", "score") else 0.0)
        if not same:
            out[name] = (one, other)
    return out
