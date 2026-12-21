# Independent Audit, Round 9 — Instructions for the Reviewer

> ⟦DRAFT — rev 10, piece 1 of 3 (the frame), 21 December 2026. Not sendable while any
> ⟦…⟧ mark remains in this file. ⟦BUILD: …⟧ marks a fact read from the package as built
> for the send; ⟦PIECE 2: …⟧ marks a requirement still to be cited by DECISIONS title and
> file:line (DECISIONS, "Ruling, 20 December 2026 — entry 23, C5 …", (b)). This block is
> removed by piece 3.⟧

**Read this document in full before opening any other file.**

You are being asked to audit a software project against a written standard. Everything
below exists to protect the value of your report, which comes from your independence and
from your willingness to say what you actually find.

---

## Revision history

| Rev | Date | Change |
|---|---|---|
| 1–9 | 30 August – 4 October 2026 | Issued for the first re-audit and rounds 2 to 8. Each was reissued after a round exposed a defect in the package or in this document. Revs 1–9 are preserved unedited in `docs/audit_package/` and are not part of your package. |
| 10 | ⟦BUILD: date of the send⟧ | Issued for round 9. **The engine you are auditing is not the one rounds 1 to 8 read**: its decision path was redesigned and rebuilt between 13 and 22 November 2026 (Section 4a). The package is built fresh from the current code. New in this revision: a defect no rule covers counts as a finding when you name its file and line (Sections 2 and 8); every Tier 1 finding says whether it can reach a live decision, and by which path (Section 6); the engine's requirements are cited, not paraphrased (Section 4a); your output is limited, and Section 6a says how to spend it. |

This document supersedes all earlier revisions and is self-contained.

---

## 1. What you are auditing

The **Phase-7 Structural Quant Engine** — a Python program that reads public price data
for one cryptocurrency pair on the 4-hour timeframe and prints a structured opinion: a
directional bias, the gates a trade must pass, an entry, a stop, three targets and a
recommended action (`LONG`, `SHORT` or a `NO-TRADE` with its reason).
⟦PIECE 2: cite the panel's sections and the action set, file:line.⟧

**The engine never places trades. It has no exchange credentials, no order-submission
code, and is not permitted to acquire any.** It prints an analysis. A human decides what,
if anything, to do with it.

So **do not file findings about execution.** Spread, slippage, latency, partial fills,
funding rates and order routing are out of scope: nothing in this codebase can touch
them. Two quantities that sound like execution are *inputs to the decision* and are in
scope like any other number the engine computes: a liquidity floor, which refuses a trade
on a candle whose traded value is below a fixed amount, and an exchange fee, which the
first target must clear. ⟦PIECE 2: cite both, by ruling title and file:line.⟧

---

## 2. What you are auditing it *against*

A ratified document — referred to below as **the Constitution** — containing **44 numbered
rules** in four tiers:

- **Tier 1 (Items 1–21)** — Invariants. Violations are defects.
- **Tier 2 (7 principles)** — Architecture. Violations are design debt.
- **Tier 3 (10 disciplines)** — Process.
- **Tier 4 (6 preferences)** — Style.

You will be given ⟦BUILD: the audit copy's file name — the version in force at the send,
v1.1 if the project owner has approved it, otherwise v1.0⟧. **Audit against that file and
no other.**

**It is text rather than PDF**, because a reviewer in an earlier round could see a PDF's
file name and none of its contents. The text was produced mechanically with
`pdftotext -layout`; the file's own header carries the source PDF's SHA-256, its page
count and the checks run before it was sent. Nothing was edited, reordered or summarised.
Layout extraction leaves artefacts — a footnote marker lands against the word it
annotates, so you will read "Determinism6" — and those are not the standard's. If anything
reads as damaged rather than merely awkward, say so.

**It is a deliberate truncation**, ⟦BUILD: pages kept⟧ of ⟦BUILD: pages in the PDF⟧. The
full document ends with a Version History whose later rows record the outcomes of earlier
audits: which items were Compliant, which Non-compliant, which Critical. That is an answer
key, and those pages were cut for that reason and no other. All 44 rules, the four tiers,
the finding schema, the severity rubric, the Minimum Viable Audit and the Next Steps
section are present and unedited. **If you find outcome language in the Constitution file —
a row recording verdicts, a count of Compliant and Non-compliant items, a list of Critical
findings — stop and say so.** An earlier attempt was correctly refused for exactly this,
when the full document was supplied by mistake. You
will not be penalised for refusing.

