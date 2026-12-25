"""
docs/build/land.py, the script that lands a delivery (ruling of 24 December 2026
on less paperwork).

It commits and pushes, so what is checked is git's own behaviour: each test
lands, or fails to land, a patch in a throwaway repository with a bare one as
its GitHub, with the real hooks, the real handover check and the real
code_hash. "Nothing was committed" is read from both of them, never from what
the script printed. The first test is the control: the same delivery goes
through when nothing is wrong with it.

Not tested: `git ls-remote` naming another commit right after a push that went
through, which no local repository can be made to do.

No fixtures: run_tests.py calls every test_* with no arguments.
"""

import contextlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

from conftest import REPO_ROOT

COPIED = ("docs/build/land.py", "docs/build/session_handover_check.py", "githooks/commit-msg",
          "githooks/pre-push", "core/code_fingerprint.py", "utils/decision_log_backup.py", ".gitignore")
ENV = {k: v for k, v in os.environ.items() if not k.startswith(("PYTEST_", "GIT_"))}
ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
ONE, TWO = "def test_one():\n    pass\n", "\n\ndef test_two():\n    pass\n"


def _run(args, cwd):
    return subprocess.run(args, cwd=cwd, env=ENV, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=180)


def _git(cwd, *args):
    done = _run(["git", *args], cwd)
    assert done.returncode == 0, (args, done.stderr)
    return done.stdout.strip()


def _write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


class Repo:
    def __init__(self, top):
        self.github, self.root = os.path.join(top, "github.git"), os.path.join(top, "work")
        _run(["git", "init", "-q", "--bare", "-b", "master", self.github], top)
        _run(["git", "init", "-q", "-b", "master", self.root], top)
        for rel in COPIED:
            target = os.path.join(self.root, rel)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            shutil.copy(os.path.join(REPO_ROOT, rel), target)
        for hook in ("commit-msg", "pre-push"):
            os.chmod(os.path.join(self.root, "githooks", hook), 0o755)
        self.write("core/__init__.py", "")
        self.write("engine.py", "LINE = 50\n")
        self.write("README.md", "The engine.\n")
        self.write("tests/test_toy.py", ONE)
        for key, value in (("user.name", "Test"), ("user.email", "t@example.com")):
            _git(self.root, "config", key, value)
        _git(self.root, "add", ".")
        # In the index too: git on Windows does not read the bit off the file.
        _git(self.root, "update-index", "--chmod=+x", "githooks/commit-msg", "githooks/pre-push")
        _git(self.root, "commit", "-q", "-m", "first")
        _git(self.root, "remote", "add", "origin", self.github)
        _git(self.root, "push", "-q", "-u", "origin", "master")
        _git(self.root, "config", "core.hooksPath", "githooks")
        self.first = self.tip()

    def write(self, rel, text):
        _write(os.path.join(self.root, rel), text)

    def tip(self):
        return _git(self.root, "rev-parse", "HEAD")

    def pushed(self):
        return _git(self.github, "rev-parse", "master")

    def has(self, rel):
        return os.path.exists(os.path.join(self.root, rel))

    def deliver(self, changes, tests="2 passed", tree=None, code_hash=None):
        """Build the patch in a clone, as a session does, and put it in the folder."""
        with tempfile.TemporaryDirectory() as folder:
            clone = os.path.join(folder, "clone")
            _git(folder, "clone", "-q", self.github, clone)
            for rel, text in changes.items():
                _write(os.path.join(clone, rel), text)
            _git(clone, "add", ".")
            self.write("change.patch", _git(clone, "diff", "--cached") + "\n")
            tree = tree or _git(clone, "write-tree")
            got = _run([sys.executable, "-c", "from core.code_fingerprint import code_fingerprint as c;"
                        "print(c()['code_hash'])"], clone).stdout.strip()
        self.hash = got
        self.write("change_commit_message.txt",
                   f"A change\n\nWhat it is.\n\nVerified-Tests: {tests}\nVerified-Code-Hash: "
                   f"{code_hash or got}\nVerified-Tree: {tree}\n")

    def land(self, *more):
        return _run([sys.executable, "docs/build/land.py", "change", *more], self.root)

    def nothing_was_committed(self):
        return self.tip() == self.pushed() == self.first


@contextlib.contextmanager
def _repo():
    with tempfile.TemporaryDirectory() as top:
        yield Repo(top)


def _stopped(repo, saying, *more, code=1):
    done = repo.land(*more)
    assert done.returncode == code and saying in done.stdout, (done.returncode, done.stdout, done.stderr)
    assert repo.nothing_was_committed()
    return done.stdout


DOCS = {"tests/test_toy.py": ONE + TWO, "README.md": "The engine, described.\n"}
ENGINE = {"tests/test_toy.py": ONE + TWO, "engine.py": "LINE = 60\n"}


