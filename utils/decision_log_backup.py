"""
Keeps one committed copy of every live decision log and failure log.

WHY THIS EXISTS

`logs/` is gitignored (see core/config.py's LOG_DIR and .gitignore), so
`logs/phase7_decision_log_<symbol>.jsonl` -- the record Constitution Item 5
and Item 6 lean on -- has no second copy anywhere by default. That was
discovered the hard way on 6 September, when the test suite was found to be
writing into and once deleting that exact file (fixed at `fc35a2f`); the only
reason that day's record survives at all is an ad-hoc manual copy someone
happened to make first.

Ruled by Viktor, 11 September 2026 ("Rulings, 11 September 2026", item 2):
keep what the suite wrote rather than pruning it, and take committed dated
snapshots (option B) rather than relying on an ad-hoc step each time, with
automation if it is available. Built on 12 September as a command run at his
discretion, at session end.

WHAT CHANGED ON 3 DECEMBER 2026, AND WHY

That morning, bringing entry 24's open question (are the failure logs backed
up?), Claude found the command had never been run since it was built: the
only snapshot on his disk or in any commit was the 6 September copy placed by
hand, so eleven live logs -- the forward measurement since 17 October among
them -- had no second copy. Nothing ran the command or reminded anyone of it,
and since 27 October the commit-msg hook stopped any commit whose message has
no Verified-Tree: line, which a snapshot commit made by hand did not have.

Viktor's ruling of 08:49 on 3 December 2026, by agreeing to Claude's
suggestion (docs/PHASE7_DECISIONS.md, "Ruling, 3 December 2026 -- the backup
keeps one committed copy of each live log ..."):

  (a) one copy per log, under the log's own name in decision_log_backups/,
      replaced only when the live log extends the committed copy byte for
      byte; a live log that does not is refused, and so is a backed-up log
      whose live file is gone. git keeps every committed version with its
      date, so each backup commit is the dated snapshot the 11 September
      ruling asked for, and the refusal is what would have caught
      6 September's loss.
  (b) this script stages each copy by name, checks that git staged exactly
      the bytes it wrote, and writes the commit message with its
      Verified-Tree: line, so the backup is committed with `git commit -F`
      and no override.
  (c) docs/build/session_handover_check.py's section 7 stops a push when a
      live log has held, for more than MAX_UNBACKED_DAYS, records its
      committed copy lacks, and on any refusal -- overdue() and findings()
      below are its rule, kept here so the script and the check cannot
      disagree.

And Claude's decision of the same session, his to reverse: the failure logs
of entry 24 (phase7_failed_runs_<symbol>.jsonl) are backed up as the decision
logs are. Each is the only record of a run that ended in an error; the
reasons that gave the decision log a second copy hold for it word for word.

WHAT IS COMPARED

"The backup" is the copy committed at HEAD, read from git, not the file in
the working tree: what HEAD holds is what a push puts on GitHub. Copies are
stored as bytes (.gitattributes gives decision_log_backups/*.jsonl -text), so
the committed copy of a CRLF log on Windows is the log's own bytes on every
platform, and a log that only grew begins with it exactly.

A live log's last line is copied only once it is complete: bytes after its
last newline are a record still being written, and are left for the next
backup.

WHAT IT DOES NOT DO

It does not touch the live logs, commit, or push: the commit and the push are
Viktor's. Records under logs/pinned/ are not backed up -- they are runs on
pinned data, not live ones; the 11 September design copied the live logs
only, and the ruling of 3 December did not change that. It does not tag the
suite-written records inside the AERO log as suite output -- a separate,
un-built piece of the 11 September ruling. The 6 September snapshot of the
earlier design stays as it is, neither compared nor reported gone. See
decision_log_backups/README.md.
"""

import argparse
import fnmatch
import json
import os
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Where the engine writes its live logs, relative to the repository's root:
# core/config.py's LOG_DIR = "logs/", which main.py resolves from its own
# folder. Named here rather than read from config, whose LOG_DIR the test
# suite points at a temporary folder (fc35a2f); tests/test_decision_log_backup.py
# checks the two agree. Not imported either, so that loading this file -- as
# session_handover_check.py does on every push -- imports nothing of the engine.
LIVE_DIR = "logs"

BACKUP_DIR = "decision_log_backups"

# The two kinds of live log. Written out rather than built from
# core/decision_log.py's LOG_FILENAME = "phase7_decision_log_{symbol}.jsonl"
# and FAILURE_LOG_FILENAME = "phase7_failed_runs_{symbol}.jsonl", so that a
# rename there is something a reader of this file notices;
# tests/test_decision_log_backup.py checks that each pattern matches the name
# the engine writes.
LIVE_LOG_GLOBS = (
    "phase7_decision_log_*.jsonl",
    "phase7_failed_runs_*.jsonl",
)

