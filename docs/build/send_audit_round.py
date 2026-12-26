#!/usr/bin/env python3
"""Send a built audit package to a named reviewer model through the OpenRouter API.

Written for round 4 (Kimi K3), repointed for round 5 (GPT-6 Astra) on 12 September
2026 after Viktor's OpenRouter billing-export check cleared OpenAI: GPT-5.6 Luna
Pro's hostile-Constitution-review and Step-8 sessions both show variant=standard
with no training routing, so under the project's own rule -- session exposure ends
with the session, training and lineage exposure never does -- that lab-level
exposure does not carry to Astra. Repointed again for round 6 (Meta Muse Spark
1.3) on 13 September 2026. Viktor's original ruling that day named
meta/muse-spark-1.2; checking OpenRouter's live models API before building this
round -- not done before that ruling -- found 1.2 no longer listed as an
invokable endpoint, only meta/muse-spark-1.3, meta/muse-spark-1.3-contributor,
and meta/muse-spark-1.2-contributor. Both -contributor tiers are excluded on
sight, regardless of price: their own pages state prompts and outputs may be
used to improve Meta's products, and this project's source is not going to a
tier with that policy. 1.3 is the live, same-price, same-context successor,
and it is also the first reviewer in this project's history from a lab with no
prior exposure to any part of it -- no billing-export check was needed the way
one was for Astra, because there is nothing on the ledger for Meta to clear.

Repointed for round 7 (Laguna S 2.1, pinned to Poolside) on 29 September 2026 --
PHASE7_DECISIONS.md, "Ruling, 29 September 2026 -- the independent audit: now, by
Laguna S 2.1, the full package in one session" -- and changed from one request to
two, per "what the auditor sees, and no planted bugs" the same day: Parts 1-6 are
graded on the first message alone, and the Part 7 material goes in a second
request.

Repointed for round 8 (Xiaomi MiMo-V2.6-Pro) on 4 October 2026, under
Viktor's delegation of the next audit to Claude (PHASE7_DECISIONS.md,
"Delegation, 4 October 2026" and the decisions after it). Round 7 ended with
no usable report: both runs found 0 of the 4 test bugs. What changed for
round 8, and nothing else: the model, its tokenizer entry, the prices, the
instruction (rev 9), the run folders, and the provider -- one of four
endpoints in a decided order, chosen with a --provider of its own, Part 7 going
to whichever answered the first message. The first message is round
7's, file for file, except the instruction; build_round8_package.py makes both
folders and checks each reused file against the hash round 7's runs recorded.
Two runs in all, as for round 7.

Round 8's first run (4 October 2026, Xiaomi's endpoint, reasoning on) found
0 of the 4 test bugs; Viktor checks the score. It is closed here
(CLOSED_RUNS), so Part 7 cannot go to it by mistake: Part 7 goes only to a
run whose Parts 1-6 pass (PHASE7_DECISIONS.md, "Decision, 4 October 2026 --
round 8's first run: 0 of 4, no Part 7 to it, run 2 next").

Repointed for round 9 (Amazon Ergo 1.0, pinned to Amazon Bedrock) on 24 December
2026 (PHASE7_DECISIONS.md, "Ruling, 24 December 2026 -- Amazon's audit sends Ergo
1.0 ..." and "Decision, 24 December 2026 -- round 9's send ..."). What changed:

  * the folders, the instruction (rev 10) and the Part 7 document are round 9's,
    built by build_audit_package.py;
  * the model is asked for by its dated checkpoint, and the provider's record
    must name that checkpoint: a reply from any other is reported, and Part 7
    is not sent after one. OpenRouter took Ergo's dated name on 26 December, for
    the probe;
  * one provider and no order after it, as ruled, so --provider is gone;
  * the two replies have caps of their own (THE TWO REPLIES' CAPS, below);
  * the reasoning comes back in blocks, one of them sealed, and goes back in
    them (THE FIRST REPLY'S REASONING, below).

Six failures in this project's audit history are what this script exists to
make impossible (until 29 September this line said three and listed four; it
said five until 30 September):

  * a run that went to whatever the Auto Router picked (round 3, GLM 5.3 Flash) --
    here the model AND the serving provider are pinned, with fallbacks off, so a
    substitution is an error rather than a silently different reviewer;
  * a run that died at a 16,384-token output ceiling with finish_reason=length,
    burning the full input charge -- here MAX_OUTPUT_TOKENS is explicit, is
    asserted to exceed the largest response this project has ever received,
    and the finish reason is recorded;
  * a run whose output existed only in a chat window -- here every token is
    streamed to disk as it arrives, under docs/audit_reports/, which is tracked;
  * a report silently corrupted by a wrong text-encoding assumption (round 6,
    Meta Muse Spark 1.3) -- requests falls back to Latin-1 for a response whose
    Content-Type carries no charset, so every non-ASCII character streamed back
    got decoded wrong and re-written to disk as mangled UTF-8; caught after the
    fact and repaired byte-for-byte (see
    docs/audit_reports/round6_muse-spark-1.3_2026-09-13/ENCODING_CORRECTION.md).
    Here resp.encoding is forced to "utf-8" immediately after the request
    returns, before anything reads resp.text or iterates the stream;
  * a Part 7 file the reviewer could read before writing Parts 1-6 (rounds 5
    and 6) -- commit_messages_PART7_ONLY.md travelled in the same single message
    as Parts 1-6, held back only by a request in its own header. Checked on
    29 September 2026: both rounds' requests, rebuilt from the package files
    with this script as it stood at each send (`4d99cdb`, `84e5e8f`), hash to
    the payload_sha256 in their run_metadata.json, and each is one message
    with that file inside it. Here the Part 7 material is a second request,
    and --send-part7 refuses to make it until the first reply finished
    normally, came from the pinned provider, and is committed in git -- so
    what Parts 1-6 said before Part 7 existed is on record, not asserted;
  * a run whose request never asked for reasoning (round 7, run 1, Laguna S
    2.1, 30 September 2026) -- 0 reasoning tokens in Poolside's own record,
    52 seconds on 455,360 prompt tokens, every rule rated Compliant and none
    of the four test bugs found. Here every request asks for reasoning, and
    --send refuses the real send until a one-line probe has shown that the
    endpoint reasons when asked (ROUND 7'S SECOND RUN, below).

And one check that is not a past failure but was ruled before the send
(PHASE7_DECISIONS.md, "Ruling, 26 September 2026 -- the pre-send token check
is audit preparation, not an engine item"): each send is measured first with
the auditor's own tokenizer (package_token_check.py, pinned by SHA-256) and
refused before any network call when it does not fit. The first send is
measured against the whole conversation it starts, with the first reply
counted at its full cap, so a run is not paid for whose Part 7 could not
follow. The second is measured exactly, with the first reply as written.

THE TWO REPLIES' CAPS

The first reply, Parts 1-6, may take all that the endpoint allows
(MAX_OUTPUT_TOKENS): reasoning counts against the cap on Bedrock, how much Ergo
reasons cannot be set, and a reply cut off is one of the round's two runs
spent. The second, Part 7, is given what is then left, up to the same cap, and
is never sent with less than PART7_MIN_OUTPUT_TOKENS. The first send is refused
unless that least would still be there after a first reply at its full cap.
COUNT_SLACK_TOKENS of the context are left alone in both, for whatever Bedrock
puts around a request that this script cannot count.

TWO COMMANDS, AND A COMMIT BETWEEN THEM

Nothing is sent without --probe, --send or --send-part7. Without any of them the
script assembles both messages, hashes them, runs the token check when given the
tokenizer folder, prints the sizes, the cost and the runs on record, and
stops. --send makes a probe of its own; the dry run makes none.

    --probe       sends the reasoning probe and stops: three short requests
                  with nothing of the project in them. It needs no package, and
                  is paid (under eight cents). What came back goes whole to
                  .run_tests_cache/round9_probe.json, which git does not see
                  (THE PROBE ON ITS OWN, below).
    --send        sends the first message (the instruction and Parts 1-6's
                  material) and writes the reply as turn1_* under
                  docs/audit_reports/round9_ergo-1.0_<date>/ for run 1,
                  and round9_ergo-1.0_run<N>_<date>/ for run N after it.
                  Refused once the round has had MAX_RUNS runs, when the
                  first message is not the bytes every earlier run sent, and
                  when its own probe shows no reasoning, was not served by the
                  pinned provider and checkpoint, or shows that the reasoning
                  sent back is not read.
    --send-part7  sends the second request: the first message again, the
                  first reply as written, and the Part 7 material. Refused
                  unless turn1_report.md, turn1_reasoning.txt,
                  turn1_reasoning_details.jsonl and turn1_run_metadata.json
                  are committed and unchanged, the
                  reply finished with finish_reason=stop, the provider and
                  the checkpoint reported were the pinned ones, the report is
                  not empty, the first message rebuilds to the same bytes it
                  was sent as, and the run is not closed (CLOSED_RUNS) and is
                  this round's. The reply is written as turn2_*.

The commit between them is Claude's design under Viktor's delegation of
21 September (items 3 and 4 of the preparation list); Viktor did not object
when it was put to him on 29 September. It makes "Parts 1-6 are saved" a
fact git records with a time, which is what "nothing found after Part 7
counts" (the test-bug scoring rule, ruling of 29 September on six questions
before the send) needs to be checkable.

THE FIRST REPLY'S REASONING GOES BACK WITH IT

Ruled 29 September 2026, by agreeing to Claude's suggestion. Laguna's chat
template at e80da38 shows an earlier reply's reasoning in full when the
request carries it and an empty <think></think> when it does not; OpenRouter
accepts it back as a `reasoning` string on the assistant message (its
reasoning-tokens guide, read 29 September). Whether Poolside's endpoint passes
it through to the template was not checked before the send. The token check
counts the second request both ways and records both, and the provider's own
count afterwards (native_tokens_prompt) says which one it saw.

For round 8 the same holds with one difference found on 4 October 2026:
MiMo-V2.6-Pro's template (at adea8e2) reads an earlier reply's reasoning only
from a field named `reasoning_content`, and ignores one named `reasoning`,
which is what this script sends, as OpenRouter's API names it. Whether
OpenRouter or the endpoint renames it on the way is not published. Nothing
here changes because of it: the two counts are still both made, and the
provider's count decides afterwards which one reached the model. It did: the
count of round 8's one Part 7 request was, to the token, the one with the
reasoning in it (658,197; round8_mimo-v2.6-pro_run2_2026-10-04).

For round 9 the reasoning is not text. The probe of 26 December 2026
(docs/audit_reports/round9-probe_ergo-1.0_2026-12-26/) brought back two blocks in
`reasoning_details`: a summary of it, which is also all that the `reasoning`
string holds, and the reasoning itself, sealed, which only Amazon can open. Sent
back as before, the summary would have stood in for the reasoning. OpenRouter's
guide has blocks like these sent back in `reasoning_details`, unchanged and in
their order, and the string only for a model that returns its reasoning as plain
text (its reasoning-tokens guide, a copy of 5 November 2026). So:

  * every block is kept as it came, in turn1_reasoning_details.jsonl, since it
    cannot be asked for again; its hash is on record, and it is committed before
    Part 7 like the report;
  * the pieces a stream brings are put together as OpenRouter's own client does
    it (join_reasoning_details), and go back with the reply (reply_message). The
    string is sent only when no block came;
  * one endpoint is pinned, not the slug that covers both of Bedrock's
    (PROVIDER_SLUG). The sealed block ends in the name of the endpoint that wrote
    it, and by the report of another program that sends such blocks back,
    OpenRouter refuses one at any other endpoint;
  * the token check cannot read a sealed block. It takes the reasoning tokens
    the provider counted when the block was written.

Whether Amazon reads the block again is what the probe's second question shows.

ROUND 7'S SECOND RUN

Ruled 30 September 2026, by agreeing to Claude's suggestion
(PHASE7_DECISIONS.md, "Ruling, 30 September 2026 -- what follows round 7's
first reply"). Run 1's reply had no reasoning -- 0 reasoning tokens in the
provider's own record -- and found none of the four test bugs; its request
had not asked for reasoning. The ruling: no Part 7 to run 1; run 2 with
reasoning requested and nothing else changed; run 1 counts as a run; two
runs in all. The design below is Claude's under the delegation of
21 September, put to Viktor before it was built:

  * every request asks for reasoning (REASONING), and --send first sends a
    one-line probe with the same pins (build_probe_body) and refuses the
    real send unless the probe's usage reports reasoning tokens above zero.
    The probe carries nothing from the package;
  * a round has at most MAX_RUNS runs. A run is any send that left a reply
    on record -- a folder holding turn1_run_metadata.json or a non-empty
    turn1_report.md -- whatever its finish reason, a reply cut off at the
    output ceiling included (Viktor's answer, the same day). A send that
    failed before any reply came back is not a run;
  * every run sends the same first message: --send refuses unless the
    payload hashes to the payload_sha256 each earlier run recorded;
  * each run writes to a folder of its own, and --send never writes into a
    folder that holds a reply. --force and --out-dir are refused with
    --send; both remain for --send-part7;
  * run 1 is closed (CLOSED_RUNS): --send-part7 never continues it. Run 2
    was closed the same day, once it had scored 0 of 4 and Viktor had
    checked the score: with two runs under half, round 7 ended, and Part 7
    goes to neither run (the same ruling, point 4);
  * the generation lookup waits about five minutes in all
    (GENERATION_LOOKUP_WAITS), not about 44 seconds: run 1's lookup ran out
    of tries, which is why its turn1_run_metadata.json names no provider.
    Why the record was late was not found.

THE PROBE ON ITS OWN

Added 25 December 2026 (PHASE7_DECISIONS.md, "Decision, 25 December 2026 --
round 9's package ..."), because the form in which Ergo's reasoning comes back
could need code before the audit goes out. It did. The first probe, of 26
December, was one question: the dated name was taken, data_collection "deny" was
taken, and the reasoning came back sealed.

Since then it is three requests (PHASE7_DECISIONS.md, "Decision, 26 December 2026
-- Ergo's reasoning comes back sealed ..."). The first is that question. The
second follows on its answer, and is asked twice: with the answer's reasoning
sent back as --send-part7 sends it, and without. The provider's own count of what
went in has to be higher with it, by the reasoning's length. A block that is
refused, or taken and dropped, is found out here for a cent and not after the
first of the round's two runs. --send makes the same probe.

NO SEARCHING

The same day: every request turns OpenRouter's web plugin off. An account can
switch a plugin on for all its requests, and a request can turn it off (its
plugins page, a copy of 5 November 2026), and Bedrock's endpoints give Ergo a web
search of their own (its endpoints API, 25 December). The repository is public
and its documents name the four held-back defects and hold every earlier report.
No request names a tool.

NOTHING LOST WITHOUT A WORD

Added 26 December 2026, to how a reply is read off the connection:

  * its lines are split where they end and nowhere else (event_lines). Until then
    they were split at U+2028, U+2029 and U+0085 too, which JSON leaves as they
    are inside a text, and the piece of the reply that held one was dropped;
  * what still cannot be read is counted, and an error the provider sends in the
    middle of a reply is kept, or the connection's own when it breaks. Each is a
    warning, and so is any end but "stop";
  * a send that broke off before any of the reply came is not a run (Viktor's
    answer of 30 September), and is no longer recorded as one;
  * a sealed reasoning is silent while it is written, so the progress line comes
    every half minute whether or not anything has arrived.

Usage (from the repository root):

    python docs/build/build_audit_package.py
    python docs/build/send_audit_round.py --probe
    python docs/build/send_audit_round.py --tokenizer-dir <folder>
    python docs/build/send_audit_round.py --tokenizer-dir <folder> --send
    python docs/build/send_audit_round.py --tokenizer-dir <folder> --send-part7

The probe and both sends ask for the OpenRouter key themselves, once every check that
costs nothing has passed, and do not show it (_openrouter_key.py).

The tokenizer folder is Ergo's:
/home/msi/Phase_7_Engine_Random_Files/Docs/04_Data/Ergo-1.0_tokenizer_6c3135e
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import importlib.util
import json
import subprocess
import sys
import time
from pathlib import Path

API_URL = "https://openrouter.ai/api/v1/chat/completions"
GENERATION_URL = "https://openrouter.ai/api/v1/generation"

ROUND = "round9"
# The dated checkpoint, not the undated name: the undated one goes to whatever
# OpenRouter resolves it to on the day (`amazon/ergo-1.0`, resolved to this on
# 24 December 2026, its models API).
MODEL = "amazon/ergo-1.0-20261201"
# The endpoint, by OpenRouter's full slug, and the name its generation record gives
# the provider. One, with no order after it (PHASE7_DECISIONS.md, "Ruling, 24
# December 2026 -- Amazon's audit sends Ergo 1.0 ..."): of the twelve endpoints that
# serve Ergo only Bedrock's two are Amazon's own. Until 26 December the slug was
# "amazon-bedrock", which covers both, and either could answer; a sealed block of
# reasoning belongs to the one that wrote it (THE FIRST REPLY'S REASONING, the
# docstring). This is the one that answered that day's probe, and the cheaper.
PROVIDER_SLUG = "amazon-bedrock/global"
PROVIDER_NAME = "Amazon Bedrock"
# The entry in package_token_check.MODELS that is this model: its tokenizer,
# its chat template, its context and its maximum output.
TOKEN_CHECK_MODEL = "ergo-1.0"

# Read by Claude on 24 December 2026, about 11:00, from OpenRouter's endpoints
# API for amazon/ergo-1.0, in the browser on Viktor's machine:
#   amazon-bedrock/global  context 1,048,568  output 131,072  $1.00 / $3.00
#   amazon-bedrock/us      context 1,048,568  output 131,072  $1.10 / $3.30
# Both list `reasoning`, `include_reasoning` and `max_tokens` among their
# parameters, and neither lists `reasoning_effort`. Read again on 25 December, about
# 20:45, and the same. To be read again at the send.
#
# data_collection stays "deny". AWS's model card says that prompts to Ergo on
# Bedrock are not kept and train nothing, and the endpoint answered the probe of
# 26 December under it. A refusal is a 404 (see send()), and the answer to one is
# not to drop "deny".
#
# THE CAPS (the docstring). Reasoning counts against the output cap: AWS's page
# says so of max_completion_tokens. Before it, the longest first reply on record
# was 80,023 tokens, 68,464 of them reasoning (MiMo-V2.6-Pro, round 8's run 2),
# and the one Part 7 reply 63,761.
MAX_OUTPUT_TOKENS = 131_072
PART7_MIN_OUTPUT_TOKENS = 40_960
# In rounds 7 and 8 the provider counted at most one token more than the check.
COUNT_SLACK_TOKENS = 2_048
# MiMo-V2.6-Pro, round 8's run 2, 4 October 2026, finish_reason stop. Until
# 24 December this named Kimi K3's 41,861 of round 4.
LARGEST_PRIOR_RESPONSE = 80_023

# USD per token at that endpoint; the probe of 26 December was billed at exactly
# these.
PRICE_IN = 1.00 / 1_000_000
PRICE_OUT = 3.00 / 1_000_000

# The first message: the instruction first, then the files it goes with. The
# set is asserted exactly: an extra or missing file aborts the run, because
# several rounds' directories carry the same filenames.
#
# rev10 is round 9's instruction. Revs 1-9 stay in docs/audit_package/ unedited,
# per the document's own preservation rule. The Constitution is v1.1, ratified on
# 24 December 2026, in the auditor's copy; tests/test_send_audit_round.py holds this
# list and build_audit_package.py's equal.
INSTRUCTION_FILE = "item16_review_instruction_rev10.md"
MESSAGE1_ATTACHMENTS = [
    "Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.txt",
    "phase7_parts_list.md",
    "phase7_engine_source.md",
    "phase7_test_suite.md",
    "MANIFEST.md",
    "version_control_history.md",
    "execution_transcripts.md",
]
MESSAGE1_FILES = [INSTRUCTION_FILE] + MESSAGE1_ATTACHMENTS

# The second message: the Part 7 material (ruling of 29 September, "what the
# auditor sees"). part7_material_round9_PART7_ONLY.md is written by hand -- what
# was known and not fixed, the four held-back defects among it -- and
# commit_messages_PART7_ONLY.md is built, cut to the engine's commits from the
# redesign's first stage on (build_audit_package.py, PART7_COMMITS_SINCE).
MESSAGE2_FILES = [
    "part7_material_round9_PART7_ONLY.md",
    "commit_messages_PART7_ONLY.md",
]

DELIVERY_NOTE_1 = (
    "The review instruction follows in full, and after it the {n} files that go "
    "with it, each delimited by a BEGIN FILE / END FILE marker carrying the "
    "file's name. The files are supplied as text in a single message because "
    "this is an API call and not a chat interface; their bytes are unmodified.\n"
)
DELIVERY_NOTE_2 = (
    "Your previous reply -- Parts 1-6 of your report -- has been saved and "
    "committed, and will not be changed. The {n} files below are the material "
    "for Part 7, as your instruction describes it, each delimited by a BEGIN "
    "FILE / END FILE marker carrying the file's name. Their bytes are "
    "unmodified.\n"
)

RUN_DIR_PREFIX = "round9_ergo-1.0_"
TURN1 = "turn1_"
TURN2 = "turn2_"

# ROUND 7'S SECOND RUN (the docstring). Two runs in all, run 1 included; the
# same for round 9 (PHASE7_DECISIONS.md, "Ruling, 17 October 2026 -- Amazon's
# audit: scored on four defects held back from the list ...").
MAX_RUNS = 2
# Run folders --send-part7 never continues, each with the reason it gives.
# Rounds 7's and 8's: their names do not carry this round's prefix, and a
# folder without it is refused anyway (main()); these say why. A run of round 9
# that scores under two of the four is added here before run 2: until then it is
# the one folder --send-part7 would find waiting.
CLOSED_RUNS = {
    "round7_laguna-s-2.1_2026-09-30": (
        "run 1 (30 September 2026) is closed: Part 7 does not go to it "
        "(PHASE7_DECISIONS.md, \"Ruling, 30 September 2026 -- what follows round "
        "7's first reply\", point 1)"),
    "round7_laguna-s-2.1_run2_2026-09-30": (
        "run 2 (30 September 2026) is closed: it found 0 of the 4 test bugs, so "
        "round 7 has ended and Part 7 does not go to it (PHASE7_DECISIONS.md, "
        "\"Round 7 ended, 30 September 2026 -- run 2 found 0 of 4\")"),
    "round8_mimo-v2.6-pro_2026-10-04": (
        "run 1 (4 October 2026) is closed: it found 0 of the 4 test bugs, so "
        "Part 7 does not go to it (PHASE7_DECISIONS.md, \"Decision, 4 October "
        "2026 -- round 8's first run: 0 of 4, no Part 7 to it, run 2 next\")"),
}
# OpenRouter's unified reasoning parameter. `enabled` asks for the model's own
# default. No effort is named, because there is none to choose: AWS's model card
# for Ergo says that the names from low to max are accepted and do not change how
# much it reasons, and OpenRouter's models API gives it mandatory reasoning and no
# list of efforts (both read on 24 December 2026).
REASONING = {"enabled": True}
# The probe: two questions with nothing from the package in them, the second asked
# twice, and a small ceiling. 8,192 is the least AWS's page says to give Ergo, since
# it reasons before it answers; at the prices above the three requests cost under
# eight cents, and the one of 26 December cost 0.0002 USD. A reply cut off at the
# ceiling still shows whether reasoning happened.
PROBE_PROMPT = "What is 17 multiplied by 24? Reply with the number only."
PROBE_SECOND = "Add 5 to that number. Reply with the number only."
PROBE_MAX_TOKENS = 8_192
# Where --probe writes what came back: a folder git ignores, so that it does not
# stand in the way of a delivery (land.py), and a later session can read it.
PROBE_RECORD = Path(".run_tests_cache") / "round9_probe.json"
# Seconds to wait before each try of the generation lookup: about five
# minutes in all. Until 30 September it was eight tries after 2-9 seconds
# each, about 44 seconds, and run 1's lookup ran out inside it.
GENERATION_LOOKUP_WAITS = (5,) * 6 + (15,) * 6 + (30,) * 6


def _load(name: str):
    path = Path(__file__).with_name(name + ".py")
    spec = importlib.util.spec_from_file_location("phase7_send_" + name.strip("_"), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


token_check = _load("package_token_check")
ask_key = _load("_openrouter_key").ask_key


def _utc_now() -> _dt.datetime:
    return _dt.datetime.now(_dt.timezone.utc)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _read_set(directory: Path, expected: list[str], what: str) -> tuple[list[dict], dict]:
    if not directory.is_dir():
        raise SystemExit(f"{what} directory not found: {directory}")
    found = sorted(p.name for p in directory.iterdir() if p.is_file())
    if found != sorted(expected):
        missing = [n for n in expected if n not in found]
        extra = [n for n in found if n not in expected]
        raise SystemExit(
            f"{what} contents do not match what this script sends.\n"
            f"  directory: {directory}\n"
            f"  missing:   {missing or 'none'}\n"
            f"  unexpected:{extra or 'none'}\n"
            "Refusing to send a package that is not the one this script describes."
        )
    records: list[dict] = []
    texts: dict[str, str] = {}
    for name in expected:
        raw = (directory / name).read_bytes()
        try:
            texts[name] = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise SystemExit(f"{name} is not valid UTF-8: {exc}")
        records.append({"name": name, "bytes": len(raw), "sha256": _sha256(raw)})
    return records, texts


def read_package(package_dir: Path) -> tuple[list[dict], dict]:
    """The first message's files, verified. Returns (file records, {name: text})."""
    return _read_set(package_dir, MESSAGE1_FILES, "first message")


