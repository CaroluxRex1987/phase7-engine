"""
Golden-path regression test.

Runs the engine end to end against pinned data and compares the decision object
to a stored snapshot. Any change that alters what the engine decides fails this
test and prints the exact fields that moved.

This is the test that makes the remaining fixes safe to attempt. Without it, a
change to bias weighting, the confidence formula or the risk model can silently
alter every decision the engine makes and nothing notices.

Constitution: Tier 3, item 4 (regression tests) and item 5 (fixed evaluation
datasets).

    Re-baseline:  set PHASE7_UPDATE_SNAPSHOT=1
                  python run_tests.py golden
                  (writes the baseline; commit it, and say why in the message)
    Normally:     python run_tests.py golden

Revision history for this file, because it matters:

    v1  Written blind — pandas_ta could not be installed in the authoring
        environment, so it had never run. Marked unverified.
    v2  First real run, 2026-08-28, on Viktor's machine. The test was wrong: it
        called Phase7Engine.run() directly, bypassing SignalRouter and therefore
        DecisionModel. Fixed to route the way main.py does, and to give BTC a
        distinct price series instead of correlating the asset with itself.
    v3  Sequence item 7, 2026-08-30. Three changes, below.


V3, AND WHY EACH PART OF IT
===========================

1. IT NO LONGER MONKEYPATCHES THE CLASS

   v2 did `DataFetcher.get_tf = pinned` — replacing a method on the shared class
   for the duration of the test. That is the same disease sequence item 6 spent
   a commit removing: reaching into something you do not own and changing it for
   everyone. It was guarded by try/finally, so it was contained, but it was also
   the last instance of the pattern in the suite.

   More to the point, it tested the wrong thing. The engine's real data path is
   DataFetcher.set_pinned_source() -> get_tf() -> _load_pinned(), built at
   sequence item 3. A test that replaces get_tf entirely never exercises any of
   it — so the baseline was pinned against a code path production does not use.

   v3 writes three CSVs to a temporary directory and points the real pinned
   source at it. Everything below that is the production path.

2. IT CONTROLS THE C3 STATE FILE

   engine_core persists {supertrend_direction, detailed_bias} (since the
   redesign's stage 2, 14 November 2026: {supertrend_direction, raw_bias}) to
   Logs/phase7_state_{symbol}_{timeframe}.json after every run, and the next run
   compares against it to produce two of the Exit Watch flags. exit_watch is IN
   the decision object, so the snapshot was a function of run history as well as
   of input.

   In practice it had been stable, for a reason that is luck rather than design:
   both "no state file" and "state file agrees with this run" produce no flags.
   Only a disagreement produces one, and on fixed data nothing disagreed.

   That luck is exactly the shape that breaks on a fresh clone, in CI, or the
   first time someone runs the engine on TESTUSDT by hand. It was visible in the
   29 August smoke output as

       Bias state changed from NEUTRAL to BULLISH CONFIRMED since the last run

   appearing in one run of the suite and not the next.

   v3 deletes the state file before every run, so exit_watch is a function of
   the input alone. GLM's own note on this item asked for exactly this.

3. THE UNREACHABLE-FETCH GUARD PATCHES THE INSTANCE

   From the plan, verbatim: "the data_fetcher singleton binds base_url at import
   — patch the instance, not just config." engine_core imports the module-scope
   singleton, so setting config does nothing to the object doing the fetching.

   Belt and braces: the pinned source already refuses to fall back to the live
   API on a missing series. This makes an unpinned fetch fail at the socket
   rather than at the market.


WHAT THIS BASELINE MUST NOT DO
------------------------------
Two tests in this file used to be EXPECTED TO FAIL: the hardcoded "AERO" string
and the doubled "relationship relationship", both scheduled for sequence item
12 as of v3. Sequence item 12 landed before the item 16 audit began and fixed
both — verified 1 September 2026 by checking that both now pass on this
baseline rather than assuming the label was still accurate. They stay in this
file as regression guards, not as a record of an open defect: the snapshot
records the engine's current output, defects included — that is what a
baseline is — but a defect this specific gets its own assertion so "the
snapshot matches" can never be mistaken for "the output is correct", whether
that assertion is failing (a live defect) or passing (a fixed one still worth
watching).

N5, 9 October 2026: the doubled-word guard is gone, with the BTC sentence it
guarded (Viktor's ruling of 5 October, point 7: the BTC-adjusted confidence is
removed). The "AERO" guard stays.

A baseline captured while something is quietly broken pins the broken behaviour
as the reference. That happened for real on 30 August: the chart renderer's NaN
repair had been raising and being swallowed for as long as anyone can tell, and
a baseline taken the day before would now be the standard.
"""

