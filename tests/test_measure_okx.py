"""
The two scripts behind "Ruling, 26 December 2026 -- NEAR, UNI and PEPE take the places of AERO,
AVAX and BNB ..." in PHASE7_DECISIONS.md. docs/build/measure_okx_candles.py is held to counts made
another way, on an exchange made up here, and docs/build/measure_replay.py to a decision the engine
is known to make and to trades counted by hand. No test asks OKX.

The last five came with "Decision, 27 December 2026 -- LONG is too rare ...": the older years' fetch,
the gates a row names, and the count of LONGs on rising days. Since the structure gate was taken out of
the engine, 28 December, a row names no such gate and holds the regime that it read.

No fixtures: run_tests.py calls every test with no arguments.
"""

import argparse
import contextlib
import gzip
import importlib.util
import io
import json
import os
import statistics
import sys
import tempfile
from unittest.mock import patch

import numpy as np
import pandas as pd
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
BUILD = os.path.join(REPO, "docs", "build")
if REPO not in sys.path:
    sys.path.insert(0, REPO)

H4, DAY = 4 * 3600 * 1000, 24 * 3600 * 1000


@contextlib.contextmanager
def _tool(name):
    """A script of docs/build, with that folder in the path as when it is run."""
    before = list(sys.path)
    sys.path.insert(0, BUILD)
    try:
        spec = importlib.util.spec_from_file_location("phase7_" + name, os.path.join(BUILD, name + ".py"))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        yield module
    finally:
        sys.path[:] = before


def _ms(text):
    return int(pd.Timestamp(text, tz="UTC").timestamp() * 1000)


def _made_up(first, step, until, volume, seed):
    """Candles in OKX's own shape, oldest first; the last one has not closed."""
    rng = np.random.default_rng(seed)
    opens = np.arange(first, until, step)
    close = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, len(opens))))
    start = np.concatenate([[100.0], close[:-1]]) * (1 + rng.normal(0, 0.0002, len(opens)))
    high = np.maximum(start, close) * (1 + rng.uniform(0, 0.01, len(opens)))
    low = np.minimum(start, close) * (1 - rng.uniform(0, 0.01, len(opens)))
    amount = np.exp(rng.normal(np.log(volume), 1.1, len(opens)))
    turnover = amount * (start + high + low + close) / 4
    return [[str(t), f"{o:.6f}", f"{h:.6f}", f"{l:.6f}", f"{c:.6f}", f"{v:.6f}", f"{q:.6f}", f"{q:.6f}",
             "1" if t + step <= until else "0"]
            for t, o, h, l, c, v, q in zip(opens.tolist(), start, high, low, close, amount, turnover)]


class _Reply:
    def __init__(self, status, body):
        self.status_code, self._body = status, body

    def json(self):
        return self._body


def _exchange(tool, series, refused=()):
    """A made-up OKX: newest first, before `after`; the calls numbered in `refused` get its refusal."""
    calls = []

    def get(url, timeout, params):
        calls.append(params)
        if len(calls) in refused:
            return _Reply(429, {"code": "50011", "msg": "Too Many Requests", "data": []})
        rows = series.get((params["instId"], params["bar"]))
        if rows is None:
            return _Reply(200, {"code": "51001", "msg": "Instrument ID doesn't exist", "data": []})
        older = [r for r in rows if int(r[0]) < params["after"]]
        return _Reply(200, {"code": "0", "msg": "", "data": older[::-1][:params["limit"]]})

    return calls, patch.multiple(tool.requests, get=get), patch.object(tool.time, "sleep", lambda s: None)


def test_every_closed_candle_is_read_once_and_a_missing_pair_is_said():
    pytest.importorskip("pandas_ta")
    with _tool("measure_okx_candles") as tool:
        now = _ms("2024-06-01 10:00")
        rows = _made_up(_ms("2024-01-10 08:00"), H4, now, 150, 1)
        assert rows[-1][8] == "0" and len(rows) > 2 * tool.PAGE
        calls, web, clock = _exchange(tool, {("ETH-USDC", "4H"): rows}, refused={2, 3})
        with web, clock:
            errors = []
            assert tool.fetch("ETH-USDC", "4h", errors, now) == rows[:-1] and errors == []
            assert {c["bar"] for c in calls} == {"4H"}
            asked = len(calls)
            assert tool.fetch("XMR-USDC", "4h", errors, now) == []
        assert len(calls) == asked + 1 and len(errors) == 1 and "51001" in errors[0]["said"]


