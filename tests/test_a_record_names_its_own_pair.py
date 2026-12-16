"""
A record names the pair its run was for, whatever started the run (entry 42).

Found writing the ruling of 17 October 2026 and listed as entry 42 by the
ruling of 19 October ("`config.SYMBOL` records AEROUSDT outside `main.py`"):
core/decision_log.py's config_snapshot recorded config.SYMBOL among the
settings that change a decision, and so did the copy of it that run_hash is
computed from (core/engine_core.py). Only main.py set config.SYMBOL to the pair
it ran. A run started any other way -- live_trading.py's run_once, a direct
SignalRouter().route, the tests -- recorded the default (AEROUSDT, then
BLESSUSDT from `e022337`) beside a decision on another pair, and its run_hash
was computed from that default. No decision changed; the record misled.

Viktor's ruling of 11 December 2026, by agreeing to Claude's suggestion
(docs/PHASE7_DECISIONS.md, "Ruling, 11 December 2026 -- entry 42 ..."), shape
A: the snapshot records the run's own pair. A run that main.py starts already
had its pair there, so its record and run_hash are what they were.

What these tests hold:

  - config_snapshot takes the pair as an argument with no default value, so a
    caller cannot take a snapshot without naming the run's pair; and the
    snapshot's SYMBOL is that pair, every other name config's own value;
  - decision_log.write records the decision's own pair as the config's
    SYMBOL, and leaves config.SYMBOL alone;
  - a run on pinned data started without main.py, with config.SYMBOL another
    pair, records its own pair in the decision log and in its archive, and its
    run_hash is the one computed from that record's settings (needs pandas_ta);
  - the same run with config.SYMBOL set to its pair, as main.py sets it, gives
    the same run_hash: what main.py's runs record does not change (needs
    pandas_ta).

Fixture-free, per run_tests.py. The last two need pandas_ta.
"""

import gzip
import inspect
import json
import os
import shutil
import sys
import tempfile
import types

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(TESTS_DIR)
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, TESTS_DIR)

OTHER_PAIR = "ETHUSDT"


def _engine_available():
    try:
        import pandas_ta  # noqa: F401
        return True
    except Exception:
        return False


def _skip_without_engine():
    if not _engine_available():
        import pytest
        pytest.skip("pandas_ta not installed")


# ============================================================
# The snapshot
# ============================================================

def test_the_snapshot_cannot_be_taken_without_the_runs_pair():
    from core import decision_log

    parameter = inspect.signature(decision_log.config_snapshot).parameters.get("symbol")
    assert parameter is not None, (
        "config_snapshot takes no `symbol`: the snapshot cannot name the pair "
        "the run was for")
    assert parameter.default is inspect.Parameter.empty, (
        f"config_snapshot's `symbol` defaults to {parameter.default!r}: a caller "
        f"that forgets it records that default, not the run's pair")


def test_the_snapshot_names_the_runs_pair_and_config_for_the_rest():
    from core import config, decision_log

    assert config.SYMBOL != OTHER_PAIR, (
        f"config.SYMBOL is {OTHER_PAIR}, so this test cannot tell the two apart")

    snapshot = decision_log.config_snapshot(config, OTHER_PAIR)

    assert list(snapshot) == list(decision_log.FINGERPRINTED_CONFIG), (
        "the snapshot's names, or their order, are not FINGERPRINTED_CONFIG's")
    assert snapshot["SYMBOL"] == OTHER_PAIR, (
        f"the snapshot's SYMBOL is {snapshot['SYMBOL']!r}, not the run's pair "
        f"{OTHER_PAIR!r}")
    others = {name: getattr(config, name, decision_log.MISSING)
              for name in decision_log.FINGERPRINTED_CONFIG if name != "SYMBOL"}
    assert {k: v for k, v in snapshot.items() if k != "SYMBOL"} == others
    assert config.SYMBOL != OTHER_PAIR, "taking the snapshot changed config.SYMBOL"


# ============================================================
# The record
# ============================================================

