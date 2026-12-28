"""
How often each part that decides changes an outcome, over the archived runs.

Written 24 December 2026 for "Decision, 24 December 2026 -- Item 16's list ..."
in PHASE7_DECISIONS.md, which files what it printed. Where this script and that
entry differ, the entry holds.

It decides again on every archive in the folder given (the engine's
logs/archive), with today's code: once whole, then once without each part named
in WITHOUT, and counts the runs in which the action, the entry, the stop or the
targets differ. An archive without quote_volume (from before the redesign's
stage 1 ran live) is skipped and counted. One without the USDC pair's candles
(from before 27 December 2026) has its own candles read for the liquidity floor.

To do that some 25,000 times it takes shortcuts: the indicators and the
structure of a frame are computed once and reused, the candles go in as a pinned
series, and nothing is hashed, archived, logged or drawn. The demonstration Item
16 asks for is tests/test_each_deciding_part_changes_an_outcome.py, which runs
the engine whole, once a part. This is only the count, and has no test.

    python docs/build/measure_parts.py <archives> <results.jsonl> [shard shards seconds]
    python docs/build/measure_parts.py --report <results.jsonl> ...

A second start goes on where the first stopped. Needs pandas_ta. Writes the
results file and nothing else.
"""

import collections
import contextlib
import glob
import gzip
import io
import json
import logging
import os
import sys
import tempfile
import time
from unittest.mock import patch

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO)

from core import config, engine_core, lineage
from data import data_fetcher as fetcher
from models import bias_engine, entry_model, risk_model, signal_router
from models.decision_model import DecisionModel
from models.risk_model import RiskModel
from structure.structure import StructureEngine

FRAMES, MEMO = {}, {}
OUTCOME = ("error", "action", "stop", "targets", "entry")


def _set(owner, name, value):
    return lambda: patch.object(owner, name, value)


def _around(owner, name, change):
    return _set(owner, name, change(getattr(owner, name)))


def _confirmation(silent):
    def change(real):
        def blockers(side, structure, disagree, which, *, adx):
            if silent == "structure":
                structure = "BULLISH TREND" if side == "LONG" else "BEARISH TREND"
            return real(side, structure, disagree and silent != "disagreement", which,
                        adx=100.0 if silent == "adx" else adx)
        return blockers
    return _around(entry_model, "_confirmation_blockers", change)


def _direction(without):
    def change(real):
        def direction(slope, fast, slow, components=None):
            if bias_engine._finite_or_none(slope) is not None:
                if without == "slope":
                    slope = fast - slow
                else:
                    fast = slow + slope
            return real(slope, fast, slow, components=components)
        return direction
    return _around(engine_core, "direction_from_emas", change)


def _answer(owner, name, key, value):
    def change(real):
        def answer(*args, **kwargs):
            out = real(*args, **kwargs)
            return dict(out, **{key: value(out)})
        return answer
    return _around(owner, name, change)


def _regime_without_volatility(self, state, stop_pct):
    if stop_pct > risk_model.REGIME_EXTREME_STOP_PCT:
        return "EXTREME RISK"
    return "HIGH VOLATILITY RISK"


def _quality_never_inside(real):
    return lambda self, action, entry, risk, reasons: real(
        self, action, dict(entry, close_inside_band=False), risk, reasons)


def _measured(real, key):
    """`real` once for each frame; every caller gets its own copy."""
    def once(df, *args, **kwargs):
        where = (key, len(df), str(df.index[-1]), float(df["close"].iloc[-1]))
        if where not in MEMO:
            MEMO[where] = real(df, *args, **kwargs)
        if key == "indicators":
            frame, failures = MEMO[where]
            return frame.copy(), list(failures)
        out = dict(MEMO[where], df=MEMO[where]["df"].copy())
        out["degraded_inputs"], out["unread"] = list(out["degraded_inputs"]), list(out["unread"])
        return out
    return once


ONCE_INDICATORS = _measured(engine_core.add_technical_indicators, "indicators")
ONCE_STRUCTURE = _measured(engine_core.calculate_structure, "structure")


def _no_spike(df, *args, **kwargs):
    frame, failures = ONCE_INDICATORS(df, *args, **kwargs)
    return frame, [f for f in failures if f.indicator != "volume"]