def read_part7(part7_dir: Path) -> tuple[list[dict], dict]:
    """The second message's files, verified the same way."""
    return _read_set(part7_dir, MESSAGE2_FILES, "second message (Part 7)")


def _attach(parts: list[str], texts: dict, names: list[str]) -> None:
    for name in names:
        parts.append(f"\n===== BEGIN FILE: {name} =====\n")
        parts.append(texts[name])
        parts.append(f"\n===== END FILE: {name} =====\n")


def build_payload(texts: dict[str, str]) -> str:
    parts = [DELIVERY_NOTE_1.format(n=len(MESSAGE1_ATTACHMENTS)), "\n",
             texts[INSTRUCTION_FILE], "\n"]
    _attach(parts, texts, MESSAGE1_ATTACHMENTS)
    return "".join(parts)


def build_part7_payload(texts: dict[str, str]) -> str:
    parts = [DELIVERY_NOTE_2.format(n=len(MESSAGE2_FILES))]
    _attach(parts, texts, MESSAGE2_FILES)
    return "".join(parts)


def _request(messages: list[dict], allow_data_collection: bool,
             max_tokens: int = MAX_OUTPUT_TOKENS) -> dict:
    return {
        "model": MODEL,
        "messages": messages,
        "max_tokens": max_tokens,
        "stream": True,
        "stream_options": {"include_usage": True},
        # OpenRouter cuts the middle out of a prompt too long for the model
        # when context compression is on. It is on by default only for
        # endpoints of 8,192 tokens or less, so not for this one; it is pinned
        # off anyway, so that a prompt that does not fit is refused rather than
        # quietly shortened (OpenRouter's context-compression page, read
        # 29 September 2026; the older name for this was `transforms`).
        # The web plugin is pinned off so that the auditor cannot search (NO
        # SEARCHING, the docstring).
        "plugins": [{"id": "context-compression", "enabled": False},
                    {"id": "web", "enabled": False}],
        # Ruled 30 September 2026: round 7's run 1 did not ask for reasoning
        # and got none (0 reasoning tokens in Poolside's own record). Whether
        # the endpoint acts on it is what the probe checks.
        "reasoning": dict(REASONING),
        "provider": {
            # "only" is the exclusive whitelist; allow_fallbacks is belt and
            # braces. If the pinned provider cannot serve the request the call
            # fails loudly instead of quietly becoming a different reviewer.
            "only": [PROVIDER_SLUG],
            "allow_fallbacks": False,
            "require_parameters": True,
            "data_collection": "allow" if allow_data_collection else "deny",
        },
    }


