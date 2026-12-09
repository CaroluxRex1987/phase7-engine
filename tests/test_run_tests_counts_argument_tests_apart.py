"""
Entry 35, 9 December 2026 -- run_tests.py counts a test that takes arguments
apart from a real error.

THE FINDING (round 8's Part 4, its structural point; on the list for after
the audit by the ruling of 15 October 2026, point 5)

run_tests.py calls every test with no arguments. A test with a parameter
that has no default -- a pytest fixture, or the values of a parametrize
mark -- failed there on its own signature, a TypeError, and was counted as
an error beside the real ones: 31 of them at e0d1870, all of that kind. A
real error arriving in the same change that removed such a test left the
count where it was. Ruled by Viktor at 08:05 on 9 December 2026, by
agreeing to Claude's suggestion, shape A (docs/PHASE7_DECISIONS.md,
"Ruling, 9 December 2026 — entry 35 ..."): such a test is not called, and
is counted apart as "not run", in the summary line and in the last-run
record.

WHAT IS PINNED

1. A test that needs an argument is not run and is counted apart, named
   with what it takes; a run of passes and such tests exits 0.
2. The case the entry names: one such test removed and a real error added
   in the same change moves the errors count.
3. The parameters are read from the signature, not from an exception's
   message: a TypeError a test raises itself, worded as the missing-
   argument one, is still an error.
4. A keyword-only parameter with no default needs an argument too.
5. Parameters with defaults, *args and **kwargs need none: such a test is
   called, as pytest calls it.

No fixtures: run_tests.py calls every test with no arguments. Each test
loads its own copy of run_tests.py and points it at a temporary tests folder
and a temporary record path, as tests/test_run_tests_leaves_a_record.py
does, so no test writes the real record or runs the real suite. Standard
library only.
"""

import contextlib
import importlib.util
import io
import json
import os
import re
import shutil
import sys
import tempfile

from conftest import REPO_ROOT

RUNNER_PATH = os.path.join(REPO_ROOT, "run_tests.py")

PROBE_NAME = "test_p7_entry35_runner_probe"

# The runner colours its output when it is loaded with a terminal on stdout
# (run_tests.py --show-output in a console); the lines are read without it.
ANSI = re.compile(r"\x1b\[[0-9;]*m")

# A test pytest gives an argument: a fixture here, a parametrize value as
# often in the suite. Its body is never reached when it is called with none.
NEEDS_AN_ARGUMENT = (
    "def test_takes_a_fixture(tmp_path):\n"
    "    pass\n"
)

PASSES = (
    "def test_passes():\n"
    "    assert True\n"
)

# A real error whose message reads like the signature's own TypeError.
RAISES_A_TYPE_ERROR = (
    "def test_raises_a_type_error():\n"
    "    raise TypeError(\"test_raises_a_type_error() missing 1 required \"\n"
    "                    \"positional argument: 'tmp_path'\")\n"
)


def _load():
    spec = importlib.util.spec_from_file_location("phase7_run_tests_entry35", RUNNER_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _run_probe(body, argv=("-q",)):
    """
    Run a private copy of run_tests.main on one probe file.

    Returns (exit code, the record it wrote, printed output). The temporary
    directory is removed; sys.path and sys.modules are put back.
    """
    work = tempfile.mkdtemp(prefix="phase7_entry35_")
    try:
        tests = os.path.join(work, "tests")
        os.makedirs(tests)
        with open(os.path.join(tests, PROBE_NAME + ".py"), "w", encoding="utf-8") as f:
            f.write(body)

        runner = _load()
        runner.TESTS = tests
        runner.ROOT = work
        runner.LAST_RUN = os.path.join(work, ".run_tests_cache", "last_run.json")

        saved_path = list(sys.path)
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                code = runner.main(list(argv))
        finally:
            sys.path[:] = saved_path
            sys.modules.pop(PROBE_NAME, None)
        with open(runner.LAST_RUN, encoding="utf-8") as f:
            record = json.loads(f.read())
        return code, record, ANSI.sub("", out.getvalue())
    finally:
        shutil.rmtree(work, ignore_errors=True)


def _counts(record):
    return (record.get("passed"), record.get("failed"),
            record.get("errors"), record.get("not_run"))


def test_a_test_that_takes_an_argument_is_counted_apart_not_as_an_error():
    code, record, out = _run_probe(PASSES + "\n" + NEEDS_AN_ARGUMENT, argv=())
    assert _counts(record) == (1, 0, 0, 1), (
        f"expected 1 passed, 0 failed, 0 errors, 1 not run; the record holds {record}"
    )
    assert code == 0, f"a run of a pass and a test left to pytest returned {code}"
    assert "1 passed   0 failed   0 errors   1 not run" in out, (
        f"the summary line does not count the test apart: {out!r}"
    )
    assert "NOT RUN test_takes_a_fixture  (takes tmp_path: pytest runs it)" in out, (
        f"the test is not named with what it takes: {out!r}"
    )


def test_a_real_error_no_longer_hides_behind_a_removed_argument_test():
    # The change entry 35 names: an argument-taking test removed, a real
    # error added. Counted together, the errors stayed 1 across it.
    _, before, _ = _run_probe(PASSES + "\n" + NEEDS_AN_ARGUMENT)
    _, after, _ = _run_probe(PASSES + "\n" + RAISES_A_TYPE_ERROR)
    assert (before.get("errors"), after.get("errors")) == (0, 1), (
        f"the errors count did not move from 0 to 1 across the change: "
        f"before {before}, after {after}"
    )
    assert (before.get("not_run"), after.get("not_run")) == (1, 0), (
        f"the not-run count did not move from 1 to 0: before {before}, after {after}"
    )


def test_a_type_error_a_test_raises_itself_is_still_an_error():
    code, record, out = _run_probe(PASSES + "\n" + RAISES_A_TYPE_ERROR)
    assert _counts(record) == (1, 0, 1, 0), (
        f"a TypeError raised inside a test that takes no argument was not "
        f"counted as an error: {record}"
    )
    assert code == 1, f"a run with a real error returned {code}"


def test_a_keyword_only_parameter_with_no_default_needs_an_argument():
    body = (
        "def test_keyword_only(*, value):\n"
        "    pass\n"
    )
    _, record, _ = _run_probe(body)
    assert _counts(record) == (0, 0, 0, 1), (
        f"a required keyword-only parameter was not counted apart: {record}"
    )


def test_defaults_and_star_arguments_need_none_so_the_test_is_called():
    # The control: run_tests.py still calls what can be called with nothing,
    # and the body runs (a failing assertion in it is counted as a failure).
    body = (
        "def test_defaults_and_stars(value=1, *args, **kwargs):\n"
        "    assert value == 1 and args == () and kwargs == {}\n"
        "\n"
        "def test_called_and_fails(value=2):\n"
        "    assert value == 1, 'the body ran'\n"
    )
    _, record, out = _run_probe(body)
    assert _counts(record) == (1, 1, 0, 0), (
        f"a test whose parameters all have defaults was not called: {record}"
    )
    assert "the body ran" in out, f"the failing body's message is missing: {out!r}"
