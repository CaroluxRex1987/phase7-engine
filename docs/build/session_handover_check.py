"""Session handover check — the mechanical half.

Answers the git-answerable items from docs/PHASE7_DECISIONS.md's "Working practice"
handover checklist (items 3, 5 and 7, plus items 8, 9 and 10 below) by running the
actual commands rather than relying on anyone remembering to. It does NOT
answer items 1, 2, 4 and 6 -- whether this session's state is written into
PHASE7_NEXT.md, whether today's rulings are recorded (there or in
PHASE7_DECISIONS.md, as fits), whether the
Engineering Notes gap is current or explicitly stated, and whether any
evidence is still sitting only in a chat window. Those four ask whether
specific prose is accurate and current, which needs something reading
and judging content -- a script cannot do that, so they stay a manual
step every session close and are printed as a reminder at the end.

This exists because the checklist itself was, until now, an instruction
("run these seven checks") rather than a structural fact of the repo --
and Viktor's own standing preference is a structural fix over a
reminder to be careful. It is invoked by hand at session close, and --
since 19 September 2026 -- also by githooks/pre-push on every `git
push`, once a clone has run `git config core.hooksPath githooks`. The
hook stops the push when this script exits non-zero (Viktor's ruling,
option A: a finding stops the push, he consults, and overrides with
`git push --no-verify` if the answer is push). Section 6 below flags a
clone where the hook is not installed, since that setting is local to
one clone and nothing else would notice it missing.

Item 10 -- the decision-log backup, added 3 December 2026 -- is section 7
below: a live log that has held records its committed copy in
decision_log_backups/ lacks for more than seven days, or that no longer
begins with that copy, stops the push (Viktor's ruling of that day; the rule
itself is utils/decision_log_backup.py's findings(), so the check and the
script that takes the backup cannot disagree).

Item 8 -- README.md currency, added 15 September 2026 -- is a partial
exception to the "prose needs judging" rule above. Whether README.md's
*content* still matches what this file's head block declares is still a
judgment call (this script does not read either document), but *how
long it has been since README.md was last touched* is a plain git fact,
and printing it removes the only reason that gap went unmade for sixteen
days: nobody ran `git log` on README.md to notice it. See `## 5.` below.
The other half of the same session's finding -- whether the ignored-file
sweep should run "every time" rather than only when Claude happens to do
one by hand -- needed no code change: `## 2.` below already runs on
every invocation of this script and always has, since the twentieth
patch. The gap that let a stray file go unnoticed that session was that
the script itself did not run (no shell access to Viktor's machine that
session), not that its sweep was incomplete.

Usage (from anywhere inside the repo, or pass the repo root as $1):
    python docs/build/session_handover_check.py
    python docs/build/session_handover_check.py D:\\phase7_engine

Exit code 0 if nothing was flagged, 1 if something needs a look --
never a claim that everything is fine, only that this script found
nothing. githooks/pre-push reads this exit code: anything other than 0
stops the push. Item 8 (below) is informational and does not affect the exit
code -- see its own docstring for why. The four manual items still need
answering regardless of which exit code this prints.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path


def _run(args: list[str], cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def _repo_root(start: Path) -> Path:
    result = _run(["git", "rev-parse", "--show-toplevel"], cwd=start)
    if result.returncode != 0:
        print(f"Not inside a git repository at {start}:", file=sys.stderr)
        print(result.stderr.strip(), file=sys.stderr)
        sys.exit(2)
    return Path(result.stdout.strip())


def check_working_tree(root: Path) -> list[str]:
    """Item 3: untracked or modified files `git status --short` shows directly."""
    result = _run(["git", "status", "--short"], cwd=root)
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    print("## 1. Untracked / modified files  (git status --short)")
    if not lines:
        print("  none")
    else:
        for line in lines:
            print(" ", line)
    return lines


# Pure build/cache noise that carries no information on any run of this
# repo -- filtered so it never has to be recognised and skipped by eye.
# Deliberately short and named explicitly here (not "**/*" catch-alls) so
# it stays legible what is being hidden. Anything not on this exact list
# still prints -- when in doubt, this list stays out, not the file.
#
# logs/ and docs/audit_package/round*/ were added 18 September 2026 (Tier 1,
# task 12). Both are engine/build OUTPUT, not signal, on this project's own
# terms: the .gitignore's "LOGS & OUTPUT" section covers logs/ (decision
# logs and cross-run state, rewritten every engine run), and this file's own
# check_ignored_files docstring already calls the generated content under
# docs/audit_package/round*/ regenerable derived bytes that
# docs/build/build_audit_package.py rebuilds from the repository -- the
# reviewer RESPONSES that incident was actually about are un-ignored by the
# .gitignore's negation rules (docs/audit_reports/**/*.json, MANIFEST.md)
# precisely so they keep showing up here, unfiltered. Filtering the leftover
# derived noise is what keeps a real surprise from being buried in routine
# clutter -- the same reasoning that filters __pycache__ below, not a
# loosening of the original lesson.
#
# .run_tests_cache was added 27 November 2026 (entry 57): run_tests.py's
# last-run record, rewritten by every run of it as .pytest_cache is by every
# pytest run. Unfiltered, every push after a run_tests.py run would stop.
_ROUTINE_IGNORED_MARKERS = (
    "__pycache__",
    ".pytest_cache",
    ".run_tests_cache",
    ".mypy_cache",
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
    "logs/",
    "docs/audit_package/round",
)


def check_ignored_files(root: Path) -> list[str]:
    """Extends item 3: files `git status --short` never shows at all.

    This is the same shape of blind spot named in this file's own
    lessons -- an ignored file does not appear in a plain status check,
    which is exactly how reviewer responses once went unnoticed under
    docs/audit_package/round*/ (since fixed with .gitignore negation
    rules, not by anyone remembering to check). This runs --ignored
    separately and always prints it rather than trusting silence from
    the check above, in case the next surprise isn't covered by an
    existing negation rule.
    """
    result = _run(["git", "status", "--ignored", "--short"], cwd=root)
    all_ignored = [
        line for line in result.stdout.splitlines() if line.startswith("!! ")
    ]
    ignored = [
        line
        for line in all_ignored
        if not any(marker in line for marker in _ROUTINE_IGNORED_MARKERS)
    ]
    print()
    print("## 2. Ignored files present  (git status --ignored) -- review, don't assume harmless")
    if not ignored:
        skipped = len(all_ignored) - len(ignored)
        print(f"  none (routine build/cache noise filtered: {skipped})" if skipped else "  none")
    else:
        for line in ignored:
            print(" ", line)
    return ignored


def check_loose_delivery_files(root: Path) -> list[Path]:
    """Item 5: loose .patch / commit-message files still sitting unapplied.

    Belt-and-suspenders alongside the .gitignore rule added at 214c5d8 --
    that rule stops `git add -A` from staging these, it does not stop
    them existing on disk after a delivery that was never finished.
    """
    print()
    print("## 3. Loose .patch / *_commit_message.txt files anywhere in the tree")
    hits = sorted(
        p
        for pattern in ("*.patch", "*_commit_message.txt")
        for p in root.rglob(pattern)
        if ".git" not in p.parts
    )
    if not hits:
        print("  none")
    else:
        for hit in hits:
            print(" ", hit.relative_to(root))
    return hits


def check_staged_index(root: Path) -> str:
    """Item 7: a fully staged commit, prepared and never made.

    Added 11 September 2026 (ruling 5) after the 6 September doc rewrite
    sat staged-but-uncommitted through a whole session and a handover
    check before anyone noticed -- untracked-file checks don't see it,
    because it isn't untracked.
    """
    result = _run(["git", "diff", "--cached", "--stat"], cwd=root)
    print()
    print("## 4. Staged-but-uncommitted changes  (git diff --cached --stat)")
    if not result.stdout.strip():
        print("  none")
    else:
        print(result.stdout.rstrip())
    return result.stdout.strip()


def check_readme_currency(root: Path) -> None:
    """Item 8: README.md's last touch, printed for a human to judge against
    docs/PHASE7_NEXT.md's current-state section -- not scored, unlike
    items 1-4 above. (Before 18 September 2026 this compared against
    PHASE7_NEXT.md's old "head block"; since that day's split the file is
    current-state only, and the state is in its "Where things stand, right
    now" section.)

    "Stale" is a judgment about content: does README.md's prose still
    match what docs/PHASE7_NEXT.md currently declares (the release gate,
    the portfolio-ready status, whatever the standing declarations are).
    That needs reading both documents, which this
    script does not do. What it can do is remove the reason the gap went
    unnoticed for sixteen days on 15 September 2026 (README.md last
    touched 30 August, fixed at `ebb0a46`): nobody ran `git log` on
    README.md to see how old it was. This prints that fact every time,
    so the judgment call at least starts from the right information.
    """
    readme_hash = _run(
        ["git", "log", "-1", "--format=%H", "--", "README.md"], cwd=root
    ).stdout.strip()
    print()
    print("## 5. README.md currency  (informational -- judge against docs/PHASE7_NEXT.md)")
    if not readme_hash:
        print("  README.md has no commit history in this repo")
        return
    readme_info = _run(
        ["git", "log", "-1", "--format=%h  %ad  %s", "--date=short", readme_hash],
        cwd=root,
    ).stdout.strip()
    head_info = _run(
        ["git", "log", "-1", "--format=%h  %ad  %s", "--date=short", "HEAD"],
        cwd=root,
    ).stdout.strip()
    since = _run(
        ["git", "rev-list", "--count", f"{readme_hash}..HEAD"], cwd=root
    ).stdout.strip()
    print(f"  README.md last touched: {readme_info}")
    print(f"  HEAD currently at:      {head_info}")
    print(f"  commits landed since README.md was touched: {since or '0'}")
    print("  does README.md's prose still match what docs/PHASE7_NEXT.md currently declares?")


_HOOKS_PATH = "githooks"
_PRE_PUSH = "githooks/pre-push"


def check_hooks_path(root: Path) -> list[str]:
    """Item 9: is the pre-push hook actually installed in this clone?

    Added 19 September 2026 with githooks/pre-push. Git does not version
    .git/hooks, so the hook is tracked under githooks/ and switched on per
    clone with `git config core.hooksPath githooks`. That setting lives in
    .git/config, which a fresh clone does not carry -- the hook would then
    silently never run, and nothing else in the workflow would notice.

    Three ways it can be off, each flagged:
      - core.hooksPath unset or pointing elsewhere
      - githooks/pre-push missing from the working tree
      - githooks/pre-push tracked without the executable bit. Git for
        Windows runs a hook regardless of that bit; git on Linux and macOS
        ignores a hook that lacks it. A file first added on Windows (where
        core.filemode is false) is recorded as 100644 unless
        `git update-index --chmod=+x` sets it.

    All three are plain string comparisons on git's own output, not
    filesystem mode checks, so the answer does not depend on which OS
    runs this.
    """
    problems: list[str] = []
    configured = _run(
        ["git", "config", "--get", "core.hooksPath"], cwd=root
    ).stdout.strip()
    normalised = configured.replace("\\", "/").rstrip("/")
    if normalised != _HOOKS_PATH:
        shown = configured if configured else "(unset)"
        problems.append(
            f"core.hooksPath is {shown}, not {_HOOKS_PATH} -- the pre-push "
            f"hook will not run. Install with: git config core.hooksPath {_HOOKS_PATH}"
        )
    if not (root / _PRE_PUSH).is_file():
        problems.append(f"{_PRE_PUSH} is missing from the working tree")
    staged = _run(["git", "ls-files", "-s", "--", _PRE_PUSH], cwd=root).stdout.strip()
    if staged and not staged.startswith("100755 "):
        problems.append(
            f"{_PRE_PUSH} is tracked as {staged.split()[0]}, not 100755 -- git on "
            f"Linux/macOS will ignore it. Fix: git update-index --chmod=+x {_PRE_PUSH}"
        )
    print()
    print("## 6. Pre-push hook installed  (core.hooksPath, githooks/pre-push)")
    if not problems:
        print("  installed")
    else:
        for problem in problems:
            print(" ", problem)
    return problems


_BACKUP_TOOL = "utils/decision_log_backup.py"


def check_decision_log_backup(root: Path, now=None, module_path: Path | None = None) -> list[str]:
    """Item 10: is every live log backed up, and has none gone more than seven
    days with records its committed copy lacks?

    Added 3 December 2026 (docs/PHASE7_DECISIONS.md, "Ruling, 3 December 2026
    -- the backup keeps one committed copy of each live log ..."), point (c).
    The backup command, built on 12 September, had never been run: nothing
    ran it or asked about it. This makes the push ask.

    The rule is not written here. It is findings() in the repository's own
    utils/decision_log_backup.py, loaded from `root`, which the script that
    takes the backup also uses. A repository with neither that file nor any
    live log in logs/ has nothing to back up and is not flagged (the
    throwaway repositories the hook's tests build are such). Live logs with
    no tool to read them, or a tool that fails to load or to run, are
    flagged: the check fails closed.
    """
    print()
    print("## 7. Decision-log backup  (utils/decision_log_backup.py -- logs/ against decision_log_backups/)")
    module_path = Path(module_path) if module_path is not None else root / _BACKUP_TOOL
    logs = root / "logs"
    has_live_logs = logs.is_dir() and any(
        p.name.startswith("phase7_") and p.suffix == ".jsonl" for p in logs.iterdir()
    )
    if not module_path.is_file():
        if not has_live_logs:
            print("  no backup tool and no live logs in this repository -- nothing to check")
            return []
        problem = f"live logs are in logs/ but {_BACKUP_TOOL} is missing -- they cannot be checked"
        print(" ", problem)
        return [problem]
    try:
        spec = importlib.util.spec_from_file_location("phase7_decision_log_backup_check", module_path)
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)
        states = tool.review(str(root))
        problems = tool.findings(str(root), now)
    except Exception as exc:  # fail closed: an unreadable backup is not a clean one
        problem = f"the backup could not be checked: {type(exc).__name__}: {exc}"
        print(" ", problem)
        return [problem]
    for problem in problems:
        print(" ", problem)
    current = sum(1 for s in states if s.status in (tool.CURRENT, tool.EMPTY))
    behind = sum(1 for s in states if s.status in (tool.NEW, tool.EXTENDED))
    refused = len(states) - current - behind
    print(f"  {len(states)} logs: {current} backed up, {behind} with records not yet backed up, "
          f"{refused} refused; a log is flagged past {tool.MAX_UNBACKED_DAYS} days, "
          f"and whenever it is refused")
    if problems:
        print("  take the backup: decision_log_backups/README.md has the steps")
    return problems


def main() -> None:
    start = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    root = _repo_root(start)

    modified = check_working_tree(root)
    ignored = check_ignored_files(root)
    loose = check_loose_delivery_files(root)
    staged = check_staged_index(root)
    check_readme_currency(root)
    hooks = check_hooks_path(root)
    backup = check_decision_log_backup(root)

    print()
    print("## Still manual -- this script cannot answer these; read PHASE7_NEXT.md")
    print("## (and PHASE7_DECISIONS.md for standing rulings) and judge, don't skip")
    print("## them because the checks above came back clean:")
    print("  - Is the current session's state written into PHASE7_NEXT.md, not only in chat?")
    print("  - Are today's rulings recorded, in PHASE7_NEXT.md or PHASE7_DECISIONS.md as fits, with what they decided and why?")
    print("  - Are the Engineering Notes current, or is the gap stated explicitly?")
    print("  - Is any evidence -- a review, a transcript, a reasoning dump -- still only in a chat window?")

    flagged = bool(modified or ignored or loose or staged or hooks or backup)
    print()
    print("== SUMMARY:", "one or more items above need a look" if flagged else "clean", "==")
    sys.exit(1 if flagged else 0)


if __name__ == "__main__":
    main()