def build_request_body(payload: str, allow_data_collection: bool) -> dict:
    """The first request: the first message alone."""
    return _request([{"role": "user", "content": payload}], allow_data_collection)


def join_reasoning_details(pieces: list[dict]) -> list[dict]:
    """The blocks that a stream's pieces make up, in their order. A summary, like
    plain text, comes in many pieces: those that follow each other are one block,
    and a signature ends a block of text. Any other piece, a sealed block above
    all, is whole as it comes. This is what OpenRouter's own client does
    (github.com/OpenRouterTeam/ai-sdk-provider at 89cf032, src/chat/index.ts). By
    its comments, pieces sent back unjoined break the next request, and their
    `index` does not say which belong together."""
    text_of = {"reasoning.summary": "summary", "reasoning.text": "text"}
    blocks: list[dict] = []
    for piece in pieces:
        kind = piece.get("type")
        last = blocks[-1] if blocks else {}
        if kind in text_of and last.get("type") == kind and not last.get("signature"):
            field = text_of[kind]
            last[field] = (last.get(field) or "") + (piece.get(field) or "")
            for key in ("signature", "format"):
                if piece.get(key) and not last.get(key):
                    last[key] = piece[key]
        else:
            blocks.append(dict(piece))
    return blocks


def reply_message(answer: str, reasoning: str, blocks: list[dict]) -> dict:
    """An earlier reply as it goes back: its answer, and its reasoning in the form
    it came in -- the blocks when there are any, the text when only text came, and
    neither when nothing did."""
    message = {"role": "assistant", "content": answer}
    if blocks:
        message["reasoning_details"] = blocks
    elif reasoning:
        message["reasoning"] = reasoning
    return message


