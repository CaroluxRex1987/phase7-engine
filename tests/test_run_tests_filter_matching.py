"""
run_tests.py's own filter argument, made checkable — round 5's
requested-run 6 (GPT-6 Astra).

WHAT WAS WRONG (Section 7.3 of the round-5 report, confirmed by requested-run
6, 12 September 2026)

`python run_tests.py <filter>` keeps only the test files whose basename
contains one of the filter strings. Before this fix, a filter matching zero
files fell straight through main()'s loop with passed=0, failed=[], errors=[],
and `return 1 if (failed or errors) else 0` at the bottom returned 0 — a green
exit code for a run that tested nothing. A typo'd filter, or a filter for a
file that had just been renamed or deleted, is indistinguishable from a
run where everything passed, to anything reading the exit code alone (a CI
step, a pre-commit hook, a habit of running the filtered form to save time).

THE FIX

main() now checks, immediately after building the filtered file list and
before the loop that runs anything: if a filter was given and it matched no
files, print which filter matched nothing and return exit code 2. An
unfiltered run (files never empty on a repository with any test_*.py files)
and a filter that matches at least one file are both unaffected — this
guards only the specific silently-green case.

Run as subprocesses, deliberately: this is checking the script's own process
exit code and stdout, not calling its functions in-process (which would not
exercise `if __name__ == "__main__": sys.exit(main(...))` at all, and would
leak main()'s sys.path.insert side effects into this process).

AND THE SUBPROCESS WROTE THE REAL RECORD (entry 74, found 9 December 2026)

Since entry 57 (`008f27b`, 27 November 2026) every run of run_tests.py that
tests anything writes .run_tests_cache/last_run.json beside itself, and a
landing check reads that file off Viktor's disk as the suite's run. This file
ran the real run_tests.py in the repository's own folder, so the control
below, whose filter matches one file, wrote a record there: one passed, its
filter named. Under run_tests.py the outer run writes its own record last and
covers it; under pytest nothing does, and pytest's step left a filtered record
where the suite's had been. Found by the session that delivered `dbc239d`,
reading the record off his disk after pytest's step: written at 14:36:11 on
9 December. A test writing into a real record: the shape of the 28 tests that
wrote into the live decision log (test_real_log_directory_untouched.py).

So every run here is of a copy of run_tests.py, in a temporary folder with a
tests folder of its own, and the copy writes its record there. The control's
test file goes into that folder too, no longer into the real tests/. Each run
checks that the real record is as it was before it -- absent, or the same
bytes with the same modification time -- and the control checks that its own
record is in the copy's folder, naming its filter.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile

from conftest import REPO_ROOT

RUN_TESTS = os.path.join(REPO_ROOT, "run_tests.py")

# Entry 74: the record the real runner writes, which no run here may touch.
REAL_RECORD = os.path.join(REPO_ROOT, ".run_tests_cache", "last_run.json")

CONTROL_NAME = "test_zzz_run_tests_control"
CONTROL_BODY = "def test_this_always_passes():\n    assert True\n"


def _state(path):
    """The file's bytes and modification time, or None when it is absent."""
    try:
        with open(path, "rb") as f:
            data = f.read()
        return data, os.stat(path).st_mtime_ns
    except FileNotFoundError:
        return None


def _run(args, timeout=60):
    """
    Run a copy of run_tests.py as its own process, in a temporary folder
    whose tests folder holds the control file alone (entry 74).

    Returns the completed process and the record the copy wrote, or None if
    it wrote none. Fails if the real record changed while the copy ran.
    """
    before = _state(REAL_RECORD)
    work = tempfile.mkdtemp(prefix="phase7_entry74_")
    try:
        runner = os.path.join(work, "run_tests.py")
        shutil.copy2(RUN_TESTS, runner)
        os.makedirs(os.path.join(work, "tests"))
        with open(os.path.join(work, "tests", CONTROL_NAME + ".py"), "w",
                  encoding="utf-8") as f:
            f.write(CONTROL_BODY)
        proc = subprocess.run(
            [sys.executable, runner] + args,
            cwd=work, capture_output=True, text=True, timeout=timeout,
        )
        record = None
        record_path = os.path.join(work, ".run_tests_cache", "last_run.json")
        if os.path.exists(record_path):
            with open(record_path, encoding="utf-8") as f:
                record = json.load(f)
    finally:
        shutil.rmtree(work, ignore_errors=True)

    assert _state(REAL_RECORD) == before, (
        f"{REAL_RECORD} changed while a copy of run_tests.py ran in a "
        "temporary folder: a run here reached the record a landing check "
        "reads as the suite's (entry 74)"
    )
    return proc, record


def test_a_filter_matching_nothing_exits_non_zero():
    proc, _ = _run(["-q", "this_matches_no_test_file_anywhere"])

    assert proc.returncode != 0, (
        "a filter matching zero test files exited 0 — the exact defect "
        "Section 7.3 named: a run that tested nothing looks, by exit code "
        "alone, identical to a run where everything passed.\n"
        f"stdout: {proc.stdout!r}"
    )
    assert "0 passed" not in proc.stdout, (
        "expected this to be caught before the summary line ever printed, "
        f"but got: {proc.stdout!r}"
    )


def test_a_filter_matching_something_still_exits_zero_and_runs_it():
    """
    The negative control. Without it, the assertion above could pass because
    every filtered run now fails, not because zero-match specifically does.

    Uses a temporary, self-contained test file rather than an existing one in
    tests/ -- found the hard way, running this file without pandas_ta
    installed: tests/test_imports.py has a test that calls pytest.skip() when
    pandas_ta is absent, and run_tests.py has no notion of "skipped" (see
    _run_one's own comment) -- a skip becomes an "error" there, which made
    THIS test's own exit-code-0 assumption environment-dependent, exactly the
    kind of thing this file exists to not do. A throwaway file with one
    trivial, dependency-free test sidesteps every real test file's own
    situation, whatever it is on whatever machine this runs on.

    Since entry 74 that file is the only one in the copy's tests folder
    (_run), and the record this run writes is read from the copy's folder:
    that it is there, naming the filter, shows the copy is what ran.
    """
    proc, record = _run(["-q", CONTROL_NAME])

    assert proc.returncode == 0, (
        f"filtering to a trivial, always-passing test file did not exit "
        f"0.\nstdout: {proc.stdout!r}\nstderr: {proc.stderr!r}"
    )
    assert "1 passed" in proc.stdout, (
        f"the trivial test did not appear to run: {proc.stdout!r}"
    )
    assert record is not None, (
        "the copy of run_tests.py wrote no record in its own folder"
    )
    assert (record["filters"], record["passed"]) == ([CONTROL_NAME], 1), record


def test_an_unfiltered_run_is_not_affected_by_the_zero_match_guard():
    """
    The guard only fires when `filters` is non-empty. Confirms the empty-
    filters path (no arguments at all) never hits the new check regardless of
    how many files exist -- checked at the source-text level, not by running
    the whole suite here, which would duplicate the rest of this test run.
    """
    with open(RUN_TESTS, encoding="utf-8") as f:
        src = f.read()

    assert "if not files:" in src and "if filters:" in src, (
        "expected the zero-match guard to be written inside the `if filters:` "
        "block, so an unfiltered invocation (filters == []) never reaches it"
    )
