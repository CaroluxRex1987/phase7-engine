"""
A run that returns an error leaves a record of its own (entry 24, 2 December 2026).

ROUND 8'S PART 7 REPLY, SECTION 1(5), confirmed from the code by that review
and again at `cfa7b88`: every return of an error in models/signal_router.py's
route_and_execute() came before decision_log.write, so a run the engine could
not finish left no line in any record of its own, and nothing that said why.
main.py's process log held a line of it when main.py was the caller;
live_trading.run_once and a direct call left nothing at all.

Viktor's ruling of 2 December 2026, by agreeing to Claude's suggestion
(docs/PHASE7_DECISIONS.md, "Ruling, 2 December 2026 -- entry 24 ..."), shape
(b): each such run appends one record to phase7_failed_runs_<pair>.jsonl
beside the decision log, and never to the decision log itself.

ENTRY 79, 22 December 2026, found by GPT-6 Astra's review of the auditor's
instruction (its Part 5, point 1): a seventh return was left out.
_build_decision_object catches what goes wrong inside it and returns an error
object, and the router wrote that object to the decision log as a decision.
These tests held "is the decision", read from the parse tree as `return
decision`, which that error object satisfied by its name.

What these tests hold:

  - every return in route_and_execute() is the decision or a call to
    _failed(), read from the parse tree, so an error path added later cannot
    return without its record; and _failed() writes the failure log, not the
    decision log;
  - each of the seven error paths, driven through the router with a stand-in
    engine, writes exactly one record, carrying the error it returned, and
    nothing else;
  - the record has its seven keys and no others, but for the assembly that
    failed after a finished engine run, whose record also carries that run's
    provenance and lineage; its code_hash is the source's own, and it is
    strict JSON;
  - a decision model that raises, under the real engine on the pinned set,
    leaves one failure record that names the run's archive, and no decision
    record (needs pandas_ta);
  - the record is placed by the router's engine's answer to whether the run
    was live: True files it in the log directory itself, anything else -- a
    False, an answer that raises, an engine with no answer -- in pinned/;
  - a record that cannot be written gives None and raises nothing, and the
    router still returns the error;
  - a run that decides writes no failure record (needs pandas_ta).

Fixture-free, per run_tests.py. Only the two marked so need pandas_ta.
"""

import ast
import json
import os
import shutil
import sys
import tempfile

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(TESTS_DIR)
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, TESTS_DIR)

SYMBOL = "TESTUSDT"
KEYS = ["code_hash", "engine_version", "error", "live", "logged_at", "symbol",
        "timeframe"]
LIVE_FILE = "phase7_failed_runs_testusdt.jsonl"
PINNED_FILE = "pinned/phase7_failed_runs_testusdt.jsonl"
FETCH_ERROR = 'Data fetch failed: MEXC said {"code":30002,"msg":"stand-in"}'


def _engine_available():
    try:
        import pandas_ta  # noqa: F401
        return True
    except Exception:
        return False


def _refuse(token):
    raise ValueError(f"not strict JSON: {token}")


class _Engine:
    """
    Stands in for Phase7Engine: run() returns what it was given, or raises
    it, and _is_live_run() gives `live`, or raises it.
    """

    def __init__(self, result, live=True):
        self.result, self.live = result, live

    def run(self, symbol, timeframe):
        if isinstance(self.result, BaseException):
            raise self.result
        return self.result

    def _is_live_run(self):
        if isinstance(self.live, BaseException):
            raise self.live
        return self.live


class _NoAnswer:
    """An engine with no _is_live_run at all."""

    def run(self, symbol, timeframe):
        return {"symbol": symbol, "timeframe": timeframe, "error": FETCH_ERROR}


