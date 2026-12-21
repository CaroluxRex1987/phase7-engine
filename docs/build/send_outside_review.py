#!/usr/bin/env python3
"""The outside review before Amazon's audit: one request to GPT-6 Astra.

WHAT DECIDED IT

PHASE7_DECISIONS.md, "Ruling, 20 December 2026 -- entry 23's outside reviewer is
GPT-6 Astra (OpenAI) ...": the reviewer, pinned by its dated checkpoint on
OpenRouter, model and provider both; one review of the Item 16 and Item 7
drafts, v1.1's repairs and rev 10 of the auditor's instruction, in a fresh
conversation. The Part 7 document goes with them (Claude's reading of C5 (a)).
The second request that ruling names, the score check after the audit, is not
built here. How this script does it: "Decision, 21 December 2026 -- the outside
review's request ...".

WHAT IS SENT

One user message, built from git objects at one commit, never from the working
tree: the commit the one tag round9-review-sent-<date> points at. Without a tag
the dry run builds from HEAD. In order: the review's instruction; the three
texts reviewed; the Constitution v1.0's audit copy; every entry of
PHASE7_DECISIONS.md that the instruction or the three texts name by title,
whole, in the file's order; the engine's .py files that the code fingerprint
covers; and the test files the texts cite. The build refuses if a citation or a
title in rev 10 or the Part 7 document no longer holds at that commit
(check_audit_instruction.py's own checks), or if a title fits no entry or more
than one.

THE SIZE

No tokenizer of this model is pinned here, so the prompt is estimated, not
counted. Round 5's request to the same checkpoint was 1,837,687 bytes and
435,612 tokens by OpenRouter's record, 0.237 a byte. The refusal uses 0.30 a
byte, which leaves room for denser text.

THE CHECKPOINT AND THE RUN

A probe that carries nothing from the project goes first, with the same model,
provider and reasoning setting. The review is refused unless OpenRouter's record
of the probe names CHECKPOINT and OpenAI. There is no flag to send it to another
checkpoint: the ruling brings that back to Viktor. One review: once a reply is on
record, whole or cut off, the script refuses another.

The git and stream helpers are send_round8_fix_verification.py's. That script's
send is done and it is not repointed, so nothing pinned there can move this
send: the model, the provider, the prices and the limits are pinned here.

Usage (from the repository root):

    python docs/build/send_outside_review.py
    git tag round9-review-sent-<date>
    set OPENROUTER_API_KEY=sk-or-...
    python docs/build/send_outside_review.py --send
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
import time
from pathlib import Path


def _load(name: str):
    path = Path(__file__).with_name(name + ".py")
    spec = importlib.util.spec_from_file_location("phase7_review_" + name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tools = _load("send_round8_fix_verification")
citations = _load("check_audit_instruction")

CHECKPOINT = "openai/gpt-6-astra-20260903"
# The probe tries these in order; whichever is accepted, CHECKPOINT must serve it.
MODEL_NAMES = (CHECKPOINT, "openai/gpt-6-astra")
# The base slug does not opt into OpenAI's flex, fast or ultrafast tiers
# (OpenRouter's provider-selection page, a stored copy of 5 November 2026).
PROVIDER_SLUG = "openai"
PROVIDER_NAME = "OpenAI"

# OpenAI's standard endpoint for CHECKPOINT, read from OpenRouter's endpoints
# API on 21 December 2026, about 22:01 in Stockholm: context 1,050,000; prompt at
# most 922,000; completion at most 128,000. The prices are those of a prompt of
# 272,000 tokens or more. PRICE_IN is the cache-write price: round 5's prompt was
# billed as one.
CONTEXT_TOKENS = 1_050_000
MAX_PROMPT_TOKENS = 922_000
MAX_OUTPUT_TOKENS = 128_000
PRICE_IN = 25.0 / 1_000_000
PRICE_OUT = 75.0 / 1_000_000

ROUND5_TOKENS_PER_BYTE = 435_612 / 1_837_687
HIGH_TOKENS_PER_BYTE = 0.30

REASONING = {"effort": "high"}
PROBE_PROMPT = "What is 17 multiplied by 24? Reply with the number only."
PROBE_MAX_TOKENS = 4_096

INSTRUCTION = "docs/audit_package/round9_outside_review_instruction.md"
AMENDMENTS = "docs/Phase7_Constitution_v1.1_draft.md"
REV10, PART7 = citations.DOCUMENTS
CONSTITUTION = "docs/audit_package/Phase7_Constitution_v1.0_RATIFIED_AUDITCOPY.txt"
DECISIONS = citations.DECISIONS

TAG_PREFIX = "round9-review-sent-"
TAG_PATTERN = re.compile(r"^round9-review-sent-\d{4}-\d{2}-\d{2}$")
RUN_DIR_PREFIX = "round9-review_gpt-6-astra_"

DELIVERY_NOTE = (
    "Your instruction follows in full, and after it {n} files, each between a BEGIN FILE "
    "and an END FILE marker carrying its name. They are text in a single message because "
    "this is an API call and not a chat interface; their bytes are unmodified.\n"
)


# --- the package -----------------------------------------------------------------------


def find_tag(repo: Path):
    """(tag, commit) for the one round9-review-sent-<date> tag, or None."""
    tags = tools._git_text(repo, "tag", "--list", TAG_PREFIX + "*").split()
    if not tags:
        return None
    if len(tags) > 1 or not TAG_PATTERN.match(tags[0]):
        raise SystemExit(f"expected one tag {TAG_PREFIX}<YYYY-MM-DD>, found: "
                         f"{', '.join(tags)}. Nothing was sent.")
    return tags[0], tools._git_text(repo, "rev-list", "-n", "1", tags[0])


def cited_entries(texts: list[str], decisions: str) -> list[str]:
    """Every entry of the decision record a text names by title, whole, in the
    record's order. Refuses a title that fits no entry, or more than one."""
    starts = [m.start() for m in re.finditer(r"(?m)^## ", decisions)] + [len(decisions)]
    entries = [decisions[a:b] for a, b in zip(starts, starts[1:])]
    headings = [citations.flat(e.split("\n", 1)[0][3:]) for e in entries]
    wanted, problems = set(), []
    for text in texts:
        for title in map(citations.flat, citations.TITLE.findall(re.sub(r"(?m)^> ?", "", text))):
            start = title[:-1].rstrip() if title.endswith("\u2026") else None
            hits = [i for i, h in enumerate(headings)
                    if (h == title if start is None else h.startswith(start))]
            if len(hits) != 1:
                problems.append(f'"{title}" fits {len(hits)} entries')
            wanted.update(hits)
    if problems:
        raise SystemExit("Titles that do not name one entry. Nothing was sent.\n  "
                         + "\n  ".join(problems))
    return [entries[i] for i in sorted(wanted)]