*This* document refers to earlier rounds openly, and that is not a leak: knowing that
findings existed, and how many, tells you nothing about which rules failed.

### What the code bundles say about earlier audits

The source and test bundles contain prior-audit language in quantity, and you should know
how much before you start. The counts below were produced by searching the package as
built for this round, not by recalling what was written into it:

- ⟦BUILD: the number of the 44 rules with a prior judgement attached in a comment or
  docstring, split into a stated verdict or severity and a defect attributed with no
  verdict, each rule named, as rev 9 counted them.⟧
- ⟦BUILD: the count-or-ordinal phrases for Critical findings.⟧
- ⟦BUILD: the AI parties named in the two bundles, with counts per bundle.⟧
- ⟦BUILD: prior-round file and folder names in `version_control_history.md`.⟧

**Why none of it was removed.** The comments are part of the artifact. Stripping them would
be the party under audit editing its own evidence before handing it over, and would hide
the kind of claim Item 8 exists to test — whether what this codebase says about itself is
true. A comment claiming a defect was fixed is a claim you can check against the code
beside it.

**What to do about it.** Grade all forty-four. On the rules with a prior judgement attached
you are not blind, so do the honest version: reach your own verdict from the code, and in
Part 6 say for each whether the comment moved you — **"I don't know" included, which is
worth more than a confident answer.** Grading those rules last costs nothing and keeps them
from colouring the rest.

**What must not reach you before you have graded, in any file, is an earlier audit's report
itself** — its verdict table, its findings, its severities as a set. If you find one, stop.

The Constitution flags some things itself, before any auditing — among them the "Minimum
Viable Audit", which names Items 2, 3, 6 and 18 as the highest-leverage subset. Treat what it
flags as open questions, not settled ones. ⟦BUILD: re-read the audit copy's own flagged
items and list any other still in it; v1.0's BTC-Adjusted Prediction passage goes in v1.1.⟧

### Grade the rules as written — and report what no rule covers

**Grade each rule against what the Constitution says.** Do not invent a 45th rule and then
fail the project against it: that is the most common way an audit like this goes wrong.

**But a defect is a defect whether or not a rule names it.** If you find one that no rule
covers, report it in Part 6 with its file and line and what is wrong. **A defect reported that way counts as a
finding, not an opinion.** (DECISIONS, "Ruling, 20 December 2026 — entry 23, C3 and C4 …",
point 1.) Keep it apart from your graded verdicts, and keep it apart from your opinions:
Part 6 has a place for each (Section 8).

---

## 3. A note on numbering

Two numbered sequences exist in this project, and they collide:

- **"Item N"** always means a rule in the Constitution. *Item 13 = Fail Safely.*
- **"Sequence item N"** means a step in a sixteen-step remediation roadmap, and appears in
  code comments. *Sequence item 13 = the step that removed position sizing.*

In your report, **write "Item N" only for Constitution rules.** For a remediation step,
write "sequence item N" in full.

---

## 4. What you will be given

This round reaches you in two messages. **The first** carries these files and nothing else:

1. This document.
2. ⟦BUILD: the Constitution's audit copy⟧ — Section 2. The PDF is deliberately not in the
   package: two files that both claim to be the standard is a defect Section 7.6 asks you
   to look for, and the package should not commit it.
3. `phase7_engine_source.md` — every module the engine runs, complete, plus the files that
   decide how it is built and pinned (`pytest.ini`, `requirements.txt`,
   `requirements-dev.txt`, `.gitattributes`, `.gitignore`).
4. `phase7_test_suite.md` — every test module and the runners, complete.
5. `MANIFEST.md` — file counts and a SHA-256 for every file in the two bundles.
6. `version_control_history.md` — the shape of the repository's history.
7. `execution_transcripts.md` — output the engine actually produced when run.

⟦BUILD: confirm this list against `build_audit_package.py`'s output for this round, and the
round name and build commit the manifest reads.⟧