class _Isolated:
    """
    config.LOG_DIR pointed at an empty directory of its own, and the pinned
    source set to `pinned` (a directory) or cleared, with the environment
    variable that can also set it removed. All restored on the way out.
    """

    def __init__(self, pinned=False):
        self.pinned = pinned

    def __enter__(self):
        from core import config
        from data.data_fetcher import DataFetcher

        self.config, self.fetcher = config, DataFetcher
        self.saved = (config.LOG_DIR, DataFetcher._pinned_dir,
                      os.environ.get("PHASE7_PINNED_DATA"))
        self.directory = tempfile.mkdtemp(prefix="phase7_failed_run_")
        self.candles = tempfile.mkdtemp(prefix="phase7_failed_run_candles_")
        os.environ.pop("PHASE7_PINNED_DATA", None)
        DataFetcher.set_pinned_source(self.candles if self.pinned else None)
        config.LOG_DIR = self.directory + os.sep
        return self

    def files(self):
        return sorted(
            os.path.relpath(os.path.join(d, f), self.directory).replace(os.sep, "/")
            for d, _, names in os.walk(self.directory) for f in names)

    def records(self, relpath):
        with open(os.path.join(self.directory, relpath), encoding="utf-8") as fh:
            return [json.loads(line, parse_constant=_refuse)
                    for line in fh if line.strip()]

    def __exit__(self, *exc):
        log_dir, pinned_dir, env = self.saved
        self.config.LOG_DIR = log_dir
        self.fetcher._pinned_dir = pinned_dir
        if env is None:
            os.environ.pop("PHASE7_PINNED_DATA", None)
        else:
            os.environ["PHASE7_PINNED_DATA"] = env
        shutil.rmtree(self.directory, ignore_errors=True)
        shutil.rmtree(self.candles, ignore_errors=True)
        return False


def _route(result, symbol=SYMBOL, timeframe="4h", live=True):
    from models.signal_router import SignalRouter

    engine = result if isinstance(result, _NoAnswer) else _Engine(result, live)
    return SignalRouter(engine_core=engine).route_and_execute(symbol, timeframe)


PROVENANCE = {"run_hash": "a run's hash", "source": "pinned"}
LINEAGE = {"input_hashes": {"struct": "a frame's hash"}}

# A finished engine run with every section the router reads by name, and
# nothing in its trend block, which _build_decision_object reads by name too.
# So it fails inside that method, in the except entry 79 is about.
FAILS_IN_ASSEMBLY = {
    "bias": {}, "trend": {}, "structure": {},
    "entry": {"long_signal": False, "short_signal": False},
    "risk": {"risk_valid": True}, "exit": {}, "degradation": [],
    "provenance": PROVENANCE, "lineage": LINEAGE, "exit_watch": [],
    "btc_context": None, "macro_note": "a note"}

# What each of route_and_execute()'s seven error returns is given, and the
# error it must return: (case, engine result, symbol, timeframe, error).
CASES = [
    ("the symbol is not a non-empty string", {}, "", "4h",
     "Invalid symbol parameter"),
    ("the timeframe is not a non-empty string", {}, SYMBOL, None,
     "Invalid timeframe parameter"),
    ("the engine's output is not a decision's shape", "not a dict", SYMBOL, "4h",
     "Engine produced invalid output format"),
    ("the engine returned an error", {"symbol": SYMBOL, "timeframe": "4h",
                                      "error": FETCH_ERROR}, SYMBOL, "4h",
     FETCH_ERROR),
    ("the decision object could not be built",
     {"bias": {}, "trend": {}, "structure": {}, "entry": {},
      "risk": {"risk_valid": True}}, SYMBOL, "4h",
     "Decision object construction failed: 'exit'"),
    ("the decision object's assembly failed", FAILS_IN_ASSEMBLY, SYMBOL, "4h",
     "Decision object construction failed: 'price_rsi_disagreement'"),
    ("the engine raised", RuntimeError("the stand-in engine raised"), SYMBOL, "4h",
     "Router execution failed: the stand-in engine raised"),
]


# ============================================================
# Every error return goes through _failed() -- read from the parse tree
# ============================================================

def _router_methods():
    path = os.path.join(REPO_ROOT, "models", "signal_router.py")
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    router = next(n for n in tree.body
                  if isinstance(n, ast.ClassDef) and n.name == "SignalRouter")
    return {n.name: n for n in router.body if isinstance(n, ast.FunctionDef)}


def _is_failed_call(node):
    return (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == "_failed"
            and isinstance(node.func.value, ast.Name) and node.func.value.id == "self")


