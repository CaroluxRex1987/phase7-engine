#!/usr/bin/env python3
"""
Dependency-free test runner.

pytest is the intended way to run this suite:

    pip install -r requirements-dev.txt
    pytest -v

This script exists so the suite also runs without pytest as the driver — it
discovers test_*.py files in tests/, calls every test_* function directly with
no fixtures, and reports. A test that needs arguments is not called: it is
counted apart, as not run (entry 35, below).

CORRECTED 6 September 2026 -- what "without pytest" actually means. Verified
in this project's own environment (pytest installed, pandas_ta installed --
the pair recorded in the head block of docs/PHASE7_NEXT.md), this runner
reproduces the project's baseline figures exactly. It does NOT run on "a
machine with nothing but a Python interpreter", the earlier claim here: most
test_*.py files `import pytest` at module scope for `pytest.mark.parametrize`,
`pytest.skip`, `pytest.approx` and similar, so with pytest genuinely absent
roughly half the test files fail to import at all, and the result is nothing
like the error count this project actually watches. What this script
buys is independence from pytest as the *test driver* -- no collection, no
fixtures, no plugins -- while pytest itself still needs to be on the path for
`import pytest` to resolve inside the test files that use it.

PART 4'S TEST SHAPES, 15 October 2026: the sentence above said "the 29-errors
figure", three short of the count. The figure is no longer written here; its
current value is in docs/PHASE7_NEXT.md, "Where things stand, right now",
under "Test suite".

Usage:
    python run_tests.py              # everything
    python run_tests.py imports      # only tests/test_imports.py
    python run_tests.py -q           # one line per file
    python run_tests.py --show-output    # don't suppress test stdout

Every run that tests anything leaves .run_tests_cache/last_run.json (below).

OUTPUT CAPTURE, added 30 August 2026
------------------------------------
Each test's stdout is captured and discarded if the test passes. A failing or
erroring test gets its output printed underneath it, tail-first.

The engine prints an eighty-line panel on every run, and nine tests run the
engine. A full-suite run was therefore around nine hundred lines, of which
roughly fifty carried information — the rest was the same panel repeated, in
tests that had passed and whose output nobody was going to read.

That is not merely untidy. It made the signal hard to find in the noise on the
one occasion it mattered most: the module-duplication bug of 29 August was
visible in a full-suite run as a `400 Client Error ... api.mexc.com` line
buried inside a passing test's output, and it went unnoticed for a full run
cycle.

Suppressing passing output is the right default; --show-output restores the old
behaviour when a passing test's output is genuinely what you need to look at.

THE LAST-RUN RECORD, added 27 November 2026 (entry 57)
-------------------------------------------------------
At the end of a run this script writes its finish time, its passed, failed
and errors counts and the filters it was given to
.run_tests_cache/last_run.json, an ignored file, so that a landing check can
read that the run happened after an apply and what it counted, as it reads
pytest's .pytest_cache/v/cache/nodeids. Until then its count rested on
Viktor's silence alone (Viktor's ruling of 27 October 2026). A run whose
filter matches no file tests nothing and writes no record. A record that
cannot be written prints one line and leaves the exit code as it was: the
record is evidence about a run, never a reason for the run to fail.

TESTS THAT TAKE ARGUMENTS, added 9 December 2026 (entry 35)
-----------------------------------------------------------
This runner calls every test with no arguments. A test with a parameter that
has no default -- a pytest fixture such as tmp_path or monkeypatch, or the
values of a parametrize mark -- could only fail on its own signature, and
until entry 35 that TypeError was counted as an error beside the real ones,
31 of them at e0d1870. A real error arriving in the same change that removed
such a test left the count where it was. Now such a test is not called: it is
counted apart, as "not run", in the summary line and in the last-run record's
not_run, and pytest runs it. The errors count is the real errors alone, and a
green run exits 0. The parameters are read from the test's signature, never
from an exception's message, so a TypeError a test raises itself is still an
error. Viktor's ruling of 9 December 2026 (docs/PHASE7_DECISIONS.md, "Ruling,
9 December 2026 — entry 35 ...").

KNOWN LIMIT: logging output is not captured. The logging handlers bind to the
real sys.stderr when they are created, before any redirect is installed, so
`logger.info(...)` lines still appear inline. There are only a handful of them
per run, and they are usually the ones worth seeing.
"""