def build_part7_request_body(payload: str, reply: dict, part7_payload: str,
                             allow_data_collection: bool, max_tokens: int) -> dict:
    """The second request: the first message again, the first reply as
    reply_message() makes it, and the Part 7 material, with the cap
    check_part7_send found room for."""
    return _request(
        [{"role": "user", "content": payload}, reply,
         {"role": "user", "content": part7_payload}],
        allow_data_collection, max_tokens)


def build_probe_body(allow_data_collection: bool) -> dict:
    """The probe's first question, with the same model, pins and reasoning request
    as a real send, and a small output ceiling."""
    return _request([{"role": "user", "content": PROBE_PROMPT}], allow_data_collection,
                    PROBE_MAX_TOKENS)


def build_probe_second_body(first: dict, with_reasoning: bool,
                            allow_data_collection: bool) -> dict:
    """The probe's second question, after the first one's answer as it came, which
    goes back with its reasoning, as Part 7's request sends it, or without."""
    answer = first.get("answer") or ""
    reply = reply_message(answer, "", [])
    if with_reasoning:
        reply = reply_message(answer, first.get("reasoning") or "",
                              join_reasoning_details(first.get("reasoning_details") or []))
    return _request([{"role": "user", "content": PROBE_PROMPT}, reply,
                     {"role": "user", "content": PROBE_SECOND}],
                    allow_data_collection, PROBE_MAX_TOKENS)


# --- the token check ---------------------------------------------------------


def _token_spec(models):
    spec = (models or token_check.MODELS)[TOKEN_CHECK_MODEL]
    if MAX_OUTPUT_TOKENS > spec.max_output_tokens:
        raise SystemExit(
            f"MAX_OUTPUT_TOKENS ({MAX_OUTPUT_TOKENS:,}) is above {spec.name}'s maximum "
            f"output ({spec.max_output_tokens:,}); the reserve the check keeps would "
            "not bound the reply.")
    return spec


def check_first_send(tokenizer_dir, payload, part7_payload, models=None,
                     counter_factory=None) -> dict:
    """The whole conversation the first send starts, worst case: the first
    request, and the second with the first reply at its full cap and the least
    room its own reply is sent with. Raises SystemExit unless both fit; returns
    the counts for the record."""
    spec = _token_spec(models)
    factory = counter_factory or token_check.load_counter
    try:
        token_check.verify_tokenizer_dir(spec, tokenizer_dir)
        count = factory(spec, tokenizer_dir)
        texts = [payload, part7_payload]
        rendered = [count(spec.render(texts[:1])), count(spec.render(texts))]
        result = token_check.check_fit(rendered, MAX_OUTPUT_TOKENS,
                                       spec.context_tokens - COUNT_SLACK_TOKENS,
                                       PART7_MIN_OUTPUT_TOKENS)
        print(f"left alone     {COUNT_SLACK_TOKENS:>11,} tokens of {spec.context_tokens:,}")
        token_check.report(spec, ["first message", "second message"], texts,
                           [count(t) for t in texts], result, out=sys.stdout)
    except token_check.CheckError as exc:
        raise SystemExit(f"CHECK NOT MADE: {exc}\nNothing was sent.")
    if not result.fits:
        raise SystemExit("The conversation does not fit. Nothing was sent.")
    return {
        "model": spec.name,
        "hf_revision": spec.hf_revision,
        "context": spec.context_tokens,
        "left_alone": COUNT_SLACK_TOKENS,
        "reserve": MAX_OUTPUT_TOKENS,
        "part7_reserve": PART7_MIN_OUTPUT_TOKENS,
        "request1_prompt_tokens": result.turns[0].prompt_tokens,
        "request2_prompt_tokens_worst_case": result.turns[1].prompt_tokens,
        "worst_case_margin": result.margin,
    }


def check_part7_send(tokenizer_dir, payload, reply_reasoning, reply_answer,
                     part7_payload, sealed_tokens=None, models=None,
                     counter_factory=None) -> dict:
    """The second request, counted with the first reply as written. Counted both
    with its reasoning (what is sent) and without (for comparison with the
    provider's own count afterwards). Reasoning that came back as text is counted;
    `sealed_tokens` stands for reasoning that came back sealed, which cannot be.
    The reply gets the room that is left, up to MAX_OUTPUT_TOKENS; raises
    SystemExit when that is less than PART7_MIN_OUTPUT_TOKENS."""
    spec = _token_spec(models)
    factory = counter_factory or token_check.load_counter
    texts = [payload, part7_payload]
    try:
        token_check.verify_tokenizer_dir(spec, tokenizer_dir)
        count = factory(spec, tokenizer_dir)
        answer_only = count(spec.render(texts, replies=[("", reply_answer)]))
        if sealed_tokens is None:
            with_reasoning = count(spec.render(texts, replies=[(reply_reasoning,
                                                                reply_answer)]))
        else:
            with_reasoning = answer_only + sealed_tokens
    except token_check.CheckError as exc:
        raise SystemExit(f"CHECK NOT MADE: {exc}\nNothing was sent.")
    room = spec.context_tokens - COUNT_SLACK_TOKENS - with_reasoning
    cap = min(MAX_OUTPUT_TOKENS, room)
    print(f"model          {spec.name}  ({spec.hf_repo} @ {spec.hf_revision[:7]})")
    print(f"request 2      {with_reasoning:>11,} tokens with the first reply's reasoning "
          f"(sent{'' if sealed_tokens is None else ', sealed: the provider counted it'}); "
          f"{answer_only:,} with its answer only")
    print(f"left alone     {COUNT_SLACK_TOKENS:>11,} tokens of {spec.context_tokens:,}")
    if cap < PART7_MIN_OUTPUT_TOKENS:
        raise SystemExit(f"VERDICT        DOES NOT FIT -- {room:,} tokens are left for the "
                         f"reply, and it is not sent with fewer than "
                         f"{PART7_MIN_OUTPUT_TOKENS:,}. Nothing was sent.")
    print(f"VERDICT        FITS -- the reply may take {cap:,} tokens; {room - cap:,} to spare")
    return {
        "model": spec.name,
        "hf_revision": spec.hf_revision,
        "context": spec.context_tokens,
        "left_alone": COUNT_SLACK_TOKENS,
        "reserve": cap,
        "request2_prompt_tokens_with_reasoning": with_reasoning,
        "request2_prompt_tokens_answer_only": answer_only,
        "margin": room - cap,
    }