def test_every_return_in_route_and_execute_is_the_decision_or_a_recorded_failure():
    returns = [n for n in ast.walk(_router_methods()["route_and_execute"])
               if isinstance(n, ast.Return)]
    decisions = [r for r in returns
                 if isinstance(r.value, ast.Name) and r.value.id == "decision"]
    failures = [r for r in returns if _is_failed_call(r.value)]
    others = [ast.unparse(r) for r in returns
              if r not in decisions and r not in failures]

    assert others == [], (
        "route_and_execute() returns something that is neither the decision "
        f"nor self._failed(...), so it leaves no failure record: {others}")
    # Counted, so the test cannot pass on a function it did not find.
    assert (len(decisions), len(failures)) == (1, 7), (
        f"{len(decisions)} decision return(s) and {len(failures)} failure "
        "return(s), expected 1 and 7: update CASES above with the new path")
    assert len(CASES) == len(failures), (
        f"{len(CASES)} cases for {len(failures)} failure returns")


def test_failed_writes_the_failure_log_and_not_the_decision_log():
    called = {ast.unparse(n.func) for n in ast.walk(_router_methods()["_failed"])
              if isinstance(n, ast.Call)}
    assert "decision_log.write_failure" in called, sorted(called)
    assert "decision_log.write" not in called, (
        "_failed() writes the decision log: a failure record would be read as "
        "a decision by every reader of it")


# ============================================================
# Each of the seven paths writes one record, carrying its error
# ============================================================

def test_each_error_path_writes_one_failure_record_and_nothing_else():
    from core import config
    from core.code_fingerprint import code_fingerprint

    code_hash = code_fingerprint()["code_hash"]
    for case, result, symbol, timeframe, error in CASES:
        with _Isolated() as box:
            returned = _route(result, symbol, timeframe)
            files = box.files()
            filename = "phase7_failed_runs_unknown.jsonl" if symbol == "" else LIVE_FILE
            records = box.records(filename) if files == [filename] else None

        assert returned == {"error": error} or returned.get("error") == error, (
            f"{case}: the router returned {returned!r}")
        assert files == [filename], (
            f"{case}: expected one failure log and nothing else, found {files}")
        assert len(records) == 1, f"{case}: {len(records)} records, expected 1"
        record = records[0]
        ran = result is FAILS_IN_ASSEMBLY
        expected = sorted(KEYS + ["provenance", "lineage"]) if ran else KEYS
        assert sorted(record) == expected, f"{case}: keys {sorted(record)}"
        if ran:
            assert record["provenance"] == PROVENANCE, record["provenance"]
            assert record["lineage"] == LINEAGE, record["lineage"]
        assert record["error"] == error, f"{case}: {record['error']!r}"
        assert record["symbol"] == symbol and record["timeframe"] == timeframe, (
            f"{case}: recorded {record['symbol']!r} / {record['timeframe']!r}")
        assert record["live"] is True, f"{case}: {record['live']!r}"
        assert record["code_hash"] == code_hash, f"{case}: {record['code_hash']!r}"
        assert record["engine_version"] == config.engine_version, case
        assert record["logged_at"].endswith("+00:00"), record["logged_at"]


def test_a_second_failure_appends_and_the_first_record_stays():
    with _Isolated() as box:
        _route(RuntimeError("first"))
        _route(RuntimeError("second"))
        records = box.records(LIVE_FILE)
    assert [r["error"] for r in records] == [
        "Router execution failed: first", "Router execution failed: second"]


def test_a_run_its_engine_does_not_call_live_is_filed_with_the_pinned_runs():
    error = {"symbol": SYMBOL, "timeframe": "4h", "error": FETCH_ERROR}
    for name, result, live in (
            ("the engine answers False", error, False),
            ("the engine's answer is not a plain True", error, 1),
            ("the engine's answer raises", error, ValueError("broken pinned request")),
            ("the engine has no answer", _NoAnswer(), True)):
        with _Isolated() as box:
            _route(result, live=live)
            files = box.files()
            records = box.records(PINNED_FILE) if files == [PINNED_FILE] else []
        assert files == [PINNED_FILE], f"{name}: {files}"
        assert len(records) == 1 and records[0]["live"] is False, f"{name}: {records}"


def test_a_live_answer_that_is_not_true_files_it_with_the_pinned_runs():
    from core import config, decision_log

    for live in (False, None, 1, "yes"):
        with _Isolated() as box:
            path = decision_log.write_failure(SYMBOL, "4h", "x", live, config)
            files = box.files()
        assert path is not None and files == [PINNED_FILE], (live, path, files)