# The one snapshot of the 11 September design, taken by hand on 6 September.
# Its name matches the first pattern but it copies no live log of that name,
# so it is left out of the comparison rather than reported as a backup whose
# live log is gone. No dated snapshot is written any more, so this list does
# not grow.
EARLIER_DESIGN_SNAPSHOTS = (
    "phase7_decision_log_aerousdt_20260906.jsonl",
)

# Viktor's ruling of 3 December 2026, (c): how long a live log may hold
# records its committed copy lacks before a push stops. Claude's number, his
# to tune.
MAX_UNBACKED_DAYS = 7

# Written at the repository's root. .gitignore ignores *_commit_message.txt,
# so it cannot be staged by accident, and session_handover_check.py's
# section 3 stops a push while it is still on disk.
MESSAGE_FILE = "decision_log_backup_commit_message.txt"

NEW = "new"
EXTENDED = "extended"
CURRENT = "current"
EMPTY = "empty"
DIVERGED = "diverged"
LIVE_GONE = "live log gone"

REFUSALS = (DIVERGED, LIVE_GONE)


@dataclass
class LogState:
    name: str
    status: str
    live_bytes: bytes = b""
    backup_records: int = 0
    live_records: int = 0
    first_unbacked_at: object = None   # a datetime, or None if unreadable
    first_unbacked_text: str = ""

    @property
    def unbacked_records(self):
        return self.live_records - self.backup_records if self.status in (NEW, EXTENDED) else 0


@dataclass
class BackupResult:
    states: list = field(default_factory=list)
    written: list = field(default_factory=list)
    refused: list = field(default_factory=list)
    replaced: list = field(default_factory=list)
    tree: str = ""
    message_path: str = ""
    error: str = ""

    @property
    def exit_code(self):
        return 1 if (self.error or self.refused) else 0


def _git(root, *args, binary=False):
    return subprocess.run(
        ["git", *args], cwd=root, capture_output=True,
        **({} if binary else {"text": True, "encoding": "utf-8", "errors": "replace"}),
    )


def _rel(name):
    return f"{BACKUP_DIR}/{name}"


def _is_live_log_name(name):
    return any(fnmatch.fnmatchcase(name, pattern) for pattern in LIVE_LOG_GLOBS)


def _complete_lines(data):
    return data[: data.rfind(b"\n") + 1]


def _records(data):
    return data.count(b"\n")


def _logged_at(line):
    """The record's logged_at as an aware UTC datetime, or None."""
    try:
        value = json.loads(line.decode("utf-8")).get("logged_at")
        moment = datetime.fromisoformat(value)
    except Exception:
        return None
    if moment.tzinfo is None:
        return None
    return moment.astimezone(timezone.utc)


def _committed_names(root):
    result = _git(root, "ls-tree", "--name-only", "HEAD", f"{BACKUP_DIR}/")
    if result.returncode != 0:
        return set()
    names = {line.rsplit("/", 1)[-1] for line in result.stdout.splitlines() if line}
    return {n for n in names if _is_live_log_name(n) and n not in EARLIER_DESIGN_SNAPSHOTS}


def _committed_copy(root, name):
    result = _git(root, "cat-file", "blob", f"HEAD:{_rel(name)}", binary=True)
    return result.stdout if result.returncode == 0 else None


def review(root=None):
    """Each live log against its copy committed at HEAD, sorted by name."""
    root = root if root is not None else REPO_ROOT
    live_dir = os.path.join(root, LIVE_DIR)
    live_names = set()
    if os.path.isdir(live_dir):
        live_names = {
            n for n in os.listdir(live_dir)
            if _is_live_log_name(n) and os.path.isfile(os.path.join(live_dir, n))
        }
    committed = _committed_names(root)

    states = []
    for name in sorted(live_names | committed):
        backup = _committed_copy(root, name) if name in committed else None
        if name not in live_names:
            states.append(LogState(name, LIVE_GONE, backup_records=_records(backup or b"")))
            continue
        with open(os.path.join(live_dir, name), "rb") as f:
            live = _complete_lines(f.read())
        state = LogState(name, "", live_bytes=live, live_records=_records(live))
        if backup is None:
            state.status = EMPTY if not live else NEW
        else:
            state.backup_records = _records(backup)
            if live == backup:
                state.status = CURRENT
            elif live.startswith(backup):
                state.status = EXTENDED
            else:
                state.status = DIVERGED
        if state.status in (NEW, EXTENDED):
            first = live[len(backup or b""):].split(b"\n", 1)[0]
            state.first_unbacked_at = _logged_at(first)
            state.first_unbacked_text = first[:120].decode("utf-8", "replace")
        states.append(state)
    return states


