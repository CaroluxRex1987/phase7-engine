# Outside Review Before Round 9 — Instructions for the Reviewer

**Read this document in full before opening any other file.**

This is a review, not an audit. A project is about to send a software engine to an
independent auditor. Before it does, one reviewer from outside reads the three texts the
auditor's work will rest on, looking for what is wrong in them. You are that reviewer. The
texts were written by Claude, Anthropic's model, which also wrote most of the engine.
Claude checking its own sentences is worth little; that is why you are asked.

**In the first line of your reply, say which model you are:** the family, and the version if
you know it. The project recorded a model of your laboratory as the auditor of an earlier
version of this engine (round 5, September 2026). A review does not need a reader who has
never seen the project, so that does not disqualify you. Do not rely on anything you
recognise: the engine's decision path was rebuilt in November 2026. The repository is
public; if you find yourself recalling a file rather than reading it, say so.

---

## 1. The three texts

**A. `docs/Phase7_Constitution_v1.1_draft.md`** — six changes to the project's written
standard, the Constitution: two amendments to Tier 1 rules (Items 16 and 7) and four
repairs of stale text. None is in force. The project owner, Viktor, approves or rejects them
after your review.

**B. `docs/audit_package/item16_review_instruction_rev10.md`** — the instruction the auditor
will be given ("rev 10"), with the first of two messages. Marks written ⟦SEND: …⟧ wait for
facts that do not exist until the audit is sent. They are not defects.

**C. `docs/audit_package/part7_material_round9_PART7_ONLY.md`** — the document the auditor
gets in the second message, after its report is saved ("the Part 7 document"). It names four
known defects left in the engine on purpose, and how the report is scored on them. The
auditor does not know of them while it writes the report.

After them come the material to check them against:

- **the Constitution v1.0 as ratified**, as extracted text (`…_RATIFIED_AUDITCOPY.txt`). It
  is the standard in force. Page numbers in text A are the ones in this file's page footers;
- **the entries of the project's decision record** (`docs/PHASE7_DECISIONS.md`) that this
  document and texts A, B and C name by title, each entry whole. Each says who made it.
  Entries refer to others you do not have. Three are here because they bear on what rev 10 must say: "Ruling, 17 October 2026 — round 8's
  fix verification accepted …" (its point 6), "Ruling, 20 December 2026 — entry 23, C5 …" and
  "Decision, 21 December 2026 — round 9's package …";
- **the engine's source**, every Python file its own code fingerprint covers, whole;
- **the test files that texts B and C cite**, whole. The rest of the test suite is not here.

Every file is as git holds it at one commit. Comments in the source were written by the party
whose texts you are checking: a comment is not evidence for a sentence, the code is.

---

## 2. What to check

### A. The six changes to the Constitution

For **each of the six**, answer:

1. Does the new wording do what the ruling it cites says it should, no more and no less?
2. Can a reader apply it? Name any word that two careful auditors would read differently, and
   any way to satisfy the words while missing their purpose.
3. Does it contradict or weaken any other passage of the Constitution? The draft states what
   each change weakens. Say what it leaves out.
4. **Accept**, **accept with this wording** (give the wording), or **reject**, with a reason.

And three questions about the draft as a whole:

- **The scope freeze.** The Constitution freezes the count and substance of its rules until
  "the audit has run" (pages 13, 23 and 24 say what that means). The draft leaves open
  whether the two amendments are allowed yet. For your answer: round 8's report of
  4 October 2026 gives a verdict on each of the 21 Tier 1 rules; Viktor later accepted that
  report narrowly, its findings to be acted on and its ratings not counted toward opening
  backtesting. You do not have that report. Is the condition met, on the Constitution's own
  words? If it is met only on one reading, name the reading.
- **What was missed.** Is there any other passage in the Constitution that is stale or
  contradicts these six changes, and that the draft does not list?
- **The passages left alone** ("Found and left as they are"): is each really version
  history?

### B. Rev 10, sentence by sentence, against the code

This is the largest part of the work. Read **every sentence in rev 10 that says what the
engine does, does not do, prints, records or refuses**, in Sections 1, 2, 4, 4a and 7, and
check it against the source. For the requirements **R1 to R32**, check each twice: against
the code, and against the decision entry it cites. A requirement that states less than the
ruling, or more, or leaves out a condition, is wrong even if every word in it is true.

