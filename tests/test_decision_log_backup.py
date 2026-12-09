"""
utils/decision_log_backup.py -- pins Viktor's ruling of 3 December 2026
(docs/PHASE7_DECISIONS.md, "Ruling, 3 December 2026 -- the backup keeps one
committed copy of each live log ..."), which replaced the dated snapshots of
the 11 September design:

  (a) one copy per log, replaced only when the live log extends the copy
      committed at HEAD byte for byte; a log that does not, and a backed-up
      log whose live file is gone, are refused;
  (b) the script stages each copy by name, checks git staged the bytes it
      wrote, and writes the commit message naming the staged tree;
  (c) findings(), which session_handover_check.py's section 7 runs on every
      push: a refusal, or a log holding records its copy lacks for more than
      seven days.

And Claude's decision of the same session: the failure logs are backed up as
the decision logs are.

Each test builds a throwaway git repository carrying the real .gitattributes,
so the -text rule the copies depend on is the one under test, and live logs
written with CRLF, as Viktor's are.

No pytest fixtures (monkeypatch, tmp_path) are used anywhere in this file.
run_tests.py is a fixture-free runner -- it calls every test_* function with
no arguments -- so a fixture parameter here would not fail loudly: the test
would not run there and would move the watched not-run count (an error until
entry 35, 9 December 2026). tempfile gives the same isolation without one.
"""

import ast
import json
import os
import shutil
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone

from conftest import REPO_ROOT

from core.decision_log import FAILURE_LOG_FILENAME, LOG_FILENAME
from utils import decision_log_backup as backup

NOW = datetime(2026, 12, 3, 8, 0, tzinfo=timezone.utc)
ADA = "phase7_decision_log_adausdt.jsonl"
FAILED = "phase7_failed_runs_adausdt.jsonl"
SEPTEMBER = "phase7_decision_log_aerousdt_20260906.jsonl"


def _run(args, cwd):
    return subprocess.run(
        args, cwd=cwd, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=120,
    )


def _git(cwd, *args):
    result = _run(["git", *args], cwd=cwd)
    assert result.returncode == 0, f"git {' '.join(args)} failed: {result.stderr}"
    return result.stdout.strip()


def _repo():
    """A throwaway repository with the real .gitattributes, one commit made."""
    work = tempfile.mkdtemp(prefix="phase7_backup_")
    _git(work, "init", "-q")
    _git(work, "config", "user.email", "test@example.com")
    _git(work, "config", "user.name", "test")
    _git(work, "config", "core.autocrlf", "false")
    shutil.copyfile(os.path.join(REPO_ROOT, ".gitattributes"), os.path.join(work, ".gitattributes"))
    _git(work, "add", ".gitattributes")
    _git(work, "commit", "-q", "-m", "initial")
    os.makedirs(os.path.join(work, "logs"))
    return work


def _record(days_ago, n):
    moment = NOW - timedelta(days=days_ago)
    return json.dumps({"logged_at": moment.isoformat(), "n": n}) + "\r\n"


def _write_log(work, name, text, mode="w"):
    with open(os.path.join(work, "logs", name), mode + "b") as f:
        f.write(text.encode("utf-8"))


def _read(path):
    with open(path, "rb") as f:
        return f.read()


def _commit_backup(work):
    result = backup.take_backup(root=work, now=NOW)
    assert result.exit_code == 0 and result.written, result.error
    _git(work, "commit", "-q", "-F", backup.MESSAGE_FILE)
    os.remove(os.path.join(work, backup.MESSAGE_FILE))
    return result


def _staged(work):
    return sorted(_git(work, "diff", "--cached", "--name-only").split())


def test_each_pattern_matches_the_name_the_engine_writes():
    """A rename in core/decision_log.py would otherwise leave a kind of log
    silently out of the backup."""
    for template in (LOG_FILENAME, FAILURE_LOG_FILENAME):
        name = template.format(symbol="blessusdt")
        assert backup._is_live_log_name(name), f"{name} is matched by no pattern in LIVE_LOG_GLOBS"
    assert not backup._is_live_log_name("phase7_state_BLESSUSDT_4h.json")
    assert not backup._is_live_log_name("phase7_engine.log")