**The second message** is sent only after your reply to the first — Parts 1 to 6 — has been
saved and committed to the project's repository; the tool that sends it refuses to until
then. It carries your first reply back to you, your reasoning included, and the material for
Part 7 (Section 12). Nothing in the first message depends on the second, and you do not need
to ask for it.

Items 3 to 7 are **generated by a script**, `docs/build/build_audit_package.py`, which walks
the repository and computes the manifest from the bytes it wrote. An early round's package
was assembled by hand and a false claim got into it as a result. Hash any file in a bundle
and compare it against `MANIFEST.md`; if they disagree, the package was altered after it was
built, and you should say so.

### The version-control history, and what it does not say

`version_control_history.md` carries hashes, dates, authorship and every file each commit
changed, with branches, tags and whether the working tree was clean. **Commit subject lines
and bodies are deliberately kept out of it**: a subject line can name a finding and its
outcome in a dozen words. The messages of the commits made since the package round 8 read
come in the second message, after Parts 1 to 6 are saved.

### The code's own comments and the tests' own docstrings

The source is heavily commented and the tests carry long docstrings. Both were written by
the party that made the fixes, and many of them describe defects earlier audits found and
how they were fixed. **None of it was stripped.** Treat every such comment as a **claim by
the party under audit**, never as a finding and never as a fact:

- A comment saying a defect was fixed is a claim. Verify it against the code beside it.
- A comment saying a value is safe, unreachable or deliberate is a claim. Check it.
- A comment naming an earlier audit's severity tells you what someone else concluded, not
  what is true now.
- A comment or docstring that turns out to be **wrong about the code it sits next to** is
  itself a finding, and a sharp one.

Grade the code. Where a comment and the code disagree, the code is what runs.

---

## 4a. What this round is

**A full audit of a largely rebuilt engine.** Rounds 1 to 8 read an engine whose direction
came from a weighted bias score and whose trades were chosen by a decision ladder. Between
13 and 22 November 2026 the decision path was redesigned and rebuilt in seven stages, and
merged on 22 November. Much of what earlier rounds graded is gone; much of what you will
read has had no independent review at all. ⟦PIECE 2: what the redesign replaced, by ruling
title and file:line — direction, the gates, the entry quality and tiers, what was removed.⟧

The last independent review the project could use read the package built from commit
`e186423` (30 September 2026): round 8, on 4 October, and its reviewer's verification of
one fix, accepted on 17 October. ⟦BUILD: the number of commits since `e186423`, and how many changed
engine code.⟧ None of them has had an independent review the project could use.

So you are asked for three things:

**One — is the engine correct against the Constitution, as it now stands?** Grade all 44
rules on the code in your package. That is the audit.

**Two — are the claimed fixes real?** The codebase asserts, in many places, that a specific
defect was closed in a specific way. Each is a testable claim about the code beside it. A fix
described but not made, made incompletely, or made in a way that introduced a new problem is
among the most valuable findings you can return.

**Three — what did no one find?** Earlier rounds read the code; between them they missed
defects that were later found only by running the program (Section 11).

If you find yourself agreeing with a comment because it is stated confidently rather than
because you checked it, that is the failure mode this section exists to name.

### What the engine is required to do

Where the project owner has ruled on what the engine must do and the code carries the
ruling, the requirement is listed below with the ruling's title in the project's decision
record and the code that carries it, by file and line in your package. **You are given the
requirements, not the reasons for them, and the ruling is cited rather than restated**, so
that what you check is the ruling and not this document's summary of it.

The list changes nothing about how you grade. It tells you which behaviour is intended
rather than accidental. **Say so wherever a requirement itself looks wrong** —
contradictory, unsafe, or at odds with the Constitution — and not only whether the code
meets it. A requirement is a claim by the party under audit about what it wants, and it can
be mistaken.

⟦PIECE 2: the requirements, each as: the requirement in one sentence; the ruling's title in
DECISIONS; file:line in the package. Read off the code at the build commit.⟧

### Files changed since the package round 8 read

⟦BUILD: the source and test files in the package that changed after `e186423`, marked new,
renamed or deleted; and what changed that the package does not carry.⟧

---

## 5. On your own independence — stated honestly

**Say which model you are, in the first line of your report** — the family, and the version
if you know it. This document does not name the model it is sent to, because a revision
that did named the wrong one. The project's ledger is worth exactly what your answer is
worth.

