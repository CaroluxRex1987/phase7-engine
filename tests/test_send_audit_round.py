"""
The audit send in two requests (docs/build/send_audit_round.py) and the build
that feeds it (docs/build/build_audit_package.py).

WHAT IT GUARDS

PHASE7_DECISIONS.md, the ruling of 29 September 2026 on what the auditor sees:
Parts 1-6 are graded on a first message alone; the Part 7 material goes in a
second, sent only after Parts 1-6 are saved. In rounds 5 and 6 the Part 7
file was in the same message as Parts 1-6, held back only by a request in its
own header (checked 29 September 2026 by rebuilding both rounds' requests).
Items 3, 4 and 5 of the preparation list for the audit.

  * the first request is the first message alone, and carries no Part 7 file;
  * the second carries the first message again, the first reply as written --
    its reasoning too (ruled 29 September, by agreeing to Claude's suggestion)
    -- and the Part 7 material;
  * both pin the model and the provider, with fallbacks and OpenRouter's
    context compression off;
  * every file the build writes into a folder is one the send sends in that
    message, and nothing else (rounds 3 and 4 built a Part 7 file no request
    ever carried);
  * the commit messages start after e65a0f7;
  * nothing is sent unless the token check was made and the request fits;
  * Part 7 is refused unless the first reply is committed, unchanged, whole
    and from the pinned provider, and the first message is the one it
    answered.

PHASE7_DECISIONS.md, "Ruling, 30 September 2026 -- what follows round 7's
first reply": run 1 asked for no reasoning and got none, and found none of
the four test bugs. Added the same day:

  * every request asks for reasoning, and --send refuses the real send
    unless a probe shows reasoning tokens above zero;
  * a round has two runs at most, and a run is any reply on record, cut off
    or not; a folder with only an HTTP error in it is not a run;
  * every run sends the bytes every earlier run sent;
  * no run is written over, and --send takes neither --out-dir nor --force;
  * Part 7 never goes to run 1, which is closed, even when it is named --
    nor to run 2, closed the same day once it scored 0 of 4 and round 7
    ended; and round 7 has had its two runs, so a third is refused;
  * the generation lookup waits about five minutes before giving up.

This file is the one test file changed while the code is frozen for round 7
(the same ruling, point 2): it tests a script that is not part of the engine,
and the rerun sends the first message by its hash from the tag.

From 4 October 2026 the send is repointed to round 8 (PHASE7_DECISIONS.md,
"Decision, 4 October 2026 -- round 8: Xiaomi MiMo-V2.6-Pro, the full package in
one session", and "-- round 8's tooling"), and this file is one of the two
test files the freeze lets change until round 8's report is triaged. Added:

  * each send names one of the four endpoints in the decided order, and only
    those; Part 7 goes to the provider that answered the first message, takes
    no --provider, and is refused when another provider answered; a 404 names
    the next in the order;
  * Part 7 is refused for a folder that is not one of this round's;
  * round 8's folders are built from round 7's, every reused file checked
    against the hash both of round 7's runs recorded, the Part 7 document
    refused while it is still the tag's text, the commit messages refused
    unless they are round 7's to the byte, and nothing written on a refusal;
  * build_audit_package.py refuses to rebuild a round that was sent (round 7's
    folders until 21 December 2026, when it moved on to round 9's);
  * the commit messages can end at a named commit (the tag), not only at HEAD.

Added 4 October 2026, once round 8's first run had scored 0 of 4
(PHASE7_DECISIONS.md, "Decision, 4 October 2026 -- round 8's first run: 0 of
4, no Part 7 to it, run 2 next"):

  * Part 7 never goes to round 8's run 1, even when it is named, and that
    run is the one committed: round 8's first message, answered by Xiaomi,
    with reasoning, finished normally.

Added 26 October 2026 (the list for after the audit, entry 54):

  * the build's engine bundle is the files code_hash reads, less
    run_tests.py and test_live.py, which go with the tests; its test bundle
    skips the directories code_hash skips, tests apart; each is sorted by
    path.

Added 26 October 2026 (the list for after the audit, entry 55):

  * each bundle's header says the order its files follow in, and they
    follow in it: the engine bundle's modules by path, then the project
    files in the order the header names them; files to go first that are
    not sorted are refused, not described.

From 21 December 2026 the build is round 9's (PHASE7_DECISIONS.md, "Decision, 21
December 2026 -- round 9's package ..."). Added:

  * a hand-written file that still holds a draft mark is refused, and --draft
    builds it into a folder of its own and nowhere else;
  * the tests of the scripts that send an audit are left out of the test bundle,
    and its header and the manifest name them;
  * the commit messages can be those of the commits that changed given paths.

From 24 December 2026 the send is round 9's too (PHASE7_DECISIONS.md, "Decision, 24
December 2026 -- round 9's send ..."): Amazon Ergo 1.0 by its dated checkpoint, on
Amazon Bedrock alone. The tests of round 8's order of four providers went with the
order. Added:

  * the build and the send name the same round, folders and files;
  * the second reply is given the room that is left, up to the cap, and never less
    than its least; the first send is refused unless that least would be there after
    a first reply at its full cap;
  * a reply that another checkpoint wrote gets no Part 7;
  * the kinds of reasoning that came back are read from the stream, what is not plain
    text is kept, and an empty reasoning text is not sent back;
  * the history names the engine's files and counts the documents; the messages'
    header counts the engine's commits left out before the range.

The same day, the second outside look at v1.1 of the Constitution
(docs/build/send_constitution_look.py; PHASE7_DECISIONS.md, "Decision, 24 December
2026 -- v1.1's third draft ..."). Added, at the end of this file:

  * it sends all 38 pages, and the auditor's 29-page copy in their place is refused;
  * it builds from its one dated tag, not the working tree, and is capped and pinned;
  * once a reply is on record it is not sent again.

From 25 December 2026 (PHASE7_DECISIONS.md, "Decision, 25 December 2026 -- round 9's
package ..."). Added:

  * --probe sends the probe alone, with no package there, and writes what came back
    where git does not see it;
  * the audit is refused when its probe was served by another provider or
    checkpoint, or by none on record, or was refused itself;
  * every request turns OpenRouter's web search off.

From 26 December 2026 (PHASE7_DECISIONS.md, "Decision, 26 December 2026 -- Ergo's
reasoning comes back sealed ..."). Added:

  * the reasoning goes back in the blocks it came in, joined as OpenRouter's own client
    joins them, and a summary never in its place; the blocks are held to the bytes that
    came and to a commit, like the report; and one endpoint is pinned;
  * a sealed block is counted as the provider counted it;
  * the probe asks a second question with the reasoning sent back and without, and the
    audit is refused when the provider read less of it than it had written;
  * a reply's lines are split where they end and nowhere else, what is lost on the way is
    said, and a send that broke off before any reply came is not a run.

The block in the first of these is the one Amazon sent on 26 December, from
docs/audit_reports/round9-probe_ergo-1.0_2026-12-26/probe.json.

From 27 December 2026. Added:

  * the package's two transcripts are made as a build makes them, outside pytest, and
    both are of runs that finished.

WHAT THESE TESTS DO NOT COVER

Nothing here touches the network: the function that would POST is replaced by a
spy, and the probe by a stand-in. send() and the probe's own POST are run on a
stand-in for the connection, fed written-out lines; what the provider really
answers is seen only by a real send. The generation lookup is fed a stand-in
session. As in test_package_token_check.py, no real
tokenizer is loaded: a counter of whitespace-separated words stands in, so the
arithmetic, the refusals and what is sent are what is asserted. No test takes a
fixture, so `run_tests.py` runs every one.

From 2 January 2027 (PHASE7_DECISIONS.md, "Decision, 2 January 2027 -- the second outside
check ...", docs/build/send_second_check.py). Added:

  * the request carries the engine, a list of what changed in the two texts and the entries
    the changed passages rest on, and names every entry it leaves out;
  * only the text that was counted is sent, from its one dated tag, under the price line,
    and once.
"""

import base64
import contextlib
import getpass
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

import pytest

from conftest import REPO_ROOT

BUILD_DIR = os.path.join(REPO_ROOT, "docs", "build")


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BUILD_DIR, filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sar = _load("phase7_send_audit_round", "send_audit_round.py")
ptc = sar.token_check


# --- stand-ins ------------------------------------------------------------------


def _words(spec, directory):
    """A stand-in tokenizer: one token per whitespace-separated word."""
    return lambda text: len(text.split())


def _render(messages, replies=()):
    """A stand-in chat template: one header word, a tag word either side of
    each message, and each earlier reply as REPLY plus its words."""
    parts = ["HEADER"]
    for i, text in enumerate(messages):
        if i:
            reasoning, answer = replies[i - 1] if i - 1 < len(replies) else ("", "")
            parts.append(f"REPLY {reasoning} {answer}")
        parts.append(f"<u> {text} </u>")
    return " ".join(parts)


def _spec(tok_dir, context):
    files = {}
    for name in sorted(os.listdir(tok_dir)):
        with open(os.path.join(tok_dir, name), "rb") as fh:
            files[name] = hashlib.sha256(fh.read()).hexdigest()
    return ptc.ModelSpec(name="Test model", hf_repo="test/model", hf_revision="0" * 40,
                         context_tokens=context, max_output_tokens=sar.MAX_OUTPUT_TOKENS,
                         render=_render, files=files)


def _write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


def _git(cwd, *args):
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=120)
    assert result.returncode == 0, f"git {' '.join(args)} failed: {result.stderr}"
    return result.stdout.strip()


class _Spy:
    """Stands in for send(): records what would have gone out, sends nothing."""

    def __init__(self):
        self.calls = []

    def __call__(self, body, api_key, run_dir, metadata, prefix):
        self.calls.append({"body": body, "run_dir": Path(run_dir),
                           "metadata": metadata, "prefix": prefix})
        return 0


def _sealed_probe():
    """The answer of the first probe, as Amazon and OpenRouter sent it."""
    with open(os.path.join(REPO_ROOT, "docs", "audit_reports",
                           "round9-probe_ergo-1.0_2026-12-26", "probe.json"),
              encoding="utf-8") as fh:
        return json.load(fh)


class _Probe:
    """Stands in for probe_reasoning(): records the body, sends nothing, and
    reports the reasoning tokens it was given, served by the pinned checkpoint
    unless told otherwise. It counts what goes in by its words, and reasoning sent
    back as `read_again` tokens, all of them unless told otherwise. What `second`
    holds is reported in place of the rest once a reply is sent back."""

    def __init__(self, reasoning_tokens=7, read_again=None, second=None, **reported):
        self.reported = {"http_status": 200, "reasoning_tokens": reasoning_tokens,
                         "provider_reported": sar.PROVIDER_NAME,
                         "model_reported": sar.MODEL, "answer": "408",
                         "reasoning": "Multiplied.", "reasoning_details": [
                             {"type": "reasoning.summary", "summary": "Multiplied."},
                             {"type": "reasoning.encrypted", "data": "AAAA"}], **reported}
        self.read_again = reasoning_tokens if read_again is None else read_again
        self.second = second or {}
        self.calls = []

    def __call__(self, body, api_key):
        self.calls.append(body)
        went_in = sum(len(message["content"].split()) for message in body["messages"])
        if any("reasoning_details" in message for message in body["messages"]):
            went_in += self.read_again
        return {**self.reported, "usage": {"prompt_tokens": went_in},
                **(self.second if len(body["messages"]) > 1 else {})}


class _Repo:
    """A throwaway git repository holding this round's package, a pinned
    stand-in tokenizer folder, and optionally a first reply."""

    def __init__(self):
        self.base = tempfile.mkdtemp(prefix="phase7_send_audit_")
        self.root = Path(self.base) / "repo"
        self.root.mkdir()
        _git(self.root, "init", "-q")
        _git(self.root, "config", "user.email", "test@example.com")
        _git(self.root, "config", "user.name", "test")
        _git(self.root, "config", "core.autocrlf", "false")
        _git(self.root, "config", "commit.gpgsign", "false")
        round_dir = self.root / "docs" / "audit_package" / sar.ROUND
        self.message1 = round_dir / "MESSAGE1_PARTS1-6"
        self.message2 = round_dir / "MESSAGE2_PART7"
        for name in sar.MESSAGE1_FILES:
            _write(str(self.message1 / name), f"first message file {name}\n")
        for name in sar.MESSAGE2_FILES:
            _write(str(self.message2 / name), f"part seven file {name}\n")
        self.tok = self.root.parent / "tok"
        _write(str(self.tok / "tokenizer.json"), "{}")
        _write(str(self.root / "README.md"), "throwaway\n")
        self.commit("initial")
        self.run_dir = self.root / "docs" / "audit_reports" / f"{sar.RUN_DIR_PREFIX}2026-10-05"

    def commit(self, message):
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", message)
        return _git(self.root, "rev-parse", "HEAD")

    def payload_sha256(self):
        _, texts = sar.read_package(self.message1)
        return hashlib.sha256(sar.build_payload(texts).encode("utf-8")).hexdigest()

    def first_reply(self, answer="## Part 1\r\nA finding.\n", reasoning="I read it.\nAll of it.",
                    pieces=(), **overrides):
        """`pieces` are the reasoning_details as they came: none, unless given."""
        details = "".join(json.dumps(piece) + "\n" for piece in pieces)
        _write(str(self.run_dir / "turn1_report.md"), answer)
        _write(str(self.run_dir / "turn1_reasoning.txt"), reasoning)
        _write(str(self.run_dir / "turn1_reasoning_details.jsonl"), details)
        meta = {
            "model": sar.MODEL,
            "provider_pinned": sar.PROVIDER_SLUG,
            "payload_sha256": self.payload_sha256(),
            "finish_reason": "stop",
            "provider_reported": sar.PROVIDER_NAME,
            "model_reported": sar.MODEL,
            "report_chars": len(answer),
            "report_sha256": hashlib.sha256(answer.encode("utf-8")).hexdigest(),
            "reasoning_sha256": hashlib.sha256(reasoning.encode("utf-8")).hexdigest(),
            "reasoning_details_sha256": hashlib.sha256(details.encode("utf-8")).hexdigest(),
        }
        meta.update(overrides)
        _write(str(self.run_dir / "turn1_run_metadata.json"), json.dumps(meta, indent=2))

    def recorded_run(self, name, payload_sha256=None, metadata=True, report="Part 1.\n"):
        """A run on record in docs/audit_reports/<name>/, as a send leaves it."""
        run_dir = self.root / "docs" / "audit_reports" / name
        if report is not None:
            _write(str(run_dir / "turn1_report.md"), report)
        if metadata:
            meta = {"payload_sha256": payload_sha256 or self.payload_sha256()}
            _write(str(run_dir / "turn1_run_metadata.json"), json.dumps(meta))
        return run_dir

    def main(self, argv, context=10_000_000, spy=None, probe=None):
        spy = spy if spy is not None else _Spy()
        probe = probe if probe is not None else _Probe()
        models = {sar.TOKEN_CHECK_MODEL: _spec(str(self.tok), context)}
        self.asked = 0

        def key():
            self.asked += 1
            return "sk-or-test"

        with contextlib.redirect_stdout(io.StringIO()):
            code = sar.main(argv, repo_root=self.root, models=models, counter_factory=_words,
                            send_fn=spy, probe_fn=probe, key_fn=key)
        return code, spy

    def refused(self, argv, context=10_000_000, probe=None, probed=0):
        """The refusal's text. Nothing is sent but `probed` of the probe's requests:
        none, unless the refusal comes after it."""
        spy = _Spy()
        probe = probe if probe is not None else _Probe()
        with pytest.raises(SystemExit) as info:
            self.main(argv, context=context, spy=spy, probe=probe)
        assert spy.calls == [], "a refusal sent something"
        assert len(probe.calls) == probed, "the probe went out when it should not"
        assert self.asked == (1 if probed else 0), "the key was asked for before a refusal"
        return str(info.value)

    def close(self):
        shutil.rmtree(self.base, ignore_errors=True)