def overdue(state, now):
    """True when the log has held records its committed copy lacks for more
    than MAX_UNBACKED_DAYS -- or when the first such record's logged_at
    cannot be read, since its age then cannot be shown to be within it."""
    if state.status not in (NEW, EXTENDED):
        return False
    if state.first_unbacked_at is None:
        return True
    return now - state.first_unbacked_at > timedelta(days=MAX_UNBACKED_DAYS)


def findings(root=None, now=None):
    """What stops a push: every refusal, and every overdue log. One line each."""
    now = now if now is not None else datetime.now(timezone.utc)
    lines = []
    for state in review(root):
        if state.status == DIVERGED:
            lines.append(
                f"{state.name}: the live log does not begin with its committed copy "
                f"({state.live_records} records live, {state.backup_records} backed up) -- "
                f"records were changed or removed; consult before anything else"
            )
        elif state.status == LIVE_GONE:
            lines.append(
                f"{state.name}: the live log is gone; its committed copy "
                f"({state.backup_records} records) is kept -- consult"
            )
        elif overdue(state, now):
            when = (state.first_unbacked_at.strftime("%Y-%m-%d %H:%M UTC")
                    if state.first_unbacked_at else "at an unreadable time")
            lines.append(
                f"{state.name}: {state.unbacked_records} records not backed up, the first "
                f"logged {when} -- more than {MAX_UNBACKED_DAYS} days"
            )
    return lines


def _message(result, now):
    counts = {}
    for state in result.states:
        if _rel(state.name) in result.written:
            label = "replaced" if state.name in result.replaced else state.status
            counts[label] = counts.get(label, 0) + 1
    summary = ", ".join(f"{n} {label}" for label, n in sorted(counts.items()))
    # The names are padded with .ljust(width), not a format spec ending in a
    # nested field ({name:<{width}}), which writes the same text: Python 3.12.3
    # parses that spec with one empty node more than 3.12.10, so this file's
    # code_hash digest differed between the sandbox and Viktor's machine
    # (docs/PHASE7_DECISIONS.md, "Correction, 4 December 2026 -- code_hash is
    # the same only under one Python patch release ...";
    # tests/test_no_format_spec_ends_in_a_field.py).
    width = max(len(s.name) for s in result.states)
    rows = []
    for state in result.states:
        if _rel(state.name) in result.written:
            if state.name in result.replaced:
                rows.append(f"  REPLACED  {state.name.ljust(width)}  {state.live_records} records"
                            f" (--force: the live log did not begin with its"
                            f" {state.backup_records}-record copy)")
            elif state.status == NEW:
                rows.append(f"  new       {state.name.ljust(width)}  {state.live_records} records")
            else:
                rows.append(f"  extended  {state.name.ljust(width)}  {state.backup_records} -> "
                            f"{state.live_records} records")
        elif state.status == LIVE_GONE:
            rows.append(f"  KEPT      {state.name.ljust(width)}  live log gone (--force);"
                        f" its {state.backup_records}-record copy is kept")
    lines = [
        f"Decision-log backup: {summary}",
        "",
        f"Taken by utils/decision_log_backup.py at {now:%Y-%m-%d %H:%M:%S} UTC, under",
        "Viktor's ruling of 3 December 2026 (docs/PHASE7_DECISIONS.md, \"Ruling,",
        "3 December 2026 -- the backup keeps one committed copy of each live log",
        "...\"). Each copy is its live log's complete lines. The script checked",
        "that git staged each one as the bytes it wrote, and that nothing else",
        "was staged, before naming the tree below.",
        "",
        *rows,
        "",
        f"Verified-Tree: {result.tree}",
    ]
    return "\n".join(lines) + "\n"


