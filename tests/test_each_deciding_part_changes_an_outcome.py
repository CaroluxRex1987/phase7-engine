"""
Item 16 of the Constitution, version 1.1: a part that decides, taken out,
changes the action, the entry, the stop or the targets. The whole engine runs
with and without the part on the same candles. The list this belongs to is
docs/audit_package/phase7_parts_list.md; one test holds the two together.

RECORDED: runs of the scheduled task, from the archives the engine wrote,
copied to fixtures/recorded_runs. CHANGED: one of them with its 4h candles
altered, for what no recorded run showed. Every run takes the live path, on the
replies the exchange would have given; only the chart is left out.

A gate taken out lets every run past; a reading never objects; a factor is 1.
"""

import contextlib
import gzip
import json
import os
import sys
from unittest.mock import patch

import pandas as pd
import pytest

pytest.importorskip("pandas_ta")

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import test_wrong_candles_are_read_for as entry2
from core import engine_core, lineage
from data import data_fetcher
from indicators import indicators
from models import bias_engine, entry_model, risk_model
from models.decision_model import DecisionModel
from models.exit_model import build_exit_watch
from models.risk_model import RiskModel
from models.signal_router import SignalRouter

RUNS = os.path.join(HERE, "fixtures", "recorded_runs")
LIST = os.path.join(os.path.dirname(HERE), "docs", "audit_package", "phase7_parts_list.md")


# --- the engine without a part ------------------------------------------------

def _set(owner, name, value):
    return lambda: patch.object(owner, name, value)


def _around(owner, name, change):
    """owner.name replaced by change(the real one)."""
    return _set(owner, name, change(getattr(owner, name)))


def _no_gate(name):
    return _set(DecisionModel, name, lambda self, action, *rest: action)


def _confirmation(silent):
    """The confirmation gate with one of its two readings never objecting."""
    def change(real):
        def blockers(side, disagree, which, *, adx):
            return real(side, disagree and silent != "disagreement", which,
                        adx=100.0 if silent == "adx" else adx)
        return blockers
    return _around(entry_model, "_confirmation_blockers", change)


def _direction(without):
    """The direction with one of its two halves always agreeing with the other."""
    def change(real):
        def direction(slope, fast, slow, components=None):
            if without == "slope":
                slope = fast - slow
            else:
                fast = slow + slope
            return real(slope, fast, slow, components=components)
        return direction
    return _around(engine_core, "direction_from_emas", change)


def _answer(owner, name, key, value):
    """The function's own answer with one field replaced."""
    def change(real):
        def answer(*args, **kwargs):
            out = real(*args, **kwargs)
            return dict(out, **{key: value(out)})
        return answer
    return _around(owner, name, change)


@contextlib.contextmanager
def _any_candle():
    """The forming candle kept, and none refused for not having closed."""
    real = data_fetcher.validate_ohlcv
    with patch.object(data_fetcher, "validate_ohlcv",
                      lambda df, timeframe=None, now=None: real(df, timeframe=timeframe)), \
            patch.object(data_fetcher.DataFetcher, "_split_forming", staticmethod(
                lambda df, timeframe, now: (df, df.iloc[:0]))), \
            patch.object(data_fetcher.DataFetcher, "_unconfirmed", staticmethod(
                lambda *a: None)):
        yield


# --- altered candles ----------------------------------------------------------

def _thin(df):
    df[["volume", "quote_volume"]] *= 5000.0 / df["quote_volume"].iloc[-1]


def _spike(df):
    df.loc[df.index[-10], ["volume", "quote_volume"]] *= 50.0


def _unbacked(df):
    entry2._wick(df, back=19, by=1.25)


def _impossible(df):
    df.loc[df.index[-10], "low"] = df["high"].iloc[-10] * 1.01


def _broken_open(df):
    df.loc[df.index[-9], "open"] = df["low"].iloc[-9]       # 2.2% under the close before it


def _node_in_the_way(df):
    """One candle, all of it between the close and Target 1, with thirty times its volume."""
    df.loc[df.index[-94], ["volume", "quote_volume"]] *= 30.0


