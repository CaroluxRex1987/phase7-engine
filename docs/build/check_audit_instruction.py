#!/usr/bin/env python3
"""Reads an audit instruction's citations against the files they cite, and
counts, in a built package, what the instruction states as counted.

WHY IT EXISTS

PHASE7_DECISIONS.md, "Ruling, 20 December 2026 -- entry 23, C5 ...", (b): the
auditor's instruction cites each requirement's ruling by its title and its
code by file and line. A citation is right only against one tree, and rev 10's
were written at a4260e6; the send is built from a later commit. So the check
runs again at that commit, and is kept here rather than in a session's sandbox.

WHAT IT CHECKS -- exit 1 if any of it fails

  * every `path:line` or `path:first-last` followed by a quotation in
    backticks: the quotation is on the cited line (a range's first line),
    white space aside;
  * every `path:line` with no quotation: named, since the bundles carry no
    line numbers and the auditor could not find it;
  * every title in double quotes that begins Ruling, Decision, Correction,
    Amendment or Three rulings: a heading of PHASE7_DECISIONS.md, whole, or its
    start when the title ends in an ellipsis;
  * the instruction's list of the files changed since the last full audit, names
    and numbers both, against git and against what the package holds (25 December
    2026: a deletion had taken a name out of the list and left its number, and
    three later changes were not in it).

WHAT IT PRINTS, AND DOES NOT JUDGE

The draft marks left (build_audit_package.py refuses to build a round while one
is), the number of commits since the last full audit and of those that changed the
engine, and with --package FOLDER, a folder build_audit_package.py wrote, the AI
parties and the Critical phrases in the two bundles, and any name in the first
message that would tell the auditor who it is. Which rules a comment attaches a
judgement to is read by a person: no pattern found them all in any revision so
far (rev 9, Section 2).

Usage (from the repository root):

    python docs/build/check_audit_instruction.py
    python docs/build/check_audit_instruction.py --package <folder>
"""

import argparse
import importlib.util
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOCUMENTS = ("docs/audit_package/item16_review_instruction_rev10.md",
             "docs/audit_package/part7_material_round9_PART7_ONLY.md")
DECISIONS = "docs/PHASE7_DECISIONS.md"
LAST_READ = "e186423"          # the commit rounds 7 and 8's package was built from
MARK = "\u27e6"

CITED = re.compile(r"`([\w./-]+\.(?:py|txt|ini)):(\d+)(?:[\u2013-](\d+))?`")
QUOTED = re.compile(r"\s*(?:,|\()\s*`([^`]+)`")
TITLE = re.compile(r'"((?:Ruling|Decision|Correction|Amendment|Three rulings)\b[^"`]*)"')
# The instruction's list of changed files: its heading, the bold start of each of its
# groups, such as **Tests, 6 deleted,** or **6 deleted,** after it, and its end.
LIST = "### Files changed since the package round 8 read"
GROUP = re.compile(r"\*\*(?:(Source|Tests), )?(\d+) (new|deleted|changed)[:,]\*\*")
LIST_END = "**Changed or added, and not in your package:**"

PARTIES = ("Luna Pro", "GLM", "Kimi", "GPT-6 Astra", "Muse Spark", "MiMo", "Laguna",
           "Grok", "Gemini", "DeepSeek", "Qwen", "Copilot", "Mistral", "Claude")
ADDRESSED = ("Amazon", "Nova", "Ergo", "Bedrock")
CRITICALS = re.compile(r"\b(?:the )?(?:one|two|three|four|five|six|first|second|third|"
                       r"fourth|fifth|sixth|last) Criticals?\b")


def flat(text):
    return " ".join(text.split())


