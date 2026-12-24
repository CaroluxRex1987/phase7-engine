#!/usr/bin/env python3
"""The second outside look at v1.1 of the Constitution: one small request.

WHAT DECIDED IT

PHASE7_DECISIONS.md, "Ruling, 24 December 2026 -- v1.1 is corrected first ...":
v1.1's third draft goes to one more outside look before Viktor rules on it. Page
34 of the Constitution asks for a review of every changed text by a party that is
not Claude, and the review of 21 December read texts that have since been
replaced. How this script does it: "Decision, 24 December 2026 -- v1.1's third
draft ...".

WHAT IS SENT

One user message, built from git objects at the commit that the one tag
v1.1-look-sent-<date> points at, never from the working tree. Without a tag the
dry run builds from HEAD. In order: the look's instruction, the draft, and the
whole Constitution v1.0 as text, all 38 pages. The review of 21 December was
given the auditor's copy, which stops at page 29; the build refuses a text that
does not reach page 38. No engine code, and nothing about the held-back defects.

THE REVIEWER, THE PROBE AND THE STREAM

send_outside_review.py's: the same pinned checkpoint and provider, the same probe
first, and the same refusal if anything else answers it.

THE COST

This request is far under 272,000 tokens, where the checkpoint is billed at the
lower of its two prices (read on 24 December 2026 from OpenRouter's endpoints
API: 12.50 USD a million for a prompt written to the cache, 50 USD a million
back). The estimate is send_outside_review.py's, by the byte. One look: once a
reply is on record, whole or cut off, the script refuses another.

Usage (from the repository root):

    python docs/build/send_constitution_look.py
    git tag v1.1-look-sent-<date>
    export OPENROUTER_API_KEY=sk-or-...
    python docs/build/send_constitution_look.py --send
"""

from __future__ import annotations

import argparse
import importlib.util
import os
import re
import sys
from pathlib import Path


def _load(name: str):
    path = Path(__file__).with_name(name + ".py")
    spec = importlib.util.spec_from_file_location("phase7_look_" + name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


review = _load("send_outside_review")
tools = review.tools

INSTRUCTION = "docs/audit_package/constitution_v1.1_look_instruction.md"
DRAFT = review.AMENDMENTS
FULL_TEXT = "docs/Phase7_Constitution_v1.0_full_text.txt"
LAST_PAGE = 38

MAX_OUTPUT_TOKENS = 32_000
LOWER_PRICE_BELOW = 272_000
PRICE_IN = 12.5 / 1_000_000
PRICE_OUT = 50.0 / 1_000_000

TAG_PREFIX = "v1.1-look-sent-"
TAG_PATTERN = re.compile(r"^v1\.1-look-sent-\d{4}-\d{2}-\d{2}$")
RUN_DIR_PREFIX = "v1.1-look_gpt-6-astra_"


def find_tag(repo: Path):
    """(tag, commit) for the one v1.1-look-sent-<date> tag, or None."""
    tags = tools._git_text(repo, "tag", "--list", TAG_PREFIX + "*").split()
    if not tags:
        return None
    if len(tags) > 1 or not TAG_PATTERN.match(tags[0]):
        raise SystemExit(f"expected one tag {TAG_PREFIX}<YYYY-MM-DD>, found: "
                         f"{', '.join(tags)}. Nothing was sent.")
    return tags[0], tools._git_text(repo, "rev-list", "-n", "1", tags[0])


def build_package(read) -> list[tuple[str, bytes]]:
    """[(name, bytes)] in the order sent, the instruction first."""
    files = [(path, read(path)) for path in (INSTRUCTION, DRAFT, FULL_TEXT)]
    pages = [int(n) for n in re.findall(r"(?m)^Phase-7 Engineering Constitution .*Page (\d+)$",
                                        files[-1][1].decode("utf-8"))]
    if pages != list(range(1, LAST_PAGE + 1)):
        raise SystemExit(f"{FULL_TEXT} does not hold pages 1 to {LAST_PAGE}, each once and in "
                         "order. Nothing was sent.")
    return files


def check_size(size: int) -> dict:
    """The estimate, and a refusal if the lower price might not hold."""
    likely = round(size * review.ROUND5_TOKENS_PER_BYTE)
    high = round(size * review.HIGH_TOKENS_PER_BYTE)
    if high >= LOWER_PRICE_BELOW:
        raise SystemExit(f"about {high:,} prompt tokens at the high estimate: more than this "
                         "look was priced for. Nothing was sent.")
    return {"estimated_prompt_tokens": likely, "high_estimate": high,
            "cost_at_most_usd": round(high * PRICE_IN + MAX_OUTPUT_TOKENS * PRICE_OUT, 2)}


def refuse_a_second_look(repo: Path) -> None:
    base = repo / "docs" / "audit_reports"
    held = [d.name for d in sorted(base.glob(RUN_DIR_PREFIX + "*")) if tools._holds_a_run(d)]
    if held:
        raise SystemExit(f"a reply is on record ({', '.join(held)}). The ruling is one look; "
                         "another is a decision first. Nothing was sent.")


def main(argv=None, repo_root: Path | None = None, probe=None, send=None) -> int:
    repo = repo_root or Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--send", action="store_true",
                        help="send; without it this is a dry run")
    args = parser.parse_args(argv)

    tag = find_tag(repo)
    if tag is None and args.send:
        raise SystemExit(f"no tag {TAG_PREFIX}<date>: the commit sent is tagged before the "
                         "send. Nothing was sent.")
    commit = tag[1] if tag else tools._git_text(repo, "rev-parse", "HEAD")
    print(f"commit         {commit}  ({tag[0] if tag else 'HEAD; not tagged yet'})")
    files = build_package(lambda path: tools.blob(repo, commit, path))
    payload = review.build_payload(files)
    raw = payload.encode("utf-8")
    size = check_size(len(raw))
    print(f"files          {len(files)} (the instruction and {len(files) - 1} after it)")
    print(f"payload        {len(raw):,} bytes, sha256 {tools._sha256(raw)}")
    print(f"prompt         about {size['estimated_prompt_tokens']:,} tokens, at most "
          f"{size['high_estimate']:,} by estimate")
    print(f"cost, at most  ${size['cost_at_most_usd']:.2f} (prices of 24 December 2026)")
    print(f"model          {review.CHECKPOINT}, {review.PROVIDER_SLUG} only, no fallback, "
          "data_collection deny")
    refuse_a_second_look(repo)
    if not args.send:
        print("\nDry run. Nothing was sent.")
        return 0

    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("OPENROUTER_API_KEY is not set in this shell. Nothing was sent.")
    model, probes = (probe or review.probe)(api_key)
    run_dir = (repo / "docs" / "audit_reports"
               / (RUN_DIR_PREFIX + tools._utc_now().strftime("%Y-%m-%d")))
    metadata = {"model_requested": model, "checkpoint_pinned": review.CHECKPOINT,
                "provider_pinned": review.PROVIDER_SLUG, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "reasoning_requested": dict(review.REASONING), "data_collection": "deny",
                "commit": commit, "tag": tag[0], "files": tools.records(files),
                "payload_sha256": tools._sha256(raw), "payload_bytes": len(raw),
                "size_estimate": size, "probes": probes}
    body = review.request_body(payload, model, MAX_OUTPUT_TOKENS)
    return (send or review.send)(body, api_key, run_dir, metadata)


if __name__ == "__main__":
    sys.exit(main())