def _texts(names, prefix):
    return {name: f"{prefix} {name}\n" for name in names}


# --- what each request carries -------------------------------------------------


def test_the_first_request_is_the_first_message_alone():
    payload = sar.build_payload(_texts(sar.MESSAGE1_FILES, "one"))
    body = sar.build_request_body(payload, allow_data_collection=False)
    assert body["messages"] == [{"role": "user", "content": payload}]
    for name in sar.MESSAGE2_FILES:
        assert name not in payload
    for name in sar.MESSAGE1_ATTACHMENTS:
        assert f"BEGIN FILE: {name} =====" in payload


def test_the_second_request_carries_the_first_message_the_reply_and_part7():
    payload = sar.build_payload(_texts(sar.MESSAGE1_FILES, "one"))
    part7 = sar.build_part7_payload(_texts(sar.MESSAGE2_FILES, "seven"))
    body = sar.build_part7_request_body(
        payload, sar.reply_message("my answer", "my reasoning", []), part7,
        allow_data_collection=False, max_tokens=50_000)
    first = sar.build_request_body(payload, allow_data_collection=False)
    assert body["messages"][0] == first["messages"][0]
    assert body["messages"][1] == {"role": "assistant", "content": "my answer",
                                   "reasoning": "my reasoning"}
    assert body["messages"][2] == {"role": "user", "content": part7}
    assert len(body["messages"]) == 3
    assert (first["max_tokens"], body["max_tokens"]) == (sar.MAX_OUTPUT_TOKENS, 50_000)
    positions = [part7.index(f"BEGIN FILE: {name} =====") for name in sar.MESSAGE2_FILES]
    assert positions == sorted(positions)
    # No text of the reasoning came back: the field is left out, not sent empty.
    assert sar.reply_message("my answer", "", []) == {"role": "assistant",
                                                      "content": "my answer"}


def test_reasoning_goes_back_in_the_blocks_it_came_in_and_never_as_its_summary():
    seen = _sealed_probe()
    blocks = seen["reasoning_details"]
    assert [block["type"] for block in blocks] == ["reasoning.summary", "reasoning.encrypted"]
    # The string holds the summary and nothing of what is sealed. Sent back alone, as
    # until 26 December, it would have passed for the reasoning.
    assert seen["reasoning"] == blocks[0]["summary"]
    reply = sar.reply_message(seen["answer"], seen["reasoning"],
                              sar.join_reasoning_details(blocks))
    assert reply == {"role": "assistant", "content": "408", "reasoning_details": blocks}
    # The sealed block ends in the endpoint that wrote it: the one that is pinned.
    tail = blocks[1]["data"].rsplit(".", 1)[1]
    written_by = json.loads(base64.urlsafe_b64decode(tail + "=" * (-len(tail) % 4)))
    assert written_by == {"endpoint_slug": f"{sar.MODEL}|{sar.PROVIDER_SLUG}"}


def test_the_pieces_of_a_stream_are_joined_as_openrouters_client_joins_them():
    summary, sealed = _sealed_probe()["reasoning_details"]
    words = summary["summary"].split(" ")
    pieces = [dict(summary, summary=words[0])]
    pieces += [{"type": "reasoning.summary", "summary": " " + word, "index": 0}
               for word in words[1:]]
    kept = json.dumps(pieces + [sealed])
    assert sar.join_reasoning_details(pieces + [sealed]) == [summary, sealed]
    assert json.dumps(pieces + [sealed]) == kept, "the pieces themselves were changed"
    # A sealed block is whole as it comes, however many there are, and what follows
    # one starts a block of its own.
    assert sar.join_reasoning_details(pieces + [sealed, sealed, summary]) == [
        summary, sealed, sealed, summary]
    # Plain text is joined up to the signature that closes it.
    text = {"type": "reasoning.text"}
    assert sar.join_reasoning_details([
        dict(text, text="One "), dict(text, text="two."), dict(text, signature="s1", format="f"),
        dict(text, text="Three."), {"type": "reasoning.new", "x": 1}, {"data": "?"}]) == [
            dict(text, text="One two.", signature="s1", format="f"), dict(text, text="Three."),
            {"type": "reasoning.new", "x": 1}, {"data": "?"}]
    assert sar.join_reasoning_details([]) == []


def test_both_requests_pin_the_provider_and_turn_compression_and_searching_off():
    payload = sar.build_payload(_texts(sar.MESSAGE1_FILES, "one"))
    part7 = sar.build_part7_payload(_texts(sar.MESSAGE2_FILES, "seven"))
    for body in (sar.build_request_body(payload, False),
                 sar.build_part7_request_body(payload, sar.reply_message("a", "r", []), part7,
                                              False, sar.MAX_OUTPUT_TOKENS)):
        assert body["model"] == "amazon/ergo-1.0-20261201"
        assert body["provider"]["only"] == ["amazon-bedrock/global"]
        assert body["provider"]["allow_fallbacks"] is False
        assert body["provider"]["data_collection"] == "deny"
        assert body["plugins"] == [{"id": "context-compression", "enabled": False},
                                   {"id": "web", "enabled": False}]
        assert "tools" not in body
        assert body["max_tokens"] == sar.MAX_OUTPUT_TOKENS
    assert sar.MAX_OUTPUT_TOKENS > sar.LARGEST_PRIOR_RESPONSE
    assert 0 < sar.PART7_MIN_OUTPUT_TOKENS < sar.MAX_OUTPUT_TOKENS
    assert sar.TOKEN_CHECK_MODEL == "ergo-1.0" and sar.PROVIDER_NAME == "Amazon Bedrock"
    assert sar.MAX_OUTPUT_TOKENS <= ptc.MODELS[sar.TOKEN_CHECK_MODEL].max_output_tokens


def test_a_part7_folder_with_a_file_too_many_or_too_few_is_refused():
    repo = _Repo()
    try:
        sar.read_part7(repo.message2)  # as built
        _write(str(repo.message2 / "extra.md"), "x")
        with pytest.raises(SystemExit) as info:
            sar.read_part7(repo.message2)
        assert "extra.md" in str(info.value)
        os.remove(repo.message2 / "extra.md")
        os.remove(repo.message2 / sar.MESSAGE2_FILES[0])
        with pytest.raises(SystemExit) as info:
            sar.read_part7(repo.message2)
        assert sar.MESSAGE2_FILES[0] in str(info.value)
    finally:
        repo.close()


# --- the build and the send agree ------------------------------------------------


def _load_builder(tmp):
    bap = _load("phase7_build_audit_package_for_send", "build_audit_package.py")
    bap.PACKAGE_DIR = tmp
    bap.OUT_DIR = os.path.join(tmp, bap.ROUND)
    bap.MESSAGE1_DIR = os.path.join(bap.OUT_DIR, "MESSAGE1_PARTS1-6")
    bap.MESSAGE2_DIR = os.path.join(bap.OUT_DIR, "MESSAGE2_PART7")
    # A round that was sent is not rebuilt; what is checked here is the layout
    # it builds, so the guard is lifted whatever it says.
    bap.SENT = False
    # The engine runs and the git history are slow and are not what this
    # checks: which files land in which folder is.
    bap._transcripts = lambda: "transcripts\n"
    bap._history_metadata = lambda: "history\n"
    bap._full_messages = lambda **kwargs: "messages\n"
    return bap


def test_every_file_the_build_writes_is_one_the_send_sends():
    tmp = tempfile.mkdtemp(prefix="phase7_build_")
    try:
        bap = _load_builder(tmp)
        for name in bap.HAND_WRITTEN:
            _write(os.path.join(tmp, name), f"hand-written {name}\n")
        asked = []
        bap._full_messages = lambda **kwargs: asked.append(kwargs) or "messages\n"
        with contextlib.redirect_stdout(io.StringIO()):
            bap.main()
        # The engine's commits only, and the ones left out before them counted.
        assert asked == [{"paths": bap.PART7_COMMIT_PATHS, "audited": bap.PART7_LAST_AUDITED}]
        # Both are round 9's since 24 December 2026, so the sets are equal.
        assert bap.ROUND == sar.ROUND == "round9"
        assert sar.INSTRUCTION_FILE == "item16_review_instruction_rev10.md"
        assert sar.INSTRUCTION_FILE in bap.MESSAGE1_HAND_WRITTEN
        assert sorted(os.listdir(bap.MESSAGE1_DIR)) == sorted(sar.MESSAGE1_FILES)
        assert bap.MESSAGE2_HAND_WRITTEN == ["part7_material_round9_PART7_ONLY.md"]
        assert sorted(os.listdir(bap.MESSAGE2_DIR)) == sorted(sar.MESSAGE2_FILES)
        # Sixteen digits of each file's hash since 24 December 2026, not all 64.
        with open(os.path.join(bap.MESSAGE1_DIR, "MANIFEST.md"), encoding="utf-8") as fh:
            digests = dict(re.findall(r"- `(.+)` — \d+ bytes — `([0-9a-f]+)`", fh.read()))
        whole = hashlib.sha256(bap._read("main.py").encode("utf-8")).hexdigest()
        assert digests["main.py"] == whole[:16]
        assert {len(digest) for digest in digests.values()} == {16}
        assert bap.MESSAGE1_DIR.endswith("MESSAGE1_PARTS1-6")
        assert bap.MESSAGE2_DIR.endswith("MESSAGE2_PART7")
        # And the send reads the folders the build writes, with nothing named.
        root = Path(tmp) / "repo"
        shutil.copytree(bap.OUT_DIR, root / "docs" / "audit_package" / bap.ROUND)
        with contextlib.redirect_stdout(io.StringIO()):
            assert sar.main([], repo_root=root) == 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_the_transcripts_in_the_package_are_of_runs_that_finished():
    """
    Found on 27 December 2026, before anything was sent: the package's second run
    is made from a test file, which had come to import conftest, and the build
    runs outside pytest. The package would have carried a traceback where the
    panel belongs, and every other test here puts a stand-in in the transcripts'
    place. So this one makes them as a build does, in a process of its own.
    """
    pytest.importorskip("pandas_ta")
    script = os.path.join(BUILD_DIR, "build_audit_package.py")
    code = ("import importlib.util, sys\n"
            "sys.stdout.reconfigure(encoding='utf-8')\n"
            "spec = importlib.util.spec_from_file_location('bap', sys.argv[1])\n"
            "bap = importlib.util.module_from_spec(spec)\n"
            "spec.loader.exec_module(bap)\n"
            "print(bap._transcripts())\n")
    tmp = tempfile.mkdtemp(prefix="phase7_transcripts_test_")
    try:
        made = subprocess.run([sys.executable, "-c", code, script], cwd=tmp,
                              capture_output=True, text=True, encoding="utf-8")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    assert made.returncode == 0, made.stderr
    text = made.stdout
    assert "This run raised" not in text, text[text.index("This run raised"):][:1500]
    assert text.count("**Action: ") == 2 and "**Error: " not in text, text[:6000]
    decided = re.findall(r"^DECISION      : (.+)$", text, re.M)
    assert len(decided) == 2 and "DEGRADED" not in text, decided
    # Both runs wrote where the build meant them to, and it is not said where that was.
    assert text.count("Decision logged to <TEMP>/logs/pinned/") == 2, text