import atexit
import contextlib
import json
import os
import pytest
import shutil
import tempfile

from conftest import fixture, REPO_ROOT, write_floor_series

SNAPSHOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "fixtures", "golden_decision.json")

# THE SECOND PINNED DECISION (the redesign's stage 4, 15 November 2026; the
# draft's section 10.1). The first fixture became a WAIT at gate 8 in stage
# 3 and its entry quality is 0 in stage 4, so the snapshot above no longer
# covers a trade's plan -- the stop, the three targets, the R:R, the order
# the panel prints. It stays as the case where the gates REFUSE, and a
# second base series whose last candle passes every gate is pinned beside
# it, with a snapshot of its own. The seed, the search and how thin the
# trade is are recorded in docs/build/make_pinned.py, which writes the file.
# 20 December 2026: the first fixture is refused one gate earlier now, by
# entry 9's floor under Target 1 (its Target 1 nets 1.18% after the fee of
# 0.40%). The second series is seed 5042's since 27 December: the floor
# refused seed 32's, and at the new fee seed 296's.
BASE_4H = "ohlcv_clean_4h.csv"
TRADE_4H = "ohlcv_trade_4h.csv"
TRADE_SNAPSHOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "fixtures", "golden_trade_decision.json")

# TESTUSDT, not AEROUSDT, on purpose: it is what makes
# test_explanation_does_not_name_a_hardcoded_symbol meaningful. Running the
# golden path on AERO would let the hardcoded string pass unnoticed.
SYMBOL = "TESTUSDT"
TIMEFRAME = "4h"
MACRO_TIMEFRAME = "1d"

# A port nothing listens on. Any fetch that escapes the pinned source dies here
# instead of reaching a live exchange and making the run irreproducible.
UNREACHABLE = "http://127.0.0.1:1"

# Fields excluded from comparison because they legitimately differ between runs
# on identical input. Anything not listed here is expected to be stable.
#
# KIMI FINDING 3, 6 September 2026: code_hash is a SHA-256 over the parse tree
# of every source file, so it moves on every commit that changes any of them --
# including the commit that adds it. Pinning it would fail this test on every
# future commit and make re-baselining routine, and re-baselining is the step
# where a real change to a decision gets waved through. It is excluded here for
# the same reason chart_path is: it is not a decision, and this file's subject
# is what the engine decided.
#
# The value is not untested. tests/test_code_fingerprint.py asserts it is
# present, well-formed, stable across two runs on identical code, and that it
# moves when a constant changes.
VOLATILE = {"chart_path", "timestamp", "generated_at", "code_hash"}


def _engine_available():
    try:
        import pandas_ta  # noqa: F401
        return True
    except Exception:
        return False


def _strip(obj):
    if isinstance(obj, dict):
        return {k: _strip(v) for k, v in obj.items() if k not in VOLATILE}
    if isinstance(obj, (list, tuple)):
        return [_strip(v) for v in obj]
    if isinstance(obj, float):
        return round(obj, 8)
    return obj


# ============================================================
# The pinned set
# ============================================================