def _calm(share):
    """Every price drawn toward the last close, `share` of its distance kept."""
    def alter(df):
        last = df["close"].iloc[-1]
        for column in ("open", "high", "low", "close"):
            df[column] = last * (df[column] / last) ** share
        df["quote_volume"] = df["volume"] * df["close"]
    return alter


# --- the two tables: with the part, then without it ---------------------------

NONE, WAIT, LONG, SHORT = "no decision", "WAIT", "CONSERVATIVE LONG", "CONSERVATIVE SHORT"
RISK, UNCONFIRMED = "NO-TRADE (RISK TOO HIGH)", "NO-TRADE (SIGNAL UNCONFIRMED)"
MACRO, CLOSE = "NO-TRADE (MACRO AGAINST)", "NO-TRADE (TARGET TOO CLOSE)"
THIN, DEGRADED = "NO-TRADE (THIN MARKET)", "NO-TRADE (DEGRADED INPUT)"
HVN = "NO-TRADE (HVN IN THE WAY)"
TRADE, AERO = "avaxusdt_4h_91b7385c1738e1d9", "aerousdt_4h_7c4b2c5f2667a550"
SOL = "solusdt_4h_697f1a32ef3b20f2"

RECORDED = (
    ("Closed candles only", TRADE, _any_candle, SHORT, THIN),
    ("EMA_50's slope", SOL, _direction("slope"), WAIT, MACRO),
    ("EMA_20 against EMA_50", SOL, _direction("order"), WAIT, CLOSE),
    ("Risk check", AERO, _around(RiskModel, "validate_risk_parameters", lambda real: lambda self, **k: (True, "OK", real(self, **k)[2])), RISK, HVN),
    ("ADX floor", "avaxusdt_4h_9ffd563a40a3a3d2", _confirmation("adx"), UNCONFIRMED, "SHORT"),
    ("Price/RSI disagreement", "dogeusdt_4h_9cdc4f0b4f26dd76", _confirmation("disagreement"), UNCONFIRMED, MACRO),
    ("Daily trend", "dogeusdt_4h_3b7ace0e89b46727", _around(entry_model, "_signal_refusals", lambda real: lambda *a, **k: real(*a, **dict(k, macro_bias="NEUTRAL"))), MACRO, LONG),
    ("Floor under Target 1", "xrpusdt_4h_5942b84a3687a467", _no_gate("_apply_target_floor_gate"), CLOSE, WAIT),
    ("Round-trip fee", "avaxusdt_4h_6f904d00e0f812bc", _set(risk_model, "ROUND_TRIP_FEE_PCT", 0.0), CLOSE, HVN),
    ("Trigger candle", "suiusdt_4h_ef826280fe6dcd35", _answer(entry_model, "read_trigger", "trigger", lambda out: True), WAIT, "SHORT"),
    ("Trigger volume", "suiusdt_4h_08d025c2f54f3acd", _answer(entry_model, "read_trigger", "trigger_volume_median", lambda out: 0.0), WAIT, SHORT),
    ("Entry quality, distance", TRADE, _answer(engine_core, "calculate_entry_quality", "score", lambda out: out["hvn_pts"]), SHORT, WAIT),
    ("Entry quality, HVN", TRADE, _answer(engine_core, "calculate_entry_quality", "score", lambda out: out["distance_pts"]), SHORT, WAIT),
    ("Tier line at 50", "suiusdt_4h_d5f0939c63f3bf66", _set(DecisionModel, "CONSERVATIVE_ENTRY_QUALITY_MIN", 0.0), WAIT, SHORT),
    ("Tier line at 70", TRADE, _set(DecisionModel, "UPPER_TIER_ENTRY_QUALITY_MIN", 50.0), SHORT, "SHORT"),
    ("Stop, 1.2 ATR", TRADE, _set(risk_model, "ATR_STOP_MULT", 1.0), SHORT, CLOSE),
    ("Stop factor, HIGH", TRADE, _set(risk_model, "VOL_MULT_HIGH", 1.0), SHORT, CLOSE),
    ("Stop factor, EXTREME", AERO, _set(risk_model, "VOL_MULT_EXTREME", 1.0), RISK, RISK),
    ("Targets 2 and 3", TRADE, lambda: patch.multiple(risk_model, TARGET2_MULT=1.0, TARGET3_MULT=1.0), SHORT, SHORT),
)
CHANGED = (
    ("Series checks", _impossible, _set(data_fetcher, "validate_ohlcv", lambda *a, **k: None), NONE, SHORT),
    ("Chain of candles", _broken_open, _set(data_fetcher.DataFetcher, "_broken_chain", staticmethod(lambda *a: None)), NONE, SHORT),
    ("Unbacked candle", _unbacked, _set(engine_core, "unbacked_candle", lambda df: None), DEGRADED, "SHORT"),
    ("Volume-spike guard", _spike, _set(indicators, "SPIKE_RATIO", 1e9), DEGRADED, SHORT),
    ("Degraded run takes no trade", _spike, _set(DecisionModel, "_apply_degradation", lambda self, missing, action, reasons: action), DEGRADED, SHORT),
    ("Stop under 0.2%", _calm(0.03), _set(risk_model, "MIN_STOP_DISTANCE_PCT", 0.0), RISK, CLOSE),
    ("Liquidity floor", _thin, _set(entry_model, "LIQUIDITY_FLOOR_USDC", 0.0), THIN, SHORT),
    ("HVN in the way", _node_in_the_way, _no_gate("_apply_hvn_gate"), HVN, SHORT),
    ("Stop factor, LOW", _calm(0.2), _set(risk_model, "VOL_MULT_LOW", 1.0), CLOSE, CLOSE),
)