def _no_dead_band(df, *args, **kwargs):
    out = ONCE_STRUCTURE(df, *args, **kwargs)
    with patch.object(StructureEngine, "REGIME_DEAD_BAND", 0.0):
        out["regime"] = StructureEngine()._detect_regime(out["df"])
    out["df"]["STRUCTURE"] = out["regime"]
    return out


def _gate(name):
    return _set(DecisionModel, name, lambda self, action, *rest: action)


WITHOUT = {
    "EMA_50's slope": _direction("slope"),
    "EMA_20 against EMA_50": _direction("order"),
    "Risk check": _around(RiskModel, "validate_risk_parameters",
                          lambda real: lambda self, **k: (True, "OK", real(self, **k)[2])),
    "its EXTREME volatility alone": _set(RiskModel, "classify_risk_regime", _regime_without_volatility),
    "its 8% limit alone": _set(risk_model, "REGIME_EXTREME_STOP_PCT", 1e9),
    "its 15% limit alone": _set(risk_model, "MAX_STOP_DISTANCE_PCT", 1e9),
    "Stop under 0.2%": _set(risk_model, "MIN_STOP_DISTANCE_PCT", 0.0),
    "4h structure": _confirmation("structure"),
    "Structure's dead band": _set(engine_core, "calculate_structure", _no_dead_band),
    "ADX floor": _confirmation("adx"),
    "Price/RSI disagreement": _confirmation("disagreement"),
    "Daily trend": _around(entry_model, "_signal_refusals",
                           lambda real: lambda *a, **k: real(*a, **dict(k, macro_bias="NEUTRAL"))),
    "Liquidity floor": _set(entry_model, "LIQUIDITY_FLOOR_USDC", 0.0),
    "Floor under Target 1": _gate("_apply_target_floor_gate"),
    "its fee alone": _set(risk_model, "ROUND_TRIP_FEE_PCT", 0.0),
    "HVN in the way": _gate("_apply_hvn_gate"),
    "Trigger candle": _answer(entry_model, "read_trigger", "trigger",
                              lambda out: out["trigger"] is not None or None),
    "Trigger volume": _answer(entry_model, "read_trigger", "trigger_volume_median", lambda out: 0.0),
    "Entry quality, distance": _answer(engine_core, "calculate_entry_quality", "score",
                                       lambda out: out["hvn_pts"]),
    "Entry quality, HVN": _answer(engine_core, "calculate_entry_quality", "score",
                                  lambda out: out["distance_pts"]),
    "Tier line at 50": _set(DecisionModel, "CONSERVATIVE_ENTRY_QUALITY_MIN", 0.0),
    "Tier line at 70": _set(DecisionModel, "UPPER_TIER_ENTRY_QUALITY_MIN", 50.0),
    "AGGRESSIVE": _around(DecisionModel, "_apply_quality_gate", _quality_never_inside),
    "PLAN CONTRADICTS ACTION": _gate("_refuse_incoherent_plan"),
    "Degraded run takes no trade": _set(DecisionModel, "_apply_degradation",
                                        lambda self, missing, action, reasons: action),
    "Volume-spike guard": _set(engine_core, "add_technical_indicators", _no_spike),
    "Unbacked candle": _set(engine_core, "unbacked_candle", lambda df: None),
    "Stop factor, LOW": _set(risk_model, "VOL_MULT_LOW", 1.0),
    "Stop factor, HIGH": _set(risk_model, "VOL_MULT_HIGH", 1.0),
    "Stop factor, EXTREME": _set(risk_model, "VOL_MULT_EXTREME", 1.0),
}


def _load(self, directory, symbol, timeframe, limit):
    if symbol.upper() == "BTCUSDT" and FRAMES["symbol"] != "BTCUSDT":
        name = "btc"
    elif symbol.upper().endswith(engine_core.FLOOR_QUOTE) and FRAMES.get("floor") is not None:
        name = "floor"
    else:
        name = "macro" if timeframe == config.MACRO_TIMEFRAME else "struct"
    if FRAMES[name] is None:
        return {"error": f"the archive holds no {name} frame"}
    out = FRAMES[name].copy()
    out.attrs["candles"] = dict(fetcher.PINNED_CANDLES)
    return out


def _record(router):
    """The whole decision, as the engine records it."""
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return router.route_and_execute(FRAMES["symbol"], "4h")


def _decide(router):
    return _outcome(_record(router))