def _write_pinned_set(directory, base_name=BASE_4H):
    """
    Derive four series from one committed base fixture and write them where
    the real pinned loader will find them.

    `base_name` is the fixture to derive from: BASE_4H, whose decision candle
    the gates refuse, or TRADE_4H, whose decision candle passes every one of
    them (stage 4 of the redesign, 15 November 2026). The derivations below
    are the same for both, so the two runs differ only by their base series
    -- which is what makes the second decision a second reading of the same
    production path and not a second path.

    Derived rather than committed so there is a single source of truth: change
    ohlcv_clean_4h.csv and all four move together. The derivations are pure
    functions of it, so the set is byte-identical on every machine.

    TESTUSDT_4h   the fixture, with quote_volume added — the series under
                  analysis. Until stage 1 of the redesign (14 November 2026)
                  it was the fixture verbatim. quote_volume is volume x close,
                  to four decimals: docs/build/make_pinned.py's rule for the
                  committed pinned set, so this series is byte for byte that
                  set's AEROUSDT_4h.csv in pandas' writing of it. The macro
                  and BTC series below do not carry the column.
    TESTUSDT_1d   a real daily aggregate of it, for the macro-confluence read
    BTCUSDT_4h    a distinct but plausible series, for BTC context
    TESTUSDC_4h   the last forty candles of the fixture with a quarter of the
                  volume, whose turnover the liquidity floor reads
                  (conftest.write_floor_series; 27 December 2026)
    """
    import pandas as pd

    base = pd.read_csv(fixture(base_name))
    struct = base.copy()
    struct["quote_volume"] = [round(float(v) * float(c), 4)
                              for v, c in zip(base["volume"], base["close"])]
    struct.to_csv(os.path.join(directory, f"{SYMBOL}_{TIMEFRAME}.csv"), index=False)
    write_floor_series(directory, SYMBOL)

    # --- macro: six 4h candles make one day ---
    #
    # v2 returned the SAME 450-row 4h series for the macro timeframe, because
    # its monkeypatch ignored the timeframe argument entirely. So the macro
    # confluence check compared the asset against a 50-period EMA of itself on
    # the wrong timeframe and called the answer a daily trend.
    groups = base.index // 6
    daily = base.groupby(groups).agg(
        timestamp=("timestamp", "first"),
        open=("open", "first"),
        high=("high", "max"),
        low=("low", "min"),
        close=("close", "last"),
        volume=("volume", "sum"),
    ).reset_index(drop=True)
    daily.to_csv(os.path.join(directory, f"{SYMBOL}_{MACRO_TIMEFRAME}.csv"), index=False)

    # --- BTC: same shape, different path ---
    #
    # Reversing the row order gives a genuinely different price path while
    # keeping every candle internally consistent (high >= low still holds,
    # because whole rows move together). Returning the same frame for every
    # symbol would correlate the asset with itself and report beta 1.00x and
    # correlation +1.00, which says nothing about the engine.
    btc = base.copy()
    for col in ("open", "high", "low", "close"):
        btc[col] = btc[col].to_numpy()[::-1] * 137_000.0
    btc["volume"] = btc["volume"].to_numpy()[::-1] * 3.0
    btc.to_csv(os.path.join(directory, f"BTCUSDT_{TIMEFRAME}.csv"), index=False)


# ============================================================
# The C3 state file
# ============================================================

# The golden runs need a log directory spelled RELATIVELY, because the
# snapshot pins the paths the engine records -- `logs/pinned/archive/...` and
# `logs/pinned/phase7_decision_log_testusdt.jsonl` since B6 (6 October 2026),
# `logs/archive/...` and `logs/phase7_decision_log_testusdt.jsonl` before it
# -- and an absolute path would put
# a machine-specific string into a file that must be identical everywhere.
# That spelling is the subject of its own test in test_lineage.py, and it is
# not something to give up.
#
# Until 6 September 2026 the relative path was resolved against the repository
# root, so the golden runs wrote their decision records, archives, charts and
# state file into the engine's REAL logs/. This gives them a working directory
# of their own instead: same relative spelling, same recorded strings, nothing
# written where the engine keeps its record.
GOLDEN_ROOT = tempfile.mkdtemp(prefix="phase7_golden_root_")
atexit.register(shutil.rmtree, GOLDEN_ROOT, True)

GOLDEN_LOG_DIR = "logs/"
GOLDEN_CHART_DIR = "logs/charts/"


@contextlib.contextmanager
def _golden_workspace():
    """
    Run with GOLDEN_ROOT as the working directory and the engine's relative
    log spellings in force. Restores both, whatever happens.
    """
    from core import config

    original_cwd = os.getcwd()
    original_log, original_chart = config.LOG_DIR, config.CHART_DIR
    try:
        os.chdir(GOLDEN_ROOT)
        config.LOG_DIR = GOLDEN_LOG_DIR
        config.CHART_DIR = GOLDEN_CHART_DIR
        yield
    finally:
        os.chdir(original_cwd)
        config.LOG_DIR, config.CHART_DIR = original_log, original_chart


def _state_path(symbol=SYMBOL, timeframe=TIMEFRAME):
    # Resolved against GOLDEN_ROOT rather than REPO_ROOT so seeding and
    # clearing the C3 state reach the same file the runs above write, and no
    # file the engine owns.
    #
    # B6, 6 October 2026: the golden runs are pinned, so their state is in
    # the log directory's pinned/ subdirectory -- found by the engine's own
    # function rather than spelled here, so the file seeded and cleared is
    # the file the engine reads. Spelled "logs" here before B6, which is now
    # where a LIVE run keeps its state.
    from core import decision_log
    return os.path.join(GOLDEN_ROOT, decision_log.records_dir(GOLDEN_LOG_DIR, False),
                        f"phase7_state_{symbol}_{timeframe}.json")