def test_the_counts_are_those_of_a_plain_count():
    pytest.importorskip("pandas_ta")
    with _tool("measure_okx_candles") as tool:
        now = _ms("2026-06-01 02:00")
        four = _made_up(_ms("2025-03-10 08:00"), H4, now, 150, 2)
        daily = _made_up(_ms("2025-03-10"), DAY, now, 900, 3)
        at = {int(r[0]): r for r in four}
        gone = {_ms("2025-12-30 04:00"), _ms("2025-12-30 08:00")}
        at[_ms("2026-04-02 00:00")][2] = "1.0"                                   # a high under its low
        quiet = at[_ms("2026-05-20 04:00")]
        quiet[2:8] = [quiet[1]] * 3 + ["0"] * 3                                  # nothing traded
        four = [r for r in four if int(r[0]) not in gone]
        calls, web, clock = _exchange(tool, {("ETH-USDT", "4H"): four, ("ETH-USDT", "1Dutc"): daily})
        with web, clock:
            series = {n: tool.fetch("ETH-USDT", n, [], now) for n in ("4h", "1d")}
        four, daily = four[:-1], daily[:-1]
        whole, last = tool.whole_history(series["4h"], "4h"), tool.last_days(series["4h"])
        assert (whole["candles"], whole["missing"], whole["first"]) == (len(four), 2, "2025-03-10 08:00")
        assert whole["holes"] == [["2025-12-30 00:00", "2025-12-30 12:00"]]
        assert sum(y["nothing_traded"] for y in whole["years"].values()) == 1
        assert sum(y["under_floor"] for y in whole["years"].values()) == sum(float(r[7]) < 10000 for r in four)

        volume, turnover = [float(r[5]) for r in four], [float(r[7]) for r in four]
        ends = range(len(four) - 540, len(four))
        assert last["under_floor_pct"] == round(100 * sum(turnover[i] < 10000 for i in ends) / 540, 1)
        assert last["median_turnover"] == round(statistics.median(turnover[-540:]))
        assert last["volume_guard_pct"] == round(100 * sum(
            max(volume[i - 19:i + 1]) > 10 * statistics.median(volume[i - 19:i + 1]) for i in ends) / 540, 1) > 0
        assert last["fail_a_check"] == 1

        # Goal B: from the first 4h close with 449 candles and 200 days behind it; refused are the 449
        # closes that read the bad candle and the 450 that read one of the two missing ones.
        goal = tool.goal_b("ETH-USDT", series)
        assert goal["first_decision"] == "2025-09-26 00:00"
        closes = range(_ms("2025-09-26"), _ms("2026-06-01"), H4)
        hit = {t + k * H4 for t in gone | {_ms("2026-04-02 00:00")} for k in range(1, 450)}
        assert sum(y["decisions"] for y in goal["years"].values()) == len(closes)
        assert sum(y["refused"] for y in goal["years"].values()) == sum(t in hit for t in closes) > 449


def test_a_day_is_built_from_its_six_candles_or_not_at_all():
    pytest.importorskip("pandas_ta")
    with _tool("measure_okx_candles") as tool:
        rows = _made_up(_ms("2024-01-10 08:00"), H4, _ms("2024-01-13 21:00"), 150, 4)[:-1]
        built = tool.built_days(rows)
        assert [int(r[0]) for r in built] == [_ms("2024-01-11"), _ms("2024-01-12")]
        six = [r for r in rows if _ms("2024-01-11") <= int(r[0]) < _ms("2024-01-12")]
        assert built[0][1] == six[0][1] and built[0][4] == six[-1][4] and len(six) == 6
        assert float(built[0][2]) == max(float(r[2]) for r in six)
        assert float(built[0][3]) == min(float(r[3]) for r in six)
        assert float(built[0][7]) == sum(float(r[7]) for r in six)


def test_trades_are_the_signals_taken_while_none_is_open():
    with _tool("measure_replay") as tool:
        times = pd.date_range("2026-12-01", periods=9, freq="4h")
        #            0    1    2    3    4    5    6    7    8
        high = [105, 101, 101, 101, 105, 101, 101, 101, 101]
        low = [99, 99, 99, 99, 99, 99, 95, 99, 99]
        candles = {"ETH": pd.DataFrame({"high": high, "low": low}, index=times)}
        short = [{"pair": "ETH", "open": str(times[i]), "stop": 104.0, "t1": 96.0} for i in (0, 2, 4, 5, 6, 7)]
        # Taken at 0, whose own candle does not count, and open until 4 touches the stop; at 5, open until
        # 6 touches Target 1; at 7.
        assert [r["open"] for r in tool.trades(short, candles)] == [str(times[i]) for i in (0, 5, 7)]
        assert tool.is_trade("CONSERVATIVE SHORT") and not tool.is_trade("NO-TRADE (THIN MARKET)")