# --- the first reply, before Part 7 -------------------------------------------


def _git(repo_root: Path, *args) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo_root), *args], capture_output=True,
                          text=True, encoding="utf-8", errors="replace")


def _uncommitted(repo_root: Path, paths: list[Path]) -> list[str]:
    """Each path that git does not hold, committed and unchanged."""
    problems = []
    for path in paths:
        try:
            rel = path.resolve().relative_to(repo_root.resolve()).as_posix()
        except ValueError:
            problems.append(f"{path} is outside the repository")
            continue
        try:
            tracked = _git(repo_root, "ls-files", "--error-unmatch", "--", rel)
            status = _git(repo_root, "status", "--porcelain", "--", rel)
        except OSError as exc:
            problems.append(f"{rel}: git could not be run ({exc})")
            continue
        state = status.stdout.strip()
        if tracked.returncode != 0:
            problems.append(f"{rel} is not committed")
        elif state.startswith("A"):
            problems.append(f"{rel} is added but not committed")
        elif state:
            problems.append(f"{rel} has changed since it was committed")
    return problems


def verify_first_reply(run_dir: Path, repo_root: Path,
                       payload_sha256: str) -> tuple[str, str, list[dict], dict]:
    """Everything that must hold before Part 7 may be sent. Returns (reasoning,
    answer, reasoning blocks, turn-1 metadata); raises SystemExit, sending
    nothing, otherwise."""
    meta_path = run_dir / f"{TURN1}run_metadata.json"
    report_path = run_dir / f"{TURN1}report.md"
    reasoning_path = run_dir / f"{TURN1}reasoning.txt"
    details_path = run_dir / f"{TURN1}reasoning_details.jsonl"
    if not meta_path.is_file():
        raise SystemExit(f"no first reply recorded in {run_dir} ({meta_path.name} is "
                         "missing). Send the first message with --send.")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    problems = []
    if (meta.get("model"), meta.get("provider_pinned")) != (MODEL, PROVIDER_SLUG):
        problems.append(f"the first reply was requested from {meta.get('model')!r} via "
                        f"{meta.get('provider_pinned')!r}, not {MODEL!r} via "
                        f"{PROVIDER_SLUG!r}")
    if meta.get("finish_reason") != "stop":
        problems.append(
            f"the first reply did not finish normally (finish_reason="
            f"{meta.get('finish_reason')!r}), so Parts 1-6 may be cut off. The ruled "
            "answer is a rerun in a fresh session, not Part 7 on an incomplete report")
    for what, key, expected in (("provider", "provider_reported", PROVIDER_NAME),
                                ("checkpoint", "model_reported", MODEL)):
        if meta.get(key) != expected:
            problems.append(f"the {what} reported for the first reply was "
                            f"{meta.get(key) or 'unavailable'!r}, not {expected!r}")
    if not meta.get("report_chars"):
        problems.append("the first reply has no report content")
    if meta.get("payload_sha256") != payload_sha256:
        problems.append("the first message does not rebuild to the bytes it was sent "
                        "as: the package changed after the first send")
    texts = {}
    for path, key in ((report_path, "report_sha256"), (reasoning_path, "reasoning_sha256"),
                      (details_path, "reasoning_details_sha256")):
        if not path.is_file():
            problems.append(f"{path.name} is missing")
            continue
        raw = path.read_bytes()
        if _sha256(raw) != meta.get(key):
            problems.append(f"{path.name} is not the file the first send wrote "
                            "(its SHA-256 differs from the one recorded)")
        texts[path] = raw.decode("utf-8")
    problems += _uncommitted(repo_root, [report_path, reasoning_path, details_path, meta_path])
    if problems:
        raise SystemExit("Refusing to send Part 7. Nothing was sent.\n  "
                         + "\n  ".join(problems))
    blocks = join_reasoning_details(
        [json.loads(line) for line in texts[details_path].split("\n") if line])
    return texts[reasoning_path], texts[report_path], blocks, meta


def _holds_a_run(run_dir: Path) -> bool:
    """Whether a folder holds a reply on record: turn1_run_metadata.json, or a
    turn1_report.md that is not empty (a stream that broke off after the reply
    had started)."""
    report = run_dir / f"{TURN1}report.md"
    return ((run_dir / f"{TURN1}run_metadata.json").is_file()
            or (report.is_file() and report.stat().st_size > 0))


def recorded_runs(repo_root: Path) -> list[Path]:
    """Every run of this round on record, whatever its finish reason. A send
    that failed before any reply came back left no reply, and is not a run."""
    base = repo_root / "docs" / "audit_reports"
    if not base.is_dir():
        return []
    return sorted(d for d in base.glob(RUN_DIR_PREFIX + "*")
                  if d.is_dir() and _holds_a_run(d))


def check_another_run(repo_root: Path, payload_sha256: str) -> list[Path]:
    """Refuses, sending nothing, when the round has had its runs, or when the
    first message is not the bytes every earlier run sent. Returns the runs on
    record."""
    runs = recorded_runs(repo_root)
    if len(runs) >= MAX_RUNS:
        raise SystemExit(
            f"Round 9 has had its {MAX_RUNS} runs:"
            + "".join(f"\n  {d.name}" for d in runs)
            + "\nThe next step is not another run: if neither found two of the four "
            "held-back defects, it is the fallback, a scoped round by another lab "
            "(PHASE7_DECISIONS.md, \"Ruling, 17 October 2026 -- if Amazon fails the "
            "check twice ...\"). Nothing was sent.")
    problems = []
    for run in runs:
        meta_path = run / f"{TURN1}run_metadata.json"
        try:
            recorded = json.loads(meta_path.read_text(encoding="utf-8")).get("payload_sha256")
        except (OSError, ValueError):
            recorded = None
        if recorded is None:
            problems.append(f"{run.name}: no payload_sha256 on record to compare with")
        elif recorded != payload_sha256:
            problems.append(f"{run.name} sent {recorded}; this first message is "
                            f"{payload_sha256}")
    if problems:
        raise SystemExit("Refusing to send: every run sends the same first message.\n  "
                         + "\n  ".join(problems) + "\nNothing was sent.")
    return runs


def _find_waiting_run(repo_root: Path) -> Path:
    """The one run directory whose first reply has no Part 7 yet. Closed runs
    (CLOSED_RUNS) are never waiting."""
    base = repo_root / "docs" / "audit_reports"
    waiting = sorted(
        d for d in base.glob(RUN_DIR_PREFIX + "*")
        if d.name not in CLOSED_RUNS
        and (d / f"{TURN1}run_metadata.json").is_file()
        and not ((d / f"{TURN2}report.md").is_file()
                 and (d / f"{TURN2}report.md").stat().st_size > 0)
    ) if base.is_dir() else []
    if len(waiting) != 1:
        raise SystemExit(
            f"found {len(waiting)} run directories waiting for Part 7 under {base}"
            + ("".join(f"\n  {d}" for d in waiting))
            + "\nPass --out-dir to name the one to continue.")
    return waiting[0]


def _next_run_dir(repo_root: Path) -> Path:
    """The folder for the next run: round9_ergo-1.0_<date> for run 1,
    round9_ergo-1.0_run<N>_<date> for run N after it. Refused if it
    already holds a reply: a run on record is never written over. Not
    created here: main() creates it once the probe has passed."""
    number = len(recorded_runs(repo_root)) + 1
    stamp = _utc_now().strftime("%Y-%m-%d")
    name = f"{RUN_DIR_PREFIX}{stamp}" if number == 1 else f"{RUN_DIR_PREFIX}run{number}_{stamp}"
    run_dir = repo_root / "docs" / "audit_reports" / name
    if _holds_a_run(run_dir):
        raise SystemExit(f"{run_dir} already holds a reply. A run on record is never "
                         "written over. Nothing was sent.")
    return run_dir


# --- the network -----------------------------------------------------------------


