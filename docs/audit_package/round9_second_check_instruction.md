# Second Outside Check Before Round 9 — Instructions for the Reviewer

**Read this document in full before opening any other file.**

This is a check of two documents, not an audit. A project is about to send a software engine to an
independent auditor. On 21 December 2026 a reviewer from outside read the documents the auditor will be
given, compared them with the engine's code, and found much that was incomplete or wrong. They were
corrected, and since then the engine has changed too. Nobody but Claude, Anthropic's model, which wrote
most of the engine and both documents, has compared the new text with the new code. You are asked to.

**In the first line of your reply, say which model you are,** the family, and the version if you know it.
The project recorded a model of your laboratory as the reviewer of December, and as the auditor of an
earlier version of this engine. That does not disqualify you. Do not rely on anything you recognise: the
repository is public, so if you find yourself recalling a file rather than reading it, say so.

---

## 1. What you have

**A. `docs/audit_package/item16_review_instruction_rev10.md`**, "rev 10": the instruction the auditor gets in
the first of two messages. Marks written ⟦SEND …⟧ wait for the day it is sent and are no defects; the words
held ready inside them may be checked.

**B. `docs/audit_package/part7_material_round9_PART7_ONLY.md`**, "the Part 7 document": what the auditor gets
in the second message, after its report is saved. It names four known defects left in the engine on
purpose, and how the report is scored on them. The auditor does not know of them while it writes.

Then the material to check them against:

- **`WHAT CHANGED`**, made by a script: every passage of A and B that is new or reworded since December's
  review, by its section and first words; the requirements that are not; and the decisions left out below. A
  passage whose cited line numbers alone moved counts as unchanged;
- **the entries of the decision record** (`docs/PHASE7_DECISIONS.md`) that the changed passages name by title,
  each whole, but for those that `WHAT CHANGED` lists as left out. Where a sentence rests on one of those,
  check it against the code and say that you did not have the decision. The entries refer to others, too;
- **five passages of the Constitution**, version 1.1, the standard the auditor grades against, as the
  auditor's own copy has them: Items 7 and 16, how a finding is recorded, the Version History's row on
  Item 7, and the release gate;
- **`docs/audit_package/phase7_parts_list.md`**, which the auditor gets as well. A and B lean on it. Check what
  they say of it, not the list itself;
- **the engine's source**, whole files. Not sent: the tests, the test runners and the script that copies the
  logs.

Every file is as git holds it at one commit. Comments in the source were written by the party whose text you
are checking. A comment is not evidence for a sentence; the code is.

---

## 2. What to check, in this order

**First, every changed passage of A and B that says what the engine does, does not do, prints, records or
refuses.** Read it against the code. Check each changed requirement, R1 to R32, twice: against the code,
and against each decision it cites. A requirement that states less than the decision, or more, or leaves out
a condition, is wrong even if every word in it is true. "Not ruled" in A marks behaviour that no decision asked
for; check that it is described rightly and is not in fact ruled by an entry you have.

These parts of the engine changed most since December, so a sentence here is likeliest to describe the
engine as it was: where the candles come from and how one is known to be closed (R2, R3); the liquidity floor,
now read from another pair (R15); the fee (R16); the structure regime, a gate no longer (R8, R10, R26);
the ACTIVITY number (R21); which failed reading refuses a trade and which is only recorded (R14, R26); and the
places that say an action is untested (R29).

**Second, the unchanged requirements,** R6 among them: does the code still do what each says? Their words held in
December, and the code under them has moved.

**Third, read A as the auditor would,** holding only the first message:

- Where is an instruction unclear, contradictory, or impossible to follow?
- Does any sentence push the auditor toward a verdict, in either direction?
- **Does anything in A hint at the four defects of B, or that such defects exist?** Quote it if so.
- Is anything in A untrue by omission, in a way the auditor could fairly object to once it reads B?

**Fourth, B:**

- Is each of H3, H6, H7 and H8 still in the source, and described rightly? Can any of them reach a decision?
- Is each of K1 to K13 true of the code, and does Section 3.2's claim hold, that none of them changes which
  trades are authorized, with the one exception it names?
- Does Section 2 claim more for its measure than the measure can show?

The "Found means" sentences are fixed and are not to be rewritten. If one is unclear, say what is unclear.

---

## 3. What is not asked

- **Do not audit the engine,** and give no verdict on a rule of the Constitution. A defect that you come upon
  while checking a sentence goes in Part 5 of your reply. Do not go looking for more.
- **Do not check line numbers.** A script has confirmed that each quotation stands on its line and that each title
  is a heading of the decision record. It cannot tell whether the line carries the sentence beside it. That
  is yours.
- **Do not check what needs git, the tests or the whole package:** commit counts, the list of changed files,
  what a cited test does, and how often a word or a model's name occurs. Leave them out unless something you
  have contradicts them.

---

## 4. What to hand back

Your reply, your reasoning included, can hold at most 64,000 tokens. Write in this order.

**Part 1 — The requirements.** One line for each of R1 to R32: *holds*, *does not hold* or *cannot tell*, with the
reason for the last two.

**Part 2 — Rev 10.** A numbered list of every sentence you would change, those behind Part 1 first. For each:
the sentence quoted, what is wrong, the code or decision that shows it (file, function and a quoted line), and
the wording you propose. Then your reading of it as the auditor.

**Part 3 — The Part 7 document.** H3, H6, H7, H8 and K1 to K13, one line each, then anything else in it.

**Part 4 — What you did not check,** and why. If you skimmed a file or a section, name it. Saying so costs you
nothing, and an unstated gap could cost the project an audit.

**Part 5 — Engine defects you came upon,** if any: file, function, what is wrong, and when it matters.

Mark each problem in Parts 1 to 3 as one of:

- **Must change** — sent as it stands, it would mislead the auditor or the project's owner;
- **Should change** — unclear or incomplete, unlikely to mislead;
- **Your preference** — style, or a choice you would have made otherwise.

**Do not be agreeable, and do not invent problems to look thorough.** "I compared this with the code and it holds"
is a useful answer. "It looks right" is not: say what you compared.