def test_the_replay_decides_a_recorded_run_as_the_engine_did_and_the_fee_reaches_the_floor():
    pytest.importorskip("pandas_ta")
    from core import lineage
    stored = lineage.read_archive(os.path.join(
        HERE, "fixtures", "recorded_runs", "avaxusdt_4h_91b7385c1738e1d9.json.gz"))
    rows = {}
    for key, pair, bar in (("struct", "AVAX-USDT", "4H"), ("macro", "AVAX-USDT", "1Dutc"), ("btc", "BTC-USDT", "4H")):
        df = lineage.rebuild_frame(stored["frames"][key]["canonical"])
        rows.setdefault(pair, {})[bar] = [[_ms(t), *(float(x) for x in r)] for t, r in zip(df.index, df[
            ["open", "high", "low", "close", "volume", "quote_volume"]].to_numpy())]
    with tempfile.TemporaryDirectory() as folder, _tool("measure_replay") as tool:
        candles, results = os.path.join(folder, "candles.json.gz"), os.path.join(folder, "rows.jsonl")
        # The floor is read from the USDC pair when the file has it: here one that traded 9,000 in the hours.
        thin = [[*r[:5], 9000 / r[4], 9000.0] for r in rows["AVAX-USDT"]["4H"][-30:]]
        with gzip.open(candles, "wt", encoding="utf-8") as fh:
            json.dump({"candles": {**rows, "AVAX-USDC": {"4H": thin}}}, fh)
        args = argparse.Namespace(candles=candles, quote="USDT", results=results + "2", fees="0.40",
                                  pairs=None, part="0/1", seconds=1e9, days=0, longs=False, without=[],
                                  **{"from": "2026-12-01"})
        with contextlib.redirect_stdout(io.StringIO()):
            tool.run(args)
        with open(results + "2", encoding="utf-8") as fh:
            assert [json.loads(line)["action"] for line in fh] == [{"0.40": "NO-TRADE (THIN MARKET)"}]

        with gzip.open(candles, "wt", encoding="utf-8") as fh:
            json.dump({"candles": rows}, fh)
        args = argparse.Namespace(candles=candles, quote="USDT", results=results, fees="0.10,0.40,0.70",
                                  pairs=None, part="0/1", seconds=1e9, days=0, longs=False, without=[],
                                  **{"from": "2026-12-01"})
        with contextlib.redirect_stdout(io.StringIO()) as said:
            tool.run(args)
            tool.run(args)          # nothing is decided twice
            tool.report(args)
        with open(results, encoding="utf-8") as fh:
            (row,) = map(json.loads, fh)
    # The live record of this run (23 December, 18:05): CONSERVATIVE SHORT at 5.651, with these two levels.
    # Its Target 1 is 3.42% away.
    assert (row["pair"], row["open"], row["days"]) == ("AVAX", "2026-12-23 12:00:00", 200)
    assert row["action"] == {"0.10": "CONSERVATIVE SHORT", "0.40": "CONSERVATIVE SHORT",
                             "0.70": "NO-TRADE (TARGET TOO CLOSE)"}
    assert row["close"] == 5.651
    assert row["stop"] == pytest.approx(5.844311536824422, rel=1e-12)
    assert row["t1"] == pytest.approx(5.457688463175578, rel=1e-12)
    assert "0 new, 0 left" in said.getvalue() and "fee 0.40: 1 signals, 0 of them LONG; 1 trades" in said.getvalue()