def test_the_build_refuses_without_the_part7_document_and_writes_nothing():
    tmp = tempfile.mkdtemp(prefix="phase7_build_")
    try:
        bap = _load_builder(tmp)
        for name in bap.MESSAGE1_HAND_WRITTEN:
            _write(os.path.join(tmp, name), f"hand-written {name}\n")
        with pytest.raises(SystemExit) as info:
            with contextlib.redirect_stdout(io.StringIO()):
                bap.main()
        assert bap.MESSAGE2_HAND_WRITTEN[0] in str(info.value)
        assert "Nothing has been written" in str(info.value)
        assert not os.path.exists(bap.OUT_DIR)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_a_draft_is_refused_and_draft_builds_it_in_its_own_folder_only():
    tmp = tempfile.mkdtemp(prefix="phase7_build_")
    try:
        bap = _load_builder(tmp)
        for name in bap.HAND_WRITTEN:
            _write(os.path.join(tmp, name), f"hand-written {name}\n")
        marked = bap.MESSAGE1_HAND_WRITTEN[0]
        _write(os.path.join(tmp, marked), f"on {bap.DRAFT_MARK}SEND: the date\n")
        with pytest.raises(SystemExit) as info:
            with contextlib.redirect_stdout(io.StringIO()):
                bap.main()
        assert f"{marked} (1)" in str(info.value)
        assert not os.path.exists(bap.OUT_DIR)

        draft = os.path.join(tmp, "a draft")
        with contextlib.redirect_stdout(io.StringIO()):
            bap.main(["--draft", draft])
        assert not os.path.exists(bap.OUT_DIR), "a draft wrote into the round's folder"
        first = os.path.join(draft, "MESSAGE1_PARTS1-6")
        assert marked in os.listdir(first)
        for name in ("MANIFEST.md", "phase7_test_suite.md"):
            with open(os.path.join(first, name), encoding="utf-8") as fh:
                text = fh.read()
            for withheld in bap.WITHHELD_TESTS:
                assert os.path.isfile(os.path.join(REPO_ROOT, withheld)), withheld
                assert withheld in text, f"{name} does not say {withheld} is left out"
                assert f"=== FILE: {withheld} ===" not in text
        with pytest.raises(SystemExit) as info:
            bap.main(["--draft", draft])
        assert "exists" in str(info.value)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_part7_commit_messages_start_after_the_cut():
    base = tempfile.mkdtemp(prefix="phase7_cut_")
    try:
        _git(base, "init", "-q")
        _git(base, "config", "user.email", "test@example.com")
        _git(base, "config", "user.name", "test")
        _git(base, "config", "commit.gpgsign", "false")
        hashes = []
        for word in ("alpha", "bravo", "charlie"):
            _write(os.path.join(base, f"{word}.txt"), word)
            _git(base, "add", "-A")
            _git(base, "commit", "-q", "-m", f"commit {word}")
            hashes.append(_git(base, "rev-parse", "HEAD"))
        bap = _load("phase7_build_audit_package_cut", "build_audit_package.py")
        bap.REPO = base
        text = bap._full_messages(since=hashes[0][:7])
        assert "commit bravo" in text and "commit charlie" in text
        assert "commit alpha" not in text
        assert f"the 2 commits made after `{hashes[0]}`" in text
        assert f"commit {hashes[0]}" not in text
        # Ended at a named commit, as round 8 ends them at the tag.
        text = bap._full_messages(since=hashes[0][:7], until=hashes[1])
        assert "commit bravo" in text and "commit charlie" not in text
        assert f"the 1 commits made after `{hashes[0]}`" in text
        # Only the commits that changed a path, and the header says so.
        assert "Of the" not in text
        text = bap._full_messages(since=hashes[0][:7], paths=("*.txt", ":!bravo.txt"))
        assert "commit charlie" in text and "commit bravo" not in text
        assert f"the 1 commits made after `{hashes[0]}`" in text
        assert "Of the 2 commits made in that range" in text
        assert "Left out" not in text
        # And what is left out before the range is counted, by the same paths.
        text = bap._full_messages(since=hashes[1], paths=("*.txt",), audited=hashes[0][:7])
        assert "commit charlie" in text and "commit bravo" not in text
        assert "the messages of the 1 commits that" in text
        assert f"after `{hashes[0][:7]}`" in text
        text = bap._full_messages(since=hashes[1], paths=("*.txt", ":!bravo.txt"),
                                  audited=hashes[0][:7])
        assert "the messages of the 0 commits that" in text
        with pytest.raises(SystemExit) as info:
            bap._full_messages(since="0000000")
        assert "REFUSING TO BUILD" in str(info.value)
    finally:
        shutil.rmtree(base, ignore_errors=True)


def test_the_cut_is_the_ruled_commit():
    assert sar.MESSAGE2_FILES[-1] == "commit_messages_PART7_ONLY.md"
    bap = _load("phase7_build_audit_package_const", "build_audit_package.py")
    # Round 9's: from the redesign's first stage on, and what is left out counted
    # from the commit rounds 7 and 8's package was built from. Round 8's own cut
    # is named in its builder, and checked to the byte below.
    assert bap.PART7_LAST_AUDITED == "e186423" == b8.TAG_COMMIT
    assert bap.PART7_COMMITS_SINCE == "696af24"
    first = _git(REPO_ROOT, "rev-list", "--reverse", "--topo-order",
                 f"{bap.PART7_COMMITS_SINCE}..HEAD", "--", *bap.PART7_COMMIT_PATHS).split()[0]
    assert first.startswith("6038283")
    assert _git(REPO_ROOT, "log", "-1", "--format=%s", first).startswith("Redesign stage 1,")
    assert bap.ROUND == "round9"
    assert b8.COMMITS_SINCE == "e65a0f7"


def test_the_history_names_the_engines_files_and_counts_the_documents():
    base = tempfile.mkdtemp(prefix="phase7_history_")
    try:
        _git(base, "init", "-q")
        _git(base, "config", "user.email", "test@example.com")
        _git(base, "config", "user.name", "test")
        _git(base, "config", "commit.gpgsign", "false")
        named = ["core/a.py", "main.py", "requirements.txt", "tests/fixtures/b.json",
                 "githooks/pre-push"]
        counted = ["docs/round7_somebody.md", "docs/build/tool.py", "qwen_1.txt", "README.md",
                   "decision_log_backups/x.jsonl", "Claude outputs/old.py"]
        for path in named + counted:
            _write(os.path.join(base, path), "one\ntwo\nthree\n")
        with open(os.path.join(base, "docs", "x.pdf"), "wb") as fh:
            fh.write(b"\x00\x01\x00")
        _git(base, "add", "-A")
        _git(base, "commit", "-q", "-m", "SUBJECT one")
        _git(base, "mv", "core/a.py", "core/z.py")
        _git(base, "mv", "docs/round7_somebody.md", "docs/round7_moved.md")
        _git(base, "mv", "qwen_1.txt", "docs/qwen_1.txt")
        _git(base, "commit", "-q", "-m", "SUBJECT two")
        bap = _load("phase7_build_audit_package_history", "build_audit_package.py")
        bap.REPO = base
        text = bap._history_metadata()
        for path in named:
            assert f"- `{path}` +3 / -0\n" in text, path
        assert "SUBJECT" not in text
        for name in ("somebody", "round7", "qwen", "README", "x.jsonl", "old.py", "tool.py"):
            assert name not in text, name
        assert "- documents and records, 7: +18 / -0\n" in text
        assert "- `core/{a.py => z.py}` +0 / -0\n- documents and records, 2: +0 / -0\n" in text
        assert text.count("\n### ") == 2
    finally:
        shutil.rmtree(base, ignore_errors=True)


# --- what the package reads as the engine ------------------------------------------


def test_the_package_reads_the_engine_code_hash_reads():
    """
    build_audit_package.py's two bundles, held to code_hash's walk (26 October
    2026; the list for after the audit, entry 54, found on 25 October landing
    entry 51).

    The engine bundle is what an auditor reads as the engine; code_hash is what
    every decision record counts as the engine. The build skipped a list of
    directories of its own, which lacked Logs, env, aider-env, Backup and
    Claude outputs and had node_modules: a .py file under one of the five
    would have gone to the auditor as the engine and was not the engine in any
    record, and one under node_modules/ was the engine and would have been
    left out. Lists of the same directories, drifted apart (rule 11).

    The engine bundle is now code_hash's own walk less run_tests.py and
    test_live.py, which go with the tests, and the test bundle is those two and
    every .py under tests/ in no directory code_hash skips, tests apart. This
    holds it on a tree built for it: a .py file in a directory of every name
    code_hash skips, at the top, under core/ and under tests/ -- so a tests/
    under core/, in neither bundle, and one under tests/, in the test bundle --
    beside files in directories it does not skip, four of them named like
    ones it does, and one under node_modules/; with the repository's
    core/code_fingerprint.py copied in, since the build reads what the engine
    is from the tree it packages. Then on the repository itself. Each bundle's
    files are sorted by path.
    """
    from core.code_fingerprint import EXCLUDED_DIR_NAMES, iter_source_files

    excluded = set(EXCLUDED_DIR_NAMES)

    def dirs(rel):
        return rel.split("/")[:-1]

    def compare(what, got, expected):
        got, expected = set(got), set(expected)
        return ([f"{what} reads {p}, and should not" for p in sorted(got - expected)]
                + [f"{what} does not read {p}" for p in sorted(expected - got)])

    def in_order(what, files):
        return [] if files == sorted(files) else [f"{what} is not sorted by path"]

    planted = {"main.py", "run_tests.py", "test_live.py", "core/__init__.py",
               "core/a.py", "models/sub/b.py", "tests/test_c.py", "tests/sub/test_d.py",
               # Named like a directory code_hash skips, and not one: the
               # walks match whole names.
               "environment/e.py", "Backups/f.py",
               "tests/environment/test_g.py", "tests/Backups/test_h.py",
               # The engine to code_hash; the build's own list skipped it.
               "node_modules/i.py"}
    for name in excluded:
        for parent in ("", "core/", "tests/"):
            planted.add(f"{parent}{name}/skipped.py")
    engine = {p for p in planted if not set(dirs(p)) & excluded}
    engine.add("core/code_fingerprint.py")
    suite = {p for p in planted if dirs(p)[:1] == ["tests"]
             and not set(dirs(p)[1:]) & (excluded - {"tests"})}

    tmp = tempfile.mkdtemp(prefix="phase7_package_walk_")
    try:
        for rel in sorted(planted):
            _write(os.path.join(tmp, *rel.split("/")), "x = 1\n")
        shutil.copyfile(os.path.join(REPO_ROOT, "core", "code_fingerprint.py"),
                        os.path.join(tmp, "core", "code_fingerprint.py"))
        bap = _load("phase7_build_audit_package_walk", "build_audit_package.py")
        bap.REPO = tmp
        source, tests = bap._walk("source"), bap._walk("tests")
        problems = (compare("code_hash's walk of the planted tree",
                            iter_source_files(tmp), engine)
                    + compare("the engine bundle of it", source,
                              engine - bap.TEST_ROOT_FILES)
                    + compare("the test bundle of it", tests,
                              suite | bap.TEST_ROOT_FILES)
                    + in_order("the engine bundle of it", source)
                    + in_order("the test bundle of it", tests))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    bap = _load("phase7_build_audit_package_walk_repo", "build_audit_package.py")
    source, tests = bap._walk("source"), bap._walk("tests")
    code = iter_source_files(REPO_ROOT)
    if not code:
        problems.append("code_hash's walk of the repository reads no file")
    at_root = {p for p in bap.TEST_ROOT_FILES if os.path.isfile(os.path.join(REPO_ROOT, p))}
    top = {f"tests/{n}" for n in os.listdir(os.path.join(REPO_ROOT, "tests"))
           if n.endswith(".py")}
    problems += compare("the engine bundle of the repository", source, set(code) - at_root)
    problems += [f"the test bundle of the repository does not read {p}"
                 for p in sorted((top | at_root) - set(tests) - set(bap.WITHHELD_TESTS))]
    problems += [f"the test bundle of the repository reads {p}, which is withheld"
                 for p in tests if p in bap.WITHHELD_TESTS]
    problems += [f"the test bundle of the repository reads {p}, which is not test material"
                 for p in tests if not (p.startswith("tests/") or p in bap.TEST_ROOT_FILES)]
    problems += [f"both bundles of the repository read {p}"
                 for p in sorted(set(source) & set(tests))]
    problems += in_order("the engine bundle of the repository", source)
    problems += in_order("the test bundle of the repository", tests)

    assert not problems, (
        "the audit package does not read the engine code_hash reads:\n  "
        + "\n  ".join(problems))


def test_each_bundle_says_the_order_its_files_follow_in():
    """
    build_audit_package.py's bundle headers, held to the files that follow
    them (26 October 2026; the list for after the audit, entry 55, found on
    26 October landing entry 54).

    _bundle wrote "N files follow, in path order" above each bundle, and the
    engine bundle is the engine's modules, sorted, and then the five project
    files, which are not among them by path: a small untrue sentence in what
    an auditor is told about its own material. The header is now made from
    what follows it. This builds both bundles as main() does, from the
    repository, and reads each one back: the count, the files that come in
    path order, and the project files named in the order they come. First,
    the call that wrote the untrue header -- the modules and the project
    files as one list -- is refused.
    """
    bap = _load("phase7_build_audit_package_order", "build_audit_package.py")
    source, tests = bap._walk("source"), bap._walk("tests")
    project = [p for p in bap.PROJECT_FILES if os.path.exists(os.path.join(REPO_ROOT, p))]
    assert source and tests and project, "the repository gives the build nothing to bundle"

    try:
        bap._bundle(source + project, "old", "the call before 26 October")
    except ValueError:
        pass
    else:
        raise AssertionError("_bundle took the modules and the project files as one "
                             "list, and its header says that list is in path order")

    def markers(text):
        return [line[len("=== FILE: "):-len(" ===")] for line in text.split("\n")
                if line.startswith("=== FILE: ") and line.endswith(" ===")]

    problems = []
    for what, text, first, then in (
            ("the engine bundle", bap._bundle(source, "t", "p", then=project)[0],
             source, project),
            ("the test bundle", bap._bundle(tests, "t", "p")[0], tests, [])):
        header, _, body = text.partition("```")
        follow = markers(text)
        if follow != first + then:
            problems.append(f"{what} does not carry the files it was given, in order")
        if follow[:len(first)] != sorted(follow[:len(first)]):
            problems.append(f"{what}'s first {len(first)} files are not in path order")
        if f" {len(follow)} files follow" not in header:
            problems.append(f"{what}'s header does not say {len(follow)} files follow")
        if then:
            if f"the first {len(first)} in path order, then " not in header:
                problems.append(f"{what}'s header does not say how many come in path order")
            at = [header.find(p) for p in then]
            if -1 in at or at != sorted(at):
                problems.append(f"{what}'s header does not name {then} in the order "
                                f"they follow")
            if "follow, in path order" in header:
                problems.append(f"{what}'s header says every file follows in path order")
        elif "files follow, in path order." not in header:
            problems.append(f"{what}'s header does not say its files follow in path order")

    assert not problems, ("a bundle's header says one order and its files follow "
                          "another:\n  " + "\n  ".join(problems))


# --- the first send: measured, or not sent ----------------------------------------


def test_send_refuses_without_the_tokenizer_folder_and_sends_nothing():
    repo = _Repo()
    try:
        text = repo.refused(["--send"])
        assert "--tokenizer-dir" in text
        # A dry run without it is allowed, and says the check was not made.
        assert repo.main([])[0] == 0
    finally:
        repo.close()


def test_send_refuses_when_the_whole_conversation_does_not_fit():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send"]
        _, spy = repo.main(argv)
        counted = spy.calls[0]["metadata"]["token_check"]
        # Exactly enough: the second request with the first reply at its full
        # cap, the least its own reply is sent with, and what is left alone.
        enough = (counted["request2_prompt_tokens_worst_case"]
                  + sar.PART7_MIN_OUTPUT_TOKENS + sar.COUNT_SLACK_TOKENS)
        assert repo.main(argv, context=enough)[0] == 0
        text = repo.refused(argv, context=enough - 1)
        assert "does not fit" in text
    finally:
        repo.close()


def test_send_refuses_with_a_tokenizer_it_was_not_pinned_to():
    repo = _Repo()
    try:
        spy = _Spy()
        models = {sar.TOKEN_CHECK_MODEL: _spec(str(repo.tok), 10_000_000)}
        _write(str(repo.tok / "tokenizer.json"), "{ }")
        with pytest.raises(SystemExit) as info:
            with contextlib.redirect_stdout(io.StringIO()):
                sar.main(["--tokenizer-dir", str(repo.tok), "--send"], repo_root=repo.root,
                         models=models, counter_factory=_words, send_fn=spy)
        assert str(info.value).startswith("CHECK NOT MADE:")
        assert spy.calls == []
    finally:
        repo.close()