def _fetch_generation(session, api_key: str, gen_id: str, sleep=time.sleep) -> dict | None:
    """The billing row for the call: provider actually used, native token counts,
    cost. One try after each wait in GENERATION_LOOKUP_WAITS."""
    for attempt, wait in enumerate(GENERATION_LOOKUP_WAITS, 1):
        sleep(wait)
        try:
            resp = session.get(
                GENERATION_URL,
                params={"id": gen_id},
                headers={"Authorization": f"Bearer {api_key}"},
                timeout=30,
            )
            if resp.status_code == 200:
                return resp.json()
        except Exception:  # noqa: BLE001 - metadata is best effort, the report is not
            pass
        print(f"  generation record not available yet (try {attempt} of "
              f"{len(GENERATION_LOOKUP_WAITS)})", flush=True)
    return None


def reasoning_tokens(usage) -> int | None:
    """The reasoning-token count a usage block reports, or None when it reports none."""
    details = (usage or {}).get("completion_tokens_details") or {}
    value = details.get("reasoning_tokens")
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def event_lines(resp):
    """A reply's lines as text, split where the connection ends them and nowhere
    else. Bytes split at line feeds and carriage returns alone, and JSON holds
    neither inside a text. Split as text, which iter_lines(decode_unicode=True)
    does, a line also ends at U+2028, U+2029 and U+0085, which JSON leaves as they
    are. A byte that is not UTF-8 becomes U+FFFD and stops nothing."""
    for line in resp.iter_lines():
        yield line.decode("utf-8", errors="replace")


def stream_events(lines, unread: list, each_line=None):
    """The events of a stream of server-sent lines, up to its [DONE]. A line that
    should hold one and cannot be read goes to `unread`. `each_line` is called at
    every line, the keep-alives (": OPENROUTER PROCESSING") among them."""
    for line in lines:
        if each_line is not None:
            each_line()
        if line.startswith("data:"):
            data = line[5:].strip()
            if data == "[DONE]":
                return
            try:
                event = json.loads(data)
            except json.JSONDecodeError:
                event = None
            if isinstance(event, dict):
                yield event
                continue
        elif not line or line.startswith((":", "event:", "id:", "retry:")):
            continue
        unread.append(line[:300])


def read_stream(lines) -> dict:
    """What a streamed reply carried, from its server-sent-event lines: the
    generation id, the finish reason, the usage block, the answer and the
    reasoning as text, the reasoning_details there were, with their kinds, and
    any error or line that could not be read. Used by the probe; send() keeps its
    own loop, which writes to disk as it reads."""
    got = {"generation_id": None, "finish_reason": None, "usage": None,
           "content": "", "reasoning": "", "reasoning_details": [],
           "reasoning_detail_types": [], "stream_errors": [], "unread_lines": []}
    for event in stream_events(lines, got["unread_lines"]):
        got["generation_id"] = event.get("id") or got["generation_id"]
        if event.get("usage"):
            got["usage"] = event["usage"]
        if event.get("error"):
            got["stream_errors"].append(event["error"])
        for choice in event.get("choices") or []:
            delta = choice.get("delta") or {}
            got["content"] += delta.get("content") or ""
            got["reasoning"] += delta.get("reasoning") or ""
            got["reasoning_details"] += delta.get("reasoning_details") or []
            got["reasoning_detail_types"] = sorted(
                {d.get("type") or "unnamed" for d in got["reasoning_details"]})
            if choice.get("finish_reason"):
                got["finish_reason"] = choice["finish_reason"]
    return got


def probe_reasoning(body: dict, api_key: str) -> dict:
    """Sends one request of the probe and reports what came back, for the record,
    with who served it by OpenRouter's own record. Decides nothing: run_probe()
    does."""
    import requests  # pinned at 2.32.5 in requirements.txt

    print(f"POST {API_URL}  probe  model={MODEL}  provider={body['provider']['only']}  "
          f"max_tokens={body['max_tokens']}  reasoning={body.get('reasoning')}", flush=True)
    resp = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json=body,
        stream=True,
        timeout=(30, 300),
    )
    resp.encoding = "utf-8"  # for resp.text, as in send(): the header names no charset
    if resp.status_code != 200:
        return {"http_status": resp.status_code, "error": resp.text[:2000],
                "reasoning_tokens": None}
    got = read_stream(event_lines(resp))
    gen_id = got["generation_id"]
    record = _fetch_generation(requests.Session(), api_key, gen_id) if gen_id else None
    row = (record or {}).get("data", record or {})
    return {
        "http_status": 200,
        "generation_id": gen_id,
        "provider_reported": row.get("provider_name"),
        "model_reported": row.get("model"),
        "finish_reason": got["finish_reason"],
        "usage": got["usage"],
        "answer": got["content"],
        "reasoning_chars": len(got["reasoning"]),
        "reasoning": got["reasoning"],
        "reasoning_details": got["reasoning_details"],
        "reasoning_detail_types": got["reasoning_detail_types"],
        "reasoning_tokens": reasoning_tokens(got["usage"]),
        "stream_errors": got["stream_errors"],
        "unread_lines": got["unread_lines"],
    }


def answer_problems(probe: dict) -> list[str]:
    """What is wrong with one answer of the probe, whatever it was asked. The
    provider's record must name the pinned provider and checkpoint, as it must for
    the reply itself: found out here it costs a cent, and there one of the round's
    two runs."""
    if probe.get("http_status") != 200:
        return [f"OpenRouter refused the probe: HTTP {probe.get('http_status')}, "
                f"{(probe.get('error') or 'no text')[:300]}"]
    problems = [f"the probe's answer carried an error: {json.dumps(error)[:300]}"
                for error in probe.get("stream_errors") or []]
    for what, key, expected in (("provider", "provider_reported", PROVIDER_NAME),
                                ("checkpoint", "model_reported", MODEL)):
        if probe.get(key) != expected:
            problems.append(f"the {what} that served the probe is "
                            f"{probe.get(key) or 'not on record'}, not {expected}")
    return problems


def probe_problems(probe: dict) -> list[str]:
    """What stands in the way of the audit after the probe's first answer; empty
    when nothing does."""
    problems = answer_problems(probe)
    if probe.get("http_status") == 200 and not (probe.get("reasoning_tokens") or 0) > 0:
        problems.insert(0, "the reasoning probe shows no reasoning. Every run is sent with "
                           "reasoning requested (ruling of 30 September 2026); why it did "
                           "not come back is to be found out first")
    return problems