def test_the_older_years_end_with_2023_and_nothing_later_is_asked_for():
    pytest.importorskip("pandas_ta")
    with tempfile.TemporaryDirectory() as folder, _tool("measure_okx_candles") as tool:
        made = {(f"{coin}-USDT", bar): _made_up(_ms("2023-11-01"), step, _ms("2024-02-01 10:00"), 1500, 7)
                for coin in (*tool.NOW, "BTC") for bar, step in (("4H", H4), ("1Dutc", DAY))}
        path = os.path.join(folder, "new", "okx_candles_2019-2023.json.gz")
        calls, web, clock = _exchange(tool, made, refused={2, 3})
        with web, clock, contextlib.redirect_stdout(io.StringIO()) as said:
            assert tool.main("older", os.path.dirname(path)) == 0
        assert {c["instId"] for c in calls} == {f"{c}-USDT" for c in (
            "ETH", "SOL", "XRP", "DOGE", "ADA", "LINK", "SUI", "NEAR", "UNI", "PEPE", "BTC")}
        assert max(c["after"] for c in calls) == _ms("2024-01-01") and "DONE" in said.getvalue()
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            kept = json.load(fh)["candles"]
        for (pair, bar), rows in made.items():
            assert kept[pair][bar] == [[int(r[0]), *r[1:6], r[7]] for r in rows if int(r[0]) < _ms("2024-01-01")]
        assert kept["ETH-USDT"]["4H"][-1][0] == _ms("2023-12-31 20:00")

        # A request that goes on failing: nothing is written, and the old file is not touched.
        os.remove(path)
        calls, web, clock = _exchange(tool, made, refused=set(range(5, 40)))
        with web, clock, contextlib.redirect_stdout(io.StringIO()):
            assert tool.main("older", os.path.dirname(path)) == 1 and not os.path.exists(path)
        assert "folder" in tool.main("older")


def _said(side, model, entry_model, **other):
    """What the decision model says of a setup that passes every gate, but for what `other` changes."""
    up = side == "LONG"
    ask = dict(price_rsi_disagreement=False, disagreement_direction="BEARISH" if up else "BULLISH", adx=30.0,
               macro_bias="NEUTRAL", floor_turnover=50000.0)
    entry = dict(hvn_before_t1=False, trigger=True, trigger_volume=2.0, trigger_volume_median=1.0, score=60.0)
    risk = dict(risk_valid=True, risk_reason="OK", risk_regime="HIGH VOLATILITY RISK", t1_net_pct=3.6,
                t1_net_floor_pct=3.0, targets=(104, 108, 112) if up else (96, 92, 88))
    bias, missing = {"raw": "BULLISH" if up else "BEARISH"}, other.pop("missing", [])
    for part in (ask, entry, risk, bias):
        part.update({k: other.pop(k) for k in list(other) if k in part})
    assert not other
    entry.update(entry_model.generate_entry_signals(**ask))
    action = model.evaluate(bias, entry, risk, degradation=missing)["final_action"]
    return {"bias": bias, "entry": entry, "risk": risk, "exit": {"action": action},
            "degradation": {"degraded": bool(missing)}}


def test_a_row_names_every_gate_that_refuses_as_the_decision_model_applies_them():
    from models import entry_model
    from models.decision_model import DecisionModel
    model, line = DecisionModel(), DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN
    one = {"risk": {"risk_valid": False}, "direction": {"raw": "NEUTRAL"}, "ADX": {"adx": 19.99},
           "price/RSI": {"price_rsi_disagreement": True}, "daily trend": {"macro_bias": "BEARISH"},
           "liquidity": {"floor_turnover": 9999.0}, "not measured": {"floor_turnover": None},
           "target": {"t1_net_pct": 2.99}, "HVN": {"hvn_before_t1": True},
           "trigger": {"trigger": False}, "trigger volume": {"trigger_volume": 1.0}, "quality": {"score": 49.99},
           "degraded": {"missing": ["something"]}}
    with _tool("measure_replay") as tool:
        assert list(one) == list(tool.LADDER)
        for side in ("LONG", "SHORT"):
            record = _said(side, model, entry_model)
            assert tool.is_trade(record["exit"]["action"]) and tool.refused_by(record, line) == []
            for gate, change in one.items():
                record = _said(side, model, entry_model, **change)
                want = [] if (side, gate) == ("SHORT", "daily trend") else [gate]
                assert tool.refused_by(record, line) == want, (side, gate, record["exit"])
        # What was not measured refuses as well, by the gate that would have read it.
        for gate, field in (("target", "t1_net_pct"), ("HVN", "hvn_before_t1"), ("trigger", "trigger"),
                            ("trigger volume", "trigger_volume"), ("trigger volume", "trigger_volume_median"),
                            ("quality", "score")):
            assert tool.refused_by(_said("LONG", model, entry_model, **{field: None}), line) == [gate]
        both = _said("LONG", model, entry_model, **one["quality"], **one["ADX"], **one["trigger"], **one["price/RSI"])
        assert tool.refused_by(both, line) == ["ADX", "price/RSI", "trigger", "quality"]
        # A list that does not fit the action the engine gave is not written down.
        both["exit"]["action"] = "WAIT"
        with pytest.raises(AssertionError):
            tool.refused_by(both, line)