def _clear_state():
    """No prior run. Both flip flags are skipped, deterministically."""
    try:
        os.remove(_state_path())
    except FileNotFoundError:
        pass
    except OSError:
        pass


def _seed_state(**values):
    """A known prior run, for the tests that exercise the flip flags."""
    path = _state_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(values, f)


def _run(seed=None, base_name=BASE_4H):
    """
    One engine run through the production path, on pinned data, with the
    network unreachable and the C3 state under the test's control.

    seed=None deletes the state file (no prior run). A dict seeds it.
    `base_name` picks which committed base series the three are derived
    from (stage 4 of the redesign).
    """
    from data.data_fetcher import DataFetcher, data_fetcher
    from models.signal_router import SignalRouter

    if seed is None:
        _clear_state()
    else:
        _seed_state(**seed)

    tmp = tempfile.mkdtemp(prefix="phase7_golden_")
    original_url = data_fetcher.base_url
    try:
        _write_pinned_set(tmp, base_name)
        data_fetcher.base_url = UNREACHABLE
        DataFetcher.set_pinned_source(tmp)
        with _golden_workspace():
            return SignalRouter().route(symbol=SYMBOL, timeframe=TIMEFRAME)
    finally:
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original_url
        shutil.rmtree(tmp, ignore_errors=True)


# ============================================================
# The baseline
# ============================================================

def test_decision_object_matches_snapshot():
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    raw = _run()
    assert "error" not in raw, (
        f"the engine reported an error on pinned data: {raw.get('error')}\n"
        "A baseline cannot be captured from a failed run."
    )
    decision = _strip(raw)

    if os.environ.get("PHASE7_UPDATE_SNAPSHOT"):
        os.makedirs(os.path.dirname(SNAPSHOT), exist_ok=True)
        with open(SNAPSHOT, "w") as f:
            json.dump(decision, f, indent=2, sort_keys=True, default=str)
        print(f"snapshot written: {SNAPSHOT}")
        return

    assert os.path.exists(SNAPSHOT), (
        "no baseline snapshot exists yet. Create one with:\n"
        "    set PHASE7_UPDATE_SNAPSHOT=1\n"
        "    python run_tests.py golden\n"
        "then commit tests/fixtures/golden_decision.json"
    )

    with open(SNAPSHOT) as f:
        expected = json.load(f)

    actual = json.loads(json.dumps(decision, sort_keys=True, default=str))

    if actual != expected:
        diffs = []
        for key in sorted(set(expected) | set(actual)):
            a, b = expected.get(key, "<missing>"), actual.get(key, "<missing>")
            if a != b:
                diffs.append(f"  {key}:\n    was: {a}\n    now: {b}")
        raise AssertionError(
            "the engine's decision changed on identical input:\n"
            + "\n".join(diffs)
            + "\n\nIf the change was intended, re-baseline with "
              "PHASE7_UPDATE_SNAPSHOT=1 and say so in the commit message."
        )