def prompt_tokens(probe: dict) -> int | None:
    """The tokens that went in, by the provider's count, or None when it gave none."""
    value = (probe.get("usage") or {}).get("prompt_tokens")
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def run_probe(record: dict, api_key: str, probe_fn, allow_data_collection: bool) -> list[str]:
    """The whole probe (THE PROBE ON ITS OWN, the docstring). Puts what comes back
    into `record` as it comes, and returns what stands in the way of the audit:
    empty when nothing does. A request that has no use after the one before it is
    not made."""
    def ask(body):
        return {"request": body, **probe_fn(body, api_key)}

    record.update(ask(build_probe_body(allow_data_collection)))
    show_probe(record)
    problems = probe_problems(record)
    if problems:
        return problems
    counted = []
    for key, with_reasoning, what in (
            ("second_with_reasoning", True, "with the first answer's reasoning sent back"),
            ("second_without_reasoning", False, "without it, to compare")):
        record[key] = answer = ask(build_probe_second_body(record, with_reasoning,
                                                           allow_data_collection))
        problems = answer_problems(answer)
        if not problems and prompt_tokens(answer) is None:
            problems = ["the provider gave no count of what went in"]
        if problems:
            return [f"the second question, {what}: {problem}" for problem in problems]
        counted.append(prompt_tokens(answer))
    written, read_again = record["reasoning_tokens"], counted[0] - counted[1]
    record["reasoning_tokens_read_again"] = read_again
    print(f"sent back       {read_again} of its {written} reasoning tokens were read again: "
          f"{counted[0]} tokens went in with them, {counted[1]} without")
    # The block's own marks can move the count by a token or two.
    if read_again < written - max(3, written // 10):
        return [f"the first answer had {written} reasoning tokens, and {read_again} of them "
                "were read when it was sent back. Part 7 is sent with the first reply's "
                "reasoning (ruling of 29 September 2026); why it does not arrive is to be "
                "found out first"]
    return []


def show_probe(probe: dict) -> None:
    shown = probe.get("reasoning_tokens")
    print(f"reasoning probe {shown if shown is not None else 'none reported'} reasoning "
          f"tokens, {probe.get('reasoning_chars', 0):,} characters returned, kinds: "
          f"{', '.join(probe.get('reasoning_detail_types') or []) or 'none named'} "
          f"(HTTP {probe.get('http_status')})")
    print(f"served by       {probe.get('model_reported') or 'unavailable'}, "
          f"{probe.get('provider_reported') or 'unavailable'}")


def probe_alone(repo_root: Path, api_key: str, probe_fn, allow_data_collection: bool) -> int:
    """--probe: the probe, its record, and nothing after it. The record is written
    whatever happens on the way: a request that was answered is paid for."""
    record = {"written_utc": _utc_now().isoformat()}
    try:
        problems = run_probe(record, api_key, probe_fn, allow_data_collection)
    finally:
        path = repo_root / PROBE_RECORD
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    for problem in problems:
        print(f"\nWARNING: {problem}", file=sys.stderr)
    print(f"\nOnly the probe was sent, and nothing of the project. What came back is in "
          f"{PROBE_RECORD.as_posix()}, for Claude to read before the audit is sent.")
    return 1 if problems else 0


def send(body: dict, api_key: str, run_dir: Path, metadata: dict, prefix: str) -> int:
    import requests  # pinned at 2.32.5 in requirements.txt

    report_path = run_dir / f"{prefix}report.md"
    reasoning_path = run_dir / f"{prefix}reasoning.txt"
    details_path = run_dir / f"{prefix}reasoning_details.jsonl"

    session = requests.Session()
    started = _utc_now()
    print(f"POST {API_URL}  model={MODEL}  provider={body['provider']['only']}  "
          f"max_tokens={body['max_tokens']}  messages={len(body['messages'])}", flush=True)

    resp = session.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json=body,
        stream=True,
        timeout=(30, 900),
    )

    # OpenRouter's response carries no explicit charset, so `requests` would
    # otherwise fall back to Latin-1 (the old HTTP default) for resp.text --
    # silently mis-decoding every non-ASCII character. This is what corrupted
    # round 6's report.md, when the stream below was read the same way. Now
    # event_lines() decodes the stream, and this is for an error's text.
    resp.encoding = "utf-8"

    if resp.status_code != 200:
        detail = resp.text[:8000]
        (run_dir / f"{prefix}http_error.txt").write_text(
            f"HTTP {resp.status_code}\n\n{detail}\n", encoding="utf-8"
        )
        print(f"\nHTTP {resp.status_code}. Body saved to "
              f"{run_dir / (prefix + 'http_error.txt')}", file=sys.stderr)
        if resp.status_code == 404:
            print(
                "A 404 with no endpoints means the pinned provider cannot serve this\n"
                "request under the constraints set here -- most likely the data_collection\n"
                '"deny" policy, or max_tokens above that endpoint\'s ceiling, or with\n'
                "--send-part7 a sealed block of reasoning that this endpoint did not write.\n"
                "That is a decision to make deliberately, not a flag to flip. Do not switch\n"
                "to Auto Router.",
                file=sys.stderr,
            )
        return 2

    gen_id = None
    finish_reason = None
    usage = None
    content_chars = 0
    reasoning_chars = 0
    detail_types = set()
    errors = []
    unread = []
    last_report = time.time()

    def progress():
        nonlocal last_report
        if time.time() - last_report >= 30:
            elapsed = int((_utc_now() - started).total_seconds())
            print(f"  {elapsed:>5}s  reasoning {reasoning_chars:>9,} chars  "
                  f"report {content_chars:>9,} chars", flush=True)
            last_report = time.time()

    # A character that UTF-8 cannot hold is written as its escape, not raised on:
    # half of a paid reply would be lost with it.
    how = {"encoding": "utf-8", "errors": "backslashreplace", "newline": ""}
    with open(report_path, "w", **how) as report_f, \
         open(reasoning_path, "w", **how) as reasoning_f, \
         open(details_path, "w", **how) as details_f:
        try:
            for event in stream_events(event_lines(resp), unread, progress):
                gen_id = event.get("id") or gen_id
                if event.get("usage"):
                    usage = event["usage"]
                if event.get("error"):
                    errors.append(event["error"])
                for choice in event.get("choices") or []:
                    delta = choice.get("delta") or {}
                    text = delta.get("content")
                    if text:
                        report_f.write(text)
                        report_f.flush()
                        content_chars += len(text)
                    thought = delta.get("reasoning")
                    if thought:
                        reasoning_f.write(thought)
                        reasoning_f.flush()
                        reasoning_chars += len(thought)
                    for detail in delta.get("reasoning_details") or []:
                        # Every kind, a line each, as it came: they go back together.
                        detail_types.add(detail.get("type") or "unnamed")
                        details_f.write(json.dumps(detail) + "\n")
                        details_f.flush()
                    if choice.get("finish_reason"):
                        finish_reason = choice["finish_reason"]
        except requests.exceptions.RequestException as exc:
            errors.append(f"the connection broke: {exc}")

    finished = _utc_now()
    metadata.update(
        {
            "started_utc": started.isoformat(),
            "finished_utc": finished.isoformat(),
            "elapsed_seconds": round((finished - started).total_seconds(), 1),
            "generation_id": gen_id,
            "finish_reason": finish_reason,
            "usage": usage,
            "report_chars": content_chars,
            "reasoning_chars": reasoning_chars,
            "reasoning_detail_types": sorted(detail_types),
            # The bytes on disk, which --send-part7 checks before it sends
            # them back.
            "report_sha256": _sha256(report_path.read_bytes()),
            "reasoning_sha256": _sha256(reasoning_path.read_bytes()),
            "reasoning_details_sha256": _sha256(details_path.read_bytes()),
            "stream_errors": errors,
            "unread_lines": unread,
        }
    )

    generation = _fetch_generation(session, api_key, gen_id) if gen_id else None
    if generation:
        (run_dir / f"{prefix}generation.json").write_text(
            json.dumps(generation, indent=2), encoding="utf-8"
        )
        row = generation.get("data", generation)
        metadata["provider_reported"] = row.get("provider_name")
        metadata["model_reported"] = row.get("model")
        metadata["native_tokens_prompt"] = row.get("native_tokens_prompt")
        metadata["native_tokens_completion"] = row.get("native_tokens_completion")
        metadata["total_cost_usd"] = row.get("total_cost")

    if not content_chars and finish_reason not in ("stop", "length"):
        # Point 5 of the ruling of 30 September 2026: a send that fails before any
        # reply comes back is not a run. Under this name it does not count as one.
        broke_off = run_dir / f"{prefix}stream_error.json"
        broke_off.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
        print(f"\nThe reply broke off before any of the report came: finish_reason "
              f"{finish_reason!r}, {json.dumps(errors)[:600] if errors else 'no error named'}. "
              f"It is not a run, and what came is in {broke_off}", file=sys.stderr)
        return 2

    (run_dir / f"{prefix}run_metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf-8"
    )

    print()
    print(f"finish_reason        {finish_reason}")
    if usage:
        print(f"tokens in / out      {usage.get('prompt_tokens')} / "
              f"{usage.get('completion_tokens')}")
    provider_reported = metadata.get("provider_reported")
    model_reported = metadata.get("model_reported")
    print(f"provider reported    {provider_reported or 'unavailable'}")
    print(f"model reported       {model_reported or 'unavailable'}")
    counted = metadata.get("token_check") or {}
    checked = [f"{counted[k]:,}" for k in ("request1_prompt_tokens",
                                             "request2_prompt_tokens_with_reasoning",
                                             "request2_prompt_tokens_answer_only")
               if k in counted]
    print(f"prompt tokens        provider {metadata.get('native_tokens_prompt', 'unavailable')}"
          f"; token check {' / '.join(checked) or 'not made'}")
    print(f"cost                 {metadata.get('total_cost_usd', 'unavailable')}")
    print(f"report               {report_path}  ({content_chars:,} chars)")
    print(f"reasoning            {reasoning_path}  ({reasoning_chars:,} chars; "
          f"kinds: {', '.join(sorted(detail_types)) or 'none named'})")

    problems = []
    if finish_reason == "length":
        problems.append(
            "finish_reason=length -- the response hit the output ceiling and is "
            "TRUNCATED. This is the failure mode of 27 August. Do not treat the "
            "report as complete."
        )
    elif finish_reason != "stop":
        problems.append(f"finish_reason={finish_reason} -- the reply broke off, so the "
                        "report is not complete.")
    if errors:
        problems.append(f"an error came with the reply: {json.dumps(errors)[:600]}")
    if unread:
        problems.append(f"{len(unread)} line(s) of the reply could not be read, so a piece of "
                        f"the report may be missing. The first: {unread[0]!r}")
    for reported, expected in ((provider_reported, PROVIDER_NAME), (model_reported, MODEL)):
        if reported and reported != expected:
            problems.append(
                f"the response was served by {reported!r}, not "
                f"{expected!r}. The reviewer is not the one that was ruled."
            )
    if content_chars == 0:
        problems.append(
            "no report content was returned -- only reasoning, if anything. This is "
            "what happened on 2 September: 36,085 tokens of reasoning and no report."
        )
    if body.get("reasoning") and not (reasoning_tokens(usage) or reasoning_chars):
        problems.append(
            "reasoning was requested and the reply carries none (no reasoning tokens, "
            "no reasoning text). The probe had shown reasoning; this reply did not. "
            "It is still a run (ruling of 30 September): score it as it stands."
        )
    elif prefix == TURN1 and detail_types and not detail_types & {"reasoning.encrypted",
                                                                  "reasoning.text"}:
        problems.append(
            f"of the reply's reasoning only this came back: {', '.join(sorted(detail_types))}. "
            "Part 7 would go out without the reasoning itself, which the ruling of "
            "29 September has go back with the reply."
        )
    for problem in problems:
        print(f"\nWARNING: {problem}", file=sys.stderr)
    if prefix == TURN1 and not problems:
        print("\nNext: read the report, commit the turn1_* files, then run --send-part7.")
    return 1 if problems else 0


