# The Phase-7 Engineering Constitution — v1.1, draft for the outside review

*A draft, not in force. v1.0, `docs/Phase7_Engineering_Constitution_v1.0_RATIFIED.pdf`,
is unchanged and stays the Constitution until Viktor approves v1.1 after one review by
GPT-6 Astra (DECISIONS, "Ruling, 20 December 2026 — entry 23's outside reviewer is
GPT-6 Astra …"). Written on 21 December 2026 by Claude (Opus 5.5).*

*Where the ratified text is quoted, it comes from `pdftotext -layout` of the v1.0 PDF at
`0ea01e0`. Line breaks are joined, page headers are removed, and the superscript glossary
note numbers are dropped. Page numbers are the PDF's own. Rev 10 of the auditor's
instruction and the Part 7 document go to the same review.*

## What v1.1 changes

There are six changes. Two are amendments to Tier 1, already drafted and ruled on
20 December; this file copies their text word for word from DECISIONS. The other four are
repairs of stale text, ruled the same day; their wording is written here for the first
time. Each amendment states what it weakens, as the amendment rule requires.

### 1. Item 16, amended (C1) — page 17

Ruling: DECISIONS, "Ruling, 20 December 2026 — entry 23, C1 …".

Ratified:

> "New indicators, models, calculations, or layers must exist because they solve a
> demonstrated problem or provide measurable value — not merely because they can be
> added."
>
> Why it's non-negotiable: More code is not a better engine. Every layer added since the
> original build should be able to point to the specific problem it solved; if it can't,
> that's a finding for the audit, not a reason to feel bad about it.

v1.1:

> "Every indicator, model, calculation or layer, whether new or already in the engine,
> must exist because it solves a demonstrated problem or provides measurable value, not
> merely because it can be added. Each must be shown able to change a decision: in the
> engine's live records, or, for a condition the engine treats as rare by design and
> names as such, by a test. A part that cannot be shown to do so is an audit finding."
>
> Why it's non-negotiable: More code is not a better engine. Every part, from the
> original build or added since, should be able to point to the problem it solved and
> show that it can change an outcome. A part that never changes anything only looks like
> judgment.

What it weakens (from the ruling): this is on purpose. A part already in the engine can
no longer stay on reasoning alone. The ratified text reached only new parts and those
added since the original build.

### 2. Item 7, one sentence added (C2) — page 15

Ruling: DECISIONS, "Ruling, 20 December 2026 — entry 23, C2 …". The rule's ratified text
stays as it is and gains a third sentence:

> "The engine must distinguish between describing current market conditions and
> predicting future price behavior. Any predictive component must be empirically tested
> before it is presented as predictive. **A LONG or SHORT is a prediction that price
> reaches T1 before the stop. Until Goal B's pre-registered verdict supports it, every
> place an action is shown says that it is untested.**"

What it weakens (from the ruling): this is on purpose. Untested actions may be shown,
labelled as untested, until the verdict. That is today's practice, now stated. The
panel's line, entry 78, landed on 21 December 2026 as `8f28921`
(`core/panel_render.py`, `UNTESTED_TEXT`). Two other places still show an action without
it, the process log's line and the simulated order: K6 of the Part 7 document. Under the
new sentence both would be findings.

### 3. Repair 1: the starting gate's second check names Item 18 (C6) — page 23

Ruling: DECISIONS, "Ruling, 20 December 2026 — entry 23, C6 and C7 …", the first point.
Under "New — audit independence safeguards", the second safeguard lists the gate as three
Items. Page 21 ("New — the audit's starting gate") lists four, and Item 18's own text says
it is checked in the first gate.

Ratified:

> Second, the Minimum Viable Audit gate items (Items 2, 3, 6) get checked a second time
> by a reviewer who did not write the code under review — …

v1.1:

> Second, the Minimum Viable Audit gate items (Items 2, 3, 6 and 18) get checked a second
> time by a reviewer who did not write the code under review — …

What it weakens: nothing. Item 18 gains the second check that the other three gate items
already had.

### 4. Repair 2: ratification stated as history (C6) — pages 21 and 13

Ruling: the same entry, the second point ("the passage saying the document is not
ratified: reworded as history"). Two passages say that the document is not ratified
yet. It was ratified on 26 August 2026 (page 1). Repairing both is Claude's reading of
the ruling, which named the repair as "the passage"; it is his to reverse.

Page 21, the first paragraph of "Next Steps: The Audit Sequence". Ratified:

> This document isn't ratified yet. Once it is, here's what happens, in order — two
> items are already known well enough to flag now, and this revision adds three concrete
> process refinements the original draft left implicit.

v1.1:

> This document was ratified on 26 August 2026. What follows is the sequence that
> ratification started, in order, as it was written before ratification — two items were
> already known well enough to flag then, and the revisions before ratification added
> process refinements the original draft left implicit, each marked "New" below.

Page 13, "The Scope Freeze", its paragraph beginning "One point of precision". Ratified:

> The freeze does not start when the document is written — it starts when it is
> ratified, and that hasn't happened yet. That's why four credential invariants and a
> named independent auditor could be added in Revision 6 without violating anything:
> there was no freeze in force to violate. The moment Viktor writes "ratified," that door
> closes, and a change of that size would require the audit to run first and turn up a
> gap. Anything still wanted in this document is wanted now, not after.

v1.1:

> The freeze does not start when the document is written — it starts when it is
> ratified, which happened on 26 August 2026. That's why four credential invariants and
> a named independent auditor could be added in Revision 6, before ratification, without
> violating anything: there was no freeze in force to violate. Since ratification, a
> change of that size requires the audit to run first and turn up a gap.

What it weakens: nothing. The ratified text's last sentence ("Anything still wanted …
is wanted now, not after") was advice for the time before ratification, and v1.1 drops
it.

### 5. Repair 3: the Constitution names no auditor (C6) — pages 21 and 22

Ruling: the same entry, the third point ("the Constitution names no model, and points to
DECISIONS for who audits"). Two passages under "New — who performs the audit" name Grok.

Pages 21 and 22, ratified:

> Viktor has named the intended auditor: Grok, from xAI, once a version he judges capable
> of the task has released. That choice is stated here as the current plan, not as a
> fifth thing this document requires — the actual requirement is the one above, a model
> with no stake in this engine and no shared authorship, and if Grok isn't ready or isn't
> equal to the task when the time comes, the requirement stands and the specific choice
> is free to change without touching a rule.

v1.1:

> This document does not name the auditor. Viktor chooses it for each audit, and
> docs/PHASE7_DECISIONS.md records the choice and its reasons. The requirement is the one
> above, a model with no stake in this engine and no shared authorship; the choice can
> change without touching a rule.

Page 22, ratified:

> Viktor's answer to that risk is above: Grok, a genuinely different model family from
> Claude, built by a different company on different training data. That satisfies the
> exact concern this paragraph raises, and it's worth saying so plainly rather than
> leaving the concern hanging after the decision that resolves it. What it doesn't
> satisfy on its own is the earlier requirement — a model with no stake in the outcome
> and no shared authorship. Different lineage is necessary for judgment independence; it
> was never sufficient by itself for the whole thing Steps 3, 4, and 8 need.

v1.1:

> An auditor from a genuinely different model family from Claude, built by a different
> company on different training data, satisfies the exact concern this paragraph raises.
> What it doesn't satisfy on its own is the earlier requirement — a model with no stake
> in the outcome and no shared authorship. Different lineage is necessary for judgment
> independence; it was never sufficient by itself for the whole thing Steps 3, 4, and 8
> need.

What it weakens: one statement goes. The ratified text said that the auditor *chosen* was
from a different family; v1.1 says only what such an auditor would satisfy. Whether a
given choice meets that is now recorded in DECISIONS, not here. No rule changes.

### 6. Repair 4: Item 7's "why" no longer names a removed feature (C6) — pages 15 and 21

Ruling: the same entry, the fourth point ("removed, the feature having gone on
9 October"). The feature was the BTC-adjusted confidence. It was removed by Viktor's
ruling of 5 October, point 7 (DECISIONS, "Ruling, 5 October 2026 — round 8 triaged …"),
and the removal is recorded in comment N5 at `core/decision_contract.py:312`, which
Claude read at `0ea01e0`.

Page 15, Item 7, ratified:

> Why it's non-negotiable: This is the direct rule the BTC-Adjusted AERO Prediction
> feature currently sits in tension with — see the Next Steps section for how that gets
> resolved without ripping the feature out.

v1.1:

> Why it's non-negotiable: A trade suggestion reads as a forecast whether it is labelled
> one or not. Showing a forecast that has not been tested as if it were known claims
> knowledge the engine does not have.

The ruling says the sentence is removed. It does not say what replaces it, and every
other Item has a "why". The replacement is Claude's wording, his to reverse; the
alternative is to drop the line and leave Item 7 with no "why".

Page 21, "Already known — Prediction V1's epistemic status", describes the feature in the
present tense. v1.1 keeps the paragraph, because the "tension" paragraph on page 22
refers back to it, and adds one sentence at its end:

> The feature was removed on 9 October 2026, by Viktor's ruling of 5 October that Bitcoin
> is reference only; this paragraph records what was known before the first audit.

Treating this paragraph as part of repair 4 is Claude's reading, his to reverse. The
ruling names only Item 7's "why".

What it weakens: nothing in force. The feature no longer exists.

## Found and left as they are

These passages also name Grok, say "not ratified", or list the gate as Items 2, 3 and 6.
Each is an account of what an earlier revision did, which makes it part of the version
history. The ruling says the version history is not edited. Reading these passages as
part of it is Claude's reading, his to reverse.

- Page 1, "Status", "Scope" and "Origin": the account of Revisions 1 to 8, including
  "Revision 8 named Grok as the intended auditor".
- Page 4, "Improvements Made", change 2 (credited to Gemini): Revision 3's gate,
  "Items 2, 3, and 6".
- Page 8, "What changed in Revision 6": "this document is not ratified", said of the
  time of Revision 6.
- Page 9, Revision 8's change 1: "Grok Named as the Intended Independent Auditor".
- Page 12, "The development sequence, once this is ratified": a condition that has since
  been met, and still true as written.

## What changes at approval, not in this draft

- The status line on page 1 and every page header ("RATIFIED v1.0 (Rev. 8 content)")
  name v1.1.
- A dated row for v1.1 is added to Version History. Adding a row is how a new version is
  recorded (page 23, "What ratification means"); no existing row is edited.
- A v1.1 PDF is built alongside the v1.0 PDF, which stays as the record. How the v1.0 PDF
  was built was not checked: `docs/build/` holds `build_constitution_rev1.py`, which was
  not read.
- `docs/audit_package/Phase7_Constitution_v1.0_RATIFIED_AUDITCOPY.txt`, the copy in
  audit packages, gets a v1.1 counterpart for Amazon's package.

## Not checked — for the review, and then Viktor

- **The scope freeze.** C1 changes the substance of Item 16, and the C2 sentence adds to
  Item 7. "The Scope Freeze" (page 13) freezes "the count and substance of the rules"
  until the audit has run, and page 23 says what "the audit has run" means: every Tier 1
  invariant has a recorded finding. This session did not check whether that condition is
  met. The freeze that "Ruling, 5 October 2026 — round 8 triaged …" lifted was the code
  freeze of "Decision, 4 October 2026 — round 8's package …", not this one (Claude read
  its point 11).
- **Every other page.** The four repairs were found by text search for their own
  subjects. Nothing else in the 23 pages was re-read for staleness.