def test_the_live_folder_is_the_one_core_config_names():
    """Read from core/config.py's source: the suite repoints config.LOG_DIR."""
    with open(os.path.join(REPO_ROOT, "core", "config.py"), encoding="utf-8") as f:
        tree = ast.parse(f.read())
    values = [node.value.value for node in tree.body
              if isinstance(node, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == "LOG_DIR" for t in node.targets)]
    assert len(values) == 1, values
    assert values[0].rstrip("/") == backup.LIVE_DIR


def test_a_first_backup_stages_every_decision_and_failure_log_as_its_bytes():
    work = _repo()
    try:
        ada = _record(30, 1) + _record(20, 2)
        failed = _record(10, 1)
        _write_log(work, ADA, ada)
        _write_log(work, FAILED, failed)

        result = backup.take_backup(root=work, now=NOW)

        assert result.exit_code == 0, result.error
        assert _staged(work) == [f"decision_log_backups/{ADA}", f"decision_log_backups/{FAILED}"]
        # The committed blob is the CRLF bytes themselves, not git's LF form.
        blob = subprocess.run(["git", "cat-file", "blob", f":decision_log_backups/{ADA}"],
                              cwd=work, capture_output=True).stdout
        assert blob == ada.encode("utf-8")
        assert _read(os.path.join(work, "decision_log_backups", FAILED)) == failed.encode("utf-8")
        assert result.tree == _git(work, "write-tree")
        message = _read(result.message_path).decode("utf-8")
        assert message.splitlines()[-1] == f"Verified-Tree: {result.tree}"
        assert b"\r" not in _read(result.message_path)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_grown_log_replaces_its_copy_and_only_it_is_staged():
    work = _repo()
    try:
        _write_log(work, ADA, _record(30, 1))
        _write_log(work, FAILED, _record(10, 1))
        _commit_backup(work)

        _write_log(work, ADA, _record(1, 2), mode="a")
        result = backup.take_backup(root=work, now=NOW)

        assert result.exit_code == 0, result.error
        assert _staged(work) == [f"decision_log_backups/{ADA}"]
        states = {s.name: s.status for s in result.states}
        assert states == {ADA: backup.EXTENDED, FAILED: backup.CURRENT}
        assert f"extended  {ADA}  1 -> 2 records" in _read(result.message_path).decode("utf-8")
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_log_that_does_not_begin_with_its_copy_is_refused_and_nothing_changes():
    """6 September's shape: records rewritten or removed in the live log."""
    work = _repo()
    try:
        _write_log(work, ADA, _record(30, 1) + _record(20, 2))
        _write_log(work, FAILED, _record(10, 1))
        _commit_backup(work)
        copy_before = _read(os.path.join(work, "decision_log_backups", ADA))

        _write_log(work, ADA, _record(30, 1) + _record(5, 3))
        _write_log(work, FAILED, _record(1, 2), mode="a")
        result = backup.take_backup(root=work, now=NOW)

        assert result.exit_code == 1
        assert [s.name for s in result.refused] == [ADA]
        assert result.written == [] and _staged(work) == []
        assert _read(os.path.join(work, "decision_log_backups", ADA)) == copy_before
        assert not os.path.exists(os.path.join(work, backup.MESSAGE_FILE))
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_force_replaces_a_refused_copy_and_its_message_says_so():
    work = _repo()
    try:
        _write_log(work, ADA, _record(30, 1) + _record(20, 2))
        _commit_backup(work)
        _write_log(work, ADA, _record(5, 3))

        result = backup.take_backup(root=work, force=True, now=NOW)

        assert result.exit_code == 0, result.error
        assert _staged(work) == [f"decision_log_backups/{ADA}"]
        message = _read(result.message_path).decode("utf-8")
        assert f"REPLACED  {ADA}" in message
        assert message.startswith("Decision-log backup: 1 replaced\n")
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_live_log_that_is_gone_is_refused_and_its_copy_kept():
    work = _repo()
    try:
        _write_log(work, ADA, _record(30, 1))
        _write_log(work, FAILED, _record(10, 1))
        _commit_backup(work)
        os.remove(os.path.join(work, "logs", ADA))
        _write_log(work, FAILED, _record(1, 2), mode="a")

        result = backup.take_backup(root=work, now=NOW)
        assert result.exit_code == 1
        assert [(s.name, s.status) for s in result.refused] == [(ADA, backup.LIVE_GONE)]
        assert _staged(work) == []

        forced = backup.take_backup(root=work, force=True, now=NOW)
        assert forced.exit_code == 0, forced.error
        assert _staged(work) == [f"decision_log_backups/{FAILED}"]
        assert os.path.isfile(os.path.join(work, "decision_log_backups", ADA))
        assert f"KEPT      {ADA}" in _read(forced.message_path).decode("utf-8")
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_nothing_is_written_while_something_else_is_staged():
    work = _repo()
    try:
        _write_log(work, ADA, _record(30, 1))
        with open(os.path.join(work, "other.txt"), "w") as f:
            f.write("x\n")
        _git(work, "add", "other.txt")

        result = backup.take_backup(root=work, now=NOW)

        assert result.exit_code == 1
        assert "already staged" in result.error and "other.txt" in result.error
        assert not os.path.exists(os.path.join(work, "decision_log_backups"))
        assert _staged(work) == ["other.txt"]
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_half_written_last_line_waits_for_the_next_backup():
    work = _repo()
    try:
        complete = _record(30, 1)
        _write_log(work, ADA, complete + '{"logged_at": "2026-12-03T07')

        result = backup.take_backup(root=work, now=NOW)

        assert result.exit_code == 0, result.error
        assert _read(os.path.join(work, "decision_log_backups", ADA)) == complete.encode("utf-8")
        _git(work, "commit", "-q", "-F", backup.MESSAGE_FILE)
        # Once that line is finished, the log extends its copy.
        _write_log(work, ADA, ':00:00+00:00"}\r\n', mode="a")
        assert [s.status for s in backup.review(work)] == [backup.EXTENDED]
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_current_copies_stage_nothing_and_write_no_message():
    work = _repo()
    try:
        _write_log(work, ADA, _record(30, 1))
        _commit_backup(work)

        result = backup.take_backup(root=work, now=NOW)

        assert result.exit_code == 0 and result.written == []
        assert [s.status for s in result.states] == [backup.CURRENT]
        assert not os.path.exists(os.path.join(work, backup.MESSAGE_FILE))
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_dry_run_writes_and_stages_nothing():
    work = _repo()
    try:
        _write_log(work, ADA, _record(30, 1))
        result = backup.take_backup(root=work, dry_run=True, now=NOW)
        assert [s.status for s in result.states] == [backup.NEW]
        assert not os.path.exists(os.path.join(work, "decision_log_backups"))
        assert _staged(work) == []
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_logs_under_pinned_and_other_files_are_not_backed_up():
    work = _repo()
    try:
        os.makedirs(os.path.join(work, "logs", "pinned"))
        with open(os.path.join(work, "logs", "pinned", ADA), "w") as f:
            f.write(_record(30, 1))
        _write_log(work, "phase7_engine.log", "a line\r\n")
        assert backup.review(work) == []
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_the_september_snapshot_is_neither_compared_nor_reported_gone():
    work = _repo()
    try:
        os.makedirs(os.path.join(work, "decision_log_backups"))
        shutil.copyfile(os.path.join(REPO_ROOT, "decision_log_backups", SEPTEMBER),
                        os.path.join(work, "decision_log_backups", SEPTEMBER))
        _git(work, "add", f"decision_log_backups/{SEPTEMBER}")
        _git(work, "commit", "-q", "-m", "september")
        assert backup.review(work) == []
        assert backup.findings(work, NOW) == []
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_log_is_overdue_only_past_seven_days_of_records_not_backed_up():
    work = _repo()
    try:
        _write_log(work, ADA, _record(30, 1))
        _commit_backup(work)
        boundary = NOW - timedelta(days=backup.MAX_UNBACKED_DAYS)

        _write_log(work, ADA, json.dumps({"logged_at": boundary.isoformat()}) + "\r\n", mode="a")
        assert backup.findings(work, NOW) == []
        assert backup.findings(work, NOW + timedelta(seconds=1)) != []

        # A newer record behind it changes nothing: the age is the oldest one's.
        _write_log(work, ADA, _record(0, 3), mode="a")
        lines = backup.findings(work, NOW + timedelta(seconds=1))
        assert len(lines) == 1 and lines[0].startswith(f"{ADA}: 2 records not backed up")
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_a_log_never_backed_up_is_overdue_from_its_first_record():
    work = _repo()
    try:
        _write_log(work, FAILED, _record(8, 1) + _record(1, 2))
        assert len(backup.findings(work, NOW)) == 1
        _write_log(work, ADA, _record(6, 1))
        assert [line.split(":")[0] for line in backup.findings(work, NOW)] == [FAILED]
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_an_unreadable_time_counts_as_overdue():
    """Its age cannot be shown to be within the limit, so the check fails closed."""
    work = _repo()
    try:
        _write_log(work, ADA, '{"n": 1}\r\n')
        lines = backup.findings(work, NOW)
        assert len(lines) == 1 and "unreadable time" in lines[0]
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_refusals_are_findings_whatever_their_age():
    work = _repo()
    try:
        _write_log(work, ADA, _record(1, 1) + _record(0, 2))
        _write_log(work, FAILED, _record(0, 1))
        _commit_backup(work)
        _write_log(work, ADA, _record(0, 3))
        os.remove(os.path.join(work, "logs", FAILED))
        lines = backup.findings(work, NOW)
        assert [line.split(":")[0] for line in lines] == [ADA, FAILED]
        assert "does not begin with its committed copy" in lines[0]
        assert "the live log is gone" in lines[1]
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_the_message_goes_through_the_real_commit_msg_hook():
    work = _repo()
    try:
        hook = os.path.join(work, "githooks", "commit-msg")
        os.makedirs(os.path.dirname(hook))
        shutil.copyfile(os.path.join(REPO_ROOT, "githooks", "commit-msg"), hook)
        os.chmod(hook, 0o755)
        _git(work, "config", "core.hooksPath", "githooks")
        _write_log(work, ADA, _record(30, 1))
        _write_log(work, FAILED, _record(10, 1))

        result = backup.take_backup(root=work, now=NOW)
        committed = _run(["git", "commit", "-F", backup.MESSAGE_FILE], cwd=work)

        assert committed.returncode == 0, committed.stderr
        assert "the one Verified-Tree names" in committed.stderr
        assert _git(work, "rev-parse", "HEAD^{tree}") == result.tree
    finally:
        shutil.rmtree(work, ignore_errors=True)


def test_the_repository_stores_backup_copies_as_bytes():
    """The real repository's rule, read through git: a copy is -text, and the
    September snapshot keeps the text=auto it was committed under."""
    copy = _git(REPO_ROOT, "check-attr", "text", "--", f"decision_log_backups/{ADA}")
    failed = _git(REPO_ROOT, "check-attr", "text", "--", f"decision_log_backups/{FAILED}")
    september = _git(REPO_ROOT, "check-attr", "text", "--", f"decision_log_backups/{SEPTEMBER}")
    assert copy.endswith(": text: unset"), copy
    assert failed.endswith(": text: unset"), failed
    assert september.endswith(": text: auto"), september