# --- the comparison -----------------------------------------------------------

def _frames(run):
    """
    A recorded run's three series, under the names entry2._route reads. They
    were recorded before the liquidity floor was read from the USDC pair, so
    their own candles stand in for it, as _route says.
    """
    path = os.path.join(RUNS, f"{run}.json.gz")
    assert lineage.verify_archive(path) == {"struct": True, "macro": True, "btc": True}
    with gzip.open(path) as fh:
        stored = json.load(fh)["frames"]
    out = {}
    for name, series in (("struct", "TESTUSDT_4h"), ("macro", "TESTUSDT_1d"), ("btc", "BTCUSDT_4h")):
        df = lineage.rebuild_frame(stored[name]["canonical"])
        df.insert(0, "timestamp", df.index.astype("datetime64[ms]").astype("int64"))
        out[series] = df.reset_index(drop=True)
    return out


def _outcome(frames, without=contextlib.nullcontext):
    """The action, and the entry, stop and targets, of one whole run."""
    with patch.object(engine_core, "plot_engine_chart", lambda **k: None), without():
        decision = entry2._route(frames)
    if "error" in decision:
        return NONE, None
    risk = decision["risk"]
    return decision["exit"]["action"], (
        decision["exit"]["current_price"], risk["atr_stop"], tuple(risk["targets"]))


def _wrong(part, frames, whole, without, action, action_without):
    got = _outcome(frames, without)
    if (whole[0], got[0]) == (action, action_without) and whole != got:
        return []
    return [f"{part}: {whole} -> {got}"]


def test_each_part_taken_out_changes_a_recorded_run():
    wrong, whole = [], {}
    for part, run, *rest in RECORDED:
        frames = _frames(run)
        if run not in whole:
            whole[run] = _outcome(frames)
        wrong += _wrong(part, frames, whole[run], *rest)
    assert not wrong, wrong


def test_each_part_taken_out_changes_a_run_on_altered_candles():
    wrong = []
    for part, alter, *rest in CHANGED:
        frames = _frames(TRADE)
        alter(frames["TESTUSDT_4h"])
        wrong += _wrong(part, frames, _outcome(frames), *rest)
    assert not wrong, wrong


def test_the_structure_regime_refuses_neither_of_the_runs_its_gate_refused():
    """
    Two rows of the table above until 28 December 2026, when the structure gate
    was taken out of the engine: with it both runs were NO-TRADE (SIGNAL
    UNCONFIRMED). The first is a rally to the average in a falling market, which
    the regime reads as a rising one.
    """
    for run, side, regime, action in (
            ("suiusdt_4h_332d8ebf6e4c5602", "BEARISH", "BULLISH TREND", SHORT),
            ("linkusdt_4h_26414519f22c5248", "BULLISH", "NEUTRAL STRUCTURE", MACRO)):
        with patch.object(engine_core, "plot_engine_chart", lambda **k: None):
            decision = entry2._route(_frames(run))
        got = (decision["bias"]["raw"], decision["structure"]["regime"], decision["exit"]["action"])
        assert got == (side, regime, action), (run, got)