def test_the_trade_decision_matches_its_snapshot():
    """
    THE SECOND PINNED DECISION (the redesign's stage 4, 15 November 2026;
    the draft's section 10.1). The same baseline comparison as above, on the
    base series whose decision candle passes every gate -- so the golden
    snapshot still pins a trade's plan now that the first fixture is a WAIT
    at gate 8 (refused by entry 9's floor since 20 December 2026, one gate
    earlier).

    Both are needed and neither replaces the other. The first pins what the
    engine does when the gates REFUSE: the labels, the sentences, the fields
    a refused run still records. This one pins what it does when they pass:
    the tier, the stop, the three targets, the R:R, the order the panel
    prints, and the trigger and quality figures a trade carries.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    raw = _run(base_name=TRADE_4H)
    assert "error" not in raw, (
        f"the engine reported an error on the trade fixture: {raw.get('error')}\n"
        "A baseline cannot be captured from a failed run."
    )
    decision = _strip(raw)

    if os.environ.get("PHASE7_UPDATE_SNAPSHOT"):
        os.makedirs(os.path.dirname(TRADE_SNAPSHOT), exist_ok=True)
        with open(TRADE_SNAPSHOT, "w") as f:
            json.dump(decision, f, indent=2, sort_keys=True, default=str)
        print(f"snapshot written: {TRADE_SNAPSHOT}")
        return

    assert os.path.exists(TRADE_SNAPSHOT), (
        "no baseline snapshot exists yet for the trade fixture. Create one with:\n"
        "    set PHASE7_UPDATE_SNAPSHOT=1\n"
        "    python run_tests.py golden\n"
        "then commit tests/fixtures/golden_trade_decision.json"
    )

    with open(TRADE_SNAPSHOT) as f:
        expected = json.load(f)

    actual = json.loads(json.dumps(decision, sort_keys=True, default=str))

    if actual != expected:
        diffs = []
        for key in sorted(set(expected) | set(actual)):
            a, b = expected.get(key, "<missing>"), actual.get(key, "<missing>")
            if a != b:
                diffs.append(f"  {key}:\n    was: {a}\n    now: {b}")
        raise AssertionError(
            "the engine's decision changed on identical input:\n"
            + "\n".join(diffs)
            + "\n\nIf the change was intended, re-baseline with "
              "PHASE7_UPDATE_SNAPSHOT=1 and say so in the commit message."
        )


def test_the_second_pinned_decision_actually_reaches_a_trade():
    """
    The whole point of the second fixture, asserted against the engine
    rather than against its own snapshot.

    A snapshot records whatever the engine does, defects included -- that is
    what a baseline is. So "the snapshot matches" cannot be read as "this
    fixture still covers a trade": a change that turned the trade into a
    WAIT and was then re-baselined would leave this file silent about the
    coverage it exists to give. The reading of 11 November found 68 of 76
    otherwise-passing records blocked by the trigger alone, so a fixture
    that reaches a trade at all is not easy to come by and its loss is
    exactly what has to be noticed.

    Asserted: a side, every gate passed, a plan on the correct side of the
    close, and the tier the lines give.

    20 DECEMBER 2026, the patch that carries entries 9, 71, 72, 25 and 4:
    seed 32 was a LONG and entry 9's floor refuses it, so the seed was
    searched again (docs/build/make_pinned.py). Seed 296 is a CONSERVATIVE
    LONG: its entry quality is 51.95, between the lines of 50 and 70. The
    two gates the patch adds are asserted passed with the others.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    raw = _run(base_name=TRADE_4H)
    assert "error" not in raw, raw.get("error")

    entry, risk = raw["entry"], raw["risk"]
    assert raw["exit"]["action"] == "CONSERVATIVE LONG", (
        f"the second pinned decision is no longer a CONSERVATIVE LONG: "
        f"{raw['exit']['action']}. The seed has to be searched again "
        f"(docs/build/make_pinned.py), not re-baselined."
    )
    assert raw["bias"]["raw"] == "BULLISH"
    assert raw["degradation"]["degraded"] is False
    assert risk["risk_valid"] is True
    assert entry["long_signal"] is True, entry["long_signal_blockers"]
    assert entry["long_signal_refusal"] is None
    assert entry["floor_turnover"] > entry["liquidity_floor"]
    assert entry["trigger"] is True
    assert entry["trigger_volume"] > entry["trigger_volume_median"]

    # Entries 9 and 4: the floor under Target 1 and the HVN in the way.
    assert risk["t1_net_pct"] >= risk["t1_net_floor_pct"], risk["t1_net_pct"]
    assert entry["hvn_before_t1"] is False

    from models.decision_model import DecisionModel
    # CONSERVATIVE: at or over the line of 50 and under the line of 70.
    # Seed 32's assertion here was the upper tier's line, with the band
    # outside the close making it LONG and not AGGRESSIVE.
    assert entry["score"] >= DecisionModel.CONSERVATIVE_ENTRY_QUALITY_MIN, (
        f"entry quality {entry['score']} is under the CONSERVATIVE line; "
        f"the tier this fixture pins would change")
    assert entry["score"] < DecisionModel.UPPER_TIER_ENTRY_QUALITY_MIN, (
        f"entry quality {entry['score']} is at or over the upper tiers' "
        f"line; the tier this fixture pins would change")

    # The plan is a long's, measured from the decision close (finding 4).
    close = raw["exit"]["current_price"]
    assert risk["atr_stop"] < close
    assert all(t > close for t in risk["targets"])