⟦BUILD: the files in the package that name a model the project's sending tools were set up
for, and which model each names. Say which model you are from your own knowledge, not from
those files.⟧

The project keeps a written ledger of which model families have seen which documents, on
the principle that a model which has read the standard is no longer independent when
grading against it. Independence is tracked by laboratory, not by checkpoint.

**The lab this round is addressed to has, as far as the ledger records, had no exposure to
any part of this project.** ⟦BUILD: the ledger's evidence and the date of its last
reconciliation; the model's knowledge cutoff, if published, and where it was read.⟧ You
were selected for that independence, **not for being the strongest model available.**
Grade accordingly: do not compensate by being either generous or harsh.

What you should know, because a ledger that records only the convenient facts is not a
ledger:

- **The repository is public on GitHub, and has been since August 2026.** Any model trained
  since may have this code in its weights; the ledger cannot track training data. **If you
  find yourself recognising this code, this Constitution or any document named here, rather
  than reading it, say so.** That will not invalidate your work; an undisclosed prior
  exposure would.
- **The clean list has been wrong twice**, both times believing a family independent when it
  was not, and both times it was a provider's billing export, not anyone's memory, that found
  it. Treat the list as a claim.
- **Rounds 1 to 8, and several attempts that ended without a report, came before you.**
  Their reviewers were from OpenAI, DeepSeek, Moonshot (Kimi), Zhipu (GLM), Meta, Poolside
  and Xiaomi; models from other labs have reviewed the Constitution or the code outside
  those rounds. None of their reports, findings or wording reaches you in either message.
  If you are one of those models, say so; it is not disqualifying, but a reader has to be
  able to see it.
- **Claude wrote the engine, its fixes, its tests and this document, and chose which lab
  audits it.** A test suite written by the author of the code is not independent evidence
  that the code is right; Section 7.3 says what to do about that. This document was checked
  sentence by sentence against the code by a reviewer from another lab before it was sent;
  that check, too, is a claim, not a guarantee.

**So check your own package before you grade anything.** Open the file named as the
Constitution and confirm it contains the Constitution. Hash a file or two against
`MANIFEST.md`. If the standard is absent, or a file's contents do not match its name, stop
and say so — that has protected this audit twice, and a report graded against the wrong
artifact would look entirely ordinary.

---

## 6. How to grade

For **each of the 44 rules**, return one of:

| Verdict | Meaning |
|---|---|
| **Compliant** | You found positive evidence the rule is met. |
| **Non-compliant** | You found specific evidence the rule is broken. |
| **Partially compliant** | Met in some code paths, broken in others. Name both. |
| **Not verifiable** | You could not determine this from what you were given — the Constitution's "Unknown". |

**"Not verifiable" is a real and respectable answer.** An audit that returns 44 confident
verdicts when six were guesses is less useful than one that returns 38 and says so, because
the reader cannot tell which six. Rules about process should be gradeable from the
version-control history; if that evidence is not enough, say Not verifiable and say what was
missing.

Every **Non-compliant** and **Partially compliant** verdict is recorded with the fields of
the Constitution's own finding schema (Next Steps, "how a finding gets recorded"):
Principle, Status, Severity, Evidence, Impact, Required action and Effort. For Evidence,
give the file path and enough quoted code to find it exactly — the bundles carry no line
numbers, so quote rather than count — and for Impact a concrete scenario: these inputs, this
state, this wrong output, not "this could be a problem".

**Severity follows the Constitution's rubric** (the same table, its Severity row), not a
summary of it here. Apply it as written.