def test_send_sends_the_first_message_alone_once_it_is_measured():
    repo = _Repo()
    try:
        code, spy = repo.main(["--tokenizer-dir", str(repo.tok), "--send"])
        assert code == 0
        [call] = spy.calls
        assert call["prefix"] == "turn1_"
        assert len(call["body"]["messages"]) == 1
        counted = call["metadata"]["token_check"]
        assert counted["request1_prompt_tokens"] > 0
        assert (counted["request2_prompt_tokens_worst_case"]
                > counted["request1_prompt_tokens"] + sar.MAX_OUTPUT_TOKENS)
        assert call["metadata"]["payload_sha256"] == repo.payload_sha256()
        assert call["run_dir"].name.startswith("round9_ergo-1.0_2")
        assert call["metadata"]["provider_pinned"] == "amazon-bedrock/global"
        assert call["body"]["max_tokens"] == sar.MAX_OUTPUT_TOKENS
        assert call["metadata"]["reasoning_probe"]["reasoning_tokens"] == 7
        assert call["metadata"]["reasoning_probe"]["reasoning_tokens_read_again"] == 7
        assert call["metadata"]["reasoning_requested"] == {"enabled": True}
    finally:
        repo.close()


# --- round 7's second run: ruled 30 September 2026 -------------------------------


def test_every_request_and_the_probe_ask_for_reasoning():
    payload = sar.build_payload(_texts(sar.MESSAGE1_FILES, "one"))
    part7 = sar.build_part7_payload(_texts(sar.MESSAGE2_FILES, "seven"))
    probe = sar.build_probe_body(allow_data_collection=False)
    seen = _sealed_probe()
    seconds = [sar.build_probe_second_body(seen, with_reasoning, False)
               for with_reasoning in (True, False)]
    for body in (sar.build_request_body(payload, False),
                 sar.build_part7_request_body(payload, sar.reply_message("a", "r", []), part7,
                                              False, 50_000),
                 probe, *seconds):
        assert body["reasoning"] == {"enabled": True}
        assert body["model"] == "amazon/ergo-1.0-20261201"
        assert body["provider"]["only"] == ["amazon-bedrock/global"]
        assert body["provider"]["allow_fallbacks"] is False
        assert body["provider"]["data_collection"] == "deny"
    # The probe carries two short questions and nothing from the package.
    assert probe["messages"] == [{"role": "user", "content": sar.PROBE_PROMPT}]
    for body, reply in zip(seconds, (
            {"role": "assistant", "content": "408",
             "reasoning_details": seen["reasoning_details"]},
            {"role": "assistant", "content": "408"})):
        assert body["messages"] == [*probe["messages"], reply,
                                    {"role": "user", "content": sar.PROBE_SECOND}]
    for body in (probe, *seconds):
        assert body["max_tokens"] == sar.PROBE_MAX_TOKENS < sar.MAX_OUTPUT_TOKENS
        assert "BEGIN FILE" not in json.dumps(body)


def _sse(*events):
    lines = [": OPENROUTER PROCESSING", ""]
    for event in events:
        lines += ["data: " + json.dumps(event), ""]
    return lines + ["data: [DONE]", ""]


def _response(events, status=200, text="", breaks=None):
    """Stands in for a streamed response. Its lines come as bytes, as `requests`
    gives them when it is not asked to decode, and the connection breaks after
    them when `breaks` is an exception."""
    def iter_lines(_self):
        for line in events:
            yield line.encode("utf-8")
        if breaks is not None:
            raise breaks
    return type("Resp", (), {"status_code": status, "encoding": None, "text": text,
                             "iter_lines": iter_lines})()


def test_the_probe_reads_reasoning_tokens_from_the_stream():
    usage = {"prompt_tokens": 20, "completion_tokens": 50,
             "completion_tokens_details": {"reasoning_tokens": 37}}
    got = sar.read_stream(_sse(
        {"id": "gen-1", "choices": [{"delta": {"reasoning": "17 times 24 is "}}]},
        {"id": "gen-1", "choices": [{"delta": {"reasoning": "408."}}]},
        {"id": "gen-1", "choices": [{"delta": {"content": "408"}, "finish_reason": "stop"}]},
        {"id": "gen-1", "choices": [], "usage": usage},
    ))
    assert got["generation_id"] == "gen-1"
    assert got["finish_reason"] == "stop"
    assert got["content"] == "408"
    assert got["reasoning"] == "17 times 24 is 408."
    assert got["reasoning_detail_types"] == []
    assert sar.reasoning_tokens(got["usage"]) == 37
    # Run 1's usage block, as its turn1_run_metadata.json recorded it: none.
    assert sar.reasoning_tokens({"completion_tokens_details": {"reasoning_tokens": 0}}) == 0
    # A usage block that reports nothing about reasoning, and none at all.
    assert sar.reasoning_tokens({"completion_tokens": 5}) is None
    assert sar.reasoning_tokens(None) is None
    # A provider that returns no text of its reasoning, only a protected block:
    # what the probe shows before the audit goes out.
    got = sar.read_stream(_sse(
        {"id": "gen-2", "choices": [{"delta": {"reasoning_details": [
            {"type": "reasoning.encrypted", "data": "AAAA"}]}}]},
        {"id": "gen-2", "choices": [{"delta": {"reasoning_details": [
            {"type": "reasoning.summary", "summary": "Multiplied."}, {"data": "?"}]}}]},
        {"id": "gen-2", "choices": [{"delta": {"content": "408"}, "finish_reason": "stop"}]},
    ))
    assert got["reasoning"] == ""
    assert got["reasoning_detail_types"] == ["reasoning.encrypted", "reasoning.summary",
                                             "unnamed"]
    # Kept as they came: their form is what the probe is sent to find out.
    assert got["reasoning_details"] == [{"type": "reasoning.encrypted", "data": "AAAA"},
                                        {"type": "reasoning.summary", "summary": "Multiplied."},
                                        {"data": "?"}]


def _probe_bodies(probe):
    """The probe's three requests, in their order, after `probe`'s first answer."""
    return [sar.build_probe_body(False), sar.build_probe_second_body(probe.reported, True, False),
            sar.build_probe_second_body(probe.reported, False, False)]


def test_send_is_refused_when_the_probe_shows_no_reasoning():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send"]
        for shown in (0, None):
            text = repo.refused(argv, probe=_Probe(reasoning_tokens=shown), probed=1)
            assert "the reasoning probe shows no reasoning" in text
        # Nothing is left behind that would count as a run.
        assert sar.recorded_runs(repo.root) == []
        probe = _Probe(reasoning_tokens=1)
        code, spy = repo.main(argv, probe=probe)
        assert code == 0 and len(spy.calls) == 1
        assert probe.calls == _probe_bodies(probe)
    finally:
        repo.close()


def test_send_is_refused_when_the_probe_was_not_served_by_the_pinned_checkpoint():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send"]
        for reported, said in (
                ({"model_reported": "amazon/ergo-1.0-20270115"}, "20270115, not " + sar.MODEL),
                ({"provider_reported": "Reka"}, "is Reka, not Amazon Bedrock"),
                ({"model_reported": None, "provider_reported": None}, "is not on record, not"),
                ({"http_status": 402, "error": "Insufficient credits"},
                 "HTTP 402, Insufficient credits")):
            text = repo.refused(argv, probe=_Probe(**reported), probed=1)
            assert said in text and "only the probe was" in text, text
            # And the same of who served the second question.
            text = repo.refused(argv, probe=_Probe(second=reported), probed=2)
            assert said in text and "with the first answer's reasoning sent back" in text, text
        assert sar.recorded_runs(repo.root) == []
    finally:
        repo.close()


def test_send_is_refused_when_the_reasoning_sent_back_is_not_read():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send"]
        # Dropped without a word; its summary read in its place; all but a token or
        # two of it read, which the block's own marks can make; and all of it.
        for read_again, refused in ((0, True), (11, True), (28, True), (29, False), (32, False)):
            probe = _Probe(reasoning_tokens=32, read_again=read_again)
            if refused:
                text = repo.refused(argv, probe=probe, probed=3)
                assert f"had 32 reasoning tokens, and {read_again} of them were read" in text
            else:
                _, spy = repo.main(argv, probe=probe)
                got = spy.calls[0]["metadata"]["reasoning_probe"]
                assert got["reasoning_tokens_read_again"] == read_again
                assert got["second_with_reasoning"]["request"] == probe.calls[1]
                assert got["second_without_reasoning"]["request"] == probe.calls[2]
        # Refused by OpenRouter, broken off, or not counted: said, and no third request.
        for second, said in (
                ({"http_status": 404, "error": "Encrypted payloads can only be"},
                 "HTTP 404, Encrypted payloads can only be"),
                ({"stream_errors": [{"code": 502, "message": "Provider disconnected"}]},
                 "Provider disconnected"),
                ({"usage": None}, "gave no count of what went in")):
            text = repo.refused(argv, probe=_Probe(second=second), probed=2)
            assert said in text, text
        assert sar.recorded_runs(repo.root) == []
    finally:
        repo.close()


def test_the_probe_goes_alone_and_leaves_its_record_out_of_gits_sight():
    repo = _Repo()
    try:
        # No package is there, and none is needed.
        shutil.rmtree(repo.root / "docs")
        _write(str(repo.root / ".gitignore"), ".run_tests_cache/\n")
        repo.commit("no package")
        details = [{"type": "reasoning.encrypted", "data": "\u00e5AAA"}]
        for probe, code, sent in (
                (_Probe(reasoning_details=details), 0, 3),
                (_Probe(reasoning_tokens=0), 1, 1),
                (_Probe(model_reported="amazon/ergo-1.0-20270115"), 1, 1),
                (_Probe(read_again=0), 1, 3)):
            with contextlib.redirect_stderr(io.StringIO()):
                got, spy = repo.main(["--probe"], probe=probe)
            assert got == code and spy.calls == [] and repo.asked == 1
            assert probe.calls == _probe_bodies(probe)[:sent]
            kept = json.loads((repo.root / sar.PROBE_RECORD).read_text(encoding="utf-8"))
            assert kept["request"] == probe.calls[0]
            assert {k: kept[k] for k in probe.reported} == probe.reported
            assert ("second_without_reasoning" in kept) is (sent == 3)
        # A request that fails on the way leaves what came before it on record.
        probe = _Probe()

        def breaks(body, api_key):
            if probe.calls:
                raise OSError("the connection broke")
            return probe(body, api_key)

        with pytest.raises(OSError):
            repo.main(["--probe"], probe=breaks)
        kept = json.loads((repo.root / sar.PROBE_RECORD).read_text(encoding="utf-8"))
        assert kept["answer"] == "408" and "second_with_reasoning" not in kept
        assert _git(repo.root, "status", "--porcelain") == ""
    finally:
        repo.close()
    # The repository itself ignores that folder.
    with open(os.path.join(REPO_ROOT, ".gitignore"), encoding="utf-8") as fh:
        assert f"{sar.PROBE_RECORD.parts[0]}/" in fh.read().split()


def test_the_probe_names_who_served_it():
    # probe_reasoning() itself, on a stand-in for the connection.
    events = _sse(
        {"id": "gen-4", "choices": [{"delta": {"reasoning_details": [
            {"type": "reasoning.summary", "summary": "Multiplied."}]}}]},
        {"id": "gen-4", "choices": [{"delta": {"content": "408"}, "finish_reason": "stop"}]},
        {"id": "gen-4", "choices": [], "usage": {
            "completion_tokens_details": {"reasoning_tokens": 5}}})
    import requests
    asked, saved = [], (requests.post, sar._fetch_generation)
    status = [200]

    def post(url, headers, json, stream, timeout):
        return _response(events, status[0], "no credits")

    requests.post = post
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            for record, problems in (
                    ({"data": {"provider_name": "Amazon Bedrock", "model": sar.MODEL}}, 0),
                    (None, 2)):
                sar._fetch_generation = lambda *args, r=record: asked.append(args[2]) or r
                got = sar.probe_reasoning(sar.build_probe_body(False), "k")
                assert got["reasoning_tokens"] == 5 and got["answer"] == "408"
                assert got["reasoning_details"] == [{"type": "reasoning.summary",
                                                     "summary": "Multiplied."}]
                assert len(sar.probe_problems(got)) == problems
            status[0] = 402
            [said] = sar.probe_problems(sar.probe_reasoning(sar.build_probe_body(False), "k"))
        assert "HTTP 402, no credits" in said and asked == ["gen-4", "gen-4"]
    finally:
        requests.post, sar._fetch_generation = saved


def test_a_round_has_two_runs_at_most_and_a_run_is_any_reply_on_record():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send"]
        # A folder that holds only an HTTP error is not a run.
        _write(str(repo.root / "docs" / "audit_reports" / f"{sar.RUN_DIR_PREFIX}2026-10-02"
                   / "turn1_http_error.txt"), "HTTP 502\n")
        assert sar.recorded_runs(repo.root) == []
        # Round 7's runs are not this round's.
        repo.recorded_run("round7_laguna-s-2.1_2026-09-30")
        assert sar.recorded_runs(repo.root) == []
        repo.recorded_run(f"{sar.RUN_DIR_PREFIX}2026-10-01")
        code, spy = repo.main(argv)
        [call] = spy.calls
        assert call["run_dir"].name.startswith(f"{sar.RUN_DIR_PREFIX}run2_")
        # A reply cut off with no metadata written is on record too: two runs.
        repo.recorded_run(f"{sar.RUN_DIR_PREFIX}run2_2026-10-03", metadata=False)
        assert len(sar.recorded_runs(repo.root)) == 2
        text = repo.refused(argv)
        assert "Round 9 has had its 2 runs" in text
        assert "the fallback, a scoped round" in text
    finally:
        repo.close()


def test_every_run_sends_the_bytes_the_earlier_runs_sent():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send"]
        run = repo.recorded_run(f"{sar.RUN_DIR_PREFIX}2026-10-01", payload_sha256="0" * 64)
        text = repo.refused(argv)
        assert "every run sends the same first message" in text
        assert "0" * 64 in text
        os.remove(run / "turn1_run_metadata.json")
        text = repo.refused(argv)
        assert "no payload_sha256 on record" in text
        repo.recorded_run(f"{sar.RUN_DIR_PREFIX}2026-10-01")
        assert repo.main(argv)[0] == 0
    finally:
        repo.close()


def test_send_takes_no_out_dir_or_force_and_never_writes_over_a_run():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send"]
        for extra in (["--out-dir", str(repo.run_dir)], ["--force"]):
            assert "for --send-part7 only" in repo.refused(argv + extra)
        # A run on record under the name the next run would be given (one run
        # on record, so the next is run 2): refused before the probe, and not
        # written over.
        stamp = sar._utc_now().strftime("%Y-%m-%d")
        repo.recorded_run(f"{sar.RUN_DIR_PREFIX}run2_{stamp}")
        text = repo.refused(argv)
        assert "never written over" in text
    finally:
        repo.close()