def test_the_snapshot_covers_every_top_level_field():
    """
    A baseline is only as good as its coverage.

    If a future change drops a whole section from the decision object, the
    comparison above catches it — but only while the snapshot still contains
    that section. Re-baselining after an accidental deletion would bake the
    deletion in and this file would go quiet about it.

    So the expected shape is asserted independently of the stored file.

    PART 4'S TEST SHAPES, 15 October 2026 (round 8's Part 4, shape 5; Viktor's
    ruling of 15 October, by agreeing to Claude's suggestions). With no
    baseline this printed "SKIP: no baseline yet" and returned: a pass, not a
    skip. Deleting the golden fixture turned this test green while
    test_decision_object_matches_snapshot, above, failed. A missing baseline
    now fails here too: the fixture is a committed file, so its absence is a
    broken checkout, not a missing tool. The pandas_ta skip went with it --
    this test reads the stored file and never runs the engine -- so it now
    runs without pandas_ta as well.
    """
    assert os.path.exists(SNAPSHOT), (
        "no baseline snapshot exists, so its coverage cannot be checked.\n"
        "tests/fixtures/golden_decision.json is committed: restore it from "
        "git. If a new baseline is intended, create one with:\n"
        "    set PHASE7_UPDATE_SNAPSHOT=1\n"
        "    python run_tests.py golden\n"
        "then commit tests/fixtures/golden_decision.json"
    )

    with open(SNAPSHOT) as f:
        stored = json.load(f)

    required = {
        "symbol", "timeframe", "macro_bias",
        "bias", "trend", "structure", "entry", "risk",
        "exit", "exit_watch", "btc_context", "explanation",
    }
    missing = sorted(required - set(stored))

    assert not missing, (
        "the stored baseline is missing decision-object sections: "
        + ", ".join(missing) +
        "\nEither the engine stopped producing them and the snapshot was "
        "re-baselined without anyone noticing, or this list is out of date. "
        "Check which before updating either."
    )


def _run_without(filename):
    """A run whose pinned set is missing one file. Used to prove it was read."""
    from data.data_fetcher import DataFetcher, data_fetcher
    from models.signal_router import SignalRouter

    _clear_state()
    tmp = tempfile.mkdtemp(prefix="phase7_golden_")
    original_url = data_fetcher.base_url
    try:
        _write_pinned_set(tmp)
        os.remove(os.path.join(tmp, filename))
        data_fetcher.base_url = UNREACHABLE
        DataFetcher.set_pinned_source(tmp)
        with _golden_workspace():
            return SignalRouter().route(symbol=SYMBOL, timeframe=TIMEFRAME)
    finally:
        DataFetcher.clear_pinned_source()
        data_fetcher.base_url = original_url
        shutil.rmtree(tmp, ignore_errors=True)