def test_the_pinned_long_is_counted_and_the_short_way_gives_the_same_row():
    pytest.importorskip("pandas_ta")
    import test_golden_path as golden
    with tempfile.TemporaryDirectory() as folder, _tool("measure_replay") as tool:
        golden._write_pinned_set(folder, base_name=golden.TRADE_4H)
        candles = {}
        for name in ("TESTUSDT_4h", "TESTUSDT_1d", "TESTUSDC_4h", "BTCUSDT_4h"):
            df = pd.read_csv(os.path.join(folder, name + ".csv"))
            turnover = df["quote_volume"] if "quote_volume" in df else [None] * len(df)
            candles.setdefault(f"{name[:-7]}-{name[-7:-3]}", {})["4H" if name.endswith("4h") else "1Dutc"] = [
                [int(t), *map(float, r), q if q is None else float(q)] for t, r, q in zip(
                    df["timestamp"], df[["open", "high", "low", "close", "volume"]].to_numpy(), turnover)]
        path = os.path.join(folder, "candles.json.gz")

        def decided(name, **other):
            with gzip.open(path, "wt", encoding="utf-8") as fh:
                json.dump({"candles": candles}, fh)
            args = argparse.Namespace(**{**dict(candles=path, quote="USDT", results=os.path.join(folder, name),
                                                fees="0.40", pairs=None, part="0/1", seconds=1e9, days=0, longs=False,
                                                without=[], **{"from": "2025-03-16T20:00"}), **other})
            with contextlib.redirect_stdout(io.StringIO()) as said:
                tool.run(args)
                if os.path.getsize(args.results):
                    tool.report(args)
            with open(args.results, encoding="utf-8") as fh:
                return [json.loads(text) for text in fh], said.getvalue()

        (row,), said = decided("whole")
        assert (row["action"], row["refused_by"]) == ({"0.40": "CONSERVATIVE LONG"}, {"0.40": []})
        assert (row["daily"], row["direction"], "opens_off" in row) == ("BULLISH", "BULLISH", False)
        assert row["quality"] == pytest.approx(50.63154234151072) and "1 signals, 1 trades, on 1 days" in said
        assert row["structure"] == "BULLISH TREND"
        assert "three versions: 1 trades as it is, 1 with the structure gate, " in said
        assert decided("short", longs=True)[0] == [row]
        # A row made while the engine had its structure gate names no regime. The report stops at one.
        with open(os.path.join(folder, "old"), "w", encoding="utf-8") as fh:
            fh.write(json.dumps({key: value for key, value in row.items() if key != "structure"}) + "\n")
        with pytest.raises(SystemExit, match="the script of 6cb8b50 reads on"):
            decided("old")
        assert decided("too_few_days", days=76)[0] == [] and decided("enough_days", days=75)[0] == [row]

        # An open 2% off the last close is marked and decided on; a candle that cannot be is refused.
        last = candles["TEST-USDT"]["4H"][-300]
        last[1] = candles["TEST-USDT"]["4H"][-301][4] * 1.02
        last[2:4] = max(last[1], last[2]), min(last[1], last[3])
        last[6] = last[5] * last[4]
        assert decided("off")[0][0]["opens_off"] is True
        last[2] = last[3] * 0.9
        (row,), said = decided("impossible", longs=True)
        assert row["action"]["0.40"].startswith("ERROR refused: ") and "daily" not in row and "1 errors" in said
        # The report counts what was refused and does not print each refusal's own words.
        assert "at the first fee: {'ERROR refused': 1}" in said and row["action"]["0.40"][15:] not in said


def test_a_quarter_is_named_by_bitcoins_own_change_and_only_when_whole():
    with _tool("measure_replay") as tool:
        times = pd.date_range("2026-01-01", "2026-12-30 20:00", freq="4h")
        close = pd.Series(100.0, index=times)
        close["2026-03-31 20:00":] = 115.0          # from 100 to 115: rising, at the line
        close["2026-06-30 20:00":] = 90.0           # from 115 to 90: falling
        btc = pd.DataFrame({"open": close.shift(1).fillna(100.0), "close": close})
        assert tool.quarters(btc) == {"2026Q1": "rising", "2026Q2": "falling", "2026Q3": "sideways"}