RUN1 = "round7_laguna-s-2.1_2026-09-30"
RUN2 = "round7_laguna-s-2.1_run2_2026-09-30"
ROUND7_PAYLOAD = "1b8b80954769efcac37cf9a83c04c7a5ea265804735ce090c9a62f1c0cebb5a9"
R8_RUN1 = "round8_mimo-v2.6-pro_2026-10-04"
ROUND8_PAYLOAD = "b6950de5809bc68aca36ef01f68c8ef9f9ba840528e62bf8a0768da48de39ca9"


def test_part7_never_goes_to_a_closed_run_even_when_it_is_named():
    assert sorted(sar.CLOSED_RUNS) == [RUN1, RUN2, R8_RUN1]
    assert sar.CLOSED_RUNS[RUN1].startswith("run 1 (30 September 2026) is closed")
    assert sar.CLOSED_RUNS[RUN2].startswith("run 2 (30 September 2026) is closed")
    assert sar.CLOSED_RUNS[R8_RUN1].startswith("run 1 (4 October 2026) is closed")
    for closed, reason in sar.CLOSED_RUNS.items():
        repo = _Repo()
        try:
            repo.run_dir = repo.root / "docs" / "audit_reports" / closed
            _part7_ready(repo)
            argv = ["--tokenizer-dir", str(repo.tok), "--send-part7"]
            text = repo.refused(argv)
            assert "found 0 run directories waiting for Part 7" in text
            text = repo.refused(argv + ["--out-dir", str(repo.run_dir)])
            assert reason in text
        finally:
            repo.close()


def _committed_metadata(name):
    path = os.path.join(REPO_ROOT, "docs", "audit_reports", name, "turn1_run_metadata.json")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def test_the_closed_runs_are_round_7s_two_runs_as_committed():
    run1, run2 = _committed_metadata(RUN1), _committed_metadata(RUN2)
    for meta in (run1, run2):
        assert meta["payload_sha256"] == ROUND7_PAYLOAD
        assert meta["finish_reason"] == "stop"
    # Run 1 asked for no reasoning and got none, and its lookup of the
    # generation record ran out, so it names no provider.
    assert run1["usage"]["completion_tokens_details"]["reasoning_tokens"] == 0
    assert "provider_reported" not in run1
    # Run 2 asked for it, the probe showed it, the reply carried it, and the
    # lookup found the provider.
    assert run2["reasoning_requested"] == {"enabled": True}
    assert run2["reasoning_probe"]["reasoning_tokens"] > 0
    assert run2["usage"]["completion_tokens_details"]["reasoning_tokens"] > 0
    assert run2["provider_reported"] == "Poolside"


def test_round_8s_closed_run_is_its_first_run_as_committed():
    # The folder closed on 4 October 2026 is round 8's run 1 as sent: round
    # 8's first message, answered by the pinned provider, with reasoning, and
    # finished normally -- so closing it withholds Part 7 from a run that
    # completed, not from one that broke off.
    meta = _committed_metadata(R8_RUN1)
    assert meta["payload_sha256"] == ROUND8_PAYLOAD
    assert meta["finish_reason"] == "stop"
    assert meta["provider_pinned"] == "xiaomi"
    assert meta["provider_reported"] == "Xiaomi"
    assert meta["reasoning_probe"]["reasoning_tokens"] > 0
    assert meta["usage"]["completion_tokens_details"]["reasoning_tokens"] > 0


def test_earlier_rounds_runs_are_on_record_and_are_not_round_9s():
    # Rounds 7 and 8 have ended. Their runs stay on record, and none of them, nor
    # the outside review, whose folder's name begins with round9 too, counts
    # against round 9's two.
    root = Path(REPO_ROOT)
    base = root / "docs" / "audit_reports"
    assert sorted(d.name for d in base.glob("round7_*") if d.is_dir()) == [RUN1, RUN2]
    assert sorted(d.name for d in base.glob("round8_*") if d.is_dir()) == [
        R8_RUN1, "round8_mimo-v2.6-pro_run2_2026-10-04"]
    assert [d.name for d in base.glob("round9-review_*")] == [
        "round9-review_gpt-6-astra_2026-12-21"]
    assert sar.RUN_DIR_PREFIX == "round9_ergo-1.0_" and sar.ROUND == "round9"
    assert all(d.name.startswith(sar.RUN_DIR_PREFIX) for d in sar.recorded_runs(root))


class _Session:
    """Stands in for requests.Session in the generation lookup."""

    def __init__(self, failures):
        self.failures = failures
        self.calls = 0

    def get(self, url, params, headers, timeout):
        self.calls += 1
        status = 404 if self.calls <= self.failures else 200
        return type("Resp", (), {"status_code": status,
                                 "json": lambda _self: {"data": {"provider_name": "Poolside"}}})()


def test_the_generation_lookup_waits_about_five_minutes():
    waits = sar.GENERATION_LOOKUP_WAITS
    assert sum(waits) >= 240
    tries = len(waits)
    slept = []
    with contextlib.redirect_stdout(io.StringIO()):
        found = sar._fetch_generation(_Session(tries - 1), "k", "gen", sleep=slept.append)
    assert found == {"data": {"provider_name": "Poolside"}}
    assert slept == list(waits)
    slept.clear()
    session = _Session(tries)
    with contextlib.redirect_stdout(io.StringIO()):
        assert sar._fetch_generation(session, "k", "gen", sleep=slept.append) is None
    assert session.calls == tries and slept == list(waits)


# --- the second send: only after the first reply is committed ---------------------


def _part7_ready(repo):
    repo.first_reply()
    return repo.commit("the first reply")


def test_part7_is_sent_with_the_first_reply_as_written():
    repo = _Repo()
    try:
        commit = _part7_ready(repo)
        code, spy = repo.main(["--tokenizer-dir", str(repo.tok), "--send-part7"])
        assert code == 0
        [call] = spy.calls
        assert call["prefix"] == "turn2_"
        assert call["run_dir"] == repo.run_dir
        user1, reply, user2 = call["body"]["messages"]
        assert reply == {"role": "assistant", "content": "## Part 1\r\nA finding.\n",
                         "reasoning": "I read it.\nAll of it."}
        assert user1["content"].startswith(sar.DELIVERY_NOTE_1.format(
            n=len(sar.MESSAGE1_ATTACHMENTS)))
        for name in sar.MESSAGE2_FILES:
            assert name in user2["content"]
        meta = call["metadata"]
        assert meta["turn1_committed_in"] == commit
        assert meta["reasoning_carried"] is True
        assert (call["body"]["max_tokens"] == meta["max_output_tokens"]
                == sar.MAX_OUTPUT_TOKENS)
        counted = meta["token_check"]
        # "I read it.\nAll of it." is six words: the reasoning is in the count.
        assert (counted["request2_prompt_tokens_with_reasoning"]
                == counted["request2_prompt_tokens_answer_only"] + 6)
    finally:
        repo.close()


def test_part7_carries_a_sealed_reasoning_and_counts_it_as_the_provider_did():
    repo = _Repo()
    try:
        summary, sealed = _sealed_probe()["reasoning_details"]
        # As a stream brings it: the summary in two pieces, one with a character that
        # splitlines() splits at, and the sealed block whole.
        pieces = [dict(summary, summary="Read all\u2028of "),
                  {"type": "reasoning.summary", "summary": "it.", "index": 0}, sealed]
        blocks = [dict(summary, summary="Read all\u2028of it."), sealed]
        argv = ["--tokenizer-dir", str(repo.tok), "--send-part7"]
        for written, counts_as in ((61_000, 61_000), (None, sar.MAX_OUTPUT_TOKENS)):
            repo.first_reply(reasoning="Read all\u2028of it.", pieces=pieces, usage={
                "completion_tokens_details": {"reasoning_tokens": written}})
            repo.commit(f"a reply of {written}")
            _, spy = repo.main(argv)
            [call] = spy.calls
            assert call["body"]["messages"][1] == {
                "role": "assistant", "content": "## Part 1\r\nA finding.\n",
                "reasoning_details": blocks}
            counted, meta = call["metadata"]["token_check"], call["metadata"]
            assert (counted["request2_prompt_tokens_with_reasoning"]
                    == counted["request2_prompt_tokens_answer_only"] + counts_as)
            assert meta["reasoning_carried"] is True
            assert meta["reasoning_carried_as"] == ["reasoning.summary", "reasoning.encrypted"]
    finally:
        repo.close()


def test_part7_is_refused_when_the_blocks_are_not_the_ones_that_came():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send-part7"]
        pieces = _sealed_probe()["reasoning_details"]
        path = repo.run_dir / "turn1_reasoning_details.jsonl"
        repo.first_reply(pieces=pieces)
        repo.commit("the first reply")
        assert repo.main(argv)[0] == 0
        kept = path.read_text(encoding="utf-8")
        _write(str(path), kept.splitlines()[0] + "\n")
        assert "turn1_reasoning_details.jsonl has changed since" in repo.refused(argv)
        repo.commit("a block fewer")
        text = repo.refused(argv)
        assert "turn1_reasoning_details.jsonl is not the file the first send wrote" in text
        os.remove(path)
        repo.commit("no blocks")
        text = repo.refused(argv)
        assert "turn1_reasoning_details.jsonl is missing" in text
        _write(str(path), kept)
        assert "turn1_reasoning_details.jsonl is not committed" in repo.refused(argv)
        repo.commit("as they came")
        assert repo.main(argv)[0] == 0
    finally:
        repo.close()


def test_part7_is_refused_until_the_first_reply_is_committed():
    repo = _Repo()
    try:
        repo.first_reply()
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7"])
        assert "turn1_report.md is not committed" in text
        _git(repo.root, "add", "-A")
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7"])
        assert "turn1_report.md is added but not committed" in text
    finally:
        repo.close()


def test_part7_is_refused_when_the_first_reply_was_cut_off():
    repo = _Repo()
    try:
        repo.first_reply(finish_reason="length")
        repo.commit("a cut-off reply")
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7"])
        assert "finish_reason='length'" in text
    finally:
        repo.close()


def test_part7_is_refused_when_another_provider_answered():
    repo = _Repo()
    try:
        repo.first_reply(provider_reported="Someone Else")
        repo.commit("a reply from elsewhere")
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7"])
        assert "'Someone Else'" in text
    finally:
        repo.close()


def test_part7_is_refused_when_the_report_changed_after_the_send():
    repo = _Repo()
    try:
        _part7_ready(repo)
        # Edited and committed: git is clean, but the bytes are not the ones
        # the send wrote.
        _write(str(repo.run_dir / "turn1_report.md"), "## Part 1\r\nA better finding.\n")
        repo.commit("an edit")
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7"])
        assert "turn1_report.md is not the file the first send wrote" in text
        # And edited without a commit: git says so too.
        _write(str(repo.run_dir / "turn1_report.md"), "## Part 1\r\nA finding.\n")
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7"])
        assert "has changed since it was committed" in text
    finally:
        repo.close()


def test_part7_is_refused_when_the_first_message_changed_since_it_was_sent():
    repo = _Repo()
    try:
        _part7_ready(repo)
        _write(str(repo.message1 / sar.INSTRUCTION_FILE), "a different instruction\n")
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7"])
        assert "the package changed after the first send" in text
    finally:
        repo.close()


def test_part7_is_refused_without_the_tokenizer_folder_or_once_it_has_a_reply():
    repo = _Repo()
    try:
        _part7_ready(repo)
        assert "--tokenizer-dir" in repo.refused(["--send-part7"])
        _write(str(repo.run_dir / "turn2_report.md"), "Part 7.\n")
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7",
                             "--out-dir", str(repo.run_dir)])
        assert "already holds a response" in text
    finally:
        repo.close()


def test_part7_is_refused_when_the_second_request_does_not_fit():
    repo = _Repo()
    try:
        _part7_ready(repo)
        # Measured exactly now, and the reply is given what is left: the whole
        # cap, then a token less, then its least, and below that it is refused.
        argv = ["--tokenizer-dir", str(repo.tok), "--send-part7"]
        _, spy = repo.main(argv)
        words = spy.calls[0]["metadata"]["token_check"]["request2_prompt_tokens_with_reasoning"]
        for cap in (sar.MAX_OUTPUT_TOKENS, sar.MAX_OUTPUT_TOKENS - 1,
                    sar.PART7_MIN_OUTPUT_TOKENS):
            _, spy = repo.main(argv, context=words + sar.COUNT_SLACK_TOKENS + cap)
            assert spy.calls[0]["body"]["max_tokens"] == cap
            assert spy.calls[0]["metadata"]["max_output_tokens"] == cap
        text = repo.refused(argv, context=words + sar.COUNT_SLACK_TOKENS
                            + sar.PART7_MIN_OUTPUT_TOKENS - 1)
        assert "DOES NOT FIT" in text
    finally:
        repo.close()


# --- round 9: one checkpoint, one provider, decided 24 December 2026 ----------------


def test_part7_is_refused_when_the_first_reply_was_not_the_pinned_ones():
    repo = _Repo()
    try:
        argv = ["--tokenizer-dir", str(repo.tok), "--send-part7"]
        # Asked of the pinned checkpoint and answered by a later one, or by one
        # the provider's record does not name.
        for reported in ("amazon/ergo-1.0-20270115", None):
            repo.first_reply(model_reported=reported)
            repo.commit(f"a reply from {reported}")
            text = repo.refused(argv)
            assert f"the checkpoint reported for the first reply was " in text
            assert repr(reported or "unavailable") in text
        # Asked of something else to begin with.
        repo.first_reply(provider_pinned="morph", provider_reported="Morph")
        repo.commit("a reply from another provider")
        assert "via 'morph', not 'amazon/ergo-1.0-20261201' via" in repo.refused(argv)
        repo.first_reply(model="amazon/ergo-1.0")
        repo.commit("a reply asked for by the undated name")
        assert "was requested from 'amazon/ergo-1.0' via" in repo.refused(argv)
        # There is no other endpoint to name.
        with pytest.raises(SystemExit):
            with contextlib.redirect_stderr(io.StringIO()):
                repo.main(["--tokenizer-dir", str(repo.tok), "--send",
                           "--provider", "amazon-bedrock"])
    finally:
        repo.close()