def test_a_record_names_the_decisions_pair_not_config_symbol():
    from core import config, decision_log

    before = config.SYMBOL
    assert before != OTHER_PAIR

    tmp = tempfile.mkdtemp(prefix="phase7_own_pair_")
    try:
        stand_in = types.SimpleNamespace(
            LOG_DIR="unused/", engine_version="test", SYMBOL=before)
        path = decision_log.write({"symbol": OTHER_PAIR, "timeframe": "4h"},
                                  stand_in, log_dir=tmp)
        assert path, "write() returned None -- the record was not written"
        assert os.path.realpath(path).startswith(os.path.realpath(tmp))
        with open(path, encoding="utf-8") as f:
            lines = [line for line in f.read().splitlines() if line]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    assert len(lines) == 1, lines
    record = json.loads(lines[0])
    assert record["config"]["SYMBOL"] == OTHER_PAIR, (
        f"a record of a decision on {OTHER_PAIR} says its config's SYMBOL was "
        f"{record['config']['SYMBOL']!r}")
    assert config.SYMBOL == before, "write() changed config.SYMBOL"


# ============================================================
# A run that main.py did not start
# ============================================================

def _pinned_run(set_config_symbol):
    """
    One golden-path run on TESTUSDT, started by SignalRouter().route as the
    tests and live_trading.py start one. With set_config_symbol, config.SYMBOL
    is the run's pair for its length, as main.py sets it; otherwise it stays
    the default. Returns the decision, its record and its archive's payload.
    """
    from core import config
    import test_golden_path as golden

    original = config.SYMBOL
    if set_config_symbol:
        config.SYMBOL = golden.SYMBOL
    try:
        decision = golden._run(seed=None)
    finally:
        config.SYMBOL = original
    assert "error" not in decision, decision.get("error")

    log_path = os.path.join(golden.GOLDEN_ROOT, decision["decision_log_path"])
    with open(log_path, encoding="utf-8") as f:
        lines = [line for line in f.read().splitlines() if line]
    record = json.loads(lines[-1])
    assert (record["decision"]["provenance"]["run_hash"]
            == decision["provenance"]["run_hash"]), (
        "the decision log's last record is not this run's")

    archive_path = os.path.join(golden.GOLDEN_ROOT,
                                decision["provenance"]["archive_path"])
    with gzip.open(archive_path, "rt", encoding="utf-8") as f:
        archive = json.load(f)
    return decision, record, archive


def test_a_run_not_started_by_main_records_its_own_pair():
    _skip_without_engine()
    from core import config, lineage
    from test_golden_path import SYMBOL

    assert config.SYMBOL != SYMBOL, (
        f"config.SYMBOL is {SYMBOL}, so this run cannot show which it records")

    decision, record, archive = _pinned_run(set_config_symbol=False)

    assert decision["symbol"] == SYMBOL
    assert record["config"]["SYMBOL"] == SYMBOL, (
        f"the decision log records config.SYMBOL ({record['config']['SYMBOL']!r}) "
        f"for a run on {SYMBOL}")
    assert archive["meta"]["config"]["SYMBOL"] == SYMBOL, (
        f"the archive, whose settings run_hash is computed from, records "
        f"{archive['meta']['config']['SYMBOL']!r} for a run on {SYMBOL}")
    assert record["config"] == archive["meta"]["config"], (
        "the record's settings are not the ones the run's run_hash was computed from")

    provenance = decision["provenance"]
    recomputed = lineage.run_hash(
        provenance["input_hashes"],
        {"config": record["config"], "modules": provenance["module_constants"]})
    assert recomputed == provenance["run_hash"], (
        "run_hash is not the one the record's settings give")


def test_main_pys_way_of_running_gives_the_same_run_hash():
    _skip_without_engine()

    direct, _, _ = _pinned_run(set_config_symbol=False)
    as_main, record, _ = _pinned_run(set_config_symbol=True)

    assert record["config"]["SYMBOL"] == as_main["symbol"]
    assert direct["provenance"]["run_hash"] == as_main["provenance"]["run_hash"], (
        "a run with config.SYMBOL set to its pair, as main.py sets it, and one "
        "without, give different run_hashes on the same pair and candles")