def main(argv: list[str] | None = None, repo_root: Path | None = None, models=None,
         counter_factory=None, send_fn=None, probe_fn=None, key_fn=None) -> int:
    repo_root = repo_root or Path(__file__).resolve().parents[2]
    round_dir = repo_root / "docs" / "audit_package" / ROUND
    send_fn = send_fn or send
    probe_fn = probe_fn or probe_reasoning

    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--package-dir", type=Path, default=round_dir / "MESSAGE1_PARTS1-6",
                        help="the first message's files")
    parser.add_argument("--part7-dir", type=Path, default=round_dir / "MESSAGE2_PART7",
                        help="the second message's files")
    parser.add_argument("--tokenizer-dir", type=Path, default=None,
                        help="the auditor's pinned tokenizer files (package_token_check.py); "
                             "required to send")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="with --send-part7 only: the run folder to continue (default: "
                             "the one run waiting for Part 7)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--probe", action="store_true",
                      help="send the reasoning probe alone, with nothing of the project in it")
    mode.add_argument("--send", action="store_true",
                      help="send the first message; without --probe, --send or --send-part7 "
                           "this is a dry run")
    mode.add_argument("--send-part7", action="store_true",
                      help="send the Part 7 material, once the first reply is committed")
    parser.add_argument("--force", action="store_true",
                        help="with --send-part7 only: overwrite an existing Part 7 reply")
    parser.add_argument("--allow-data-collection", action="store_true",
                        help="permit providers that may train on the prompt (default: deny)")
    args = parser.parse_args(argv)

    if MAX_OUTPUT_TOKENS <= LARGEST_PRIOR_RESPONSE:
        raise SystemExit("MAX_OUTPUT_TOKENS is not above the largest prior response.")

    if args.probe:
        return probe_alone(repo_root, (key_fn or ask_key)(), probe_fn,
                           args.allow_data_collection)

    records, texts = read_package(args.package_dir)
    part7_records, part7_texts = read_part7(args.part7_dir)
    payload = build_payload(texts)
    part7_payload = build_part7_payload(part7_texts)
    payload_sha256 = _sha256(payload.encode("utf-8"))

    for label, directory, recs, text in (
            ("first message", args.package_dir, records, payload),
            ("second message", args.part7_dir, part7_records, part7_payload)):
        print(f"{label:<15}{directory}")
        for record in recs:
            print(f"  {record['bytes']:>9,}  {record['sha256'][:16]}  {record['name']}")
        raw = text.encode("utf-8")
        print(f"  payload {len(raw):,} bytes, {len(text):,} chars, sha256 {_sha256(raw)}")
    print(f"model          {MODEL}")
    print(f"provider       {PROVIDER_SLUG} only, fallbacks off, context compression off, "
          f"web search off, data_collection {'allow' if args.allow_data_collection else 'deny'}")
    print(f"max output     {MAX_OUTPUT_TOKENS:,} tokens for the first reply; what is left for "
          f"the second, at least {PART7_MIN_OUTPUT_TOKENS:,} "
          f"(largest prior response {LARGEST_PRIOR_RESPONSE:,})")

    metadata = {
        "model": MODEL,
        "provider_pinned": PROVIDER_SLUG,
        "max_output_tokens": MAX_OUTPUT_TOKENS,
        "package_dir": str(args.package_dir),
        "files": records,
        "payload_sha256": payload_sha256,
        "payload_bytes": len(payload.encode("utf-8")),
        "data_collection": "allow" if args.allow_data_collection else "deny",
        "reasoning_requested": dict(REASONING),
    }

    if args.send_part7:
        if args.tokenizer_dir is None:
            raise SystemExit("--send-part7 needs --tokenizer-dir: the second request is "
                             "measured before it is sent. Nothing was sent.")
        run_dir = args.out_dir or _find_waiting_run(repo_root)
        if Path(run_dir).name in CLOSED_RUNS:
            raise SystemExit(f"Refusing to send Part 7: {CLOSED_RUNS[Path(run_dir).name]}. "
                             "Nothing was sent.")
        if not Path(run_dir).name.startswith(RUN_DIR_PREFIX):
            raise SystemExit(f"Refusing to send Part 7: {Path(run_dir).name} is not a "
                             f"{ROUND} run folder (they start {RUN_DIR_PREFIX}). "
                             "Nothing was sent.")
        report2 = run_dir / f"{TURN2}report.md"
        if report2.exists() and report2.stat().st_size > 0 and not args.force:
            raise SystemExit(f"{report2} already holds a response. Refusing to overwrite "
                             "a paid run. Nothing was sent.")
        reasoning1, answer1, blocks1, meta1 = verify_first_reply(run_dir, repo_root,
                                                                 payload_sha256)
        kinds1 = [block.get("type") for block in blocks1]
        # A sealed block is counted as what the provider counted, and at the first
        # reply's whole cap if it gave no count.
        sealed = ((reasoning_tokens(meta1.get("usage")) or MAX_OUTPUT_TOKENS)
                  if "reasoning.encrypted" in kinds1 else None)
        counted = check_part7_send(args.tokenizer_dir, payload, reasoning1, answer1,
                                   part7_payload, sealed, models, counter_factory)
        commit = _git(repo_root, "log", "-1", "--format=%H", "--",
                      (run_dir / f"{TURN1}report.md").resolve()
                      .relative_to(repo_root.resolve()).as_posix()).stdout.strip()
        metadata.update({
            "turn": 2,
            "max_output_tokens": counted["reserve"],
            "part7_dir": str(args.part7_dir),
            "part7_files": part7_records,
            "part7_payload_sha256": _sha256(part7_payload.encode("utf-8")),
            "turn1_report_sha256": meta1["report_sha256"],
            "turn1_reasoning_sha256": meta1["reasoning_sha256"],
            "turn1_reasoning_details_sha256": meta1["reasoning_details_sha256"],
            "turn1_committed_in": commit,
            "reasoning_carried": bool(blocks1 or reasoning1),
            "reasoning_carried_as": kinds1 or (["text"] if reasoning1 else []),
            "token_check": counted,
        })
        body = build_part7_request_body(payload, reply_message(answer1, reasoning1, blocks1),
                                        part7_payload, args.allow_data_collection,
                                        counted["reserve"])
        prefix = TURN2
    else:
        counted = None
        if args.tokenizer_dir is not None:
            counted = check_first_send(args.tokenizer_dir, payload, part7_payload,
                                       models, counter_factory)
            upper = ((counted["request1_prompt_tokens"]
                      + counted["request2_prompt_tokens_worst_case"]) * PRICE_IN
                     + 2 * MAX_OUTPUT_TOKENS * PRICE_OUT)
            print(f"cost, at most  ${upper:.2f} for both requests, both replies at "
                  f"{MAX_OUTPUT_TOKENS:,} (${PRICE_IN * 1e6:.2f} / "
                  f"${PRICE_OUT * 1e6:.2f} per million)")
        else:
            print("token check    not made: pass --tokenizer-dir. --send and "
                  "--send-part7 refuse without it.")
        runs = recorded_runs(repo_root)
        print(f"runs on record {len(runs)} of {MAX_RUNS}"
              + "".join(f"\n  {d.name}" + ("  (closed)" if d.name in CLOSED_RUNS else "")
                        for d in runs))
        if not args.send:
            print("\nDry run. Nothing was sent. Re-run with --send to send the first message.")
            return 0
        if args.out_dir is not None or args.force:
            raise SystemExit("--out-dir and --force are for --send-part7 only: --send writes "
                             "each run to a folder of its own and never over a run on "
                             "record. Nothing was sent.")
        if counted is None:
            raise SystemExit("--send needs --tokenizer-dir: the conversation is measured "
                             "before anything is sent. Nothing was sent.")
        check_another_run(repo_root, payload_sha256)
        metadata.update({"turn": 1, "token_check": counted})
        body = build_request_body(payload, args.allow_data_collection)
        prefix = TURN1

    if prefix == TURN1:
        run_dir = _next_run_dir(repo_root)
    api_key = (key_fn or ask_key)()
    if prefix == TURN1:
        metadata["reasoning_probe"] = {}
        problems = run_probe(metadata["reasoning_probe"], api_key, probe_fn,
                             args.allow_data_collection)
        if problems:
            raise SystemExit("Refusing to send. The audit was not sent; only the probe was.\n  "
                             + "\n  ".join(problems))
    run_dir.mkdir(parents=True, exist_ok=True)
    return send_fn(body, api_key, run_dir, metadata, prefix)


if __name__ == "__main__":
    sys.exit(main())