class _Sent:
    """Runs send() itself on a stand-in for the connection, once for each set of
    lines, always into the same folder: it had only ever been checked by a real send."""

    def __init__(self):
        self.run_dir = Path(tempfile.mkdtemp(prefix="phase7_send_"))
        self.posted = []

    def __call__(self, lines, served=sar.MODEL, breaks=None, prefix="turn1_"):
        import requests
        sent = self

        class _Http:
            def post(self, url, headers, json, stream, timeout):
                sent.posted.append(json)
                return _response(lines, breaks=breaks)

        saved = sar._fetch_generation, requests.Session
        sar._fetch_generation = lambda *args: {"data": {
            "provider_name": "Amazon Bedrock", "model": served}}
        requests.Session = _Http
        out, err = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = sar.send(sar.build_request_body("p", False), "k", self.run_dir,
                                {"provider_pinned": sar.PROVIDER_SLUG}, prefix)
        finally:
            sar._fetch_generation, requests.Session = saved
        return code, err.getvalue()

    def read(self, name):
        return (self.run_dir / name).read_bytes().decode("utf-8")

    def close(self):
        shutil.rmtree(self.run_dir, ignore_errors=True)


def test_the_send_keeps_what_reasoning_came_back_and_names_a_wrong_checkpoint():
    pieces = [{"type": "reasoning.text", "text": "Read it."},
              {"type": "reasoning.encrypted", "data": "\u00e5AAA"}]
    lines = _sse(
        {"id": "gen-3", "choices": [{"delta": {"reasoning": "Read it.",
                                               "reasoning_details": pieces[:1]}}]},
        {"id": "gen-3", "choices": [{"delta": {"reasoning_details": pieces[1:]}}]},
        {"id": "gen-3", "choices": [{"delta": {"content": "Part 1."}, "finish_reason": "stop"}]},
        {"id": "gen-3", "choices": [], "usage": {"prompt_tokens": 9, "completion_tokens": 5}})
    sent = _Sent()
    try:
        # What an earlier send left in the folder is not kept with this one's.
        _write(str(sent.run_dir / "turn1_reasoning_details.jsonl"), '{"data": "old"}\n')
        for served, code in ((sar.MODEL, 0), ("amazon/ergo-1.0-20270115", 1)):
            got, err = sent(lines, served)
            assert got == code
            assert ("20270115" in err) is (code == 1)
            meta = json.loads(sent.read("turn1_run_metadata.json"))
            assert meta["model_reported"] == served
            assert meta["reasoning_detail_types"] == ["reasoning.encrypted", "reasoning.text"]
            assert sent.read("turn1_reasoning.txt") == "Read it."
            # Every kind, as it came: together they are what goes back.
            kept = sent.read("turn1_reasoning_details.jsonl")
            assert [json.loads(line) for line in kept.splitlines()] == pieces
            assert meta["reasoning_details_sha256"] == hashlib.sha256(
                kept.encode("utf-8")).hexdigest()
            assert meta["stream_errors"] == meta["unread_lines"] == []
        assert [body["max_tokens"] for body in sent.posted] == [sar.MAX_OUTPUT_TOKENS] * 2
        # A summary alone is not the reasoning, and Part 7 would go out without it.
        got, err = sent(_sse(
            {"id": "g", "choices": [{"delta": {"reasoning": "Read.", "reasoning_details": [
                {"type": "reasoning.summary", "summary": "Read."}]}}]},
            {"id": "g", "choices": [{"delta": {"content": "Part 1."}, "finish_reason": "stop"}]}))
        assert got == 1 and "only this came back: reasoning.summary" in err
    finally:
        sent.close()


def test_a_replys_lines_are_split_where_they_end_and_nowhere_else():
    from requests.models import Response

    # U+2028, U+2029 and U+0085, which JSON leaves as they are inside a text.
    text = "one\u2028two\u2029three\u0085four \u00e5"
    event = {"id": "g", "choices": [{"delta": {"content": text}, "finish_reason": "stop"}]}
    resp = Response()
    resp.raw = io.BytesIO((": OPENROUTER PROCESSING\n\ndata: " + json.dumps(
        event, ensure_ascii=False) + "\r\n\r\ndata: [DONE]\n\n").encode("utf-8"))
    got = sar.read_stream(sar.event_lines(resp))
    assert (got["content"], got["finish_reason"], got["unread_lines"]) == (text, "stop", [])
    # A byte that is not UTF-8 is shown and stops nothing.
    resp = Response()
    resp.raw = io.BytesIO(b'data: {"choices": [{"delta": {"content": "a\xff"}}]}\n')
    assert sar.read_stream(sar.event_lines(resp))["content"] == "a\ufffd"
    # What should hold an event and cannot be read is kept, and nothing else is; every
    # line is a sign of life, a keep-alive's too; and nothing is read after [DONE].
    unread, lines = [], []
    events = list(sar.stream_events(
        [": OPENROUTER PROCESSING", "", "event: x", 'data:{"a": 1}', 'data: {"a": ', "data: 3",
         '{"error": "not a stream"}', "data: [DONE]", "data: x"], unread, lambda: lines.append(1)))
    assert events == [{"a": 1}] and len(lines) == 8
    assert unread == ['data: {"a": ', "data: 3", '{"error": "not a stream"}']


def test_a_reply_that_breaks_off_says_so_and_is_no_run_when_nothing_came():
    import requests
    repo = _Repo()
    sent = _Sent()
    try:
        sent.close()
        sent.run_dir = repo.run_dir
        repo.run_dir.mkdir(parents=True)
        start = {"id": "g", "choices": [{"delta": {"content": "Part 1. \ud83d"}}]}
        error = {"id": "g", "error": {"code": 502, "message": "Provider disconnected"},
                 "choices": [{"delta": {"content": ""}, "finish_reason": "error"}]}
        broken = requests.exceptions.ChunkedEncodingError("ended early")
        # Before any of the reply: said, on record, and not one of the round's two runs.
        for lines, breaks, said in (
                (_sse(error), None, "Provider disconnected"),
                ([": OPENROUTER PROCESSING"], broken, "the connection broke: ended early"),
                (_sse(), None, "no error named")):
            code, err = sent(lines, breaks=breaks)
            assert code == 2 and said in err and "It is not a run" in err, err
            assert json.loads(sent.read("turn1_stream_error.json"))["report_chars"] == 0
            assert sar.recorded_runs(repo.root) == []
        # After it had started: a run, with the half that came and a warning. The half of
        # a character that ends it is written as its escape, and does not stop the reply.
        for lines, breaks, said in (
                (_sse(start, error), None, "finish_reason=error -- the reply broke off"),
                (_sse(start)[:-2], broken, "the connection broke: ended early"),
                (_sse(start, {"choices": [{"delta": {}, "finish_reason": "content_filter"}]}),
                 None, "finish_reason=content_filter -- the reply broke off"),
                (["data: {"] + _sse(start, {"choices": [{"delta": {}, "finish_reason": "stop"}]}),
                 None, "1 line(s) of the reply could not be read")):
            code, err = sent(lines, breaks=breaks)
            assert code == 1 and said in err and "It is not a run" not in err, err
            assert sent.read("turn1_report.md") == "Part 1. \\ud83d"
            assert sar.recorded_runs(repo.root) == [repo.run_dir]
    finally:
        sent.close()
        repo.close()


def test_part7_is_refused_for_a_folder_that_is_not_this_rounds():
    repo = _Repo()
    try:
        repo.run_dir = repo.root / "docs" / "audit_reports" / "round9_other_2026-10-05"
        _part7_ready(repo)
        text = repo.refused(["--tokenizer-dir", str(repo.tok), "--send-part7",
                             "--out-dir", str(repo.run_dir)])
        assert "is not a round9 run folder" in text
    finally:
        repo.close()


# --- round 8's package: round 7's files, checked by hash ------------------------------

b8 = _load("phase7_build_round8_package", "build_round8_package.py")


class _Round8:
    """A throwaway repository holding round 7's built folders (stand-in bytes,
    with REUSED pointed at their hashes), round 7's two run records, the
    instruction and the Part 7 document, with the git calls stood in."""

    def __init__(self):
        self.base = tempfile.mkdtemp(prefix="phase7_round8_")
        root = self.root = Path(self.base)
        self.saved = {k: getattr(b8, k) for k in (
            "REPO", "PACKAGE_DIR", "REPORTS_DIR", "OUT_DIR", "SOURCE_DIR", "REUSED",
            "_git_show", "check_commit_messages")}
        b8.REPO = str(root)
        b8.PACKAGE_DIR = str(root / "docs" / "audit_package")
        b8.REPORTS_DIR = str(root / "docs" / "audit_reports")
        b8.OUT_DIR = os.path.join(b8.PACKAGE_DIR, b8.ROUND)
        b8.SOURCE_DIR = os.path.join(b8.PACKAGE_DIR, b8.SOURCE_ROUND)
        source = Path(b8.SOURCE_DIR) / b8.MESSAGE1
        reused = {}
        for name in self.saved["REUSED"]:
            _write(str(source / name), f"round 7 sent {name}\r\n")
            reused[name] = hashlib.sha256(f"round 7 sent {name}\r\n".encode()).hexdigest()
        _write(str(source / b8.SOURCE_INSTRUCTION), "rev 8\n")
        b8.REUSED = reused
        files = [{"name": n, "sha256": d} for n, d in reused.items()]
        files.append({"name": b8.SOURCE_INSTRUCTION, "sha256": "8" * 64})
        for run in b8.SOURCE_RUNS:
            _write(os.path.join(b8.REPORTS_DIR, run, "turn1_run_metadata.json"),
                   json.dumps({"files": files}))
        _write(os.path.join(b8.PACKAGE_DIR, b8.INSTRUCTION), "rev 9\r\n")
        _write(os.path.join(b8.PACKAGE_DIR, b8.PART7_DOCUMENT), "corrected\r\n")
        self.at_tag = b"as at the tag\n"
        b8._git_show = lambda rev_path: self.at_tag
        b8.check_commit_messages = lambda: (b"the commit messages\n", [])

    def build(self):
        with contextlib.redirect_stdout(io.StringIO()):
            b8.main()

    def refused(self):
        with pytest.raises(SystemExit) as info:
            self.build()
        assert not os.path.exists(b8.OUT_DIR), "a refusal wrote something"
        return str(info.value)

    def close(self):
        for k, v in self.saved.items():
            setattr(b8, k, v)
        shutil.rmtree(self.base, ignore_errors=True)


def _round8_sent():
    """The file names round 8's two requests carried, from its run 2 as committed.
    Until 24 December 2026 these were send_audit_round.py's own lists."""
    path = os.path.join(REPO_ROOT, "docs", "audit_reports",
                        "round8_mimo-v2.6-pro_run2_2026-10-04", "turn2_run_metadata.json")
    with open(path, encoding="utf-8") as fh:
        meta = json.load(fh)
    return ([record["name"] for record in meta["files"]],
            [record["name"] for record in meta["part7_files"]])


def test_round8_is_round_7s_first_message_with_only_the_instruction_replaced():
    r8 = _Round8()
    try:
        r8.build()
        m1 = Path(b8.OUT_DIR) / b8.MESSAGE1
        m2 = Path(b8.OUT_DIR) / b8.MESSAGE2
        first, second = _round8_sent()
        assert sorted(os.listdir(m1)) == sorted(first)
        assert sorted(os.listdir(m2)) == sorted(second)
        records, texts = sar._read_set(m1, first, "round 8's first message")
        for name in b8.REUSED:
            assert (m1 / name).read_bytes() == (Path(b8.SOURCE_DIR) / b8.MESSAGE1 / name).read_bytes()
        assert texts[b8.INSTRUCTION] == "rev 9\r\n"
        assert (m2 / b8.PART7_DOCUMENT).read_bytes() == b"corrected\r\n"
        assert (m2 / b8.COMMIT_MESSAGES).read_bytes() == b"the commit messages\n"
        manifest = (Path(b8.OUT_DIR) / "MANIFEST.md").read_text(encoding="utf-8")
        for record in records:
            assert f"`{record['sha256']}` -- `{record['name']}`" in manifest
    finally:
        r8.close()


def test_round8_is_refused_when_a_reused_file_is_not_what_round_7_sent():
    r8 = _Round8()
    try:
        name = "phase7_test_suite.md"
        _write(os.path.join(b8.SOURCE_DIR, b8.MESSAGE1, name), "round 7 sent it\n")
        text = r8.refused()
        assert f"{name} is not the file round 7 sent" in text
        os.remove(os.path.join(b8.SOURCE_DIR, b8.MESSAGE1, name))
        assert f"{name} is missing" in r8.refused()
    finally:
        r8.close()


def test_round8_is_refused_when_a_run_record_disagrees_with_what_is_reused():
    r8 = _Round8()
    try:
        b8.REUSED = dict(b8.REUSED, **{"MANIFEST.md": "0" * 64})
        text = r8.refused()
        assert "round7_laguna-s-2.1_2026-09-30's record does not list" in text
    finally:
        r8.close()


def test_round8_is_refused_without_rev9_or_with_the_part7_document_uncorrected():
    r8 = _Round8()
    try:
        os.remove(os.path.join(b8.PACKAGE_DIR, b8.INSTRUCTION))
        assert f"{b8.INSTRUCTION} is not in docs/audit_package/" in r8.refused()
        _write(os.path.join(b8.PACKAGE_DIR, b8.INSTRUCTION), "rev 9\n")
        # The tag's text, checked out with CRLF: still uncorrected.
        _write(os.path.join(b8.PACKAGE_DIR, b8.PART7_DOCUMENT), "as at the tag\r\n")
        assert "is still the text it had at round7-sent-2026-09-30" in r8.refused()
    finally:
        r8.close()


def test_round8_is_refused_when_the_commit_messages_are_not_round_7s():
    r8 = _Round8()
    try:
        b8.check_commit_messages = lambda: (None, ["the commit messages differ"])
        assert "the commit messages differ" in r8.refused()
    finally:
        r8.close()


def test_round8_reuses_exactly_what_both_of_round_7s_runs_recorded():
    # Against the committed records, not the stand-ins: the hashes the build
    # checks are the ones both runs sent.
    for run, files in b8.recorded_files().items():
        assert {n: d for n, d in files.items() if n != b8.SOURCE_INSTRUCTION} == b8.REUSED, run
        assert b8.SOURCE_INSTRUCTION in files
    first, second = _round8_sent()
    assert [b8.INSTRUCTION, *b8.REUSED] == first
    assert [b8.PART7_DOCUMENT, b8.COMMIT_MESSAGES] == second
    assert b8.ROUND == "round8"


def test_the_commit_messages_up_to_the_tag_are_round_7s_to_the_byte():
    # Generated from this repository, through the tag. The tag is on Viktor's
    # machine and in every full clone of GitHub's repository.
    raw, problems = b8.check_commit_messages()
    assert problems == []
    assert hashlib.sha256(raw).hexdigest() == b8.COMMIT_MESSAGES_SHA256


