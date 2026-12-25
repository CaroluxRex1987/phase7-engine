"""
Lands one delivered patch: applies it, tests it, commits it and pushes it, and
stops at the first thing that is not as the commit message says.

Written 25 December 2026, for Viktor's ruling of 24 December on less paperwork.
It takes the place of the command list he ran by hand, nine to thirteen commands
a delivery, each with an output to compare by eye.

    python docs/build/land.py <name>
    python docs/build/land.py <name> --live-run-read

<name>.patch and <name>_commit_message.txt lie in the repository's root. The
message carries what was verified before delivery, one line each:

    Verified-Tree: <the git hash of the tree>        githooks/commit-msg reads it too
    Verified-Tests: <the end of pytest's last line>  such as "1258 passed"
    Verified-Code-Hash: <code_hash>

What it does, in order:

 1. Reads that nothing else is going on: branch master, nothing unpushed, nothing
    changed, and nothing the pre-push hook would stop on, such as another file left
    in the folder or a backup of the decision logs that is due. The hook asks too,
    but only once the commit exists.
 2. Applies the patch with --index. The tree must be the one the message names,
    and nothing may lie beside it. That one comparison covers every file.
 3. code_hash must be the message's.
 4. pytest, with several workers when pytest-xdist is there. Its last line must
    be the message's, and the tests may leave nothing changed behind.
 5. If code_hash is not the one of the commit before, IT STOPS HERE, on purpose:
    the live run comes before the commit, and Claude reads its record. Then the
    second form goes on, and only when a live record carries the new code_hash.
 6. Commits, with the hook. Removes the two files. Pushes, with the hook. Reads
    that GitHub has the commit.

It can be run again after any stop: it finds out for itself how far the last one
got, and tests that passed on this very tree are not run twice. It never forces,
never skips a hook, never takes a patch back and never edits a file. What it did
is in .run_tests_cache/last_landing.json, which a landing check reads.

Exit 0: landed. 1: something differs. 2: it waits for the live run.
"""

import argparse
import contextlib
import datetime
import glob
import importlib.util
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tarfile
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORKERS = 4
RECORD = os.path.join(".run_tests_cache", "last_landing.json")
HASH_CODE = ("import sys; sys.path.insert(0, sys.argv[1]); sys.dont_write_bytecode = True\n"
             "from core.code_fingerprint import code_fingerprint\n"
             "print(code_fingerprint(sys.argv[1])['code_hash'])")


class Stop(Exception):
    """Something is not as the message says. Nothing after it was done."""


class Wait(Exception):
    """The one stop that is part of the procedure: the live run."""


def git(*args):
    done = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if done.returncode:
        raise Stop(f"git {' '.join(args[:3])} failed:\n{done.stderr.strip()}")
    return done.stdout


def say(text):
    print(f"land: {text}", flush=True)


def verified(message, name, form):
    """The value of the message's one `Verified-<name>:` line."""
    found = re.findall(rf"(?m)^Verified-{name}: (.*)$", message)
    if len(found) != 1 or not re.fullmatch(form, found[0]):
        raise Stop(f"the message has no single, well-formed Verified-{name}: line")
    return found[0]


def beside_the_index():
    """What `git status` shows that is not simply staged."""
    lines = git("status", "--porcelain", "--untracked-files=all").splitlines()
    return [line for line in lines if line[1] != " " or line[0] == "?"]


def code_hash(tree):
    """code_hash of a tree, by its own core/code_fingerprint.py, outside the folder."""
    packed = subprocess.run(["git", "archive", tree], cwd=ROOT, capture_output=True, check=True)
    with tempfile.TemporaryDirectory(prefix="phase7_land_") as folder:
        with tarfile.open(fileobj=io.BytesIO(packed.stdout)) as tar:
            tar.extractall(folder, filter="data")
        done = subprocess.run([sys.executable, "-c", HASH_CODE, folder], cwd=folder,
                              capture_output=True, text=True)
    if done.returncode:
        raise Stop(f"code_hash could not be computed:\n{done.stderr.strip()[-600:]}")
    return done.stdout.strip()


