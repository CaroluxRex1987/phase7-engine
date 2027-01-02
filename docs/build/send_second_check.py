#!/usr/bin/env python3
"""The second outside check before Amazon's audit: one request to GPT-6 Astra.

WHAT DECIDED IT

PHASE7_DECISIONS.md, "Decision, 2 January 2027 -- the second outside check ...". The
first review read rev 10 of the auditor's instruction and the Part 7 document at
REVIEWED. Both were corrected after it and followed the engine through its changes,
and no one but their author has compared the new text with the code.

WHAT IS SENT

One user message, built from git objects at the commit that the one tag
round9-second-check-sent-<date> points at, never from the working tree. Without a tag
the dry run builds from HEAD. In order: the check's instruction; the two texts; a list,
made here, of what changed in them since REVIEWED; the decision entries that the
changed passages name by title, whole; five passages of the Constitution; the list of
the engine's parts; and the engine's source but for NOT_SENT. No tests. The build
refuses if a citation or a title in either text no longer holds at that commit.

THE SIZE IS COUNTED, NOT ESTIMATED

OpenAI's public tokenizer o200k_base and OVERHEAD_TOKENS more gave OpenRouter's count
exactly for the three requests this checkpoint has had from the scripts here: 313,078
and 33,173 tokens, each text built again from its tag and its SHA-256 the recorded one,
and the probe's 21. The project's Python has no such tokenizer, so the count is made
before the delivery and written in COUNTED beside the SHA-256 of the text it is of.
--send refuses a text of any other hash. After a commit that changes what is sent:
--write <file>, count the file, and write both values here. This script is no part of
what is sent, so that commit does not change the text.

THE REVIEWER, THE PROBE AND THE STREAM

send_outside_review.py's: the same pinned checkpoint and provider, the same probe first,
and the same refusal if anything else answers it. One check: once a reply is on record,
whole or cut off, the script refuses another.

Usage (from the repository root):

    python docs/build/send_second_check.py
    git tag round9-second-check-sent-<date>
    python docs/build/send_second_check.py --send

The send asks for the OpenRouter key itself and does not show it (_openrouter_key.py).
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import sys
from pathlib import Path


def _load(name: str):
    path = Path(__file__).with_name(name + ".py")
    spec = importlib.util.spec_from_file_location("phase7_second_" + name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


review = _load("send_outside_review")
tools, citations = review.tools, review.citations

# The commit tagged round9-review-sent-2026-12-21.
REVIEWED = "d28ca18c3754f7f2b80e6235fa492c86b514dca3"

INSTRUCTION = "docs/audit_package/round9_second_check_instruction.md"
REV10, PART7 = review.REV10, review.PART7
PARTS_LIST = "docs/audit_package/phase7_parts_list.md"
CONSTITUTION = "docs/audit_package/Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.txt"
CHANGED_NAME = "WHAT CHANGED (made by docs/build/send_second_check.py)"

# Python files that the code fingerprint covers and no requirement is about.
NOT_SENT = ("run_tests.py", "test_live.py", "utils/decision_log_backup.py")

# Entries named by a changed passage and left out, each by the start of its title.
LEFT_OUT = {
    "Ruling, 17 October 2026 \u2014 Amazon's audit": "how the four defects came to be held back",
    "Ruling, 18 October 2026 \u2014 the four held-back defects": "the same",
    "Ruling, 17 November 2026 \u2014 the held-back defects' replacements": "the same",
    "Decision, 15 November 2026 \u2014 stage 5 of the redesign's build":
        "what the redesign removed, compared with the code in December",
}

# A passage of the Constitution: from the one line that matches the first pattern up to the
# next that matches the second.
PASSAGES = (
    (r" +7 +No Unsupported Predictive Claims +INVARIANT", r" +8 +Epistemic Honesty10 +INVARIANT"),
    (r" +16 +Complexity Must Provide Demonstrated Value17 +INVARIANT",
     r" +17 +Backtesting Must Be Isolated .*INVARIANT"),
    (r" New \u2014 how a finding gets recorded\..*", r" New \u2014 two working rules for the audit\..*"),
    (r" +v1\.1, Item 7 +December 24, .*", r" +v1\.1, repair 1 +December 24, .*"),
    (r" *The release gate \u2014 added after the freeze lifted", r" *Glossary & Explanatory Notes"),
)

COUNTED = {
    "sha256": "d7f75efc3a146b77d0a4b82a51be9f8e6b4431a7ebe68bfac137bb007cf5fdbe",
    "tokens": 265399,
}
OVERHEAD_TOKENS = 6

# OpenAI's standard endpoint for the checkpoint, read from OpenRouter's endpoints API on
# 2 January 2027: these prices hold for a prompt under 272,000 tokens, and 25 and 75 USD
# a million from there. PRICE_IN is the cache-write price, which both earlier requests
# were billed at. What buying credits costs is not in it.
LOWER_PRICE_BELOW = 272_000
MAX_OUTPUT_TOKENS = 64_000
PRICE_IN = 12.5 / 1_000_000
PRICE_OUT = 50.0 / 1_000_000

TAG_PREFIX = "round9-second-check-sent-"
TAG_PATTERN = re.compile(r"^round9-second-check-sent-\d{4}-\d{2}-\d{2}$")
RUN_DIR_PREFIX = "round9-second-check_gpt-6-astra_"


def find_tag(repo: Path):
    """(tag, commit) for the one round9-second-check-sent-<date> tag, or None."""
    tags = tools._git_text(repo, "tag", "--list", TAG_PREFIX + "*").split()
    if not tags:
        return None
    if len(tags) > 1 or not TAG_PATTERN.match(tags[0]):
        raise SystemExit(f"expected one tag {TAG_PREFIX}<YYYY-MM-DD>, found: "
                         f"{', '.join(tags)}. Nothing was sent.")
    return tags[0], tools._git_text(repo, "rev-list", "-n", "1", tags[0])


# --- what changed ------------------------------------------------------------------------


def passages(text: str) -> list[tuple[str, str]]:
    """[(heading, passage)]: a paragraph, a list item or a table row at a time."""
    heading, out = "", []
    for block in re.split(r"\n\s*\n|\n(?=- )|\n(?=\| )", text):
        block = block.strip()
        found = re.match(r"#+ +(.*)", block)
        if found:
            heading = found.group(1)
        elif block.strip("-"):
            out.append((heading, block))
    return out


def _words(passage: str) -> str:
    """A passage without its line breaks and its cited line numbers."""
    return re.sub(r"`([\w./-]+\.(?:py|txt|ini)):\d+(?:[\u2013-]\d+)?`", r"`\1`",
                  citations.flat(passage))


def changed_passages(before: str, now: str) -> tuple[list, list]:
    """(changed, unchanged) passages of `now`, each as (heading, passage)."""
    known = {_words(passage) for _, passage in passages(before)}
    changed, same = [], []
    for heading, passage in passages(now):
        (same if _words(passage) in known else changed).append((heading, passage))
    return changed, same


def _title(entry: str) -> str:
    return citations.flat(entry.split("\n", 1)[0][3:])


def choose_entries(changed: list[str], whole: list[str], decisions: str):
    """(the entries sent, the titles the texts name that are not)."""
    for start in LEFT_OUT:
        if not any(_title("## " + e).startswith(start) for e in decisions.split("\n## ")[1:]):
            raise SystemExit(f"LEFT_OUT names no entry: {start}. Nothing was sent.")
    sent = [e for e in review.cited_entries(changed, decisions)
            if not _title(e).startswith(tuple(LEFT_OUT))]
    left = [_title(e) for e in review.cited_entries(whole, decisions) if e not in sent]
    return sent, left


def change_list(texts: dict, left: list[str]) -> str:
    """`texts` is {path: (changed, unchanged)}."""
    lines = [f"Against the commit that the review of 21 December 2026 read, {REVIEWED[:7]}."]
    for path, (changed, same) in texts.items():
        lines += ["", f"{path}: {len(changed)} passages new or reworded, {len(same)} not."]
        heading = None
        for section, passage in changed:
            if section != heading:
                heading = section
                lines.append(f"  {heading}")
            lines.append("    - " + " ".join(citations.flat(passage).lstrip("-|> ").split()[:9]))
        kept = [m.group(1) for _, p in same if (m := re.match(r"- \*\*(R\d+)\.", p))]
        if kept:
            lines.append("  Requirements not reworded: " + ", ".join(kept))
    lines += ["", "Entries of the decision record that the two documents name and that are not here, "
              "since only unchanged passages name them or they say how the four defects were "
              "chosen or what the redesign removed:"]
    return "\n".join(lines + [f"  - {title}" for title in left]) + "\n"


def constitution_passages(text: str) -> str:
    lines, out = text.split("\n"), []
    for first, end in PASSAGES:
        starts, ends = ([i for i, line in enumerate(lines) if re.fullmatch(p, line.strip("\f"))]
                        for p in (first, end))
        ends = [i for i in ends if starts and i > starts[0]]
        if len(starts) != 1 or not ends:
            raise SystemExit(f"a passage of the Constitution was not found once: {first}. "
                             "Nothing was sent.")
        out.append("\n".join(lines[starts[0]:ends[0]]).replace("\f", "").rstrip())
    return ("\n\n" + "-" * 40 + "\n\n").join(out) + "\n"


# --- the package -------------------------------------------------------------------------


def build_package(read, read_before, engine: list[str]) -> list[tuple[str, bytes]]:
    """[(name, bytes)] in the order sent, the instruction first. `read(path)` gives a
    file's bytes at the commit sent, `read_before(path)` at REVIEWED."""
    decisions = read(review.DECISIONS).decode("utf-8")
    texts, problems, split = {}, [], {}
    for path in (REV10, PART7):
        text = texts[path] = read(path).decode("utf-8")
        _, wrong = citations.citation_problems(text, lambda p: read(p).decode("utf-8"))
        _, unknown = citations.title_problems(text, decisions)
        problems += [f"{path}: {p}" for p in wrong + unknown]
        split[path] = changed_passages(read_before(path).decode("utf-8"), text)
    if problems:
        raise SystemExit("Citations that no longer hold. Nothing was sent.\n  "
                         + "\n  ".join(problems))
    missing = [p for p in NOT_SENT if p not in engine]
    if missing:
        raise SystemExit(f"NOT_SENT names no engine file: {missing}. Nothing was sent.")
    sent, left = choose_entries([p for changed, _ in split.values() for _, p in changed],
                                list(texts.values()), decisions)
    files = [(INSTRUCTION, read(INSTRUCTION))]
    files += [(path, text.encode("utf-8")) for path, text in texts.items()]
    files += [(CHANGED_NAME, change_list(split, left).encode("utf-8")),
              (f"{review.DECISIONS} ({len(sent)} entries, each whole; the others are left out)",
               "".join(sent).encode("utf-8")),
              (f"{CONSTITUTION} ({len(PASSAGES)} passages; the rest is left out)",
               constitution_passages(read(CONSTITUTION).decode("utf-8")).encode("utf-8")),
              (PARTS_LIST, read(PARTS_LIST))]
    files += [(p, read(p)) for p in engine if p not in NOT_SENT]
    return [(name, raw) for name, raw in files if raw]