def test_a_delivery_that_is_as_its_message_says_lands():
    with _repo() as repo:
        repo.deliver(DOCS)
        done = repo.land()
        assert done.returncode == 0 and "LANDED" in done.stdout, (done.stdout, done.stderr)
        assert repo.tip() == repo.pushed() != repo.first
        assert _git(repo.root, "log", "-1", "--format=%s") == "A change"
        assert not repo.has("change.patch") and not repo.has("change_commit_message.txt")
        assert _git(repo.root, "status", "--porcelain") == ""
        with open(os.path.join(repo.root, ".run_tests_cache", "last_landing.json")) as fh:
            kept = json.load(fh)
        assert (kept["landed"], kept["tests"], kept["code_hash"]) == (repo.tip(), "2 passed", repo.hash)


def test_another_tree_stops_it():
    with _repo() as repo:
        repo.deliver(DOCS, tree="0" * 40)
        _stopped(repo, "the message names " + "0" * 40)


def test_another_code_hash_stops_it():
    with _repo() as repo:
        repo.deliver(DOCS, code_hash="0" * 64)
        _stopped(repo, "code_hash is")


def test_another_count_and_a_failing_test_stop_it():
    with _repo() as repo:
        repo.deliver(DOCS, tests="3 passed")
        _stopped(repo, 'the tests ended with "2 passed", the message has "3 passed"')
    with _repo() as repo:
        repo.deliver({"tests/test_toy.py": ONE + "\n\ndef test_two():\n    assert False\n"})
        _stopped(repo, "pytest ended with exit code 1: 1 failed, 1 passed")


def test_a_test_that_leaves_a_file_behind_stops_it():
    with _repo() as repo:
        repo.deliver({"tests/test_toy.py": ONE + "\n\ndef test_two():\n    open('left.txt', 'w').close()\n"})
        _stopped(repo, "?? left.txt")


def test_a_message_without_its_three_lines_stops_it_before_the_patch():
    with _repo() as repo:
        repo.deliver(DOCS)
        path = os.path.join(repo.root, "change_commit_message.txt")
        with open(path, encoding="utf-8") as fh:
            lines = fh.readlines()
        for name in ("Tree", "Tests", "Code-Hash"):
            _write(path, "".join(l for l in lines if not l.startswith(f"Verified-{name}:")))
            _stopped(repo, f"Verified-{name}: line")
            assert _git(repo.root, "status", "--porcelain") == ""


def test_whatever_else_is_going_on_stops_it_before_the_patch():
    with _repo() as repo:
        repo.deliver(DOCS)
        repo.write("notes.txt", "mine\n")
        _stopped(repo, "?? notes.txt")
        os.remove(os.path.join(repo.root, "notes.txt"))
        for left in ("other.patch", "other_commit_message.txt", "docs/evidence.json"):
            repo.write(left, "")
            _stopped(repo, f"other files lie in the folder: {left}")
            os.remove(os.path.join(repo.root, left))
        _git(repo.root, "config", "--unset", "core.hooksPath")
        _stopped(repo, "the hooks are not switched on")
        _git(repo.root, "config", "core.hooksPath", "githooks")
        repo.write("logs/phase7_decision_log_btcusdt.jsonl",
                   '{"logged_at": "2026-01-01T00:00:00+00:00"}\n')
        _stopped(repo, "backup of the decision logs is due")
        shutil.rmtree(os.path.join(repo.root, "logs"))
        assert "engine, described" not in open(os.path.join(repo.root, "README.md")).read()
        _git(repo.root, "-c", "core.hooksPath=/dev/null", "commit", "-q", "--allow-empty", "-m", "mine")
        done = repo.land()
        assert done.returncode == 1 and "not the same commit" in done.stdout, done.stdout
        assert repo.pushed() == repo.first


def test_a_moved_code_hash_waits_for_the_live_run_and_for_claude():
    with _repo() as repo:
        repo.deliver(ENGINE)
        out = _stopped(repo, "the live run comes now", code=2)
        assert "MOVES" in out and "the tests, a few minutes" in out
        _stopped(repo, "the live run comes now", "--live-run-read", code=2)
        row = {"logged_at": "2999-01-01T00:00:00+00:00", "decision": {
            "symbol": "TESTUSDT", "exit": {"action": "WAIT"}, "provenance": {"code_hash": "0" * 64}}}
        log = "logs/phase7_decision_log_testusdt.jsonl"
        repo.write(log, json.dumps(row) + "\n")
        _stopped(repo, "the live run comes now", "--live-run-read", code=2)
        row["decision"]["provenance"]["code_hash"] = repo.hash
        repo.write(log, json.dumps(row) + "\n")
        out = _stopped(repo, "Claude reads that record", code=2)
        assert "TESTUSDT" in out and "the tests passed on this tree at" in out
        done = repo.land("--live-run-read")
        assert done.returncode == 0 and repo.pushed() == repo.tip() != repo.first, (done.stdout, done.stderr)


def test_a_push_that_fails_leaves_the_commit_and_the_next_run_goes_on():
    with _repo() as repo:
        repo.deliver(DOCS)
        os.rename(repo.github, repo.github + ".away")
        done = repo.land()
        assert done.returncode == 1 and "the push did not go through" in done.stdout, (done.stdout, done.stderr)
        assert repo.tip() != repo.first and repo.has("change_commit_message.txt")
        os.rename(repo.github + ".away", repo.github)
        done = repo.land()
        assert done.returncode == 0 and repo.pushed() == repo.tip(), (done.stdout, done.stderr)
        assert not repo.has("change_commit_message.txt")