def build_package(read, engine: list[str]) -> list[tuple[str, bytes]]:
    """[(name, bytes)] in the order sent, the instruction first. `read(path)` gives
    a file's bytes; `engine` is the engine's files."""
    texts = {p: read(p).decode("utf-8") for p in (INSTRUCTION, AMENDMENTS, REV10, PART7)}
    decisions = read(DECISIONS).decode("utf-8")
    problems, tests = [], set()
    for path in (REV10, PART7):
        _, wrong = citations.citation_problems(texts[path],
                                               lambda p: read(p).decode("utf-8"))
        _, unknown = citations.title_problems(texts[path], decisions)
        problems += [f"{path}: {p}" for p in wrong + unknown]
        tests |= {m.group(1) for m in citations.CITED.finditer(texts[path])}
    if problems:
        raise SystemExit("Citations that no longer hold. Nothing was sent.\n  "
                         + "\n  ".join(problems))
    entries = cited_entries(list(texts.values()), decisions)
    name = f"{DECISIONS} ({len(entries)} entries, each whole; the others are left out)"
    files = [(p, t.encode("utf-8")) for p, t in texts.items()]
    files += [(CONSTITUTION, read(CONSTITUTION)), (name, "".join(entries).encode("utf-8"))]
    files += [(p, read(p)) for p in engine + sorted(tests - set(engine))]
    return [(n, b) for n, b in files if b]


def build_payload(files: list[tuple[str, bytes]]) -> str:
    (_, instruction), rest = files[0], files[1:]
    parts = [DELIVERY_NOTE.format(n=len(rest)), "\n", instruction.decode("utf-8"), "\n"]
    for name, raw in rest:
        parts.append(f"\n===== BEGIN FILE: {name} =====\n{raw.decode('utf-8')}"
                     f"\n===== END FILE: {name} =====\n")
    return "".join(parts)


def check_size(size: int) -> dict:
    """The estimate, and a refusal if even the high one does not fit."""
    likely, high = round(size * ROUND5_TOKENS_PER_BYTE), round(size * HIGH_TOKENS_PER_BYTE)
    if high > MAX_PROMPT_TOKENS or high + MAX_OUTPUT_TOKENS > CONTEXT_TOKENS:
        raise SystemExit(f"about {high:,} prompt tokens at the high estimate: the request "
                         "may not fit. Nothing was sent.")
    return {"estimated_prompt_tokens": likely, "high_estimate": high,
            "cost_at_most_usd": round(high * PRICE_IN + MAX_OUTPUT_TOKENS * PRICE_OUT, 2)}


# --- the requests ------------------------------------------------------------------------