Look in particular for:

- a sentence that is true of the engine before its redesign and not of this one;
- a gate, order, comparison (at least, above) or boundary stated wrongly;
- a citation that quotes a real line which does not carry the claim beside it;
- a behaviour the code has and an auditor would need to know, which no sentence states;
- the seven changes and the question about the stop in Section 4a: is each described
  correctly, and is the question fair, or does it lead the auditor to an answer?

Then read rev 10 **as the auditor would**, holding only the first message:

- Where is an instruction unclear, contradictory, or impossible to follow?
- Does any sentence push the auditor toward a verdict, in either direction?
- "Ruling, 20 December 2026 — entry 23, C3 and C4 …" requires two texts in rev 10: a defect
  no rule covers counts as a finding when Part 6 names its file and line, and every Tier 1
  finding says whether it can reach a live decision and by which path. Is each there, and
  does each say what the ruling says? The ruling also says that nothing in the first of them
  may hint at the held-back defects.
- **Does anything in rev 10 hint at the four defects of text C, or that such defects
  exist?** Quote it if so.
- Is anything in rev 10 untrue by omission, in a way the auditor could fairly object to once
  it reads text C?

### C. The Part 7 document

- **H3, H6, H7 and H8:** is each described correctly, and is each still in the source you
  have? Is any of them more serious than the document says: can it reach a decision?
- **Each "Found means" sentence:** could two scorers disagree on whether a report meets it?
  Give an example of a report sentence that would divide them. The sentences were ruled and
  committed before this review and are not to be rewritten so that they are easier or harder
  to meet; say what is unclear and leave the choice to Viktor. After the audit you, or a
  fresh session of the same model, will be asked to score the report against them.
- **K1 to K6 and Section 3.3:** is each true of the code?
- Does the document say anything that is false, or claim more for its measure than the
  measure can show?

---

## 3. What is not asked

- **Do not audit the engine.** Give no verdicts on the Constitution's rules. If you come upon
  a defect in the engine while checking a sentence, put it in Part 5 of your reply, and do
  not go looking for more.
- **Do not count lines.** A script (`docs/build/check_audit_instruction.py`) reads every
  `file:line` citation in B and C and confirms that the quoted text is on that line, and that
  every title is a heading in the decision record; it passed at the commit you are reading,
  or this message would not have been built. It cannot tell whether the line supports the
  sentence. That is yours.
- **Do not check what needs git or the whole package:** numbers of commits, lists of changed
  files, and how often a word or a model's name occurs in the bundles. Say nothing about
  them unless something you do have contradicts them.

---

## 4. What to hand back

Write in this order, and finish Parts 1 to 3 before spending words on Part 4 or 5. Your
reply, your reasoning included, can hold at most 128,000 tokens.

**Part 1 — The Constitution.** The six changes in order, each with your answer to the four
points in Section 2A, then the three questions about the draft.

**Part 2 — Rev 10.** First, one line for each of R1 to R32: *holds*, or *does not hold*, or
*cannot tell*, with a reason for the last two. Then a numbered list of every other sentence
you would change. For each: the sentence quoted, what is wrong, the code or ruling that shows
it (file, function and a quoted line), and the replacement you propose. Then your reading of
rev 10 as the auditor.

**Part 3 — The Part 7 document.** H3, H6, H7, H8, their "Found means" sentences, K1 to K6
and Section 3.3, then anything else.

**Part 4 — What you did not check**, and why. If you skimmed a file or a section, name it. A
statement here costs you nothing, and an unstated gap costs the project an audit.

**Part 5 — Engine defects you came upon**, if any: file, function, what is wrong, and when it
matters.

Mark each problem in Parts 1 to 3 as one of:

- **Must change** — sent as it stands, it would mislead the auditor or Viktor;
- **Should change** — unclear or incomplete, unlikely to mislead;
- **Your preference** — style, or a choice you would have made otherwise.

**Do not be agreeable, and do not invent problems to look thorough.** "I checked this
against the code and it holds" is a useful answer. "It looks right" is not: say what you
compared. Where you disagree with a ruling itself, say so once, apart from whether the text
follows the ruling.