def test_build_audit_package_refuses_to_rebuild_a_round_that_was_sent():
    tmp = tempfile.mkdtemp(prefix="phase7_build_")
    try:
        bap = _load_builder(tmp)
        bap.SENT = True
        for name in bap.HAND_WRITTEN:
            _write(os.path.join(tmp, name), f"hand-written {name}\n")
        with pytest.raises(SystemExit) as info:
            with contextlib.redirect_stdout(io.StringIO()):
                bap.main()
        assert f"{bap.ROUND} was sent" in str(info.value)
        assert not os.path.exists(bap.OUT_DIR)
        # Rounds 7 and 8 were sent; whatever it builds next, it is not those.
        fresh = _load("phase7_build_audit_package_sent", "build_audit_package.py")
        assert fresh.ROUND not in (b8.SOURCE_ROUND, b8.ROUND)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# --- the outside review before Amazon's audit (docs/build/send_outside_review.py) -------
#
# PHASE7_DECISIONS.md, "Ruling, 20 December 2026 -- entry 23's outside reviewer is
# GPT-6 Astra (OpenAI) ..." and "Decision, 21 December 2026 -- the outside review's
# request ...". Here and not in a module of its own because this module is already
# left out of the auditor's package; a new one would reach the auditor.

sor = _load("phase7_send_outside_review", "send_outside_review.py")


def _working_tree(path):
    # LF, as git holds it: the working tree on Windows is CRLF.
    return (Path(REPO_ROOT) / path).read_bytes().replace(b"\r\n", b"\n")


def _review_package(read=_working_tree):
    return sor.build_package(read, sor.tools.engine_files(Path(REPO_ROOT), "HEAD"))


def test_the_review_carries_the_three_texts_and_what_they_are_checked_against():
    files = dict(_review_package())
    names = list(files)
    assert names[:5] == [sor.INSTRUCTION, sor.AMENDMENTS, sor.REV10, sor.PART7,
                         sor.CONSTITUTION]
    assert "models/decision_model.py" in names and "core/engine_core.py" in names
    # A test file rev 10 cites, and one it does not.
    assert "tests/test_one_name_one_meaning.py" in names
    assert "tests/test_smoke.py" not in names
    entries = files[names[5]].decode("utf-8")
    for start in ("## Ruling, 20 December 2026 \u2014 entry 23, C1:",
                  "## Ruling, 20 December 2026 \u2014 entry 23, C5:",
                  "## Ruling, 17 November 2026 \u2014 the held-back defects' replacements",
                  "## Three rulings \u2014 made, 31 August 2026"):
        assert entries.count("\n" + start) + entries.startswith(start) == 1, start
    payload = sor.build_payload(list(files.items()))
    assert payload.count("===== BEGIN FILE: ") == len(files) - 1
    size = sor.check_size(len(payload.encode("utf-8")))
    assert size["high_estimate"] < sor.MAX_PROMPT_TOKENS


def test_the_review_is_refused_when_a_citation_or_a_title_no_longer_holds():
    def moved(path):
        raw = _working_tree(path)
        return b"\n" + raw if path == "models/risk_model.py" else raw

    def renamed(path):
        raw = _working_tree(path)
        return (raw.replace(b"## Ruling, 20 December 2026 \xe2\x80\x94 entry 23, C2",
                            b"## Ruling, 20 December 2026 \xe2\x80\x94 entry 23, X2")
                if path == sor.DECISIONS else raw)

    for read, said in ((moved, "models/risk_model.py:36"), (renamed, "entry 23, C2")):
        with pytest.raises(SystemExit) as info:
            _review_package(read)
        assert said in str(info.value) and "Nothing was sent" in str(info.value)


def test_a_title_that_fits_two_entries_is_refused():
    record = "## Ruling, 1 May 2026 \u2014 a b\n\nx\n## Ruling, 1 May 2026 \u2014 a c\n\ny\n"
    assert sor.cited_entries(['"Ruling, 1 May 2026 \u2014 a\n> c"'], record) == [
        "## Ruling, 1 May 2026 \u2014 a c\n\ny\n"]
    with pytest.raises(SystemExit) as info:
        sor.cited_entries(['"Ruling, 1 May 2026 \u2014 a \u2026"'], record)
    assert "fits 2 entries" in str(info.value)


def test_a_review_too_large_for_the_endpoint_is_refused():
    with pytest.raises(SystemExit):
        sor.check_size(int(sor.MAX_PROMPT_TOKENS / sor.HIGH_TOKENS_PER_BYTE) + 10)


class _Reply:
    def __init__(self, events=(), status=200, drop=False):
        self.status_code, self.text = status, "refused"
        self.events, self.drop = events, drop

    def iter_lines(self, decode_unicode=True):
        for event in self.events:
            yield "data: " + json.dumps(event)
        if self.drop:
            raise ConnectionError("dropped")
        yield "data: [DONE]"


def _answer(text, finish="stop"):
    return [{"id": "gen-1", "choices": [{"delta": {"reasoning": "why "}}]},
            {"id": "gen-1", "choices": [{"delta": {"content": text}, "finish_reason": finish}]},
            {"id": "gen-1", "choices": [], "usage": {"prompt_tokens": 7}}]


_SERVED = {"model": sor.CHECKPOINT, "provider_name": sor.PROVIDER_NAME}


def test_the_review_is_pinned_and_goes_only_where_the_probe_was_served_by_the_checkpoint():
    bodies = []

    def post(*replies):
        waiting = list(replies)
        return lambda body, key: (bodies.append(body), waiting.pop(0))[1]

    name, _ = sor.probe("k", post(_Reply(_answer("408"))), lambda *a: _SERVED)
    assert name == sor.CHECKPOINT == "openai/gpt-6-astra-20260903"
    body = bodies[0]
    assert body["provider"] == {"only": ["openai"], "allow_fallbacks": False,
                                "require_parameters": True, "data_collection": "deny"}
    assert body["plugins"] == [{"id": "context-compression", "enabled": False}]
    assert body["messages"] == [{"role": "user", "content": sor.PROBE_PROMPT}]
    # The dated name refused: the undated one, on the same condition.
    name, probes = sor.probe("k", post(_Reply(status=404), _Reply(_answer("408"))),
                             lambda *a: _SERVED)
    assert name == "openai/gpt-6-astra" and len(probes) == 2
    for record in ({**_SERVED, "model": "openai/gpt-6-astra-20261201"},
                   {**_SERVED, "provider_name": "Azure"}, None):
        with pytest.raises(SystemExit) as info:
            sor.probe("k", post(_Reply(_answer("408"))), lambda *a, r=record: r)
        assert "Only the probe was sent" in str(info.value)
    with pytest.raises(SystemExit):
        sor.probe("k", post(_Reply(status=404), _Reply(status=404)), lambda *a: _SERVED)


def test_a_refused_key_is_not_reported_as_a_refused_model():
    def refused(*statuses):
        waiting = [_Reply(status=s) for s in statuses]
        with pytest.raises(SystemExit) as info, contextlib.redirect_stdout(io.StringIO()):
            sor.probe("k", lambda body, key: waiting.pop(0), lambda *a: _SERVED)
        return str(info.value)

    assert "refused the API key, not the model" in refused(401, 401)
    assert "refused the account's credits, not the model" in refused(402, 402)
    assert "accepted neither model name" in refused(404, 404)
    assert "accepted neither model name" in refused(401, 404)