import contextlib
import datetime
import importlib.util
import inspect
import io
import json
import os
import sys
import traceback

ROOT = os.path.dirname(os.path.abspath(__file__))
TESTS = os.path.join(ROOT, "tests")

# Entry 57: where the last-run record goes. Read at the moment of writing,
# not bound at import, so a test can point it at a temporary directory.
LAST_RUN = os.path.join(ROOT, ".run_tests_cache", "last_run.json")

# How many trailing lines of a failing test's output to show. The interesting
# part of an engine panel is the decision at the bottom, so the tail is the
# useful end.
# Deliberately short. The assertion message is printed in full in the Failures
# section below; this is supplementary context, not the finding.
TAIL_LINES = 12

GREEN, RED, YELLOW, GREY, BOLD, RESET = (
    "\033[32m", "\033[31m", "\033[33m", "\033[90m", "\033[1m", "\033[0m"
)
if not sys.stdout.isatty():
    GREEN = RED = YELLOW = GREY = BOLD = RESET = ""


def load(path):
    name = os.path.splitext(os.path.basename(path))[0]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _run_one(fn, capture):
    """
    Call one test, returning (outcome, message, captured_output).

    outcome is "pass", "fail" or "error". Output is captured only when
    `capture` is true; the buffer is returned either way so callers do not have
    to special-case it.
    """
    buf = io.StringIO()
    redirect = contextlib.redirect_stdout(buf) if capture else contextlib.nullcontext()
    try:
        with redirect:
            fn()
        return "pass", "", buf.getvalue()
    except AssertionError as e:
        return "fail", str(e), buf.getvalue()
    except (KeyboardInterrupt, SystemExit):
        raise
    except BaseException as e:
        # Not `except Exception`. pytest.skip() raises Skipped, which pytest
        # deliberately makes a BaseException subclass rather than an Exception
        # subclass -- found 6 September 2026, the semantic document audit:
        # `except Exception` here let a skip crash the whole run instead of
        # counting as one file's problem, the first time a test skipped with
        # pytest importable but pandas_ta absent. This runner has no notion of
        # "skipped"; it becomes an error, as a fixture-taking test did until
        # entry 35 (9 December 2026), which counts those apart, uncalled.
        return "error", f"{type(e).__name__}: {e}", buf.getvalue()


def _required_arguments(fn):
    """
    Entry 35: the parameters a test needs and this runner cannot give it --
    every one with no default, which pytest fills from a fixture or a
    parametrize mark. Empty when the test can be called with no arguments.
    *args and **kwargs need nothing. A callable whose signature cannot be
    read is called as before.
    """
    try:
        sig = inspect.signature(fn)
    except (TypeError, ValueError):
        return []
    kinds = (inspect.Parameter.POSITIONAL_ONLY,
             inspect.Parameter.POSITIONAL_OR_KEYWORD,
             inspect.Parameter.KEYWORD_ONLY)
    return [p.name for p in sig.parameters.values()
            if p.kind in kinds and p.default is inspect.Parameter.empty]


def _print_captured(output, indent="      "):
    """Print the tail of a failing test's captured stdout."""
    lines = output.rstrip().splitlines()
    if not lines:
        return
    hidden = len(lines) - TAIL_LINES
    if hidden > 0:
        print(f"{indent}{GREY}... {hidden} earlier lines suppressed "
              f"(--show-output for all){RESET}")
        lines = lines[-TAIL_LINES:]
    for line in lines:
        print(f"{indent}{GREY}|{RESET} {line}")


def _write_last_run(passed, failed, errors, not_run, filters):
    """Write the last-run record (entry 57). Never raises on a write error."""
    record = {
        "finished": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "not_run": not_run,
        "filters": list(filters),
    }
    path = LAST_RUN
    tmp = path + ".tmp"
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(record, sort_keys=True) + "\n")
        os.replace(tmp, path)
    except OSError as e:
        print(f"{YELLOW}could not write the last-run record {path}: {e}{RESET}")