def request_body(content: str, model: str, max_tokens: int = MAX_OUTPUT_TOKENS) -> dict:
    return {
        "model": model,
        "messages": [{"role": "user", "content": content}],
        "max_tokens": max_tokens,
        "stream": True,
        "stream_options": {"include_usage": True},
        "plugins": [{"id": "context-compression", "enabled": False}],
        "reasoning": dict(REASONING),
        "provider": {"only": [PROVIDER_SLUG], "allow_fallbacks": False,
                     "require_parameters": True, "data_collection": "deny"},
    }


def _post(body: dict, api_key: str):
    import requests  # pinned at 2.32.5 in requirements.txt
    print(f"POST {tools.API_URL}  model={body['model']}  provider={PROVIDER_SLUG}  "
          f"max_tokens={body['max_tokens']}", flush=True)
    resp = requests.post(tools.API_URL, json=body, stream=True, timeout=(30, 900),
                         headers={"Authorization": f"Bearer {api_key}",
                                  "Content-Type": "application/json"})
    # OpenRouter names no charset; requests would decode as Latin-1 (round 6).
    resp.encoding = "utf-8"
    return resp


def probe(api_key: str, post=_post, fetch=None) -> tuple[str, list[dict]]:
    """(the model name to send with, every probe's record). Refuses unless
    OpenRouter's record says CHECKPOINT served it, from OpenAI."""
    fetch, probes = fetch or tools.fetch_generation, []
    for name in MODEL_NAMES:
        resp = post(request_body(PROBE_PROMPT, name, PROBE_MAX_TOKENS), api_key)
        if resp.status_code != 200:
            probes.append({"model_requested": name, "http_status": resp.status_code,
                           "error": resp.text[:2000]})
            print(f"probe {name}: HTTP {resp.status_code}  {resp.text[:300]}")
            continue
        got = tools.read_stream(resp.iter_lines(decode_unicode=True))
        record = (fetch(api_key, got["generation_id"]) if got["generation_id"] else None) or {}
        probes.append({"model_requested": name, "http_status": 200,
                       "generation_id": got["generation_id"], "usage": got["usage"],
                       "answer": got["content"][:200], "finish_reason": got["finish_reason"],
                       "model_reported": record.get("model"),
                       "provider_reported": record.get("provider_name")})
        served = (record.get("model"), record.get("provider_name"))
        print(f"probe {name}: answered {got['content'][:40]!r}, served by {served}")
        if served != (CHECKPOINT, PROVIDER_NAME):
            raise SystemExit(f"Refusing to send: the probe was served by {served}, not "
                             f"{(CHECKPOINT, PROVIDER_NAME)}. Only the probe was sent. "
                             "Bring it back: no other model is substituted.")
        return name, probes
    statuses = {p["http_status"] for p in probes}
    if statuses <= {401, 402}:
        # 21 December 2026: an expired key was reported as a refused model name.
        why = ("the API key" if statuses == {401} else "the account's credits"
               if statuses == {402} else "the API key or the account's credits")
        raise SystemExit(f"Refusing to send: OpenRouter refused {why}, not the model. "
                         "Nothing of the project was sent; it can be run again.")
    raise SystemExit("Refusing to send: OpenRouter accepted neither model name. Only the "
                     "probes were sent. Bring it back: no other model is substituted.")


def refuse_a_second_review(repo: Path) -> None:
    base = repo / "docs" / "audit_reports"
    held = [d.name for d in sorted(base.glob(RUN_DIR_PREFIX + "*")) if tools._holds_a_run(d)]
    if held:
        raise SystemExit(f"a reply is on record ({', '.join(held)}). The ruling is one "
                         "review; another is a decision first. Nothing was sent.")