def test_the_4h_guard_taken_out_lets_a_daily_run_decide():
    with patch.object(SignalRouter, "route",
                      lambda self, symbol, timeframe: self.route_and_execute(symbol, "1d")):
        assert _outcome(_frames(TRADE))[0] == NONE
        assert _outcome(_frames(TRADE), _set(engine_core, "DECISION_TIMEFRAME", "1d"))[0] != NONE


def test_the_exchanges_mark_taken_out_lets_an_unmarked_candle_decide():
    frames = dict(_frames(TRADE), unmarked=("TESTUSDT",))
    assert _outcome(frames)[0] == NONE
    assert _outcome(frames, _set(data_fetcher.DataFetcher, "_unconfirmed",
                                 staticmethod(lambda *a: None)))[0] == SHORT


def test_what_the_list_says_cannot_change_an_outcome_cannot():
    """
    ATR from 0.01% to 20% of the price, both sides: lifting the 8% limit or the
    15% limit never changes whether the risk check and the floor pass, and what
    they pass is never in a regime AGGRESSIVE asks for. The fee stood beside the
    two limits until 27 December 2026; at 0.40% it decides for every Target 1
    from 3% to 3.4% away, and the table above has a run of it.
    """
    model, regimes, by_the_fee = RiskModel(), set(), []
    for step in range(1, 2001):
        atr = step / 100.0
        _, state = bias_engine.calculate_dynamic_regime(
            pd.DataFrame({"close": [100.0], "ATR": [atr]}))
        for side in ("LONG", "SHORT"):
            stop, t1, _, _ = model.calculate_stop_targets(
                current_price=100.0, atr_val=atr, side=side, volatility_state=state)

            def read():
                valid, _, regime = model.validate_risk_parameters(
                    current_price=100.0, atr_stop=stop, volatility_state=state)
                net = risk_model.t1_net_percent(side, 100.0, t1)
                return valid, valid and net >= risk_model.T1_NET_FLOOR_PCT, regime

            whole = read()
            for name in ("REGIME_EXTREME_STOP_PCT", "MAX_STOP_DISTANCE_PCT"):
                with patch.object(risk_model, name, 1e9):
                    assert read()[:2] == whole[:2], (name, atr, side)
            with patch.object(risk_model, "ROUND_TRIP_FEE_PCT", 0.0):
                if read()[:2] != whole[:2]:
                    by_the_fee.append(round(abs(t1 - 100.0), 4))
            if whole[1]:
                regimes.add(whole[2])
    assert regimes == {"HIGH VOLATILITY RISK"}
    assert 3.0 <= min(by_the_fee) and max(by_the_fee) < 3.4, by_the_fee


def test_two_lines_of_the_list_no_other_test_shows():
    """A malformed input waits; the low-volume node raises its Exit Watch flag."""
    assert DecisionModel().evaluate([], {}, {})["final_action"] == WAIT
    flags = build_exit_watch({}, {"hvn": 2.0, "lvn": 1.01}, {"raw": "BULLISH"}, 1.0, 1.0, 0.0, {})
    assert any("low-volume node ($1.0100)" in flag for flag in flags), flags


def test_the_list_says_what_this_file_shows():
    with open(LIST, encoding="utf-8") as fh:
        rows = {line.split("|")[1].strip(): line for line in fh if line.startswith("| ")}
    for part, run, _, action, without in RECORDED:
        opened = pd.Timestamp(_frames(run)["TESTUSDT_4h"]["timestamp"].iloc[-1], unit="ms")
        shown = f"{run.split('usdt')[0].upper()} {opened:%d %b %H:%M}"
        assert f"| {shown}: {action} → {without} |" in rows[part], part
    for part, _, _, action, without in CHANGED:
        assert f"| altered: {action} → {without} |" in rows[part], part
    # And no row for a part that is gone, as two were on 28 December 2026.
    shown = {part for part, *_ in RECORDED + CHANGED} | {"4h only", "The exchange's mark"}
    assert {part for part, row in rows.items() if "→" in row} - {"Part"} == shown