def take_backup(root=None, force=False, dry_run=False, now=None):
    """
    Copy every live log whose committed copy it extends (or that has none),
    stage the copies by name, and write the commit message naming the staged
    tree. Refuses -- writing and staging nothing -- when anything is already
    staged, or, without force, when a live log does not begin with its
    committed copy or a backed-up log's live file is gone.
    """
    root = root if root is not None else REPO_ROOT
    now = now if now is not None else datetime.now(timezone.utc)
    result = BackupResult()

    staged = _git(root, "diff", "--cached", "--name-only")
    if staged.returncode != 0:
        result.error = f"git could not read the index: {staged.stderr.strip()}"
        return result
    if staged.stdout.strip():
        result.error = ("something is already staged; a backup commit holds the copies "
                        "alone:\n  " + "\n  ".join(staged.stdout.split()))
        return result

    result.states = review(root)
    result.refused = [s for s in result.states if s.status in REFUSALS]
    if result.refused and not force:
        return result
    if force:
        result.replaced = [s.name for s in result.refused if s.status == DIVERGED]
        result.refused = []

    to_write = [s for s in result.states
                if s.status in (NEW, EXTENDED) or s.name in result.replaced]
    if dry_run or not to_write:
        return result

    os.makedirs(os.path.join(root, BACKUP_DIR), exist_ok=True)
    for state in to_write:
        with open(os.path.join(root, BACKUP_DIR, state.name), "wb") as f:
            f.write(state.live_bytes)
        added = _git(root, "add", "--", _rel(state.name))
        if added.returncode != 0:
            result.error = f"git add {_rel(state.name)} failed: {added.stderr.strip()}"
            return result
        result.written.append(_rel(state.name))

    # The staged blob of each copy must be its bytes as written: no line-ending
    # conversion (.gitattributes' -text) and no other filter.
    for state in to_write:
        rel = _rel(state.name)
        listed = _git(root, "ls-files", "-s", "--", rel).stdout.split()
        raw = _git(root, "hash-object", "--no-filters", "--", rel).stdout.strip()
        if len(listed) < 2 or listed[1] != raw:
            _git(root, "reset", "-q", "--", *result.written)
            result.error = (f"git staged {rel} as bytes other than the copy written "
                            f"(index {listed[1] if len(listed) > 1 else 'none'}, file {raw}) -- "
                            f"is .gitattributes' -text rule for {BACKUP_DIR}/*.jsonl in place? "
                            f"Nothing is left staged.")
            return result

    staged_now = sorted(_git(root, "diff", "--cached", "--name-only").stdout.split())
    if staged_now != sorted(result.written):
        _git(root, "reset", "-q", "--", *result.written)
        result.error = (f"the index holds {staged_now}, not the copies written "
                        f"{sorted(result.written)}. Nothing is left staged.")
        return result

    tree = _git(root, "write-tree")
    if tree.returncode != 0 or not tree.stdout.strip():
        _git(root, "reset", "-q", "--", *result.written)
        result.error = f"git write-tree failed: {tree.stderr.strip()}. Nothing is left staged."
        return result
    result.tree = tree.stdout.strip()

    result.message_path = os.path.join(root, MESSAGE_FILE)
    with open(result.message_path, "wb") as f:
        f.write(_message(result, now).encode("utf-8"))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--force", action="store_true",
                        help="Replace a copy its live log does not begin with, and go on past "
                             "a live log that is gone. Only after a consult.")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would happen without writing or staging anything.")
    args = parser.parse_args()

    result = take_backup(force=args.force, dry_run=args.dry_run)
    for state in result.states:
        if state.status in (NEW, EXTENDED):
            detail = f"{state.unbacked_records} records to back up"
        elif state.status in (CURRENT, EMPTY):
            detail = "nothing to copy"
        elif state.status == DIVERGED:
            detail = (f"REFUSED: the live log ({state.live_records} records) does not begin "
                      f"with its committed copy ({state.backup_records} records)")
        else:
            detail = f"REFUSED: the live log is gone; its {state.backup_records}-record copy is kept"
        print(f"{state.status:<13} {state.name}  {detail}")

    if result.error:
        print(f"\nSTOPPED: {result.error}")
    elif result.refused:
        print("\nSTOPPED: nothing was written or staged. Consult first; if the answer is to go on,")
        print("rerun with --force.")
    elif args.dry_run:
        print("\nDry run: nothing was written or staged.")
    elif not result.written:
        print("\nEvery committed copy is current: nothing was written or staged.")
    else:
        print(f"\nStaged {len(result.written)} copies; the staged tree is {result.tree}.")
        print(f"The commit message is {MESSAGE_FILE}, in {REPO_ROOT}. Next:")
        remove = "del" if os.name == "nt" else "rm"
        print(f"  git -C {REPO_ROOT} commit -F {MESSAGE_FILE}")
        print(f"  {remove} {os.path.join(REPO_ROOT, MESSAGE_FILE)}")
        print(f"  git -C {REPO_ROOT} push")
    return result.exit_code


if __name__ == "__main__":
    sys.exit(main())