def _outcome(d):
    if "error" in d:
        return {"error": str(d["error"])[:160]}
    return {"action": d["exit"]["action"], "stop": d["risk"]["atr_stop"],
            "targets": [float(t) for t in d["risk"]["targets"]],
            "entry": [d["exit"]["current_price"], d["entry"]["zone_lower"], d["entry"]["zone_upper"]],
            "volatility": d["bias"]["volatility"]}


def measure(archives, results, shard=0, shards=1, seconds=1e9):
    started, done, new = time.time(), set(), 0
    if os.path.exists(results):
        with open(results, encoding="utf-8") as fh:
            done = {json.loads(line)["file"] for line in fh}
    paths = sorted(glob.glob(os.path.join(archives, "*_4h_*.json.gz")))[shard::shards]
    router = signal_router.SignalRouter()
    with open(results, "a", encoding="utf-8") as out:
        for path in paths:
            name = os.path.basename(path)
            if name in done:
                continue
            if time.time() - started > seconds:
                break
            stored = lineage.read_archive(path)
            FRAMES.clear()
            MEMO.clear()
            FRAMES["symbol"] = name.split("_4h_")[0].upper()
            for key in ("struct", "macro", "btc", "floor"):
                frame = stored["frames"].get(key)
                FRAMES[key] = lineage.rebuild_frame(frame["canonical"]) if frame else None
            row = {"file": name}
            if FRAMES["struct"] is not None and "quote_volume" in FRAMES["struct"].columns:
                row["candle"] = str(FRAMES["struct"].index[-1])
                row["whole"] = whole = _decide(router)
                row["without"] = {}
                for part, taken_out in WITHOUT.items():
                    with taken_out():
                        got = _decide(router)
                    if [got.get(k) for k in OUTCOME] != [whole.get(k) for k in OUTCOME]:
                        row["without"][part] = got.get("action", got.get("error"))
            out.write(json.dumps(row) + "\n")
            out.flush()
            new += 1
    print(f"{new} archives read, {len(paths) - len(done) - new} left")


def report(paths):
    rows = []
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            rows += [json.loads(line) for line in fh]
    runs = [r for r in rows if "action" in r.get("whole", {})]
    print(f"{len(rows)} archives, {len(runs)} decided on, candles of "
          f"{min(r['candle'] for r in runs)} to {max(r['candle'] for r in runs)}")
    print(dict(collections.Counter(r["whole"]["action"] for r in runs).most_common()))

    def trades(action):
        return action.split()[0] in ("LONG", "SHORT", "CONSERVATIVE", "AGGRESSIVE")

    print(f"{'without':30} differs  action differs  trade more  trade less")
    for part in WITHOUT:
        hit = [(r["whole"]["action"], r["without"][part]) for r in runs if part in r["without"]]
        moved = [(a, b) for a, b in hit if a != b]
        print(f"{part:30} {len(hit):7} {len(moved):15}"
              f" {sum(trades(b) and not trades(a) for a, b in moved):11}"
              f" {sum(trades(a) and not trades(b) for a, b in moved):11}")


def main(argv):
    if argv and argv[0] == "--report":
        return report(argv[1:])
    logging.disable(logging.CRITICAL)
    with tempfile.TemporaryDirectory(prefix="phase7_parts_") as folder, \
            patch.object(config, "LOG_DIR", folder), \
            patch.object(fetcher.DataFetcher, "_pinned_dir", folder), \
            patch.object(fetcher.DataFetcher, "_load_pinned", _load), \
            patch.object(engine_core, "add_technical_indicators", ONCE_INDICATORS), \
            patch.object(engine_core, "calculate_structure", ONCE_STRUCTURE), \
            patch.object(engine_core, "plot_engine_chart", lambda **k: None), \
            patch.object(lineage, "frame_hash", lambda df: "not taken"), \
            patch.object(lineage, "write_archive", lambda *a, **k: None), \
            patch.object(engine_core.code_fingerprint, "code_fingerprint",
                         lambda *a, **k: {"format": 1, "code_hash": None, "files": {}}), \
            patch.object(signal_router.decision_log, "write", lambda *a, **k: None), \
            patch.object(signal_router.decision_log, "write_failure", lambda *a, **k: None):
        return measure(argv[0], argv[1], *map(int, argv[2:4]), *map(float, argv[4:5]))


if __name__ == "__main__":
    main(sys.argv[1:])