def cost_at_most(tokens: int) -> float:
    """USD, the probe's own cap included. Refuses a prompt at the higher price."""
    if not 0 < tokens < LOWER_PRICE_BELOW:
        raise SystemExit(f"{tokens:,} prompt tokens: not under {LOWER_PRICE_BELOW:,}, where the "
                         "price doubles. Nothing was sent.")
    probe = 1_000 * PRICE_IN + review.PROBE_MAX_TOKENS * PRICE_OUT
    return round(tokens * PRICE_IN + MAX_OUTPUT_TOKENS * PRICE_OUT + probe, 2)


def refuse_another(repo: Path) -> None:
    base = repo / "docs" / "audit_reports"
    held = [d.name for d in sorted(base.glob(RUN_DIR_PREFIX + "*")) if tools._holds_a_run(d)]
    if held:
        raise SystemExit(f"a reply is on record ({', '.join(held)}). This is one check; another "
                         "is a decision first. Nothing was sent.")


def main(argv=None, repo_root: Path | None = None, build=None, probe=None, send=None,
         key_fn=None) -> int:
    repo = repo_root or Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--send", action="store_true",
                        help="send; without it this is a dry run")
    parser.add_argument("--write", type=Path, metavar="FILE",
                        help="write the message to FILE, to be counted")
    args = parser.parse_args(argv)

    tag = find_tag(repo)
    if tag is None and args.send:
        raise SystemExit(f"no tag {TAG_PREFIX}<date>: the commit sent is tagged before the "
                         "send. Nothing was sent.")
    commit = tag[1] if tag else tools._git_text(repo, "rev-parse", "HEAD")
    print(f"commit         {commit}  ({tag[0] if tag else 'HEAD; not tagged yet'})")
    files = (build or build_package)(lambda path: tools.blob(repo, commit, path),
                                     lambda path: tools.blob(repo, REVIEWED, path),
                                     tools.engine_files(repo, commit))
    payload = review.build_payload(files)
    raw = payload.encode("utf-8")
    sha256 = tools._sha256(raw)
    print(f"files          {len(files)} (the instruction and {len(files) - 1} after it)")
    print(f"payload        {len(raw):,} bytes, sha256 {sha256}")
    if args.write:
        args.write.write_bytes(raw)
        print(f"written to     {args.write}")
    counted = sha256 == COUNTED["sha256"]
    if counted:
        tokens = COUNTED["tokens"]
        cost = cost_at_most(tokens)
        print(f"prompt         {tokens:,} tokens, counted; the price doubles at "
              f"{LOWER_PRICE_BELOW:,}")
        print(f"cost, at most  ${cost:.2f} (prices of 2 January 2027, the probe included)")
    else:
        print(f"prompt         about {round(len(raw) * review.ROUND5_TOKENS_PER_BYTE):,} tokens by "
              "estimate: this text is not the one that was counted")
    print(f"model          {review.CHECKPOINT}, {review.PROVIDER_SLUG} only, no fallback, "
          "data_collection deny")
    refuse_another(repo)
    if not args.send:
        print("\nDry run. Nothing was sent.")
        return 0
    if not counted:
        raise SystemExit("the text has changed since it was counted, so its price is not known. "
                         "Nothing was sent.")

    api_key = (key_fn or tools.ask_key)()
    model, probes = (probe or review.probe)(api_key)
    run_dir = (repo / "docs" / "audit_reports"
               / (RUN_DIR_PREFIX + tools._utc_now().strftime("%Y-%m-%d")))
    metadata = {"model_requested": model, "checkpoint_pinned": review.CHECKPOINT,
                "provider_pinned": review.PROVIDER_SLUG, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "reasoning_requested": dict(review.REASONING), "data_collection": "deny",
                "commit": commit, "tag": tag[0], "files": tools.records(files),
                "payload_sha256": sha256, "payload_bytes": len(raw),
                "prompt_tokens_counted": tokens, "cost_at_most_usd": cost, "probes": probes}
    body = review.request_body(payload, model, MAX_OUTPUT_TOKENS)
    return (send or review.send)(body, api_key, run_dir, metadata)


if __name__ == "__main__":
    sys.exit(main())