def test_longs_on_rising_days_are_those_counted_by_hand():
    with _tool("measure_replay") as tool:
        times = pd.date_range("2026-10-01", periods=12, freq="4h")
        candles = {"ETH": pd.DataFrame({"high": [101, 101, 101, 101, 111, 101, 101, 101, 101, 101, 101, 89],
                                        "low": [99] * 12}, index=times)}
        # Two days, the first rising. LONG at 1, open until 4 touches Target 1, so the one at 2 is no trade.
        # The structure gate would have refused the one at 1 and passed the one at 2.
        gates = [["quality"], [], [], ["ADX", "quality"], ["quality"], ["ADX"],
                 ["daily trend"], ["daily trend", "quality"], ["direction"], ["direction"], ["direction"], ["direction"]]
        rows = [{"pair": "ETH", "open": str(t), "stop": 90.0, "t1": 110.0, "close": 100.0, "distance": 1.6 if i else 1.5,
                 "structure": "BULLISH TREND" if i == 2 else "BEARISH TREND",
                 "daily": "BULLISH" if i < 6 else "BEARISH", "direction": "NEUTRAL" if g == ["direction"] else "BULLISH",
                 "action": {"0.40": "WAIT" if g else "LONG"}, "refused_by": {"0.40": g}}
                for i, (t, g) in enumerate(zip(times, gates))]
        # What could not be decided is no day of any kind.
        rows += [dict(rows[1], open="2026-10-03 00:00:00", action={"0.40": "ERROR no answer"}, refused_by={}),
                 {"pair": "ETH", "open": "2026-10-03 04:00:00", "action": {"0.40": "ERROR refused: x"}, "refused_by": {}}]
        with contextlib.redirect_stdout(io.StringIO()) as said:
            tool.longs(rows, "0.40", candles, {"2026Q4": "rising"}, [["ADX", "quality"]])
        said = [" ".join(line.split()) for line in said.getvalue().splitlines()]
        assert "2 signals, 1 trades, on 1 days {'ETH': 1}" in said
        #       pair-days: all, rising, trades, per 100 rising, a pair a year
        assert "all 2 1 1 100.0 182.5" in said and "BTC's rising quarters 2 1 1 100.0 182.5" in said
        #       refuses, first, alone, trades without it: at 1 and 5; at 0, whose trade 4 ends
        assert "ADX 2 2 1 2" in said and "quality 3 2 2 1" in said
        assert "2 trades without daily trend" in said and "2 trades without ADX and quality" in said
        # With the gate the one at 2 is a trade, since none is open. Half of the points at 1.5 ATR, so of the
        # third version's candidates only the one at 0 is near enough.
        assert ("the backtest's three versions: 1 trades as it is, 1 with the structure gate, 1 without price/RSI "
                "and all of the HVN") in said
        # One pair a row: what refuses it, its distance from the average, its regime, and who takes it.
        versions = {"A": ([], 1.5, "BULLISH TREND"),                # all three
                    "B": ([], 1.5, "BEARISH TREND"),                # all but the one with the gate
                    "C": ([], 1.6, "BULLISH TREND"),                # all but the third: the HVN's points carry it
                    "D": (["price/RSI"], 1.5, "BULLISH TREND"), "E": (["HVN"], 1.5, "BULLISH TREND"),
                    "F": (["quality"], 1.5, "BULLISH TREND"),       # these three only the third
                    "G": (["quality"], 1.6, "BULLISH TREND"), "H": (["ADX"], 1.5, "BULLISH TREND"),
                    "I": (["quality"], None, "NEUTRAL STRUCTURE")}  # and these three none
        with contextlib.redirect_stdout(io.StringIO()) as said:
            tool.longs([dict(rows[1], pair=pair, distance=distance, structure=regime, refused_by={"0.40": gates},
                             action={"0.40": "WAIT" if gates else "LONG"})
                        for pair, (gates, distance, regime) in versions.items()],
                       "0.40", dict.fromkeys(versions, candles["ETH"]), {}, [])
        assert "three versions: 3 trades as it is, 2 with the structure gate, 5 without price/RSI" in said.getvalue()
        with pytest.raises(AssertionError):
            tool.longs([dict(rows[1], daily="BEARISH")], "0.40", candles, {}, [])