**Every Tier 1 finding also states, as a field of its own, whether it can reach a live
decision: yes or no, and by which path** — the chain from the defect to the action, entry,
stop or targets the engine prints on a normal run, function by function. "No" needs its
reason too: what stops the defect from getting there. (DECISIONS, "Ruling, 20 December
2026 — entry 23, C3 and C4 …", point 2.) State it separately from the severity, even where
the one decides the other: the project checks the two against each other, and a finding
whose path is wrong is worth correcting even when its severity is right.

---

## 6a. Your output is limited — spend it on findings

Your reply to the first message can hold at most ⟦BUILD: the served model's completion cap,
read from the provider's endpoint at the send⟧ tokens, and the project does not know
whether your reasoning counts against that limit. A reply cut off before it ends counts as a
failed run. So:

- **Part 1 is one line per rule.** No reasons in the table.
- **Do not reproduce code at length.** Quote the line or two that locate a finding.
- **Write the Parts in order, and finish Part 5 before you spend words on Part 6's
  opinions.** If you see you are running short, end Part 6 with a line saying so, and what
  you would have added.
- A finding stated once, precisely, is worth more than the same finding argued three ways.

---

## 7. The six checks that matter most

This codebase's characteristic failure has never been broken logic. It is **code that
asserts things which are not true** — a panel line reporting a file nothing wrote, a fallback
substituting an invented indicator value, a "validation" score that restated the thing it
claimed to validate, an action label naming a direction its own risk levels contradicted.
Aim your attention there.

**7.1 — Does any number the engine prints come from a fallback rather than from the
market?** Trace every `except` block that assigns a value. A calculation that fails and then
substitutes a plausible constant produces output indistinguishable from a real reading. Some
fallbacks legitimately recompute the same quantity by another route; the question is whether
the fallback *measures* or *invents*. **Check that claim rather than accepting it:** a
fallback whose docstring said it recomputed the same quantity was found to smooth with a
different average than the library it replaced.

**Search the branches nothing can reach, first rather than last.** Four separate findings in
this project were the same shape: a fabricated constant on a path a healthy run never takes.
They survived repeated audits *because* they were unreachable. Unreachable is not the same
as safe: it is one edit elsewhere from becoming the live path. When you find an `except` or
an `else` that substitutes a value, ask what the engine would print if it fired.

**7.2 — Does the engine claim anything it does not do?** Read every string the program prints
or writes and ask whether the code behind it actually performs the action described. Check
that the files it names get written, and that a claim is conditional on the write having
succeeded rather than on the attempt.

**7.3 — Can a test in this suite pass without proving anything?** This is the check the
project most wants a second opinion on. An earlier auditor's judgement of the suite was that
"it tests that selected implementation details have not changed more strongly than it tests
whether the engine is correct." Look for:

- tests that iterate a collection and assert nothing when it is empty;
- tests that inject a failure at a point the code path never reaches;
- tests asserting only absence, which would also pass if the feature vanished;
- tests whose setup contradicts what they claim to test;
- tests that return instead of skipping, so an unmet precondition reports as a pass;
- tests whose fixture can no longer produce the condition the test was written for.

Report each one you find, whether or not it maps to a Constitution rule.

**7.4 — Is any input to a decision a restatement of another input?** Where two values feed
one decision, check whether they are independent measurements or the same measurement twice,
and whether a factor already inside a composite is applied a second time on top of it.

**7.5 — Does anything use future information?** Any operation that fills a gap from a
*later* row — a backward fill, a centred window, an interpolation that reaches forwards, an
indicator that peeks a bar ahead — lets the engine see something it could not have known.
Find every one, and for each say whether it can reach a decision or only a chart. The engine
makes one decision per run, on the most recent closed candle; whether a fill can reach it is
a question about window sizes and frame length — work it out rather than assuming either
answer.

**7.6 — Do two modules compute the same thing from different sources, without anything
comparing them?** Look for a quantity derived independently in more than one place — a
direction, a threshold, a state, a count — and ask what happens when the two disagree, and
what in the code would notice. **The same check applies to two sequences assumed to
correspond**: two price series once fetched separately were paired element by element after
both timestamp indexes had been discarded, correct only by accident. Wherever two collections
are zipped, indexed together or assumed to be the same length, ask what guarantees it and
what the code does when the guarantee fails. Ask of any invariant: **what input would break
this, and does any fixture in the suite produce that input?** If not, the invariant is
unproven however many tests appear to cover it.

---

## 8. What to hand back

**Part 1 — Verdict table.** All 44 rules, one line each: rule number, short name, verdict.

**Part 2 — Findings.** Every Non-compliant and Partially compliant verdict in full, per
Section 6, the Tier 1 findings with their reach field. Ordered by severity, most severe
first.

**Part 3 — Not verifiable.** Each one, with a sentence on what you would have needed.

**Part 4 — Test suite assessment.** Section 7.3's results, and your overall judgement: does
this suite test the engine, or does it test that the engine has not changed?

**Part 5 — Release gate.** The Constitution's release gate reads: "No output of this engine
may be relied on for a real trading decision while any Tier 1 finding rated Critical stands
unresolved." ⟦BUILD: its page in the PDF, and whether that page is in the audit copy; if it
is not, say so here.⟧ State whether the gate is met, on your findings alone.

**Part 6 — Outside the Constitution.** Three labelled sections, kept apart:

- **6a — Defects no rule covers.** Each with its file and line, what is wrong, and the
  scenario in which it matters. **These count as findings** (Section 2).
- **6b — Notes on your own reading.** For each rule with a prior judgement attached
  (Section 2), whether the comment moved you; claimed fixes you could not confirm; and any
  place where you noticed yourself relying on a comment rather than on the code.
- **6c — Your opinions.** Anything you think matters that is not a defect: a rule you think
  should exist, a design you would do differently, a disagreement with the Constitution
  itself. Labelled as opinion.

Part 7 comes afterwards, in the second message (Section 12). **Parts 1–6 are the report.**
If you stop there, the round has succeeded.

---

## 9. Two instructions about tone

**Do not be agreeable.** You are not being asked to confirm that the work is good. A report
that finds nothing will be read as an audit that failed, not as code that passed. Earlier
audits of this project returned seventeen non-compliances; fifteen findings with five rated
Critical; three more Criticals in round 5, with seven more defects from its follow-up
checks; three findings in round 6; and ten in round 8, two of them later rated Critical by
the project. Others were found only by running the program. Since round 8's package the
engine's decision path has been redesigned and rebuilt (Section 4a), by the same party that
wrote everything before it. It is implausible that this much new code introduced no defects
of its own. **The counts are given; the content is not, and you should not ask for it.**

**Do not manufacture findings to seem rigorous either.** If a rule is genuinely met, say
Compliant and move on. The failure in both directions is the same: a verdict delivered for
the sake of the report rather than because the evidence supports it.

If you disagree with the Constitution itself, say so in Part 6c. It is a written standard,
not scripture, and it has been amended before.

---

## 10. If something is missing or contradictory

Say so rather than working around it.

- **A file you need is absent.** The manifest lists everything that shipped. If a module is
  imported and not present, that is a packaging error or a defect in the code; say which you
  think it is.
- **The Constitution contradicts itself.** Report it as an observation and grade against the
  reading you find more defensible, saying which you chose and why.
- **A rule does not apply to software of this kind.** Say so. Do not stretch a rule to produce
  a verdict.

---

## 11. You cannot run this code, and that has already cost one audit

You are receiving source, not a runnable environment. One Critical in this project was
invisible to reading: it appeared only when two data sources pointed in opposite directions,
a state that arises regularly in live markets and that no fixture produced. Four review
passes and a full independent audit read the code and missed it; it surfaced on the first run
against live data.

`execution_transcripts.md` contains output the engine actually produced, captured verbatim.
**Treat it as you treat comments: as claims by the party under audit.** It was produced and
selected by the party being graded, and a transcript proves what happened on one run.

**You may request specific runs.** If a verdict would be easier with the program's actual
behaviour under some condition — an input shape, a forced failure, a degraded state — say so
precisely, in a marked section at the end of your report: the condition, and what output
would distinguish the possible answers. Those runs will be executed verbatim and the raw
output returned to you.

---

## 12. Part 7 — in the second message, after Parts 1–6 are saved

**Write Parts 1 to 6 in your reply to the first message, and end that reply there.** It is
saved and committed as it stands, and is not changed afterwards.

The second message then brings your first reply, with your reasoning, so that you continue
from your own work; the commit messages of every commit made after `e186423` up to the
commit this package was built from, which name earlier findings with their severities; and a
document the project wrote for the Part 7 pass, which the second message describes.

You may then produce **Part 7 — Plan versus execution**: places where the stated intent and
the shipped code differ, any claim in those messages or that document your own reading does
not support, and anything in them that changes a view you formed in Parts 1–6 — said as a
change, not written back into the earlier parts.

**The value of Parts 1–6 is that they were formed without that material.** Once you have read
it, you cannot un-read it, and there is no second chance to be independent.