def read(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as fh:
        return fh.read()


def citation_problems(text, read_file=read):
    """(how many citations carry a quotation, [what is wrong with any])."""
    problems, quoted = [], 0
    for match in CITED.finditer(text):
        path, first = match.group(1), int(match.group(2))
        where = match.group(0).strip("`")
        quotation = QUOTED.match(text, match.end())
        if quotation is None:
            problems.append(f"{where}: no quotation follows it")
            continue
        quoted += 1
        try:
            lines = read_file(path).splitlines()
        except OSError:
            problems.append(f"{where}: there is no such file")
            continue
        line = lines[first - 1] if 0 < first <= len(lines) else ""
        if flat(quotation.group(1)) not in flat(line):
            problems.append(f"{where}: the line reads {flat(line)!r}, not "
                            f"{flat(quotation.group(1))!r}")
    return quoted, problems


def title_problems(text, decisions):
    """(how many titles are quoted, [the ones that are no DECISIONS heading])."""
    headings = [flat(line[3:]) for line in decisions.splitlines() if line.startswith("## ")]
    titles = [flat(t) for t in TITLE.findall(text)]
    problems = []
    for title in titles:
        if title.endswith("\u2026"):
            start = title[:-1].rstrip()
            found = any(h.startswith(start) for h in headings)
        else:
            found = title in headings
        if not found:
            problems.append(f'"{title}": no such heading in {DECISIONS}')
    return len(titles), problems


def prose(bundle):
    """A bundle as running text, so a phrase broken over two comment lines counts."""
    return flat(re.sub(r"\n[ \t]*#+[ \t]?", "\n", bundle))


def count(bundle, name):
    # "Claude outputs" is a folder's name, not the party.
    pattern = r"(?<!\w)" + re.escape(name) + r"(?!\w)(?! outputs)"
    return len(re.findall(pattern, bundle, re.IGNORECASE))


def package_counts(folder):
    first = os.path.join(folder, "MESSAGE1_PARTS1-6")
    texts = {}
    for name in sorted(os.listdir(first)):
        with open(os.path.join(first, name), encoding="utf-8") as fh:
            texts[name] = prose(fh.read())
    source, tests = texts["phase7_engine_source.md"], texts["phase7_test_suite.md"]
    lines = ["AI parties (source, tests):"]
    lines += [f"  {n}: {count(source, n)}, {count(tests, n)}" for n in PARTIES
              if count(source, n) or count(tests, n)]
    phrases = sorted(set(CRITICALS.findall(source) + CRITICALS.findall(tests)))
    lines.append(f"Critical phrases: {phrases}")
    names = [f"  {f}: {n} x{count(t, n)}" for f, t in texts.items() for n in ADDRESSED
             if count(t, n)]
    lines.append("Names of the addressed lab in the first message:"
                 + ("" if names else " none"))
    return lines + names


def _git(*args):
    return subprocess.run(["git", "-C", REPO, *args], capture_output=True, text=True,
                          check=True).stdout


def _builder():
    path = os.path.join(REPO, "docs", "build", "build_audit_package.py")
    spec = importlib.util.spec_from_file_location("phase7_check_builder", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def changed_files(status, builder):
    """{("Source" or "Tests", "new", "deleted" or "changed"): {names}} from git's
    name-status lines, as the instruction lists them: a test by its name under
    tests/. A file that neither bundle holds, or held, is left out."""
    skipped = builder._code_fingerprint().EXCLUDED_DIR_NAMES
    groups = {(bundle, what): set() for bundle in ("Source", "Tests")
              for what in ("new", "deleted", "changed")}
    for line in status.splitlines():
        letter, path = line.split("\t")
        what = {"A": "new", "D": "deleted", "M": "changed"}[letter]
        folders = path.split("/")[:-1]
        if path in builder.WITHHELD_TESTS:
            continue
        if path in builder.TEST_ROOT_FILES or (folders[:1] == ["tests"] and path.endswith(".py")):
            groups["Tests", what].add(path.removeprefix("tests/"))
        elif path in builder.PROJECT_FILES or (path.endswith(".py")
                                               and not set(folders) & set(skipped)):
            groups["Source", what].add(path)
    return groups


def list_problems(text, groups):
    """What the instruction's list of changed files gets wrong."""
    section = text[text.index(LIST):text.index(LIST_END)]
    marks, bundle, listed = list(GROUP.finditer(section)), None, {}
    for mark, following in zip(marks, marks[1:] + [None]):
        bundle = mark.group(1) or bundle
        body = section[mark.end():following.start() if following else len(section)]
        listed[bundle, mark.group(3)] = (int(mark.group(2)), {
            name for name in re.findall(r"`([^`\s]+)`", body) if not name.endswith("/")})
    problems = []
    for (bundle, what), names in groups.items():
        stated, given = listed.get((bundle, what), (0, set()))
        where = f"{bundle}, {what}"
        problems += [f"{where}: {name} is not in the list" for name in sorted(names - given)]
        problems += [f"{where}: {name} is in the list and is not {what}"
                     for name in sorted(given - names)]
        if stated != len(names):
            problems.append(f"{where}: the list says {stated}, and there are {len(names)}")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--package", metavar="FOLDER")
    args = parser.parse_args(argv)
    decisions, failed = read(DECISIONS), False
    for rel in DOCUMENTS:
        text = read(rel)
        cited, wrong = citation_problems(text)
        titled, unknown = title_problems(text, decisions)
        marks = text.count(MARK)
        print(f"{rel}: {cited} quoted citations, {titled} titles, {marks} draft marks")
        for problem in wrong + unknown:
            failed = True
            print(f"  WRONG: {problem}")
    builder = _builder()
    status = _git("diff", "--name-status", "--no-renames", LAST_READ)
    wrong = list_problems(read(DOCUMENTS[0]), changed_files(status, builder))
    print(f"the list of files changed after {LAST_READ}: {len(wrong)} wrong")
    for problem in wrong:
        failed = True
        print(f"  WRONG: {problem}")
    commits = [_git("rev-list", "--count", f"{LAST_READ}..HEAD", *paths).strip()
               for paths in ((), ("--", *builder.PART7_COMMIT_PATHS))]
    print(f"commits after {LAST_READ}: {commits[0]}, of which {commits[1]} changed the engine's "
          "Python files")
    if args.package:
        print("\n".join(package_counts(args.package)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