def main(argv):
    quiet = "-q" in argv
    show_output = "--show-output" in argv
    capture = not show_output
    filters = [a for a in argv if not a.startswith("-")]

    sys.path.insert(0, TESTS)
    sys.path.insert(0, ROOT)

    files = sorted(
        os.path.join(TESTS, f) for f in os.listdir(TESTS)
        if f.startswith("test_") and f.endswith(".py")
    )
    if filters:
        files = [f for f in files if any(k in os.path.basename(f) for k in filters)]

        # REQUESTED-RUN 6 MUTANT ESCAPE (GPT-6 Astra, round 5), 12 September 2026,
        # Section 7.3.
        # A filter matching zero files fell straight through the loop below
        # with passed=0, failed=[], errors=[] -- `1 if (failed or errors)
        # else 0` at the bottom then returns 0. A typo'd filter, in a CI step
        # or a habit of running `run_tests.py <name>` while renaming a file,
        # produced "0 passed 0 failed 0 errors" and a green exit code: a run
        # that tested nothing looks identical, to anything reading the exit
        # code alone, to a run where everything passed. Caught here, before
        # the loop, rather than by inference from the printed counts after it
        # -- the loop has no way to distinguish "ran zero tests because
        # nothing failed" from "ran zero tests because nothing matched".
        if not files:
            print(f"{RED}No test files matched filter: "
                  f"{' '.join(filters)}{RESET}")
            return 2

    passed, failed, errors, not_run = 0, [], [], []

    for path in files:
        rel = os.path.relpath(path, ROOT)
        try:
            mod = load(path)
        except (KeyboardInterrupt, SystemExit):
            raise
        except BaseException as e:
            # Not `except Exception` -- a module-level `pytest.importorskip()`
            # or `pytest.skip()` raises Skipped during this exec_module call,
            # and Skipped is a BaseException subclass for the same reason
            # noted in _run_one() above. Found alongside that one, same audit.
            errors.append((rel, f"could not load: {type(e).__name__}: {e}", ""))
            print(f"{RED}ERROR{RESET}  {rel}  (could not load: {e})")
            continue

        fns = [(n, getattr(mod, n)) for n in sorted(dir(mod))
               if n.startswith("test_") and callable(getattr(mod, n))]
        if not quiet:
            print(f"\n{BOLD}{rel}{RESET}  {GREY}({len(fns)} tests){RESET}")

        for name, fn in fns:
            needs = _required_arguments(fn)
            if needs:
                # Entry 35: not called. pytest runs it; called here with
                # nothing it could only fail on its own signature, and it
                # was counted as an error beside the real ones.
                not_run.append((rel, name, needs))
                if not quiet:
                    print(f"  {GREY}NOT RUN{RESET} {name}  "
                          f"(takes {', '.join(needs)}: pytest runs it)")
                continue

            outcome, msg, output = _run_one(fn, capture)

            if outcome == "pass":
                passed += 1
                if not quiet:
                    print(f"  {GREEN}PASS{RESET}  {name}")
                    if show_output:
                        _print_captured(output)
                continue

            if outcome == "fail":
                failed.append((rel, name, msg, output))
                if not quiet:
                    print(f"  {RED}FAIL{RESET}  {name}")
            else:
                errors.append((rel, f"{name}: {msg}", output))
                if not quiet:
                    print(f"  {YELLOW}ERROR{RESET} {name}  ({msg})")
                    if os.environ.get("VERBOSE"):
                        traceback.print_exc(file=sys.stderr)

            # A failing test's output is the one that is worth reading, so it
            # is printed next to the failure rather than held for the summary.
            if not quiet and output.strip():
                _print_captured(output)

    print(f"\n{BOLD}{'=' * 68}{RESET}")
    print(f"{GREEN}{passed} passed{RESET}   {RED}{len(failed)} failed{RESET}   "
          f"{YELLOW}{len(errors)} errors{RESET}   {GREY}{len(not_run)} not run{RESET}")

    if failed:
        print(f"\n{BOLD}Failures{RESET}")
        for rel, name, msg, _ in failed:
            print(f"\n  {RED}{rel}::{name}{RESET}")
            for line in msg.strip().splitlines():
                print(f"    {line}")

    if errors:
        print(f"\n{BOLD}Errors{RESET}")
        for rel, msg, _ in errors:
            print(f"  {YELLOW}{rel}{RESET}  {msg}")

    _write_last_run(passed, len(failed), len(errors), len(not_run), filters)

    return 1 if (failed or errors) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
