"""
docs/build/session_handover_check.py's section 7 -- the decision-log backup,
added 3 December 2026 (docs/PHASE7_DECISIONS.md, "Ruling, 3 December 2026 --
the backup keeps one committed copy of each live log ...", point (c)).

The rule itself is utils/decision_log_backup.py's findings(), tested in
tests/test_decision_log_backup.py. What is tested here is the check's own
part: that it loads that file from the repository it checks, says nothing
where there is nothing to back up (the throwaway repositories
tests/test_pre_push_hook.py builds have neither the tool nor a log), fails
closed where there are live logs it cannot check, and that a finding makes
main() exit 1 -- the exit code githooks/pre-push stops the push on.

No pytest fixtures: run_tests.py calls every test_* function with no
arguments (see that file's docstring). tempfile and a module loaded afresh
per test give the same isolation.
"""

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

from conftest import REPO_ROOT

CHECK_PATH = os.path.join(REPO_ROOT, "docs", "build", "session_handover_check.py")
TOOL_PATH = os.path.join(REPO_ROOT, "utils", "decision_log_backup.py")
NOW = datetime(2026, 12, 3, 8, 0, tzinfo=timezone.utc)
ADA = "phase7_decision_log_adausdt.jsonl"


def _load_check():
    spec = importlib.util.spec_from_file_location("phase7_handover_backup_test", CHECK_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _repo(with_tool=True):
    work = tempfile.mkdtemp(prefix="phase7_handover_backup_")
    for args in (["init", "-q"], ["config", "user.email", "test@example.com"],
                 ["config", "user.name", "test"], ["config", "core.autocrlf", "false"]):
        subprocess.run(["git", *args], cwd=work, capture_output=True, check=True)
    shutil.copyfile(os.path.join(REPO_ROOT, ".gitattributes"), os.path.join(work, ".gitattributes"))
    if with_tool:
        os.makedirs(os.path.join(work, "utils"))
        shutil.copyfile(TOOL_PATH, os.path.join(work, "utils", "decision_log_backup.py"))
    subprocess.run(["git", "add", "-A"], cwd=work, capture_output=True, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "initial"], cwd=work, capture_output=True, check=True)
    return work


def _log(work, days_ago):
    os.makedirs(os.path.join(work, "logs"), exist_ok=True)
    moment = NOW - timedelta(days=days_ago)
    with open(os.path.join(work, "logs", ADA), "ab") as f:
        f.write((json.dumps({"logged_at": moment.isoformat()}) + "\r\n").encode("utf-8"))


def test_a_repository_with_neither_tool_nor_logs_is_not_flagged():
    work = _repo(with_tool=False)
    try:
        assert _load_check().check_decision_log_backup(Path(work), NOW) == []
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_records_not_backed_up_within_seven_days_do_not_stop_the_push():
    work = _repo()
    try:
        _log(work, 6)
        assert _load_check().check_decision_log_backup(Path(work), NOW) == []
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_records_not_backed_up_past_seven_days_stop_it():
    work = _repo()
    try:
        _log(work, 8)
        problems = _load_check().check_decision_log_backup(Path(work), NOW)
        assert len(problems) == 1 and problems[0].startswith(f"{ADA}: 1 records not backed up")
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_the_rule_is_the_tool_in_the_repository_checked():
    """A tool that answers differently is obeyed: the check holds no rule of its own."""
    work = _repo()
    try:
        tool = os.path.join(work, "utils", "decision_log_backup.py")
        with open(tool, "a", encoding="utf-8") as f:
            f.write("\nMAX_UNBACKED_DAYS = 30\n")
        _log(work, 8)
        assert _load_check().check_decision_log_backup(Path(work), NOW) == []
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_live_logs_with_no_tool_to_check_them_stop_it():
    work = _repo(with_tool=False)
    try:
        _log(work, 0)
        problems = _load_check().check_decision_log_backup(Path(work), NOW)
        assert len(problems) == 1 and "is missing" in problems[0]
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_tool_that_fails_stops_it():
    work = _repo()
    try:
        tool = os.path.join(work, "utils", "decision_log_backup.py")
        with open(tool, "a", encoding="utf-8") as f:
            f.write("\nraise RuntimeError('broken on purpose')\n")
        problems = _load_check().check_decision_log_backup(Path(work), NOW)
        assert len(problems) == 1 and "broken on purpose" in problems[0]
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_backup_finding_makes_main_exit_one():
    """Every other section clean, section 7 flagged: the exit code the
    pre-push hook reads must be 1."""
    check = _load_check()
    check._repo_root = lambda start: Path(start)
    for name in ("check_working_tree", "check_ignored_files", "check_loose_delivery_files",
                 "check_hooks_path"):
        setattr(check, name, lambda root: [])
    check.check_staged_index = lambda root: ""
    check.check_readme_currency = lambda root: None
    calls = []
    check.check_decision_log_backup = lambda root: calls.append(root) or ["a log is behind"]
    saved = sys.argv
    sys.argv = ["session_handover_check.py", REPO_ROOT]
    try:
        try:
            check.main()
        except SystemExit as exit_:
            code = exit_.code
        else:
            code = None
    finally:
        sys.argv = saved
    assert calls == [Path(REPO_ROOT)]
    assert code == 1