def test_the_macro_series_is_actually_read():
    """
    Proof that v3's rewiring is live, rather than an argument that it is.

    v3 moved this file off a class-level monkeypatch and onto the real pinned
    source, and gave the macro timeframe a genuine daily series instead of the
    4h series v2 handed it by accident. The snapshot did not move. That is a
    legitimate outcome — the fixture is a sustained uptrend, so `close > EMA_50`
    is BULLISH on either timeframe, and everything downstream was already
    identical because the 4h series is the same file.

    It is also exactly what a test that had silently stopped reading its input
    would look like. The two are indistinguishable from the snapshot alone, so
    this asserts the difference directly: remove the macro file and the macro
    read must change.

    ITEM 8/13 RE-AUDIT, 1 September 2026 (WHAT THIS USED TO EXPOSE, NOW FIXED).
    A macro fetch that failed did not raise and did not mark the run degraded
    — engine_core validated the frame, and on failure left macro_bias at its
    initialised "NEUTRAL". A missing timeframe and a genuinely directionless
    market produced the same word, and the panel printed MACRO TREND: NEUTRAL
    either way — the fabricated-fallback pattern sequence item 9's degrade
    ruling names: a real value and a failure sharing a representation.

    engine_core.py now records a degradation whenever the macro frame fails
    validation (or raises while being processed), the same as any other
    missing input. macro_bias still cannot invent a direction from absent
    data, so it still reports NEUTRAL — but the run built on it is now marked
    degraded, so a missing macro series and a genuinely flat one no longer
    look identical to anything downstream.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    with_macro = _run()
    without_macro = _run_without(f"{SYMBOL}_{MACRO_TIMEFRAME}.csv")
    _clear_state()

    with_macro_bias = with_macro.get("macro_bias")
    without_macro_bias = without_macro.get("macro_bias")

    assert with_macro_bias != without_macro_bias, (
        f"deleting {SYMBOL}_{MACRO_TIMEFRAME}.csv from the pinned set did not "
        f"change macro_bias (both {with_macro_bias!r}).\n"
        "The macro timeframe is therefore not being read from the pinned "
        "source, and the golden baseline is pinned against a data path the "
        "engine does not use."
    )
    assert without_macro_bias == "NEUTRAL", (
        f"a missing macro series produced macro_bias={without_macro_bias!r}, "
        f"expected 'NEUTRAL' -- the engine still cannot invent a direction "
        f"from a fetch it never got."
    )

    with_degradation = with_macro.get("degradation", {})
    without_degradation = without_macro.get("degradation", {})

    assert with_degradation.get("degraded") is False, (
        f"the run with a full pinned set (macro series included) reports "
        f"itself degraded: {with_degradation}"
    )
    assert without_degradation.get("degraded") is True, (
        f"a missing macro series does not mark the run degraded: "
        f"{without_degradation}\n"
        "Item 8/13 requires a failed macro read to be reported as a "
        "failure, not silently rendered as an ordinary neutral reading."
    )
    assert any("macro" in m.lower() for m in without_degradation.get("missing_inputs", [])), (
        f"the degradation block does not name the macro timeframe: "
        f"{without_degradation.get('missing_inputs')}"
    )


def test_engine_is_deterministic_on_identical_input():
    """
    Constitution Tier 1, item 4 (Determinism).

    Two runs on the same pinned data, in the same process.

    This is stronger than it was in v2. The caches it was written to catch are
    gone as of sequence item 6, but the C3 state file is a second channel for
    run history to leak into output, and v2 did not control it — the first run
    wrote state that the second read. It passed because both runs agreed, which
    is the answer you get when the leak is real but benign.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    first = _strip(_run())
    second = _strip(_run())

    if first != second:
        diffs = [k for k in set(first) | set(second) if first.get(k) != second.get(k)]
        raise AssertionError(
            "two runs on identical input produced different results.\n"
            f"fields that differ: {', '.join(sorted(diffs))}"
        )


# ============================================================
# C3 — the cross-run comparison flags
# ============================================================

def test_a_bias_flip_against_prior_state_is_reported():
    """
    The first test of the C3 feature itself.

    Two of the eight Exit Watch flags are comparisons against the previous run,
    read from a state file. Nothing tested that they fire — the golden path
    only ever saw the no-prior-state case, where they are correctly silent.
    Silence is also what a broken comparison produces.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    # THE REDESIGN'S STAGE 2, 14 November 2026: the state's key is
    # "raw_bias" and what is compared is bias.raw. It was "detailed_bias" and
    # bias.detailed, with a prior of BEARISH CONFIRMED or BULLISH CONFIRMED,
    # words no run produces any more.
    actual_bias = _run().get("bias", {}).get("raw", "")
    assert actual_bias in ("BULLISH", "BEARISH", "NEUTRAL"), (
        f"the run produced no direction to compare against: {actual_bias!r}")

    # A prior state that cannot match whatever the run produces.
    prior = "BEARISH" if actual_bias == "BULLISH" else "BULLISH"
    flags = " ".join(_run(seed={"raw_bias": prior}).get("exit_watch", []))

    assert (f"Bias state changed from {prior} to {actual_bias}" in flags), (
        f"seeded a prior bias of {prior!r} and ran to {actual_bias!r}, but no "
        f"bias-flip flag was raised.\nExit Watch said: {flags or '(nothing)'}\n"
        "Either the state file is not being read, or the comparison is broken. "
        "Both fail silently in normal use, because 'no flag' is also what "
        "agreement looks like."
    )


def test_a_state_file_from_before_stage_2_reports_no_bias_flip():
    """
    The redesign's stage 2, 14 November 2026. Until then the state held
    bias_label's words under "detailed_bias". Compared with the direction,
    the first run after the change would have reported "Bias state changed
    from BULLISH CONFIRMED to BULLISH" on a pair whose direction had not
    changed, once on every pair. The state is saved under "raw_bias", so an
    old file has nothing to compare, and the first run reports no flip.

    Both halves: an old file whose label agrees in direction, and one whose
    label does not. Neither is compared. The second is a flip the first run
    after the change does not report; that is the price of not reporting
    the false one, and the next run compares like with like.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    actual_bias = _run().get("bias", {}).get("raw", "")
    assert actual_bias == "BULLISH", actual_bias
    for old_label in ("BULLISH CONFIRMED", "BEARISH CONFIRMED", "NEUTRAL"):
        flags = " ".join(_run(seed={"detailed_bias": old_label}).get("exit_watch", []))
        assert "Bias state changed" not in flags, (old_label, flags)

    # And the run saves the new key, so that the next one has it.
    _run()
    try:
        with open(_state_path()) as fh:
            saved = json.load(fh)
    finally:
        _clear_state()
    assert saved.get("raw_bias") == "BULLISH", saved
    assert "detailed_bias" not in saved, saved
    _clear_state()