def send(body: dict, api_key: str, run_dir: Path, metadata: dict, post=_post,
         fetch=None) -> int:
    """Streams the reply to disk as it arrives, then records what served it."""
    fetch = fetch or tools.fetch_generation
    run_dir.mkdir(parents=True, exist_ok=True)
    started = tools._utc_now()
    resp = post(body, api_key)
    if resp.status_code != 200:
        (run_dir / "http_error.txt").write_text(
            f"HTTP {resp.status_code}\n\n{resp.text[:8000]}\n", encoding="utf-8")
        print(f"HTTP {resp.status_code}: {resp.text[:300]}\nNo reply, so no review is on "
              f"record. Saved to {run_dir / 'http_error.txt'}.", file=sys.stderr)
        return 2

    gen_id = finish_reason = usage = error = None
    written = {"content": 0, "reasoning": 0}
    paths = {"content": run_dir / "report.md", "reasoning": run_dir / "reasoning.txt"}
    last = time.time()
    with open(paths["content"], "w", encoding="utf-8", newline="") as report_f, \
         open(paths["reasoning"], "w", encoding="utf-8", newline="") as reasoning_f:
        out = {"content": report_f, "reasoning": reasoning_f}
        try:
            for line in resp.iter_lines(decode_unicode=True):
                if not line or not line.startswith("data: "):
                    continue
                if line[6:].strip() == "[DONE]":
                    break
                try:
                    event = json.loads(line[6:])
                except json.JSONDecodeError:
                    continue
                gen_id = event.get("id") or gen_id
                usage = event.get("usage") or usage
                error = event.get("error") or error
                for choice in event.get("choices") or []:
                    for key, handle in out.items():
                        text = (choice.get("delta") or {}).get(key)
                        if text:
                            handle.write(text)
                            handle.flush()
                            written[key] += len(text)
                    finish_reason = choice.get("finish_reason") or finish_reason
                if time.time() - last >= 30:
                    seconds = int((tools._utc_now() - started).total_seconds())
                    print(f"  {seconds:>5}s  reasoning {written['reasoning']:>9,} chars  "
                          f"report {written['content']:>9,} chars", flush=True)
                    last = time.time()
        except Exception as exc:  # noqa: BLE001 - a dropped line still leaves a record
            error = f"{type(exc).__name__}: {exc}"

    finished = tools._utc_now()
    record = (fetch(api_key, gen_id) if gen_id else None) or {}
    if record:
        (run_dir / "generation.json").write_text(json.dumps(record, indent=2),
                                                 encoding="utf-8")
    metadata = {**metadata,
                "started_utc": started.isoformat(), "finished_utc": finished.isoformat(),
                "generation_id": gen_id, "finish_reason": finish_reason, "usage": usage,
                "stream_error": error,
                "report_chars": written["content"], "reasoning_chars": written["reasoning"],
                "report_sha256": tools._sha256(paths["content"].read_bytes()),
                "reasoning_sha256": tools._sha256(paths["reasoning"].read_bytes()),
                "model_reported": record.get("model"),
                "provider_reported": record.get("provider_name"),
                "native_tokens_prompt": record.get("native_tokens_prompt"),
                "native_tokens_completion": record.get("native_tokens_completion"),
                "total_cost_usd": record.get("total_cost")}
    (run_dir / "run_metadata.json").write_text(json.dumps(metadata, indent=2),
                                               encoding="utf-8")
    for key in ("finish_reason", "model_reported", "provider_reported",
                "native_tokens_prompt", "native_tokens_completion", "total_cost_usd"):
        print(f"{key:<26}{metadata[key]}")
    print(f"report                    {paths['content']}  ({written['content']:,} chars)")
    problems = []
    if error:
        problems.append(f"the stream ended in an error: {error}")
    if finish_reason != "stop":
        problems.append(f"finish_reason={finish_reason!r}: the review may be cut off")
    if (record.get("model"), record.get("provider_name")) != (CHECKPOINT, PROVIDER_NAME):
        problems.append("the record does not say that the pinned checkpoint served it")
    if not written["content"]:
        problems.append("no review text came back")
    for problem in problems:
        print(f"WARNING: {problem}", file=sys.stderr)
    return 1 if problems else 0


# --- main ----------------------------------------------------------------------------------


def main(argv=None, repo_root: Path | None = None) -> int:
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
    files = build_package(lambda path: tools.blob(repo, commit, path),
                          tools.engine_files(repo, commit))
    payload = build_payload(files)
    raw = payload.encode("utf-8")
    size = check_size(len(raw))
    print(f"files          {len(files)} (the instruction and {len(files) - 1} after it)")
    print(f"payload        {len(raw):,} bytes, sha256 {tools._sha256(raw)}")
    print(f"prompt         about {size['estimated_prompt_tokens']:,} tokens, at most "
          f"{size['high_estimate']:,} by estimate; the limit is {MAX_PROMPT_TOKENS:,}")
    print(f"cost, at most  ${size['cost_at_most_usd']:.2f} (prices of 21 December 2026)")
    print(f"model          {CHECKPOINT}, {PROVIDER_SLUG} only, no fallback, "
          "data_collection deny")
    refuse_a_second_review(repo)
    if not args.send:
        print("\nDry run. Nothing was sent.")
        return 0

    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("OPENROUTER_API_KEY is not set in this shell. Nothing was sent.")
    model, probes = probe(api_key)
    run_dir = (repo / "docs" / "audit_reports"
               / (RUN_DIR_PREFIX + tools._utc_now().strftime("%Y-%m-%d")))
    metadata = {"model_requested": model, "checkpoint_pinned": CHECKPOINT,
                "provider_pinned": PROVIDER_SLUG, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "reasoning_requested": dict(REASONING), "data_collection": "deny",
                "commit": commit, "tag": tag[0], "files": tools.records(files),
                "payload_sha256": tools._sha256(raw), "payload_bytes": len(raw),
                "size_estimate": size, "probes": probes}
    return send(request_body(payload, model), api_key, run_dir, metadata)


if __name__ == "__main__":
    sys.exit(main())