# ============================================================
# A record that cannot be written
# ============================================================

def test_a_record_that_cannot_be_written_raises_nothing_and_the_error_returns():
    from core import config, decision_log

    with _Isolated() as box:
        blocker = os.path.join(box.directory, "a_file_not_a_folder")
        with open(blocker, "w") as fh:
            fh.write("x")
        assert decision_log.write_failure(SYMBOL, "4h", "x", True, config,
                                          log_dir=blocker) is None
        config.LOG_DIR = blocker + os.sep
        returned = _route(RuntimeError("no disk"))
        files = box.files()
    assert returned == {"error": "Router execution failed: no disk"}, returned
    assert files == ["a_file_not_a_folder"], files


def test_negative_control_a_record_that_can_be_written_returns_its_path():
    from core import config, decision_log

    with _Isolated() as box:
        path = decision_log.write_failure(SYMBOL, "4h", "x", True, config)
        expected = os.path.join(box.directory + os.sep, LIVE_FILE)
    assert path == expected, (path, expected)


# ============================================================
# A decision model that raises, under the real engine
# ============================================================

def test_a_decision_model_that_raises_leaves_a_failure_and_no_decision():
    """
    Entry 79 as it was found: DecisionModel.evaluate raises after a full
    engine run. The record must be a failure's, and must still say which run
    it was -- the archive that run wrote is named by its run_hash.
    """
    if not _engine_available():
        import pytest
        pytest.skip("pandas_ta not installed")

    from data.data_fetcher import data_fetcher
    from models.signal_router import SignalRouter
    from test_golden_path import SYMBOL as GOLDEN_SYMBOL, TIMEFRAME, UNREACHABLE
    from test_golden_path import _write_pinned_set

    class _Raises:
        def evaluate(self, *args, **kwargs):
            raise RuntimeError("the stand-in model raised")

    original_url = data_fetcher.base_url
    with _Isolated(pinned=True) as box:
        try:
            _write_pinned_set(box.candles)
            data_fetcher.base_url = UNREACHABLE
            returned = SignalRouter(decision_model=_Raises()).route(
                symbol=GOLDEN_SYMBOL, timeframe=TIMEFRAME)
        finally:
            data_fetcher.base_url = original_url
        files = box.files()
        failures = f"pinned/phase7_failed_runs_{GOLDEN_SYMBOL.lower()}.jsonl"
        records = box.records(failures) if failures in files else []

    error = "Decision object construction failed: the stand-in model raised"
    assert returned.get("error") == error, returned.get("error")
    assert not [f for f in files if "phase7_decision_log_" in f], (
        f"a run that could not decide was logged as a decision: {files}")
    assert len(records) == 1 and records[0]["error"] == error, records

    run_hash = records[0]["provenance"]["run_hash"]
    archives = [f for f in files if "/archive/" in f]
    assert len(archives) == 1 and run_hash[:16] in archives[0], (
        f"the record's run_hash {run_hash} does not name the archive {archives}")
    assert records[0]["lineage"], "the record carries no lineage"


# ============================================================
# A run that decides writes no failure record
# ============================================================

def test_a_run_that_decides_writes_no_failure_record():
    if not _engine_available():
        import pytest
        pytest.skip("pandas_ta not installed")

    from data.data_fetcher import data_fetcher
    from models.signal_router import SignalRouter
    from test_golden_path import SYMBOL as GOLDEN_SYMBOL, TIMEFRAME, UNREACHABLE
    from test_golden_path import _write_pinned_set

    original_url = data_fetcher.base_url
    with _Isolated(pinned=True) as box:
        try:
            _write_pinned_set(box.candles)
            data_fetcher.base_url = UNREACHABLE
            decision = SignalRouter().route(symbol=GOLDEN_SYMBOL, timeframe=TIMEFRAME)
        finally:
            data_fetcher.base_url = original_url
        files = box.files()

    assert "error" not in decision, decision.get("error")
    decision_log = f"pinned/phase7_decision_log_{GOLDEN_SYMBOL.lower()}.jsonl"
    assert decision_log in files, (
        f"the run wrote no decision record, so this test shows nothing: {files}")
    assert not [f for f in files if "phase7_failed_runs_" in f], (
        f"a run that decided wrote a failure record: {files}")