def test_a_supertrend_flip_against_prior_state_is_reported():
    """
    The other half. SuperTrend direction is ±1, so seeding both signs must
    produce exactly one flag: the run's own direction matches one and opposes
    the other.

    Asserting EXACTLY one is what makes this a test. "At least one" would pass
    if the flag fired unconditionally, which is the opposite defect and just as
    wrong.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    fired = []
    for direction in (1.0, -1.0):
        flags = " ".join(_run(seed={"supertrend_direction": direction}).get("exit_watch", []))
        if "SuperTrend flipped" in flags:
            fired.append(direction)
    _clear_state()

    assert len(fired) == 1, (
        f"seeded both SuperTrend directions; the flip flag fired for {fired} "
        f"— expected exactly one.\n"
        "Zero means the comparison never runs. Two means it fires regardless "
        "of the prior value, which would put a flag on the panel on every run."
    )


# ============================================================
# Fixed by sequence item 12, before the item 16 audit -- kept as guards
# ============================================================

def test_explanation_does_not_name_a_hardcoded_symbol():
    """
    Constitution Tier 4, item 2 (generalization over historical fit) — rated
    Compliant by the audit on the grounds that "the symbol is a parameter" and
    the scan report covers seven assets.

    That holds for the arithmetic. It does not hold for the prose.

    models/decision_model.py hardcodes "AERO" into user-facing reasoning text at
    lines 411, 413 and 419:

        f"...agreeing with AERO's own bias"
        f"...AERO and BTC have a {correlation_label.lower()} relationship..."

    So running the engine on SOLUSDT produces an explanation that talks about
    AERO. Running it on BTCUSDT produces one claiming to compare AERO against
    BTC while actually comparing BTC to itself.

    core/panel_render.py:83 has the same shape — decision.get("symbol",
    "AEROUSDT") — so a decision object without a symbol renders as AERO rather
    than as an error.

    Found 2026-08-28 by running the engine on TESTUSDT and reading the panel.
    Missed by all four audit runs, because none of them ran it.

    STALE-LABEL RE-AUDIT, 1 September 2026: this docstring said "EXPECTED TO
    FAIL until sequence item 12" from v3 onward. Item 12 fixed both hardcoded
    sites before the item 16 audit engagement began, and this test has been
    passing since -- confirmed here, not assumed, by checking the actual
    result rather than trusting the label. Kept as a regression guard: if
    AERO is hardcoded back in, this is what catches it.
    """
    if not _engine_available():
        pytest.skip("pandas_ta not installed")

    decision = _run()
    reasons = " ".join(decision.get("explanation", {}).get("reasons", []))
    btc = decision.get("btc_context", {}) or {}
    # N5, 9 October 2026: a read of btc["btc_adjusted"]["reasons"] stood here.
    # At 9e507b1 the BTC block carried no "btc_adjusted" key -- the router
    # merged the adjustment's sentence in as btc["reasons"] -- so str(btc)
    # below was what searched it. The sentence and btc["reasons"] are gone
    # with the BTC-adjusted confidence; the explanation and the whole BTC
    # block are still searched.
    haystack = (reasons + " " + str(btc)).upper()

    assert "AERO" not in haystack, (
        "the engine was run on TESTUSDT and its explanation names AERO.\n"
        "Symbol names are hardcoded in models/decision_model.py (lines 411, "
        "413, 419) and core/panel_render.py (line 83).\n"
        "Fix: interpolate the symbol under analysis, or say 'this asset'."
    )


# N5, 9 October 2026: test_correlation_phrase_is_not_doubled stood here. The
# doubled "relationship relationship" was built by the BTC-adjusted
# confidence's sentence, which is gone with it (Viktor's ruling of 5 October,
# point 7); kept, the test would pass on a decision object that holds no such
# sentence at all. tests/test_btc_is_reference_only.py checks that the
# sentence does not come back.