def record():
    try:
        with open(os.path.join(ROOT, RECORD), encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def write_record(**fields):
    path = os.path.join(ROOT, RECORD)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({**fields, "written": now}, fh, sort_keys=True)
        fh.write("\n")


def run_the_tests():
    """pytest on the working tree, shown as it runs. The end of its last line."""
    command = [sys.executable, "-m", "pytest", "-q", "--color=no"]
    if importlib.util.find_spec("xdist"):
        command += ["-n", str(min(WORKERS, os.cpu_count() or 1))]
    say("the tests, a few minutes: " + " ".join(command[2:]))
    seen = b""
    with subprocess.Popen(command, cwd=ROOT, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT) as running:
        while chunk := os.read(running.stdout.fileno(), 4096):
            seen += chunk
            sys.stdout.buffer.write(chunk)
            sys.stdout.buffer.flush()
    ends = re.findall(r"(?m)^=*\s*(\d+ \w+.*?) in [\d.]+s\b", seen.decode("utf-8", "replace"))
    if running.returncode or not ends:
        raise Stop(f"pytest ended with exit code {running.returncode}: "
                   f"{ends[-1] if ends else 'no last line to read'}")
    return ends[-1]


def live_records(new_hash):
    """The live decision records that carry this code_hash, newest last."""
    found = []
    for path in glob.glob(os.path.join(ROOT, "logs", "phase7_decision_log_*.jsonl")):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                if new_hash in line:
                    row = json.loads(line)
                    if row["decision"]["provenance"].get("code_hash") == new_hash:
                        found.append((row["logged_at"], row["decision"]["symbol"],
                                      row["decision"]["exit"]["action"]))
    return sorted(found)


def nothing_the_push_would_stop_on(name):
    """The pre-push hook's own questions, asked before the commit and not after it:
    other files left in the folder, the hooks switched on, the logs' backup."""
    path = os.path.join(ROOT, "docs", "build", "session_handover_check.py")
    spec = importlib.util.spec_from_file_location("phase7_land_handover", path)
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    root, ours = pathlib.Path(ROOT), (f"{name}.patch", f"{name}_commit_message.txt")
    with contextlib.redirect_stdout(io.StringIO()):
        left = {line[3:] for line in check.check_ignored_files(root)}
        left |= {str(path.relative_to(root)) for path in check.check_loose_delivery_files(root)}
        hooks = check.check_hooks_path(root)
        backup = check.check_decision_log_backup(root)
    if left - set(ours):
        raise Stop("other files lie in the folder: " + ", ".join(sorted(left - set(ours))))
    if hooks:
        raise Stop("the hooks are not switched on in this clone: " + " ".join(hooks))
    if backup:
        raise Stop("the backup of the decision logs is due and comes first "
                   "(decision_log_backups/README.md); its commit changes the tree, so tell "
                   "Claude, who builds the message again:\n" + "\n".join(backup))


def land(name, live_run_read=False):
    patch = os.path.join(ROOT, f"{name}.patch")
    message_path = os.path.join(ROOT, f"{name}_commit_message.txt")
    if not os.path.exists(message_path):
        raise Stop(f"{name}_commit_message.txt is not in the folder")
    with open(message_path, encoding="utf-8", newline="") as fh:
        message = fh.read()
    tree = verified(message, "Tree", r"[0-9a-f]{40}")
    tests = verified(message, "Tests", r"\d+ \w+.*")
    new_hash = verified(message, "Code-Hash", r"[0-9a-f]{64}")

    if git("rev-parse", "--abbrev-ref", "HEAD").strip() != "master":
        raise Stop("the branch is not master")
    committed = git("rev-parse", "HEAD^{tree}").strip() == tree
    if committed and git("log", "-1", "--format=%B").strip() != message.strip():
        raise Stop("the last commit has this tree and another message")
    if not committed:
        if git("rev-parse", "HEAD") != git("rev-parse", "origin/master"):
            raise Stop("master and origin/master are not the same commit; "
                       "something is not pushed, or not fetched")
        nothing_the_push_would_stop_on(name)
        if git("write-tree").strip() == git("rev-parse", "HEAD^{tree}").strip():
            if git("status", "--porcelain").strip():
                raise Stop("the folder has changes of its own:\n" + git("status", "--short"))
            if not os.path.exists(patch):
                raise Stop(f"{name}.patch is not in the folder")
            git("apply", "--index", "--check", patch)
            git("apply", "--index", patch)
            say("applied")
        if git("write-tree").strip() != tree:
            raise Stop(f"the staged tree is {git('write-tree').strip()}, the message names {tree}")
        if beside_the_index():
            raise Stop("beside the patch the folder has:\n" + "\n".join(beside_the_index()))
        say(f"the tree is {tree}, the one the message names")

        got = code_hash(tree)
        if got != new_hash:
            raise Stop(f"code_hash is {got}, the message names {new_hash}")
        moved = got != code_hash("HEAD")
        say(f"code_hash is {got[:8]}…, the message's, "
            + ("and MOVES" if moved else "and does not move"))

        last = record()
        if last.get("tree") == tree and last.get("tests") == tests:
            say(f"the tests passed on this tree at {last['written']}: {tests}")
        else:
            ended = run_the_tests()
            if ended != tests:
                raise Stop(f"the tests ended with \"{ended}\", the message has \"{tests}\"")
            if git("write-tree").strip() != tree or beside_the_index():
                raise Stop("the tests changed the folder:\n" + "\n".join(beside_the_index()))
            write_record(tree=tree, tests=tests, code_hash=got, name=name)
            say(f"the tests: {tests}")

        if moved:
            runs = live_records(new_hash)
            if not runs:
                raise Wait("code_hash moves, so the live run comes now, before the commit. Make it, "
                           "and tell Claude. Nothing is committed.")
            say(f"live records with it: {len(runs)}, the newest {runs[-1]}")
            if not live_run_read:
                raise Wait("Claude reads that record before the commit. Nothing is committed.")

        if subprocess.run(["git", "commit", "-q", "-F", message_path], cwd=ROOT).returncode:
            raise Stop("the commit did not go through; nothing is committed")
        if git("rev-parse", "HEAD^{tree}").strip() != tree:
            raise Stop("the commit's tree is not the one the message names")
    say(f"committed: {git('log', '-1', '--format=%h %s').strip()}")

    if os.path.exists(patch):
        os.remove(patch)
    # The pre-push hook stops on a delivery file, so the message is held here across
    # the push and written back if that fails: this script needs it to go on.
    os.remove(message_path)
    if subprocess.run(["git", "push", "-q", "origin", "master"], cwd=ROOT).returncode:
        with open(message_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(message)
        raise Stop("the push did not go through; the commit is made and not pushed")
    tip = git("rev-parse", "HEAD").strip()
    if git("ls-remote", "origin", "refs/heads/master").split()[:1] != [tip]:
        raise Stop("GitHub's master is not this commit")
    write_record(tree=tree, tests=tests, code_hash=new_hash, name=name, landed=tip)
    say(f"LANDED: {tip} is on GitHub")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Lands one delivered patch; see the docstring.")
    parser.add_argument("name", help="the patch's name, without .patch")
    parser.add_argument("--live-run-read", action="store_true",
                        help="Claude has read the live run's record")
    args = parser.parse_args(argv)
    try:
        land(args.name, args.live_run_read)
    except Stop as stop:
        say(f"STOPPED. {stop}")
        return 1
    except Wait as wait:
        say(f"WAITING. {wait}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