def test_the_review_is_refused_without_its_one_dated_tag():
    tmp = Path(tempfile.mkdtemp(prefix="phase7_review_"))

    def git(*args):
        subprocess.run(["git", "-C", str(tmp), "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)
    try:
        git("init")
        git("commit", "--allow-empty", "-m", "x")
        with pytest.raises(SystemExit) as info:
            sor.main(["--send"], repo_root=tmp)
        assert "no tag round9-review-sent-<date>" in str(info.value)
        git("tag", "round9-review-sent-2026-12-21")
        assert sor.find_tag(tmp)[0] == "round9-review-sent-2026-12-21"
        git("tag", "round9-review-sent-2026-12-22")
        with pytest.raises(SystemExit):
            sor.find_tag(tmp)
    finally:
        # Git's object files are read-only, which stops rmtree on Windows.
        shutil.rmtree(tmp, ignore_errors=True)


def test_a_review_on_record_is_never_sent_again_whole_or_cut_off():
    for reply, code in ((_Reply(_answer("review \u2014 done")), 0),
                        (_Reply(_answer("half", "length")), 1),
                        (_Reply(_answer("half", None), drop=True), 1)):
        tmp = Path(tempfile.mkdtemp(prefix="phase7_review_"))
        try:
            run_dir = tmp / "docs" / "audit_reports" / (sor.RUN_DIR_PREFIX + "2026-12-21")
            sor.refuse_a_second_review(tmp)
            with contextlib.redirect_stdout(io.StringIO()), \
                    contextlib.redirect_stderr(io.StringIO()):
                got = sor.send(sor.request_body("x", sor.CHECKPOINT), "k", run_dir,
                               {"tag": "t"}, lambda b, k, r=reply: r, lambda *a: _SERVED)
            assert got == code
            saved = json.loads((run_dir / "run_metadata.json").read_text(encoding="utf-8"))
            assert saved["model_reported"] == sor.CHECKPOINT and saved["tag"] == "t"
            text = (run_dir / "report.md").read_text(encoding="utf-8")
            assert text == reply.events[1]["choices"][0]["delta"]["content"]
            with pytest.raises(SystemExit) as info:
                sor.refuse_a_second_review(tmp)
            assert run_dir.name in str(info.value)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def test_an_http_error_leaves_no_review_on_record():
    tmp = Path(tempfile.mkdtemp(prefix="phase7_review_"))
    try:
        run_dir = tmp / "docs" / "audit_reports" / (sor.RUN_DIR_PREFIX + "2026-12-21")
        with contextlib.redirect_stderr(io.StringIO()):
            assert sor.send({}, "k", run_dir, {}, lambda b, k: _Reply(status=502)) == 2
        sor.refuse_a_second_review(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# --- the second outside look at v1.1 (docs/build/send_constitution_look.py) -------------
#
# PHASE7_DECISIONS.md, "Ruling, 24 December 2026 -- v1.1 is corrected first ..." and
# "Decision, 24 December 2026 -- v1.1's third draft ...". Here for the reason the
# outside review's tests are: this module never reaches the auditor.

scl = _load("phase7_send_constitution_look", "send_constitution_look.py")


def test_the_look_sends_the_draft_and_all_38_pages_and_refuses_the_auditors_copy():
    files = scl.build_package(_working_tree)
    assert [name for name, _ in files] == [scl.INSTRUCTION, scl.DRAFT, scl.FULL_TEXT]
    text = files[2][1].decode("utf-8")
    # The text is this PDF's: its header names the committed file's hash.
    pdf = (Path(REPO_ROOT) / "docs"
           / "Phase7_Engineering_Constitution_v1.0_RATIFIED.pdf").read_bytes()
    assert f"Source PDF SHA-256 : {hashlib.sha256(pdf).hexdigest()}" in text
    # What the review of 21 December was not given (page 32, and page 34).
    for passage in ("has run; the scope freeze", "Tier 1 and Tier 2 amendments require review"):
        assert passage in text and passage not in _working_tree(sor.CONSTITUTION).decode("utf-8")
    with pytest.raises(SystemExit) as info:
        scl.build_package(lambda p: _working_tree(sor.CONSTITUTION if p == scl.FULL_TEXT else p))
    assert "does not hold pages 1 to 38" in str(info.value)
    size = scl.check_size(len(sor.build_payload(files).encode("utf-8")))
    assert size["high_estimate"] < 100_000 and size["cost_at_most_usd"] < 3
    with pytest.raises(SystemExit):
        scl.check_size(int(scl.LOWER_PRICE_BELOW / sor.HIGH_TOKENS_PER_BYTE) + 10)


def test_the_look_goes_from_its_one_tag_pinned_and_capped_and_only_once():
    tmp = Path(tempfile.mkdtemp(prefix="phase7_look_"))
    sent = []

    def git(*args):
        subprocess.run(["git", "-C", str(tmp), "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false", *args],
                       check=True, capture_output=True)

    def main(*argv):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = scl.main(list(argv), repo_root=tmp,
                            probe=lambda key: (sor.CHECKPOINT, [{"probe": key}]),
                            send=lambda *a: sent.append(a) or 0,
                            key_fn=lambda: asked.append(1) or "k")
        return code, out.getvalue()

    asked = []
    try:
        for path in (scl.INSTRUCTION, scl.DRAFT, scl.FULL_TEXT):
            (tmp / path).parent.mkdir(parents=True, exist_ok=True)
            (tmp / path).write_bytes(_working_tree(path))
        git("init")
        git("add", ".")
        git("commit", "-m", "x")
        code, said = main()
        assert code == 0 and "Dry run. Nothing was sent." in said
        with pytest.raises(SystemExit) as info:
            main("--send")
        assert "no tag v1.1-look-sent-<date>" in str(info.value)
        git("tag", "v1.1-look-sent-2026-12-24")
        assert not asked and not sent
        # The working tree moves on; what the tag names is what goes.
        (tmp / scl.DRAFT).write_bytes(b"changed since\n")
        assert main("--send")[0] == 0 and asked == [1]
        body, used, run_dir, metadata = sent.pop()
        content = body["messages"][0]["content"]
        assert "changed since" not in content and "Page 38" in content
        assert body["model"] == "openai/gpt-6-astra-20260903" and used == "k"
        assert body["max_tokens"] == 32_000 and body["provider"]["only"] == ["openai"]
        assert metadata["tag"] == "v1.1-look-sent-2026-12-24"
        assert run_dir.name.startswith("v1.1-look_gpt-6-astra_")
        # A reply on record, whole or cut off: never again.
        run_dir.mkdir(parents=True)
        (run_dir / "report.md").write_text("half", encoding="utf-8")
        with pytest.raises(SystemExit) as info:
            main("--send")
        assert run_dir.name in str(info.value) and not sent and asked == [1]
        git("tag", "v1.1-look-sent-2026-12-25")
        with pytest.raises(SystemExit):
            scl.find_tag(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# --- the second outside check (docs/build/send_second_check.py), 2 January 2027 ---------
#
# PHASE7_DECISIONS.md, "Decision, 2 January 2027 -- the second outside check ...". Here
# for the reason the outside review's tests are: this module never reaches the auditor.

ssc = _load("phase7_send_second_check", "send_second_check.py")


def _second_package(read=_working_tree):
    repo = Path(REPO_ROOT)
    return ssc.build_package(read, lambda p: ssc.tools.blob(repo, ssc.REVIEWED, p),
                             ssc.tools.engine_files(repo, "HEAD"))


def test_the_second_check_carries_the_engine_what_changed_and_the_entries_it_rests_on():
    files = dict(_second_package())
    names = list(files)
    assert names[:4] == [ssc.INSTRUCTION, ssc.REV10, ssc.PART7, ssc.CHANGED_NAME]
    engine = set(ssc.tools.engine_files(Path(REPO_ROOT), "HEAD"))
    held = {p for p in engine if _working_tree(p)}
    assert held & set(names) == held - set(ssc.NOT_SENT) and len(held) > 20
    assert not [n for n in names if n.startswith("tests/")]
    changed, entries, rules = (files[n].decode("utf-8") for n in names[3:6])
    # R2 speaks of OKX since 27 December; R6 has only had its line numbers moved.
    assert "- **R2.**" in changed and "- **R6.**" not in changed
    assert "Requirements not reworded: R6, " in changed
    heads = [line[3:] for line in entries.splitlines() if line.startswith("## ")]
    assert any(h.startswith("Ruling, 28 December 2026 \u2014 the structure gate") for h in heads)
    for start in ssc.LEFT_OUT:
        assert not any(h.startswith(start) for h in heads), start
        assert f"\n  - {start}" in changed, start
    # No entry is dropped in silence: a title either text names is here or listed.
    texts = [_working_tree(p).decode("utf-8") for p in (ssc.REV10, ssc.PART7)]
    named = sor.cited_entries(texts, _working_tree(sor.DECISIONS).decode("utf-8"))
    assert len(named) == len(heads) + changed.split("Entries of the decision")[1].count("\n  - ")
    for words in ("No Unsupported Predictive Claims", "Complexity Must Provide Demonstrated",
                  "how a finding gets recorded", "Amended \u2014 one", "stands unresolved."):
        assert rules.count(words) == 1, words
    for words in ("Epistemic Honesty10", "two working rules", "v1.1, repair 1", "Glossary &"):
        assert words not in rules, words


def test_a_passage_counts_as_changed_by_its_words_and_not_by_a_moved_line_number():
    before = "## 1. A\n\none `a.py:3` (`x`)\ntwo\n\n- **R1.** b\n- **R2.** c\n"
    now = "## 1. A\n\none `a.py:41` (`x`) two\n\n- **R1.** b, not c\n- **R2.** c\n\n---\n"
    changed, same = ssc.changed_passages(before, now)
    assert changed == [("1. A", "- **R1.** b, not c")]
    assert [p for _, p in same] == ["one `a.py:41` (`x`) two", "- **R2.** c"]
    quoted_anew = now.replace("(`x`)", "(`y`)")
    assert len(ssc.changed_passages(before, quoted_anew)[0]) == 2


def test_the_second_check_is_refused_when_something_it_rests_on_has_moved():
    def altered(path, old, new):
        def read(p):
            raw = _working_tree(p)
            assert p != path or old in raw
            return raw.replace(old, new) if p == path else raw
        return read

    for read, said in (
            (altered("models/risk_model.py", b"ATR_STOP_MULT = 1.2", b"ATR_STOP_MULT = 1.3"),
             "models/risk_model.py:36"),
            (altered(ssc.CONSTITUTION, b" two working rules for the audit", b" rules"),
             "not found once"),
            (altered(sor.DECISIONS, "stage 5 of the redesign\u2019s".replace("\u2019", "'")
                     .encode("utf-8"), b"stage V of the redesign's"), "stage 5")):
        with pytest.raises(SystemExit) as info:
            _second_package(read)
        assert said in str(info.value) and "Nothing was sent" in str(info.value)


def test_the_second_checks_price_is_of_a_counted_text_and_holds_under_272000_tokens():
    # 12.50 a million in, 50 a million out, and a probe at its own cap.
    assert ssc.cost_at_most(200_000) == round(2.5 + 3.2 + 0.0125 + 0.2048, 2)
    for tokens in (0, 272_000, 300_000):
        with pytest.raises(SystemExit) as info:
            ssc.cost_at_most(tokens)
        assert "Nothing was sent" in str(info.value)
    assert re.fullmatch("[0-9a-f]{64}", ssc.COUNTED["sha256"])
    assert 0 < ssc.COUNTED["tokens"] < 272_000


def test_the_second_check_goes_from_its_one_tag_counted_pinned_and_only_once():
    tmp = Path(tempfile.mkdtemp(prefix="phase7_second_"))
    sent, asked, counted = [], [], dict(ssc.COUNTED)

    def git(*args):
        subprocess.run(["git", "-C", str(tmp), "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false", *args],
                       check=True, capture_output=True)

    def build(read, read_before, engine):
        return [(ssc.INSTRUCTION, b"ask"), ("main.py", read("main.py"))]

    def main(*argv):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = ssc.main(list(argv), repo_root=tmp, build=build,
                            probe=lambda key: (sor.CHECKPOINT, [{"probe": key}]),
                            send=lambda *a: sent.append(a) or 0,
                            key_fn=lambda: asked.append(1) or "k")
        return code, out.getvalue()

    try:
        (tmp / "main.py").write_bytes(b"one = 1\n")
        (tmp / "core").mkdir()
        (tmp / "core" / "code_fingerprint.py").write_bytes(
            _working_tree("core/code_fingerprint.py"))
        git("init")
        git("add", ".")
        git("commit", "-m", "x")
        code, said = main("--write", str(tmp / "message.txt"))
        assert code == 0 and "by estimate" in said and "Dry run. Nothing was sent." in said
        with pytest.raises(SystemExit) as info:
            main("--send")
        assert "no tag round9-second-check-sent-<date>" in str(info.value)
        git("tag", "round9-second-check-sent-2027-01-02")
        # A text that was not counted has no price, and no key is asked for.
        with pytest.raises(SystemExit) as info:
            main("--send")
        assert "changed since it was counted" in str(info.value) and not asked and not sent
        raw = (tmp / "message.txt").read_bytes()
        ssc.COUNTED.update(sha256=hashlib.sha256(raw).hexdigest(), tokens=200_000)
        assert "200,000 tokens, counted" in main()[1]
        # The working tree moves on; what the tag names is what goes.
        (tmp / "main.py").write_bytes(b"two = 2\n")
        assert main("--send")[0] == 0 and asked == [1]
        body, used, run_dir, metadata = sent.pop()
        assert body["messages"][0]["content"].encode("utf-8") == raw and b"one = 1" in raw
        assert body["model"] == "openai/gpt-6-astra-20260903" and used == "k"
        assert body["max_tokens"] == 64_000 and body["provider"]["only"] == ["openai"]
        assert metadata["prompt_tokens_counted"] == 200_000
        assert run_dir.name.startswith("round9-second-check_gpt-6-astra_")
        # A reply on record, whole or cut off: never again.
        run_dir.mkdir(parents=True)
        (run_dir / "report.md").write_text("half", encoding="utf-8")
        with pytest.raises(SystemExit) as info:
            main("--send")
        assert run_dir.name in str(info.value) and not sent and asked == [1]
        git("tag", "round9-second-check-sent-2027-01-03")
        with pytest.raises(SystemExit):
            ssc.find_tag(tmp)
    finally:
        ssc.COUNTED.clear()
        ssc.COUNTED.update(counted)
        # Git's object files are read-only, which stops rmtree on Windows.
        shutil.rmtree(tmp, ignore_errors=True)


# --- the key (docs/build/_openrouter_key.py), 24 December 2026 -------------------------

ork = _load("phase7_openrouter_key", "_openrouter_key.py")
GOOD_KEY = "sk-or-v1-" + "0123456789abcdef" * 4


def _ask(*given):
    """ask_key fed these answers in turn; an exception among them is raised.
    Returns (the key or the refusal's text, what was printed, answers left)."""
    answers = list(given)

    def read(prompt):
        assert prompt == ork.PROMPT
        answer = answers.pop(0)
        if isinstance(answer, BaseException):
            raise answer
        return answer

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            result = ork.ask_key(read)
        except SystemExit as stop:
            result = str(stop)
    return result, out.getvalue(), len(answers)


def test_the_key_is_asked_for_hidden_and_never_repeated():
    assert _ask(GOOD_KEY) == (GOOD_KEY, "", 0)
    # A paste with spaces, or with the marks some terminals put round it.
    assert _ask(f"  \x1b[200~{GOOD_KEY}\x1b[201~ ")[0] == GOOD_KEY
    # Not a key: said with its length and without its text, and asked again.
    wrong = "export OPENROUTER_API_KEY=" + GOOD_KEY
    key, said, _ = _ask("", wrong, GOOD_KEY)
    assert key == GOOD_KEY and "0 characters" in said and f"{len(wrong)} characters" in said
    assert GOOD_KEY not in said and "export" not in said
    refusal, said, left = _ask("a", "b", "c", GOOD_KEY)
    assert refusal == "No key was given. Nothing was sent." and left == 1
    assert "Nothing was sent" in _ask(KeyboardInterrupt())[0]

    # A terminal that would show it: getpass warns and reads on, and this does not.
    def shown(prompt):
        warnings.warn("Can not control echo on the terminal.", getpass.GetPassWarning)
        return GOOD_KEY

    with pytest.raises(SystemExit) as info:
        ork.ask_key(shown)
    assert "cannot hide" in str(info.value)


def test_every_send_script_asks_and_none_reads_the_shell():
    build = Path(REPO_ROOT) / "docs" / "build"
    senders = sorted(p.name for p in build.glob("send_*.py"))
    assert len(senders) == 6, senders
    for name in senders:
        text = (build / name).read_text(encoding="utf-8")
        assert "ask_key" in text, name
        for word in ("OPENROUTER_API_KEY", "os.environ", "getenv"):
            assert word not in text, (name, word)


# --- v1.1 of the Constitution and the auditor's copy (docs/build/build_constitution_v1_1.py)
#
# PHASE7_DECISIONS.md, "Ruling, 24 December 2026 -- v1.1 of the Constitution is ratified
# ..." and "Decision, 24 December 2026 -- v1.1 is built ...". Here and not in a module of
# its own because these tests hold the words that say how an earlier audit came out.

V11_PDF = "docs/Phase7_Engineering_Constitution_v1.1_RATIFIED.pdf"
V11_TEXT = "docs/Phase7_Constitution_v1.1_full_text.txt"
V11_COPY = "docs/audit_package/Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.txt"
LOOK = "docs/audit_reports/v1.1-look_gpt-6-astra_2026-12-24/report.md"
LEFT_OUT = r"\[Passage (\d) of 5 left out of this copy: it says how an earlier audit came out\.\]"


def _constitution_words(path):
    """The extracted text as one line of words: no page footers, no repeated table
    heads, and no glossary markers where they stand on a line of their own."""
    text = _working_tree(path).decode("utf-8").split("BEGIN EXTRACTED TEXT\n" + "=" * 80, 1)[1]
    text = re.sub(r"(?m)^\f?Phase-7 Engineering Constitution — RATIFIED v1\.\d.*$", "", text)
    text = re.sub(r"(?m)^\f? *(Version +Date +Status +Notes|Candidate +Proposed tier +Gist)$",
                  "", text)
    return " ".join(text.split())


def test_the_auditors_copy_is_the_whole_of_v11_less_the_five_marked_passages():
    assert V11_COPY.rsplit("/", 1)[1] in sar.MESSAGE1_ATTACHMENTS
    full, copy = _constitution_words(V11_TEXT), _constitution_words(V11_COPY)
    assert re.findall(LEFT_OUT, copy) == list("12345")
    # What stands between two marks in the copy stands in the document too, in that
    # order, and what is left between those pieces is what was left out.
    left_out, at = [], 0
    for piece in re.split(LEFT_OUT.replace("(", "(?:", 1), copy):
        found = full.find(piece.strip(), at)
        assert found >= 0, piece[:80]
        left_out.append(full[at:found].strip())
        at = found + len(piece.strip())
    assert full[at:].strip() == "" and left_out[0] == ""
    assert [words[:24] for words in left_out[1:]] == [
        "Ten items are Compliant,", "with ten Tier 1 items No", "On August 27, 2026 that ",
        "Two of them were Non-com", "— half the register came"]
    # None of them is in the copy, header included; what an auditor is held to is.
    whole = " ".join(_working_tree(V11_COPY).decode("utf-8").split())
    for words in left_out[1:]:
        assert words not in whole
    for verdicts in ("ten Non-compliant", "rated Critical, one Unknown", "half the register",
                     "findings are Critical", "are currently Non-compliant"):
        assert verdicts not in whole, verdicts
    for rule in ("Tier 1 and Tier 2 amendments require review by a party that is not Claude.",
                 "No output of this engine may be relied on for a real trading decision while "
                 "any Tier 1 finding rated Critical stands unresolved.",
                 "Backtesting architecture is not built until Items 2, 3, 6 and 18 are all "
                 "Compliant.", "as they stand at commit 8068bc8 of the project's repository"):
        assert rule in copy, rule


def test_each_text_names_the_pdf_it_was_made_from():
    root = Path(REPO_ROOT)
    ratified = hashlib.sha256((root / V11_PDF).read_bytes()).hexdigest()
    copy_pdf = hashlib.sha256((root / V11_COPY.replace(".txt", ".pdf")).read_bytes()).hexdigest()
    assert f"Source PDF SHA-256 : {ratified}" in _working_tree(V11_TEXT).decode("utf-8")
    header = _working_tree(V11_COPY).decode("utf-8").split("BEGIN EXTRACTED TEXT", 1)[0]
    assert f"Source PDF SHA-256   : {copy_pdf}" in header and ratified in header


def test_items_7_and_16_are_the_reviewers_text_word_for_word():
    """Viktor's ruling of 24 December 2026, 15:22. The reviewer's words are read from
    its report as it came back, by the hash the run recorded."""
    report = _working_tree(LOOK)
    assert hashlib.sha256(report).hexdigest().startswith("26017ba188a8")
    text = report.decode("utf-8")
    item16, item7 = (text.split(f"## {n}. ", 1)[1].split("\n## ", 1)[0] for n in (1, 2))
    # The glossary's marker after "empirically" is in a ratified sentence, not here.
    ratified = _constitution_words(V11_TEXT)
    given = [[" ".join(line[2:].split()) for line in part.splitlines()
              if line.startswith("> ") and line[2:].strip()] for part in (item16, item7)]
    assert [len(paragraphs) for paragraphs in given] == [2, 4]
    for paragraphs in given:
        places = [ratified.find(words) for words in paragraphs]
        assert -1 not in places and places == sorted(places), places
    # The four paragraphs of Item 7 follow its two ratified sentences without a break.
    assert ("before it is presented as predictive. " + " ".join(given[1]) + "”") in ratified
