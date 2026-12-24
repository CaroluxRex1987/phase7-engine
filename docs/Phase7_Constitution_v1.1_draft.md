# The Phase-7 Engineering Constitution — v1.1, third draft, for a second outside look

***Ratified on 24 December 2026, and superseded by the document itself:**
`docs/Phase7_Engineering_Constitution_v1.1_RATIFIED.pdf`, its text in
`docs/Phase7_Constitution_v1.1_full_text.txt`. Below this paragraph is the draft as the reviewer was
sent it, at `8068bc8`. Where its wording and the PDF's differ, the PDF has the reviewer's
(DECISIONS, "Decision, 24 December 2026 — v1.1 is built …").*

*A draft, not in force. v1.0, `docs/Phase7_Engineering_Constitution_v1.0_RATIFIED.pdf`,
is unchanged and stays the Constitution until Viktor approves v1.1. The first draft (this file
at `d28ca18`) was reviewed by GPT-6 Astra on 21 December 2026:
`docs/audit_reports/round9-review_gpt-6-astra_2026-12-21/report.md`, its Part 1. The second
draft (at `928fb67`) answered that review. **This third draft corrects what the second had
wrong about the document itself** (DECISIONS, "Decision, 24 December 2026 — v1.1's third
draft …"): the freeze's lifting is on record in v1.0 and is not a reading to approve; v1.0 has
38 pages, of which the reviewer was sent 29 and the first two drafts name none after 24; and page 34
asks for an outside review of every changed text, which the new texts have not had. Written by
Claude (Opus 5.6). Viktor approved the wording of Items 16 and 7, sections 1 and 2 below, on
22 December 2026 (DECISIONS, "Ruling, 22 December 2026 — Items 16 and 7 of v1.1 …"), and those
two texts are unchanged here. On 24 December he ruled the order: this draft corrected, its new
texts to one outside look, and then his ruling on v1.1 as a whole (DECISIONS, "Ruling,
24 December 2026 — v1.1 is corrected first …").*

*Where the ratified text is quoted, it comes from `pdftotext -layout` of the v1.0 PDF, all 38
pages, filed as `docs/Phase7_Constitution_v1.0_full_text.txt`. Line breaks are joined, page
headers are removed, and the superscript glossary note numbers are dropped. Page numbers are
the PDF's own.*

## What v1.1 changes

Eight changes. Two are amendments to Tier 1. Viktor ruled their first texts on 20 December
(C1 and C2); the reviewer rejected both as drafted; the texts below are new, and he approved
them on 22 December. Four are the repairs of stale text he ruled on 20 December. The seventh is
four more stale passages the reviewer found. The eighth is the passages that still say the
scope is frozen, which Claude found on 24 December by reading all 38 pages. Each change states
what it weakens, as page 34 requires. The count of rules stays 44.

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

The first draft (C1) said that every part "must be shown able to change a decision". Taken
at its word, that made a finding of every part that is not meant to change one: the logs,
the hashes, the Bitcoin section. It also let a part pass on a test of a state the whole
engine cannot reach.

v1.1, approved 22 December 2026:

> "Every indicator, model, calculation or layer, whether new or already in the engine, must
> exist because it solves a demonstrated problem or provides measurable value, not merely
> because it can be added. What each part is for must be stated. A part meant to affect a
> decision must be shown able to change one: on the same inputs, which the whole engine can
> receive, the action, the entry, the stop or a target differs with the part and without
> it. That is shown on recorded runs, or, where no recorded run shows it, by a test, and
> the engine's documents say which. A part meant for something else, such as information,
> records or safety, must be shown to do that. A part that cannot be shown to do what it is
> for is an audit finding."
>
> Why it's non-negotiable: More code is not a better engine. Every part, from the original
> build or added since, should be able to point to the problem it solved and show that it
> does its job. A part that is supposed to judge and never changes anything only looks like
> judgment. Being able to change a decision does not show that the change is for the
> better; that is for Goal B and the paper-trading year to answer.

What it weakens: a part already in the engine can no longer stay on reasoning alone (from
the ruling, on purpose). Against C1's text: a part that is not meant to affect a decision no
longer has to change one, and "rare by design" is gone; a part no recorded run shows at work
needs a test, whatever the reason it is rare.

What it would find today: the AGGRESSIVE tier, which the engine cannot reach (entry 81).

### 2. Item 7, one sentence added (C2) — page 15

Ruling: DECISIONS, "Ruling, 20 December 2026 — entry 23, C2 …". The rule's two ratified
sentences stay as they are. The first draft added that every place an action is shown says
it is untested until Goal B's verdict "supports it". Three things were wrong with that. The
ratified sentence before it forbids what it allows, and it did not say that it is an
exception. After a test that fails, "untested" is no longer true. And Goal B's verdict
(POSITIVE, NEUTRAL, NEGATIVE or INCONCLUSIVE) compares risk and return with buy-and-hold;
the share of trades that reach T1 before the stop is reported beside it, not graded, so no
verdict "supports" the prediction as worded. The third is Claude's find, not the
reviewer's.

v1.1, approved 22 December 2026:

> "The engine must distinguish between describing current market conditions and
> predicting future price behavior. Any predictive component must be empirically tested
> before it is presented as predictive. **One exception: a LONG or SHORT, in any of its
> forms, is a prediction that price reaches T1 before the stop, and it may be shown before
> it has been tested if its test status is shown with it. Every panel, chart, message or
> file that gives a person an action or a side says that it is untested, or, once the
> backtest specified in docs/PHASE7_DECISIONS.md (Goal B) has a recorded result, gives that
> result, favourable or not, and names the version of the engine it tested. A version that
> can decide differently from the one tested is untested. A record kept as data, such as the
> decision log, needs no label.**"

What it weakens: untested actions may be shown, labelled, until there is a result (from the
ruling, on purpose; today's practice, now stated as the exception it is). The decision log
and its archive carry no label, as "Ruling, 21 December 2026 — entry 78 …" already reads it.

What it would find today: the panel has its line (entry 78, `8f28921`,
`core/panel_render.py`, `UNTESTED_TEXT`). The process log's line and the simulated order
give an action without one (K6 of the Part 7 document). The chart names no action (entry
78's search).

### 3. Repair 1: the starting gate's second check names Item 18 (C6) — page 23

Ruling: DECISIONS, "Ruling, 20 December 2026 — entry 23, C6 and C7 …", the first point.
Under "New — audit independence safeguards", the second safeguard lists the gate as three
Items. Page 21 ("New — the audit's starting gate") lists four. (The first draft said that
Item 18's own text says so too. It does not: Items 2, 3 and 6 carry such a line, Item 18
does not. Claude's error, found by the reviewer.) v1.0 itself records the contradiction and
what is owed: page 31, the DEFECT row, and page 32, the AUDITED row, which says the audit
settled it "in favour of the four-item gate" and that the correction "needs its own proposal
and its own row". This is the proposal.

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
the ruling, which named the repair as "the passage"; it is his to reverse. The texts write
dates as v1.0 does.

Page 21, the first paragraph of "Next Steps: The Audit Sequence". Ratified:

> This document isn't ratified yet. Once it is, here's what happens, in order — two
> items are already known well enough to flag now, and this revision adds three concrete
> process refinements the original draft left implicit.

v1.1:

> This document was ratified on August 26, 2026. The audit sequence below is in force. Two
> items were already known well enough to flag before ratification, and each says what has
> become of it; the process refinements the original draft left implicit are marked "New".

Page 13, "The Scope Freeze", its paragraph beginning "One point of precision". Ratified:

> The freeze does not start when the document is written — it starts when it is
> ratified, and that hasn't happened yet. That's why four credential invariants and a
> named independent auditor could be added in Revision 6 without violating anything:
> there was no freeze in force to violate. The moment Viktor writes "ratified," that door
> closes, and a change of that size would require the audit to run first and turn up a
> gap. Anything still wanted in this document is wanted now, not after.

v1.1:

> The freeze does not start when the document is written — it starts when it is
> ratified, which happened on August 26, 2026. That's why four credential invariants and
> a named independent auditor could be added in Revision 6, before ratification, without
> violating anything: there was no freeze in force to violate. From ratification until the
> freeze lifted, a change of that size required the audit to run first and turn up a gap.

The second draft's last sentence was in the present tense ("Since ratification, a change of
that size requires …"), which the freeze's lifting had made untrue (section 8).

What it weakens: nothing. The ratified text's last sentence ("Anything still wanted …
is wanted now, not after") was advice for the time before ratification, and v1.1 drops
it.

### 5. Repair 3: the Constitution names no auditor (C6) — pages 21 and 22

Ruling: the same entry, the third point ("the Constitution names no model, and points to
DECISIONS for who audits"). Two passages under "New — who performs the audit" name Grok.
v1.0 already records that the plan changed: page 30, the AUDITOR row of August 27, 2026, which
left the text naming Grok as it was.

Pages 21 and 22, ratified:

> Viktor has named the intended auditor: Grok, from xAI, once a version he judges capable
> of the task has released. That choice is stated here as the current plan, not as a
> fifth thing this document requires — the actual requirement is the one above, a model
> with no stake in this engine and no shared authorship, and if Grok isn't ready or isn't
> equal to the task when the time comes, the requirement stands and the specific choice
> is free to change without touching a rule.

v1.1:

> This document does not fix who the auditor is. Viktor chooses it for each audit, and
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

> An auditor from a genuinely different model family, built by a different company, answers
> the concern this paragraph raises about shared lineage. It does not prove independent
> judgment, since training data overlap between companies too, and it does not by itself
> meet the earlier requirement — a model with no stake in the outcome and no shared
> authorship. Different lineage is necessary for judgment independence; it was never
> sufficient by itself for the whole thing Steps 3, 4, and 8 need.

What it weakens: two statements go. The ratified text said that the auditor *chosen* was
from a different family, and that this "satisfies the exact concern"; v1.1 says what such an
auditor answers and what it does not prove. Whether a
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
present tense. v1.1 keeps the paragraph, because page 22 refers back to it, and puts this
before it:

> Closed: the feature described here was removed on October 9, 2026, by Viktor's ruling of
> October 5 that Bitcoin is reference only. What follows is what was known before the first
> audit, not a question about the current engine.

Treating this paragraph as part of repair 4 is Claude's reading, his to reverse. The
ruling names only Item 7's "why".

What it weakens: nothing in force. The feature no longer exists.

### 7. More stale passages, found by the reviewer — pages 12, 16, 21, 22 and 23

Not in Viktor's ruling of C6, which named four repairs; his to accept with the rest or to
strike. Each was read in the ratified text by Claude before it was taken. None changes what
a rule requires.

- **Layer 5** (page 21, and its mentions on pages 12, 16 and 22). Entry quality's
  multipliers are gone, so the open question about them is too. Before the paragraph on
  page 21: "Closed: the multipliers described here left the engine with the redesign of
  November 2026. Entry quality is now two distances with no multiplier." Page 12's "This
  document already uses that status once, on purpose: see Layer 5" becomes "This document
  used that status once before ratification, on purpose: see Layer 5". Item 11's "why" drops
  its last sentence, which sends the audit to Layer 5. On page 22 the paragraph on the
  "tension" gains at its start: "Both items are closed now; the reasoning below still holds
  for any item flagged before an audit."
- **Page 23, who audits.** "is also the party positioned to audit the engine against them"
  becomes "was, when this was written, also the party positioned to audit the engine against
  them". "Where Claude marks something Compliant" becomes "where anyone marks something
  Compliant".
- **Page 22, the audit package.** "all sixteen modules" becomes "every module of the
  engine".

A fifth, page 13's count of the amendment candidates, is in section 8 with the paragraph it
stands in.

What it weakens: nothing.

### 8. The freeze's own passages, which still say that it holds — pages 1, 13, 24, 33, 35 and 36

Not in Viktor's ruling of C6, and not found by the reviewer, who was sent pages 1 to 29; his to
accept with the rest or to strike. v1.0's Version History records that the freeze lifted on
August 27, 2026 (page 32, the AUDITED row: "no longer frozen"), and page 34 rests on it. Six
other pages were left saying that the scope is frozen.

**Page 1, "Scope".** Ratified:

> 21 Tier 1 invariants, 7 Tier 2 principles, 10 Tier 3 process items, 6 Tier 4 preferences — a
> 44-rule register, now frozen. Revision 6 was the first revision to change this count,
> permitted only because the scope freeze begins at ratification and ratification had not yet
> happened. Revisions 7 and 8 changed no rule. The document is now ratified: this register does
> not change again until the audit runs and finds a gap.

v1.1:

> 21 Tier 1 invariants, 7 Tier 2 principles, 10 Tier 3 process items, 6 Tier 4 preferences — a
> 44-rule register. Revision 6 was the first revision to change this count, permitted only
> because the scope freeze begins at ratification and ratification had not yet happened.
> Revisions 7 and 8 changed no rule. The freeze lifted on August 27, 2026. Version 1.1 changes
> the text of Items 7 and 16 and leaves the count as it was.

**Page 13, "The Scope Freeze".** This goes before its first paragraph:

> This freeze lifted on August 27, 2026, when every Tier 1 item had a recorded finding. What
> follows is the rule as it held until then, and why; changes since then go through Amendment
> control, after Version History.

Its last paragraph, ratified:

> When the freeze does lift, the Future Amendment Candidates appendix — currently six drafted
> principles, none adopted — becomes the starting pool for a genuine v1.1, reviewed the same
> lightweight way described under Version History: a short note on what changes and why, Claude
> proposes, Viktor decides, a new dated row.

v1.1, the rest of the paragraph unchanged:

> When the freeze lifted, the Future Amendment Candidates appendix — the candidates listed
> there, none adopted — became the starting pool for amendments, each made the way described
> under Version History and Amendment control: a short note on what changes, why, and what it
> weakens; Claude proposes, a party that is not Claude reviews any change to Tier 1 or Tier 2,
> Viktor decides, and it gets a new dated row.

**Page 24, "Future Amendment Candidates".** "None of these are part of this document's frozen
scope" becomes "None of these are part of this document's scope".

**Page 33, "How a future amendment would actually happen".** Ratified:

> Once the scope freeze eventually lifts — after the audit has run and shown something this
> document doesn't yet cover — a proposed v1.1 change should be written up the same lightweight
> way this revision was: a short note stating what changes, why, and what it deliberately leaves
> untouched, reviewed the same way this document is reviewed (Claude proposes, Viktor decides),
> then given its own dated row in this table. No heavier process than that is required — the
> point of the freeze is timing, not bureaucracy.

v1.1:

> The scope freeze lifted on August 27, 2026. A proposed change is written up the same
> lightweight way this revision was: a short note stating what changes, why, and what it
> deliberately leaves untouched, reviewed the same way this document is reviewed (Claude
> proposes, Viktor decides), then given its own dated row in this table. Amendment control,
> below, adds three requirements to that.

And the note under it, ratified:

> This is a revised first blueprint, not a final ruling. Wording, phrasing, and item placement
> remain open to revision on review — but the scope itself is still deliberately frozen: no more
> principles get added until the audit in Next Steps has actually run and shown something this
> document doesn't yet cover. The only thing never up for revision is that future changes get
> versioned, not silently made.

v1.1:

> This is a revised blueprint, not a final ruling. Rules, wording, and item placement can
> change, but only through Amendment control, below. The only thing never up for revision is that
> future changes get versioned, not silently made.

**Page 35, "The release gate"** (its heading is on page 34). Both rules there stay word for word.
The text under the first describes the engine of August as if it were today's. Ratified:

> Unresolved means no fix has landed and been re-audited. As of August 27, 2026 that is Item 3
> (Data Integrity), Item 11 (No Circular Reasoning) and Item 13 (Fail Safely) — the engine can
> currently present fabricated indicator values as measurements, count one signal four times as
> though it were four, and do both without saying so on the panel. Running it to look at is fine.
> Acting on it is not.

v1.1:

> Unresolved means no fix has landed and been re-audited. On August 27, 2026 that was Item 3
> (Data Integrity), Item 11 (No Circular Reasoning) and Item 13 (Fail Safely) — the engine could
> then present fabricated indicator values as measurements, count one signal four times as
> though it were four, and do both without saying so on the panel. Which findings stand
> unresolved now is recorded in docs/PHASE7_DECISIONS.md. While one does, running the engine to
> look at is fine. Acting on it is not.

Under the second, "Two of them are currently Non-compliant." becomes "Two of them were
Non-compliant on August 27, 2026."

**Page 36, glossary note 4.** Ratified:

> Scope frozen — A decision to stop adding new rules to this document until a specific future
> event happens — here, until the audit (see "Minimum Viable Audit" and the Next Steps section)
> has actually run. Wording can still be improved; the list of rules itself cannot grow until
> then. See "The Scope Freeze" in How This Document Works for the full explanation.

v1.1:

> Scope frozen — A decision to stop adding new rules to this document until a specific future
> event happens — here, until the audit (see "Minimum Viable Audit" and the Next Steps section)
> had actually run. That happened on August 27, 2026. Since then the rules and their wording can
> change, but only through Amendment control. See "The Scope Freeze" in How This Document Works
> for the full explanation.

What it weakens: the register is no longer described as frozen, which it has not been since
August 27, 2026; with that goes page 33's condition that an audit must first show a gap before a
principle is added, which v1.0 ended that day, not v1.1. "No heavier process than that is
required" goes, because page 34 requires more; that is stricter. The release gate's rule and its
definition of unresolved do not change.

## Found and left as they are

Most of these passages also name Grok, say "not ratified", or list the gate as Items 2, 3 and
6. Except for pages 12, 16, 20 and 35, each is an account of what an earlier revision did, which
makes it part of the version history. The ruling says the version history is not edited. Reading
these passages as part of it is Claude's reading, his to reverse.

- Page 1, "Origin" and "What changed in Revision 1": the account of Revisions 1 to 8,
  including "Revision 8 named Grok as the intended auditor". "Status" and "Scope" are not
  history, as the reviewer said: the status line changes at approval, and "Scope" is in
  section 8.
- Page 4, "Improvements Made", change 2 (credited to Gemini): Revision 1's gate,
  "Items 2, 3, and 6".
- Page 8, "What changed in Revision 6": "this document is not ratified", said of the
  time of Revision 6.
- Page 9, Revision 8's change 1: "Grok Named as the Intended Independent Auditor".
- Page 12, "The development sequence, once this is ratified": not history but a condition
  that has since been met, and still true as written.
- Pages 26 to 33, Version History's rows: not edited, by the ruling and by v1.0's own practice.
- Page 35, the gap in Item 20 (a crash reporter could carry a credential out through the
  process environment, a channel the rule does not name). v1.0 records it as waiting for a
  review by a party that is not Claude. Closing it would be a third amendment to Tier 1, which
  Viktor has not ruled; v1.1 leaves it waiting.
- Page 16, Item 14's pointer to the "configurable-risk-tolerance feature idea", and page
  20's "the engine currently focuses on one asset". The reviewer would change both. The
  first already says that it is an idea. The second is part of a Tier 4 rule's own text, and
  Goal B still tests one pair.

## What changes at approval, not in this draft

- The status line on page 1 and every page header ("RATIFIED v1.0 (Rev. 8 content)")
  name v1.1.
- Two dated rows are added to Version History: one for repair 1, which page 32 says needs "its
  own row", and one for the rest of v1.1. Each says what it weakens and which outside review it
  had, and quotes Viktor's words. Adding a row is how a new version is recorded (page 24, "What
  ratification means"); no existing row is edited.
- A v1.1 PDF is built alongside the v1.0 PDF, which stays as the record. v1.0's is built by
  `docs/build/build_constitution_rev1.py`: run on 24 December in the Linux sandbox, it gives a
  PDF whose extracted text equals the filed one's, byte for byte. v1.1 gets a script of its own,
  so that v1.0's can still be rebuilt.
- `docs/audit_package/Phase7_Constitution_v1.0_RATIFIED_AUDITCOPY.txt`, the copy in
  audit packages, gets a v1.1 counterpart for Amazon's package. It ends where v1.0's does,
  before the rows that record an audit's outcome (page 30 on), and so also lacks Amendment
  control, the release gate and the glossary. **Its header says so.** v1.0's says "Pages present
  29 of 29" and that nothing was omitted, which is true of the 29-page PDF it was made from and
  not of the Constitution.

## The scope freeze

**It lifted on August 27, 2026, and v1.0 says so.** Page 32, the AUDITED row: Kimi K3 recorded
a finding on each of the 21 Tier 1 items, ten Compliant, ten Non-compliant and one Unknown, in
two runs (`docs/audit_reports/round1_deepseek-v4-pro_kimi-k3_2026-08-27/`, Runs A and B; Claude
read on 24 December that each of the 21 has every field of page 23's schema). The first
amendments under the lifted freeze are of the same day (page 33, the AMENDED row). So approving
v1.1 is not approving a reading of the freeze.

The second draft argued the lifting from round 8's report instead. That was the weaker ground:
that table's words include "Partially compliant" and "Not verifiable", which page 23's schema
does not have. Claude's error. The reviewer, who had neither page 32 nor any of the reports, could
only answer with two reservations.

**What governs a change now is Amendment control, page 34.** A change to Tier 1 or Tier 2 is
reviewed by a party that is not Claude, "given the current text and the proposed change, asked
whether the change weakens anything"; it states what it weakens; and no change is exempt for
being wording only.

## What the outside look is for

GPT-6 Astra rejected the first texts of Items 16 and 7. The texts in sections 1 and 2 are
Claude's answer to that, and one of the three reasons for Item 7's is Claude's own. No party
outside has seen them, or the rewording in sections 3 to 7, or anything in section 8. The second
draft read the review of 21 December as covering the corrections it asked for. Page 34 does not
say that a rejected text may be replaced by one no reviewer has read, so Viktor ruled a second
look (24 December).

## Not checked

- **The rest of the document.** Claude read all 38 pages on 24 December for passages that are
  stale or contradict these changes. The reviewer of December read pages 1 to 29.
