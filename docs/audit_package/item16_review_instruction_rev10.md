# Independent Audit, Round 9 — Instructions for the Reviewer

> ⟦DRAFT — rev 10. Not sendable while any ⟦…⟧ mark remains in this file;
> `build_audit_package.py` refuses to build the round while one does. Each ⟦SEND …⟧ mark
> holds its words ready, as they were true on 25 December 2026, and says what is read or
> counted again before the brackets come off. What the rest of this document says of the
> package was read from a draft built that day. This block is removed with the last mark.⟧

**Read this document in full before opening any other file.**

You are being asked to audit a software project against a written standard. Everything
below exists to protect the value of your report, which comes from your independence and
from your willingness to say what you actually find.

---

## Revision history

| Rev | Date | Change |
|---|---|---|
| 1–9 | 30 August – 4 October 2026 | Issued for the first re-audit and rounds 2 to 8. Each was reissued after a round exposed a defect in the package or in this document. Revs 1–9 are preserved unedited in `docs/audit_package/` and are not part of your package. |
| 10 | ⟦SEND: date of the send⟧ | Issued for round 9. **The engine you are auditing is not the one rounds 1 to 8 read**: its decision path was redesigned and rebuilt between 13 and 22 November 2026 (Section 4a). The package is built fresh from the current code. The Constitution is version 1.1, and you are given all of it but five marked passages (Section 2). New in this revision: a defect no rule covers counts as a finding when you name its file and line (Sections 2 and 8); every Tier 1 finding says whether it can reach a live decision, and by which path (Section 6); each of the engine's requirements names its ruling and quotes the code that carries it (Section 4a); your output is limited, and Section 6a says how to spend it. |

This document supersedes all earlier revisions and is self-contained.

---

## 1. What you are auditing

The **Phase-7 Structural Quant Engine** — a Python program that reads public price data for
a cryptocurrency pair against USDT and decides on its 4-hour candles. One run of the engine
is for one pair; the command line can name several, and `main.py:192`
(`failed = [symbol for symbol in pairs if not run_pair(symbol)]`) runs them one after
another. It prints a structured opinion: a directional bias, the gates a trade must pass,
an entry, a stop, three targets and a recommended action. The panel is built by
`core/panel_render.py:169` (`def render_panel(decision):`). Its sections, in order: the
market readings, from `core/panel_render.py:1118` (`f"BIAS       :`) to
`core/panel_render.py:1159` (`f"MACRO NOTE : {macro_note}`); the price, the band, the gates
and the plan, from `core/panel_render.py:1161` (`f"{live_price_line}"`) to
`core/panel_render.py:1176` (`f"{plan_lines}`); entry quality, `core/panel_render.py:1178`
(`f"{_entry_quality_lines(entry, entry_score)}"`); the decision and its UNTESTED line,
`core/panel_render.py:1190` (`f"DECISION      :`) and `core/panel_render.py:1192`
(`f"UNTESTED      :`); the reasoning, `core/panel_render.py:1194`
(`f"Decision Reasoning:`); the Exit Watch, `core/panel_render.py:1197`
(`f"Exit Watch (advisory only`); and Bitcoin's section, `core/panel_render.py:1207`
(`f"{btc_section}"`).

The code can write sixteen actions. Seven name a side or none: `LONG` and `SHORT`
(`models/decision_model.py:663`, `return side`), `AGGRESSIVE LONG` and `AGGRESSIVE SHORT`
(`models/decision_model.py:653`, `return f"AGGRESSIVE {side}"`), `CONSERVATIVE LONG` and
`CONSERVATIVE SHORT` (`models/decision_model.py:640`, `return f"CONSERVATIVE {side}"`),
and `WAIT` (`models/decision_model.py:1009`, `return "WAIT"`, among others). Nine are a
`NO-TRADE` with its reason in brackets: `RISK NOT ASSESSED`
(`models/decision_model.py:926`, `return "NO-TRADE (RISK NOT ASSESSED)"`),
`RISK TOO HIGH` (`models/decision_model.py:932`, `return "NO-TRADE (RISK TOO HIGH)"`),
`SIGNAL UNCONFIRMED`, `MACRO AGAINST` and `THIN MARKET` (`models/entry_model.py:515–517`,
`SIGNAL_UNCONFIRMED = "NO-TRADE (SIGNAL UNCONFIRMED)"`), `TARGET TOO CLOSE` and
`HVN IN THE WAY` (`models/decision_model.py:397–398`,
`TARGET_TOO_CLOSE = "NO-TRADE (TARGET TOO CLOSE)"`), `PLAN CONTRADICTS ACTION`
(`models/decision_model.py:737`, `return "NO-TRADE (PLAN CONTRADICTS ACTION)"`) and
`DEGRADED INPUT` (`models/decision_model.py:801`,
`final_action = "NO-TRADE (DEGRADED INPUT)"`). Section 4a lists the gate behind each.

**As the engine stands, no run of it can end in four of the sixteen.** The two `AGGRESSIVE`
ones are R20's subject. `RISK NOT ASSESSED` cannot come out, because the router turns a
result with no risk verdict away before the decision model sees it
(`models/signal_router.py:81`, `if read_risk_verdict(raw_output.get("risk")) is None:`).
`PLAN CONTRADICTS ACTION` cannot, because the plan and the action take their side from one
direction (`core/engine_core.py:1020`, `side = plan_side(raw_bias)`). The last two are kept
as guards. This is the project's reading of its own code; check it.

**The engine never places trades.** It reads OKX's public market data with no credentials
(`data/data_fetcher.py:374`,
`response = requests.get(f"{self.base_url}{OKX_CANDLES}", params=params,`), contains no
code that submits an order, and may not be given a credential that can trade or move funds
(Items 18 and 19). It prints an analysis. A human decides what, if anything, to do with it.

So **do not file findings about execution on an exchange.** Spread, slippage, latency,
partial fills, funding rates and order routing are out of scope: this codebase implements
none of them. **Everything it does compute, print or write is in scope, whatever it is
about.** Two quantities that sound like execution are *inputs to the decision*: a liquidity
floor, which refuses a trade on a candle whose traded value is below a fixed amount, and an
exchange fee, which the first target must clear. Both are requirements, R15 and R16 in
Section 4a, with the rulings and the code that carry them.

---

## 2. What you are auditing it *against*

A ratified document — referred to below as **the Constitution** — containing **44 rules**
in four tiers. It numbers only Tier 1's. The others stand by name in one table a tier, and
where a number is given to one, here or in the code's comments, it is its place in that
table:

- **Tier 1 (Items 1–21)** — Invariants. Violations are defects.
- **Tier 2 (7 principles)** — Architecture. Violations are design debt.
- **Tier 3 (10 disciplines)** — Process.
- **Tier 4 (6 preferences)** — Style.

You will be given `Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.txt`: version 1.1, ratified
on 24 December 2026. **Audit against that file and no other.**

**It is text rather than PDF**, because a reviewer in an earlier round could see a PDF's
file name and none of its contents. The text was produced mechanically with
`pdftotext -layout`; the file's own header carries the source PDF's SHA-256, its page
count and what was left out. Beyond that, nothing was edited, reordered or summarised.
Layout extraction leaves artefacts — a footnote marker lands against the word it
annotates, so you will read "Determinism6" — and those are not the standard's. If anything
reads as damaged rather than merely awkward, say so.

**It is the whole document, less five passages.** One row of the Version History and the text
around the release gate say how an earlier audit came out: which items were Compliant, which
Non-compliant, which Critical. That is an answer key, and those words were taken out for that
reason and no other. Where each stood, a note in square brackets says so: "Passage N of 5
left out of this copy". Everything else is there and unedited: the 44 rules, the four tiers,
Next Steps with its finding schema, severity rubric and Minimum Viable Audit, the Version
History, Amendment control, the release gate and the glossary. Its Version History names
models that reviewed the document or audited the engine; that is not an outcome. **If you
find outcome language in the Constitution file — a count of Compliant and Non-compliant
items, a rule named as failed, a list of Critical findings — stop and say so.** An earlier
attempt was correctly refused for exactly this, when the full document was supplied by
mistake. You will not be penalised for refusing.

**Item 7 leans on a document you do not have**, the project's specification of its backtest,
which it calls Goal B. The Version History's row "v1.1, Item 7" gives what the rule needs
from it: when a trade is entered, what counts as a win and as a loss, and what is reported.
That backtest has not been built, so there is no result, and none applies to this engine.

*This* document refers to earlier rounds openly. How many findings they made does not say
which rules failed, but the next subsection does: it lists the rules an earlier judgement
is attached to in the code you will read, with some of the verdicts. On those you are not
blind.

### What the code bundles say about earlier audits

The source and test bundles contain prior-audit language in quantity, and you should know
how much before you start. The counts below were produced by searching the package as
built for this round, not by recalling what was written into it:

- **Twenty-one of the forty-four rules have a prior judgement attached to them in a comment
  or docstring.**
  - *A stated verdict or severity — fourteen rules.* Items 3, 6 and 11 are described as
    Critical, Item 6 as raised to it from Major; Item 13 as one of an audit's Criticals and,
    with Item 8, as Minor in a later finding; Items 2 and 10 as Minor; Item 14 as graded
    Compliant by one reviewer and found broken by another; Item 16 as having gone
    Non-compliant, and in the finding that names Item 2; Item 18 as kept Compliant; the
    Tier 2 principle *Explicit configuration* as Moderate; Tier 3 items 3 and 4 as
    Non-compliant; and Tier 4 item 2 as rated Compliant, with the reasoning quoted.
  - *A defect attributed to the rule with no verdict stated — seven rules.* Item 5; Items 4
    and 12, together the subject of a dispute described as dissolved by repair; and four
    rules cited by their place in the Constitution's tables: "T2-1", *Separation of
    responsibilities*; "T2-3", *Explicit interfaces/contracts*; "Tier 2, item 6",
    *Controlled dependencies*; and "T3-5", *Fixed evaluation datasets*.
- **Five distinct count-or-ordinal phrases for Critical findings** appear: "five Criticals",
  "the four Criticals", "the first Critical", "the third Critical" and "the last Critical".
- **Eight AI parties are named in the two bundles.** Six are prior reviewers: Luna Pro
  (twice, in the tests), GLM (12 times in the source bundle, 12 in the tests), Kimi (18 and
  13), GPT-6 Astra (4 and 11), Muse Spark (12 and 10) and MiMo (twice, in the tests). Grok is
  named once, in the source, as the session in which a folder was found moving the code's
  fingerprint. Claude (30 and 41) is named as the party that proposed and made the fixes. Treat every one as a claim by the party under audit about what someone
  else said or did.
- **`version_control_history.md` counts the documents and records each commit touched and does
  not name them** (Section 4). Many are named for an earlier round's reviewer and date: a
  folder for each round's report, the reviews of the Constitution, a reviewer's saved
  reasoning. None of those files reaches you in either message. The file's list of tags still
  gives the dates of earlier sends.

These counts can be wrong: every earlier revision's were, when the next one searched again. A
judgement you find that is not listed here is worth a line in Part 6b.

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
flags as open questions, not settled ones. It also
carries two items marked "Already known", in its Next Steps section, and says before each
that the question is retired. One describes a BTC-adjusted prediction, removed from the
engine on 9 October 2026. The other calls the entry score's multipliers Unknown for circular
reasoning (Item 11); those multipliers are gone too (Section 4a, "Entry quality and the
tiers"). Retiring a question answers nothing about what replaced it: test that.

### Grade the rules as written — and report what no rule covers

**Grade each rule against what the Constitution says.** Do not invent a 45th rule and then
fail the project against it: that is the most common way an audit like this goes wrong.

**But a defect is a defect whether or not a rule names it.** If you find one that no rule
covers, report it in Part 6 with its file, the line, and what is wrong. Your bundles carry
no line numbers, so name the line by quoting it. **A defect reported that way counts as a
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
2. `Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.txt` — Section 2. The PDF is deliberately not in the
   package: two files that both claim to be the standard is a defect Section 7.6 asks you
   to look for, and the package should not commit it.
3. `phase7_engine_source.md` — every module the engine runs, complete, plus the files that
   decide how it is built and pinned (`pytest.ini`, `requirements.txt`,
   `requirements-dev.txt`, `.gitattributes`, `.gitignore`).
4. `phase7_test_suite.md` — the test modules and the runners, each complete. Eighteen modules
   are left out, and named in the bundle's header and in the manifest. What they test is not in
   your package either: the project's own scripts under `docs/build/`, those that measure, read
   the runs, build, check, land and send, and its two git hooks under `githooks/`, which can stop
   a commit or a push. Three of the eighteen, `tests/test_package_token_check.py`,
   `tests/test_send_audit_round.py` and `tests/test_send_round8_fix_verification.py`, also
   describe earlier rounds' sends and results.
5. `MANIFEST.md` — file counts, and the first sixteen hex digits of a SHA-256 for every file in
   the two bundles.
6. `version_control_history.md` — the shape of the repository's history.
7. `execution_transcripts.md` — output the engine actually produced when run.
8. `phase7_parts_list.md` — what each part of the engine is for and what shows that it does it,
   which Item 16 asks the project to say. It is written by hand, and it is a claim like any other:
   check it against the code and the tests, and report a part it leaves out or a comparison that
   does not show what the list says.

The manifest reads `Round: round9`, and gives the commit the package was built from as its
repository HEAD. This document is part of that commit, so it cannot give the hash itself.

**The second message** is sent only after your reply to the first — Parts 1 to 6 — has been
saved and committed to the project's repository; the tool that sends it refuses to until
then. It carries your first reply back to you, with your reasoning as far as the provider
returned it, and the material for Part 7 (Section 12). Nothing in the first message depends on
the second, and you do not need to ask for it.

Items 3 to 7 are **generated by a script**, `docs/build/build_audit_package.py`, which
walks the repository and computes the manifest from the text it wrote. An early round's
package was assembled by hand and a false claim got into it as a result. The manifest
hashes each file's text as UTF-8 with LF line ends, without the fence and the line breaks
the bundle puts around it. Hash any file in a bundle and compare; if the two disagree, say
so, with what you hashed. A mismatch shows that they differ, not how that came about.

### The version-control history, and what it does not say

`version_control_history.md` carries hashes, dates, authorship and the files each commit
changed, with branches, tags and whether the working tree was clean. The code, the tests and
the files that build, pin, guard or schedule the engine are named one by one. Documents,
records, backups and the scripts under `docs/` are counted in one line for each commit, to
keep the package within what the served model can hold. **Commit subject lines
and bodies are deliberately kept out of it**: a subject line can name a finding and its
outcome in a dozen words. The messages of the commits that changed the engine, from the
redesign's first of 14 November 2026 on, come in the second message, after Parts 1 to 6 are
saved.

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
read has had no independent review at all. What was replaced, by the rulings that replaced
it (the requirements below cite the code that now stands):

- **Direction.** A weighted sum of six factors gave the bias. Direction is now EMA50's
  slope and the order of the two EMAs ("Ruling, 7 November 2026 — the redesign's direction
  is EMA50's slope and the EMAs' order …"; R6): `core/engine_core.py:1001`
  (`measured_direction = direction_from_emas(`) and `core/engine_core.py:1017`
  (`raw_bias = measured_direction`). The record of what stood there is at
  `models/bias_engine.py:4` (`# THE WEIGHTED SUM -- REMOVED`).
- **The gates.** A ladder that read trend health is replaced by a fixed order of gates
  ("Ruling, 25 October 2026 — the engine's indicators: one direction source, gates for
  weights …"; "Ruling, 12 November 2026 — the
  redesign's design is approved as a whole, as drafted in version 13"; R8). The two volume
  gates and the trigger are new ("Ruling, 31 October 2026 — volume enters the redesign as
  two gates …"; R15 and R18). One gate that the redesign had kept, the structure regime's, was
  taken out on 28 December 2026 (R10).
- **Entry quality and the tiers.** Entry quality was a sum of five parts under three
  multipliers, and the tiers read trend health; entry quality is now two distances with no
  multiplier ("Ruling, 7 November 2026 — the redesign's entry quality has no structure
  multiplier"; R19). It sets the tiers' lines ("Ruling, 11 November 2026 — the redesign's
  tier lines are 70 and 50 …"), and the close's place against the band and the risk regime
  decide `AGGRESSIVE` above the upper one (R20).
- **Removed.** Trend health, the confidence score and the expected-value line, the
  validation score, the Exit Watch's exhaustion and reversal flags, and the weighted sum
  ("Decision, 15 November 2026 — stage 5 of the redesign's build: the removals …";
  "Ruling, 9 November 2026 — the redesign's exit watch drops its exhaustion and reversal
  flags"). Their records stand where each was: `models/decision_model.py:1043`
  (`# CONFIDENCE, TRADE QUALITY AND EV -- REMOVED`) and `models/exit_model.py:156` (`# THE REDESIGN'S STAGE 5, 15 November 2026: the EXHAUSTION
  flag stood`). The module that computed trend health is now
  `indicators/trend_readings.py` ("Decision, 21 November 2026 — stage 7 of the redesign's
  build …").

The last full audit read the package built from commit `e186423` (30 September 2026): round
8, on 4 October. The project does not rely on its ratings. On 17 October the same reviewer
checked the fixes made after it, and the project accepted that report on one answer alone,
the stop's. ⟦SEND, counted again at the build commit by
`check_audit_instruction.py`: Since `e186423` the project has made 194 commits, and 50 of them
changed the engine's code.⟧ **No one has audited the engine since it was rebuilt.** In
December a reviewer from another lab read much of its source to check this document against
it, not to grade the engine (Section 5).

So you are asked for three things:

**One — is the engine correct against the Constitution, as it now stands?** Grade all 44
rules on the code in your package. That is the audit.

**Two — are the claimed fixes real?** The codebase asserts, in many places, that a specific
defect was closed in a specific way. Each is a testable claim about the code beside it. A fix
described but not made, made incompletely, or made in a way that introduced a new problem is
among the most valuable findings you can return.

**Three — what did no one find?** Earlier rounds read the code; between them they missed
defects that were later found only by running the program (Section 11).

**And one question of its own: the stop.** R23 says that the stop's distance comes from ATR
and the volatility state and from nothing else. An earlier version of the engine let more
than that move it, and the change was checked once, by one reviewer. Direction still has
two proper uses here: it picks the side of the close the plan is drawn on, and a NEUTRAL
one keeps the plan off the panel (R7). So trace five things apart, naming every input to
each: the stop's distance, the side it is placed on, the check of it, its record and its
display. **Does how strong the direction is, or conviction, or any reading of the trend
change the distance or the risk verdict, beyond that choice of side?** Answer yes or no in
Part 2, with the lines that show it, even if you find nothing wrong.

**Under question two, seven changes made after round 8 are named here.** Each was made to
fix something. The reviewer who checked them on 17 October was asked whether each fixed it;
whether it broke something else was asked of all the changes at once, and the answer did
not name these seven. Check each for a defect of its own:

- the risk regime no longer reads the trend: `models/risk_model.py:599`
  (`def classify_risk_regime(self, volatility_state: str, stop_distance_pct: float) -> str:`);
- a frame with no readable time axis is rejected: `data/validation.py:424`
  (`if not isinstance(df.index, pd.DatetimeIndex) and "timestamp" not in df.columns:`);
- the panel's band distance says what it is measured from: `core/panel_render.py:727`
  (`f"BAND DISTANCE : {distance:.2f}% from the band's midpoint\n"`);
- the series cleaner refuses a method it does not know: `indicators/indicators.py:135`
  (`accepted = ("forward_fill", "fill_value")`);
- the structure module's volume-weighted means of five candles' closes no longer carry the
  name of the engine's twenty-candle VWMA: `structure/structure.py:464`
  (`vw_mean_recent = np.average(c_recent, weights=v_recent)`). A momentum reading the panel
  printed on two lines lost one of them in the same change. The redesign has since removed
  the VWMA and the other line too; the guard on the names is
  `tests/test_one_name_one_meaning.py:109`
  (`def test_no_engine_function_assigns_a_vwma_name_at_all_now():`);
- four statements the code beside them did not support. Two are left since the redesign.
  The structure regime is a plain function of the frame and no longer claims a memory of
  earlier runs: `structure/structure.py:169`
  (`def _detect_regime(self, df: pd.DataFrame) -> str:`). The note of a failed ADX says
  what it costs: `indicators/indicators.py:744`
  (`"the confirmation gate refuses both sides, since no trade is "`). The labels of a
  failed trend health, and a failed volume read reported as neutral, went with the code
  they described. The tests are in one file,
  `tests/test_round8_f9_claims_match_the_code.py:219`
  (`def test_the_adx_failure_note_states_what_is_lost():`) among them;
- three faults of the test suite. Two tests that only searched the source for a text now
  run the code: `tests/test_decision_bar_integrity.py:313`
  (`PART 4'S TEST SHAPES, 15 October 2026`) and `tests/test_decision_bar_integrity.py:626`
  (`PART 4'S TEST SHAPES, 15 October 2026`). A test that passed when its stored baseline
  was missing now fails: `tests/test_golden_path.py:549`
  (`PART 4'S TEST SHAPES, 15 October 2026`). And the runner's docstring no longer states a
  count it had wrong: `run_tests.py:28` (`PART 4'S TEST SHAPES, 15 October 2026`).

If you find yourself agreeing with a comment because it is stated confidently rather than
because you checked it, that is the failure mode this section exists to name.

### What the engine is required to do

Where it has been decided what the engine must do and the code carries the decision, the
requirement is listed below, with the title of the entry in the project's decision record
(`docs/PHASE7_DECISIONS.md`) that decides it and the code that carries it. **You are given
the requirements, not the reasons for them.** Most are the project owner's rulings, many of
them made by agreeing to a suggestion of Claude's; some are Claude's own decisions, made
under his delegation and his to reverse. Each entry says which it is. The decision record
is not in your package: the titles are there so that the project's own reviewer can check
every sentence below against the entry it names, and many comments in the code cite the
same titles.

**Your bundles carry no line numbers** (each bundle's header says so). So every citation
gives the file's own line number, counted from the file's first line, and quotes the code on
that line; find the line by the quotation. Where a citation and the code disagree, the code
is what runs, and the disagreement is worth reporting.

**"Not ruled" marks what the code does where the rulings are silent.** The list says it so
that a requirement does not claim more than was decided. Nobody asked for that behaviour;
judge it as you would any other line.

The list changes nothing about how you grade. It tells you which behaviour is intended
rather than accidental. **Say so wherever a requirement itself looks wrong** —
contradictory, unsafe, or at odds with the Constitution — and not only whether the code
meets it. A requirement is a claim by the party under audit about what it wants, and it can
be mistaken.

⟦SEND: run `docs/build/check_audit_instruction.py` at the build commit. With the commit after
`bb19b51` every citation in this document held, line and quotation both, and so did its list of
changed files. This mark leaves no words behind.⟧

*The candles*

- **R1.** The engine decides on 4h candles only. A run on any other timeframe is refused
  before the engine reads its saved state, fetches a candle or writes a decision record, an
  archive or a state file. The refusal itself is recorded in the failure log (R32), and a
  run started through `main.py` has its process log open before it. "Ruling, 20 October
  2026 — B5: 4h only for now, and a guard refuses any other timeframe"; "Ruling, 2 December
  2026 — entry 24: a run that returns an error is recorded in a failure log of its own …"
  (its point 1). `core/engine_core.py:63` (`DECISION_TIMEFRAME = "4h"`),
  `core/engine_core.py:568` (`if timeframe != DECISION_TIMEFRAME:`).
- **R2.** Every series is decided on closed candles only. On a live run the candle still
  forming is taken out before validation and before any indicator is computed; of its
  prices only its open (R3) and its latest (R30) are read, the second to be shown and not
  to decide. A live series fails if a newer candle than its last one has closed, or if its
  last one closed less than 60 seconds ago. The exchange marks each candle that it has
  closed, and a live series fails too if a candle that has ended by the engine's clock has no
  mark, or if one has its mark over 60 seconds before the engine's clock has it end. A pinned
  file's rows are all treated as closed, with no check against the clock and no mark. The
  record names, for each usable series, the candle it decided on and how many forming candles
  were dropped, which is null for a pinned file.
  "Ruling, 26 September 2026 — decisions are made on closed candles (finding 16)"; "Decision,
  27 December 2026 — how OKX's candles are read …" (its point 2), for the mark.
  `data/data_fetcher.py:607` (`closed, dropped = self._split_forming(`),
  `data/data_fetcher.py:635` (`or self._unconfirmed(closed, dropped, timeframe, now_ts)`),
  `data/validation.py:494` (`if since_close >= expected:`), `data/validation.py:188`
  (`FINALITY_GRACE_SECONDS = 60`), `data/data_fetcher.py:300`
  (`out.attrs["candles"] = dict(PINNED_CANDLES)`), `core/engine_core.py:415`
  (`def _decision_candle(df, timeframe)`).
- **R3.** Three checks look for a candle that is possible and still wrong. Two of them fail
  the series. On a live fetch, every candle must open within 1% of the close of the one
  before it, the forming candle's open included when there is one; a pinned file is not
  held to this, and neither is the series of R15. Wherever a series carries a turnover, live or pinned, each candle's
  turnover divided by its volume must lie between its low and its high, each of the two
  figures allowed 0.01 of rounding. The third degrades the run and is asked of the asset's
  own 4h candles alone: a candle among the last twenty whose true range is over five times
  the median of the twenty before it, on a volume under twice theirs. *Not ruled:* a candle
  after twenty whose median range or volume is zero is not judged. "Ruling, 17 December
  2026 — entry 2: a candle that is possible and still wrong is read for …"; "Decision, 27
  December 2026 — how OKX's candles are read …" (its point 3), for the 1%.
  `data/data_fetcher.py:636` (`or (self._broken_chain(closed, dropped)`),
  `data/data_fetcher.py:68` (`CHAIN_TOLERANCE_PCT = 1.0`),
  `data/data_fetcher.py:515` (`chain = pd.concat([closed, dropped.iloc[:1]])`),
  `data/validation.py:399` (`least = prices["low"] * (volume - ROUNDING_STEP)`),
  `indicators/indicators.py:30–32` (`UNBACKED_RANGE_RATIO = 5.0`),
  `indicators/indicators.py:308` (`& (usual_range > 0))`), `core/engine_core.py:781`
  (`unbacked = unbacked_candle(df)`).
- **R4.** On the asset's own 4h candles, a candle among the last twenty with a volume over
  ten times the median of those same twenty degrades the run, and its volume is used as it
  is. The window stays twenty candles. The same reading of the daily candles or of
  Bitcoin's refuses nothing (R14, R27). *Not ruled:* when that median is zero, nothing is
  compared. "Three rulings — made, 31 August 2026" (its item 1); "Decision, 19 December
  2026 — entries 16 and 25 …". `indicators/indicators.py:16` (`SPIKE_RATIO = 10.0`),
  `core/config.py:133` (`VOLUME_SPIKE_WINDOW = 20`), `indicators/indicators.py:942`
  (`if baseline_median > 0:`), `indicators/indicators.py:943`
  (`spikes = finite_recent[finite_recent > SPIKE_RATIO * baseline_median]`).
- **R5.** No value of EMA_20, EMA_50, RSI, ADX, ATR or SuperTrend is replaced for lying far
  from the rest of its series, and an infinite one becomes a missing one. All of them pass
  through `clean_series`; EMA50's slope is computed from EMA_50 afterwards and does not, and
  an infinite slope is a missing one there too (`indicators/indicators.py:1012`,
  `[np.inf, -np.inf], np.nan)`).
  "Ruling, 27 September 2026 — indicator values are no longer replaced beyond 5 sigma
  (finding 7)". `indicators/indicators.py:148`
  (`series = series.replace([np.inf, -np.inf], np.nan)`).

*Direction*

- **R6.** The direction is BULLISH when EMA50's slope is rising and EMA_20 is above EMA_50,
  BEARISH when the slope is falling and EMA_20 is below EMA_50, and NEUTRAL otherwise; when
  one of the three cannot be read, the run is degraded and the direction is reported as
  NEUTRAL because no side could be read.
  "Ruling, 7 November 2026 — the redesign's direction is EMA50's slope and the EMAs' order
  …". `models/bias_engine.py:215` (`elif slope_word == "RISING" and order_word == "ABOVE":`),
  `models/bias_engine.py:217` (`elif slope_word == "FALLING" and order_word == "BELOW":`),
  `core/engine_core.py:1007` (`if measured_direction is None:`).
- **R7.** Under a NEUTRAL direction no side can be taken. The action is WAIT, unless the
  risk verdict, which is read first (R8), has already refused the run; then that refusal
  stays the label. The panel prints no stop, targets or reward-to-risk, and the chart
  draws no stop and no targets. The engine still computes a plan, because the risk check needs a stop, and records it. *Not ruled:* that
  plan is always drawn as a LONG's. "Ruling, 12 November 2026 — the redesign's design is
  approved as a whole, as drafted in version 13"; "Ruling, 27 September 2026 — a NEUTRAL
  bias prints no plan (finding 5)"; "Ruling, 23 December 2026 — entry 83: a failed reading
  no gate uses …", for the chart. `models/decision_model.py:930` (`if not risk_valid:`),
  `models/decision_model.py:1002` (`if raw_bias not in ("BULLISH", "BEARISH"):`),
  `core/panel_render.py:489` (`plan_withheld = plan_is_withheld(raw_bias_val)`),
  `core/engine_core.py:1743` (`risk_data=None if plan_is_withheld(raw_bias) else {`),
  `models/bias_engine.py:230` (`def plan_side(direction):`).

*The gates, in the order they run*

- **R8.** The gates run in one order, and the first that refuses gives the action: the
  inputs' form, the risk verdict, the direction, the confirmation signal (ADX and the
  price/RSI disagreement, then the daily trend and the liquidity floor), the floor
  under Target 1, the HVN, the trigger with its volume, and entry quality, which sets the
  tier's band (R20). Then the direction of the plan's targets is checked against the
  action, and a degraded run cannot end in a side. The check of the inputs' form asks only
  that each block handed to the decision model is a dictionary; it reads no value in one.
  What a gate needs and cannot read refuses at that gate: NO-TRADE (RISK NOT ASSESSED) at
  the risk verdict, NO-TRADE (SIGNAL UNCONFIRMED) for the ADX and the
  turnover, the gate's own label at the floor and at the HVN, and WAIT at the trigger and
  at entry quality. Two readings pass their gate when they could not be read, an unread
  daily trend as NEUTRAL and an unread RSI as no disagreement; the degraded run is what
  then refuses the side (R26). "Ruling, 12 November 2026 — the redesign's design is
  approved as a whole …" for the nine gates, of which one is gone (R10); "Decision,
  20 December 2026 — what the patch of entries 9, 71, 72, 25 and 4 read into their rulings"
  for where the floor and the HVN sit. `models/decision_model.py:169` (`final_action = self._determine_final_action(`),
  `models/decision_model.py:899`
  (`logger.warning("Invalid input types for decision engine, defaulting to WAIT")`),
  `models/decision_model.py:180` (`final_action = self._apply_signal_gate(`),
  `models/decision_model.py:194` (`final_action = self._apply_target_floor_gate(`),
  `models/decision_model.py:195` (`final_action = self._apply_hvn_gate(`),
  `models/decision_model.py:205` (`final_action = self._apply_trigger_gate(`),
  `models/decision_model.py:216` (`final_action = self._apply_quality_gate(`),
  `models/decision_model.py:239` (`final_action = self._refuse_incoherent_plan(`),
  `models/decision_model.py:250` (`final_action = self._apply_degradation(`).
- **R9.** A trade is taken only if that side's confirmation signal holds; every reason it
  does not is recorded for both sides, and a risk refusal stays the label. "Ruling,
  21 September 2026 — the entry signals confirm (work order F)". `models/entry_model.py:677`
  (`def generate_entry_signals(`), `models/decision_model.py:375`
  (`if final_action == "NO-TRADE (RISK TOO HIGH)":`).
- **R10.** No gate, tier or score reads the structure regime, which says whether the mean of the
  last five closes lies above or below that of the last fifteen. Until 28 December 2026 it was a
  gate: it had to be the side's own trend. It is still recorded and printed, and the panel's line
  says that no gate reads it. Without it one run's record can say that both sides' signals hold;
  the direction (R6) is what picks the side. "Ruling, 28 December 2026 — the structure gate is
  taken out …". `models/entry_model.py:635` (`def _confirmation_blockers(`), which takes no
  structure; `core/panel_render.py:1134`
  (`f"(the last 5 closes against the last 15; no gate reads it)\n"`).
- **R11.** No trade is taken under an ADX of 20, and an ADX with no valid reading does not
  show a trend. "Ruling, 5 October 2026 — round 8 triaged …" (its point 4); "Ruling,
  11 November 2026 — the ADX floor of 20 and the stop's 1.2 may be on the tunable list".
  `models/entry_model.py:451` (`MIN_TREND_ADX = 20.0`), `models/entry_model.py:651`
  (`elif measured < MIN_TREND_ADX:`).
- **R12.** A price/RSI disagreement over four candles that points against the side, or whose
  direction was not recorded, refuses the side, on both sides. "Ruling, 18 December 2026 —
  entry 17: the price/RSI disagreement vetoes a side as built, on both sides …".
  `indicators/trend_readings.py:98` (`DISAGREEMENT_LOOKBACK = 4`),
  `models/entry_model.py:662` (`if disagreement_direction == opposing:`),
  `models/entry_model.py:666` (`elif disagreement_direction not in ("BULLISH", "BEARISH"):`).
- **R13.** No LONG is taken while the daily trend is BEARISH; a NEUTRAL daily trend passes,
  and a SHORT is not gated by it. "Ruling, 25 October 2026 — the engine's indicators …"
  (its point 3). `models/entry_model.py:584` (`elif macro_bias == "BEARISH":`).
- **R14.** The daily trend is the last closed daily candle's close against its EMA_50:
  BULLISH above it, BEARISH below it, NEUTRAL when they are equal. The engine asks for 201
  daily candles, so it reads 200 closed ones where the pair has them and the ones there are
  where it has fewer; under 50 there is no EMA_50. A daily series that cannot be used, or
  an EMA_50 that cannot be read, degrades the run, which refuses a SHORT as well as a LONG;
  a failure of any other daily indicator is recorded and refuses nothing. "Decision, 19
  December 2026 — entries 16 and 25 …"; "Ruling, 17 December 2026 — entries 61 and 67 are
  fixed right after entry 2, not after the audit". `core/engine_core.py:671`
  (`macro_limit = 201`), `core/engine_core.py:705` (`if failure.indicator == "EMA_50":`),
  `core/engine_core.py:714` (`if macro_close > macro_ema50:`).
- **R15.** The coin's pair against USDC must have turned over at least 10,000 USDC in the
  decision candle's four hours, or the action is `NO-TRADE (THIN MARKET)`. That pair is a
  series of its own, the one a customer in the EEA can trade; everything else is read from
  the pair against USDT. It is read where its last closed candle is the decision candle and
  nowhere else, and a turnover that could not be read degrades the run and refuses the side
  too. "Ruling, 31 October 2026 — volume enters the redesign as two gates …"; "Ruling,
  11 November 2026 — the redesign's tier lines are 70 and 50, and its three labels are kept;
  the liquidity floor F is 10,000 USDT …"; "Ruling, 26 December 2026 — NEAR, UNI and PEPE
  take the places of AERO, AVAX and BNB; the engine reads the candles of OKX's USDT pairs,
  and the floor from its USDC pairs" (its point 3); "Decision, 27 December 2026 — the
  liquidity floor is read from the USDC pair's candle …".
  `core/engine_core.py:1291` (`floor_pair = symbol.upper()[:-4] + FLOOR_QUOTE`),
  `core/engine_core.py:1299` (`if raw_floor.index[-1] == raw_struct.index[-1]:`),
  `models/entry_model.py:513` (`LIQUIDITY_FLOOR_USDC = 10000.0`),
  `models/entry_model.py:598` (`elif turnover < LIQUIDITY_FLOOR_USDC:`).
- **R16.** Target 1's distance from the decision close, as a percentage of it and less a
  round-trip fee of 0.40%, must be at least 3%, on both sides, or the action is
  `NO-TRADE (TARGET TOO CLOSE)`. Target 1 lies at the stop's own distance (R24), so no stop
  under 3.4% can trade, and that has a recorded consequence: a stop is at most 1.02% away
  in LOW volatility and 2.4% in MEDIUM, and EXTREME volatility is refused on risk (R25), so
  only HIGH volatility can trade. The project owner has let this stand until the
  paper-trading year is reviewed. "Ruling, 18 December 2026 — entry 9: T1 nets at least 3%
  after fees, on both sides …"; "Ruling, 26 December 2026 — the engine's prices come from
  OKX Europe and no longer from MEXC …" (its point 2), for the fee; "Correction, 20 December
  2026 — with entry 9's floor, a stop under 3.1% never trades …", for the consequence, at
  the fee of that day. `models/risk_model.py:144` (`T1_NET_FLOOR_PCT = 3.0`),
  `models/risk_model.py:150` (`ROUND_TRIP_FEE_PCT = 0.40`), `models/decision_model.py:433`
  (`if net < floor:`).
- **R17.** A side is refused when the HVN lies between the close and Target 1 on its way: for
  a LONG above the close and at or below Target 1, for a SHORT the mirror. "Decision,
  19 December 2026 — entries 4 and 6: a side is refused when the HVN lies between the close
  and T1 …". `models/entry_model.py:140` (`return price < node <= target`),
  `models/entry_model.py:141` (`return target <= node < price`),
  `models/decision_model.py:478` (`if in_the_way:`).
- **R18.** The trigger: for a LONG the decision candle closes above its own open and above
  the previous candle's close, for a SHORT below both, on a volume strictly above the
  median of the twenty candles before it; otherwise the action is WAIT. "Ruling, 11
  November 2026 — the redesign's trigger is the candle that closes beyond its open and the
  previous close …" for the candle; "Ruling, 31 October 2026 — volume enters the redesign
  as two gates …" for its volume being asked about; "Ruling, 12 November 2026 — the
  redesign's design is approved as a whole …" for the twenty candles and "strictly", which
  are section 5 of the design it approves. `models/entry_model.py:774`
  (`trigger = closed > opened and closed > before`), `models/entry_model.py:776`
  (`trigger = closed < opened and closed < before`), `models/entry_model.py:731`
  (`TRIGGER_VOLUME_LOOKBACK = 20`), `models/decision_model.py:532`
  (`if not volume > median:`).
- **R19.** Entry quality is D + H, with D = 80 × max(0, 1 − d/3) for the close's distance d
  from the EMA band's midpoint and H = 20 × max(0, 1 − h/2) for its distance h from the
  HVN, both in ATRs, with no multiplier; an input that cannot be read leaves it unmeasured,
  which is a WAIT and not a zero when this gate is reached. "Ruling, 25 October 2026 — the
  engine's indicators …" (its point 5); "Ruling, 7 November 2026 — the redesign's entry
  quality has no structure multiplier"; "Ruling, 12 November 2026 — the redesign's design
  is approved as a whole …", for the formula, which is section 3.1 of the design it
  approves. `models/entry_model.py:68–71` (`DISTANCE_MAX_POINTS = 80.0`),
  `models/entry_model.py:295` (`score = (None if distance_pts is None or hvn_pts is None`),
  `models/decision_model.py:609` (`if quality is None:`).
- **R20.** Entry quality of 70 or more gives `LONG` or `SHORT`, and `AGGRESSIVE` when the
  close is inside the band (between EMA_20 and EMA_50, ends included) and the risk regime
  is NORMAL or LOW; 50 to under 70 gives `CONSERVATIVE`; under 50 is WAIT. As the engine
  stands `AGGRESSIVE` cannot be reached: only HIGH volatility trades (R16), and its regime
  is neither of the two (R25). That is known, and whether it should change is the project
  owner's to decide. "Ruling, 11 November 2026 — the redesign's tier lines are 70 and 50
  …"; "Ruling, 25 October 2026 — the engine's indicators …" (its point 4); "Ruling, 7
  November 2026 — the redesign's AGGRESSIVE reads the close inside the band"; "Three
  rulings — made, 31 August 2026" (its item 3, the risk regime).
  `models/decision_model.py:851–852` (`UPPER_TIER_ENTRY_QUALITY_MIN = 70.0`),
  `models/entry_model.py:253` (`inside = bool(lower <= close <= upper)`),
  `models/decision_model.py:644`
  (`aggressive_allowed = regime in ("NORMAL RISK", "LOW RISK")`).
- **R21.** No gate, tier or score reads the swing sequence, so a CHOCH against the side is
  not a gate; the Exit Watch keeps a flag for one, which changes no action. "Ruling, 11
  November 2026 — a CHOCH against the side is not a gate in the redesign".
  `models/entry_model.py:556` (`def _signal_refusals(`), which lists every reason the
  signal refuses a side; `models/exit_model.py:205`
  (`(raw_bias == "BULLISH" and "CHOCH BEARISH" in sequence)`). Nor does any read the panel's
  ACTIVITY number: the decision candle's volume, from 1 to 10, against the candles of the same time
  of day on the 30 days before. Where it cannot be worked out the panel says why, and the run goes on
  and is not degraded. "Ruling, 31 December 2026 — the panel shows how much the decision candle
  traded …". `indicators/activity.py:31` (`def read_activity(candles):`).

*The plan*

- **R22.** The plan's entry is the decision candle's close, and the stop, the targets and
  the reward-to-risk are measured from it; no order at the band is built. "Ruling,
  27 September 2026 — the plan is measured from the decision close (finding 4)"; "Decision,
  20 December 2026 — entry 3: a limit order at the band is not built …".
  `core/engine_core.py:1483` (`current_price = float(df_struct["close"].iloc[-1])`).
- **R23.** The stop is ATR(14) × 1.2 × the volatility factor (0.85 low, 1.0 medium, 1.35
  high, 1.60 extreme) from the close, and nothing else moves it; a volatility state that is
  not one of the four computes no stop. The state is ATR(14) over the close: MEDIUM over 1%,
  HIGH over 2%, EXTREME over 4%. *Not ruled:* those three lines, which have stood since the
  project's first commits with no reason on record. "Ruling, 27 September 2026 — the stop comes from
  ATR alone (finding 6)"; "Ruling, 5 October 2026 — round 8 triaged …" (its point 1);
  "Ruling, 3 December 2026 — entry 29 …"; "Ruling, 16 December 2026 — the stop stays as it
  is, ATR(14) × 1.2 × the volatility factor …". `models/risk_model.py:36`
  (`ATR_STOP_MULT = 1.2`), `models/risk_model.py:42–44` (`VOL_MULT_HIGH = 1.35`),
  `models/risk_model.py:501` (`stop_mult = ATR_STOP_MULT * vol_multiplier`),
  `models/bias_engine.py:62–64` (`MEDIUM_VOLATILITY_OVER = 0.01`),
  `models/risk_model.py:491` (`raise ValueError(`).
- **R24.** The three targets are one, two and three stop distances from the close. "Ruling,
  20 December 2026 — the stop and the three targets stay as they are …".
  `models/risk_model.py:37–39` (`TARGET1_MULT = 1.0`), `models/risk_model.py:524`
  (`target_t1 = current_price + (stop_distance * TARGET1_MULT)`).
- **R25.** The risk regime is read from the volatility state and the stop's distance, and
  from nothing else; ADX is not an input to it. EXTREME volatility, or a stop over 8% from
  the close in any volatility, is EXTREME RISK, which refuses the trade; HIGH, MEDIUM and
  LOW volatility are otherwise HIGH VOLATILITY RISK, NORMAL RISK and LOW RISK. *Not ruled:*
  a volatility state that is none of the four gives UNKNOWN RISK. "Ruling, 5 October 2026 —
  round 8 triaged …" (its point 3); "Ruling, 7 November 2026 — round 8's F2 is Critical:
  the risk regime read ADX …". `models/risk_model.py:642`
  (`if volatility_state == "EXTREME VOLATILITY" or stop_distance_pct > REGIME_EXTREME_STOP_PCT:`),
  `models/risk_model.py:131` (`REGIME_EXTREME_STOP_PCT = 8.0`).

*Degradation, the panel and the record*

- **R26.** A failed input does not stop a run that can still have a plan: it is named in
  the record and the reasoning, no number is invented for it, and any action naming a side
  becomes `NO-TRADE (DEGRADED INPUT)`, while a WAIT or an earlier refusal keeps its label.
  A direction or a daily trend that could not be read is carried as NEUTRAL beside that
  note, and is not a measured NEUTRAL. Two kinds of failure are treated otherwise. Without
  usable 4h candles, an ATR or a structure analysis there is no plan to degrade, and the
  run ends in an error (R32). And a failure among what only informs refuses nothing:
  the ACTIVITY number (R21), Bitcoin's readings (R27), the daily indicators other than EMA_50 (R14), the 4h
  SuperTrend, and four readings of the 4h structure: the structure regime (R10), the swing
  sequence, the swing level and the volume sentiment. Such a failure is recorded, and the
  Exit Watch, whose flags use the SuperTrend and the swing sequence, says when it could not
  read one of those two.
  Every other failed reading of the asset's own 4h candles degrades the run. Viktor's
  ruling of 29 August 2026, made before the decision record's entries began; its text is
  quoted at `models/decision_model.py:743` (`Viktor's ruling of 29 August 2026, verbatim:`). The cap
  it once named went with the scores it capped: "Decision, 15 November 2026 — stage 5 of
  the redesign's build: the removals …". For the SuperTrend: "Ruling, 18 December 2026 —
  entry 71: the 4h SuperTrend's refusal is fixed in the next patch …". For the four:
  "Ruling, 23 December 2026 — entry 83: a failed reading no gate uses …",
  `structure/structure.py:125`
  (`unread.append(f"structure regime detection failed: {exc}")`).
  `models/decision_model.py:801` (`final_action = "NO-TRADE (DEGRADED INPUT)"`),
  `core/engine_core.py:799` (`if "ATR" not in df.columns:`), `core/engine_core.py:774`
  (`if failure.indicator in STRUCT_SUPERTREND_COLUMNS:`), `core/engine_core.py:867`
  (`degradation.extend(structure_obj["degraded_inputs"])`).
- **R27.** The Bitcoin section of the panel is reference: nothing in it decides, and its
  failures do not degrade the asset's run. A market stress that was not measured prints
  UNKNOWN, and the section's record names the readings its own printed lines went without,
  and nothing else. A run on BTCUSDT itself has no such section: there Bitcoin is the
  asset. "Ruling, 5 October 2026 — round 8 triaged …" (its point 7); "Ruling, 16 December
  2026 — entry 47: BTC's record names the readings its own lines went without …".
  `models/decision_model.py:117` (`def evaluate(`), `core/panel_render.py:133`
  (`return "UNKNOWN"`), `models/btc_context.py:224`
  (`def name_missing_readings(regime: str, volatility: str,`), `core/engine_core.py:1076`
  (`if symbol.upper() != "BTCUSDT":`).
- **R28.** When the direction could not be read, no change of direction is reported, and
  the last measured direction stays the prior. The next run whose direction is measured is
  compared with that one, and a change it reports then says "since the last measured run".
  "Ruling, 18 December 2026 — entry 72: an unmeasured direction keeps the last measured
  bias as the prior …". `core/engine_core.py:1717` (`if measured_direction is None:`),
  `models/exit_model.py:274` (`since = ("the last measured run"`).
- **R29.** The panel carries a line saying that a LONG or SHORT is a prediction no backtest
  has tested. It is on every panel that shows a decision, whatever the action. The process
  log's line that names the action, the simulated order and the chart of a run with a plan
  say it in the same words. Item 7 of the Constitution is graded on its own words, not on
  these. "Ruling, 20 December 2026 — entry 23, C2: Item 7 keeps its text and gains one
  sentence …"; "Ruling, 21 December 2026 — entry 78 goes as a patch of its own …"; for the
  other three places, "Decision, 24 December 2026 — v1.1 is built …".
  `core/panel_render.py:37` (`UNTESTED_TEXT = (`), `core/panel_render.py:1192`
  (`f"UNTESTED      : {UNTESTED_TEXT}\n"`), `models/signal_router.py:249`
  (`logger.info(f"Signal router successfully processed`), `live_trading.py:143`
  (`"untested": UNTESTED_TEXT,`), `utils/plotting.py:253`
  (`ax.set_xlabel(f"UNTESTED: {UNTESTED_TEXT}", fontsize=12)`).
- **R30.** The panel shows, first in its price block, the price when the run fetched its 4h
  candles, marked as information only, above the decision close the plan is measured from;
  the chart draws a labelled line at it. A pinned file and a reply with no forming candle
  have no such price, and the panel then says which of the two it was. "Ruling, 17 December
  2026 — the panel and the chart show the current price". `core/panel_render.py:998`
  (`f"CURRENT PRICE : {c_current}${live_price:.{price_dp}f}{reset}"`),
  `utils/plotting.py:296`
  (`ax.axhline(live_price, color="#22d3ee", linestyle="-", linewidth=1.4,`).
- **R31.** Each run that completes hashes the candles it read and archives them; a run
  whose archive could not be written goes on, and its record says that there is none. Nor
  does a decision log that could not be written stop or refuse anything; the panel then
  says that the decision was not logged. An archive is kept for 90 days and its hash stays
  in the decision log. *Not ruled:* the age is the file's own, by its modification time,
  and an archive past it is removed when a later run of the same kind, live or pinned,
  looks. Viktor's ruling of 2 September 2026, made before the decision record's entries
  began; the code names it at `core/lineage.py:92`
  (`# Viktor's ruling, 2 September 2026.`). `core/lineage.py:94` (`RETENTION_DAYS = 90`),
  `core/lineage.py:494` (`if os.path.getmtime(path) >= cutoff:`),
  `core/engine_core.py:2081` (`"archive_path": archive_path,`), `core/panel_render.py:386`
  (`logged_to = decision.get("decision_log_path") or ""`).
- **R32.** Every error the router returns, whether a refusal, a failed fetch or a decision
  that could not be assembled, is recorded in a failure log of its own, beside the decision
  log and never in it; and every record names the pair its run was for. "Ruling, 2 December
  2026 — entry 24: a run that returns an error is recorded in a failure log of its own …";
  "Ruling, 11 December 2026 — entry 42: a record names the pair its run was for …";
  "Decision, 22 December 2026 — entries 79 and 80 in one patch: a failed assembly goes to
  the failure log …". `core/decision_log.py:631` (`def write_failure(`),
  `models/signal_router.py:234` (`if "error" in decision:`), `core/decision_log.py:187`
  (`def config_snapshot(config, symbol):`).

### Files changed since the package round 8 read

Against `e186423`, by `git diff`. A file listed as changed may have changed in its comments
only.

**Source, 3 new:** `core/threshold_text.py`, `indicators/activity.py`, `indicators/trend_readings.py`.
**1 deleted:** `indicators/trend_health.py`, whose place the third took.
**26 changed:**
`.gitattributes`, `.gitignore`, `core/code_fingerprint.py`, `core/config.py`,
`core/decision_contract.py`, `core/decision_log.py`, `core/engine_core.py`,
`core/lineage.py`, `core/panel_render.py`, `data/data_fetcher.py`, `data/validation.py`,
`indicators/indicators.py`, `indicators/volume_profile.py`, `live_trading.py`, `main.py`,
`models/bias_engine.py`, `models/btc_context.py`, `models/decision_model.py`,
`models/entry_model.py`, `models/exit_model.py`, `models/risk_model.py`,
`models/signal_router.py`, `requirements-dev.txt`, `structure/structure.py`,
`utils/decision_log_backup.py`, `utils/plotting.py`.

**Tests, 59 new,** under `tests/`:
`made_up_okx.py`, `second_reading.py`, `suite_guard/sitecustomize.py`,
`test_a_failed_4h_supertrend_refuses_nothing.py`,
`test_a_failed_run_is_recorded.py`, `test_a_fallback_gives_pandas_tas_number.py`,
`test_a_neutral_chart_draws_no_plan.py`, `test_a_reading_no_gate_uses_refuses_nothing.py`,
`test_a_record_names_its_own_pair.py`,
`test_a_second_reading_of_the_rules_decides_the_same.py`,
`test_activity_is_shown_and_read_by_nothing.py`,
`test_an_absent_value_is_not_a_reading.py`, `test_an_infinite_slope_is_not_flat.py`,
`test_an_unmeasured_direction_keeps_the_last_measured_bias.py`,
`test_b10_outputs_agree_with_finding_4_and_the_action.py`,
`test_b4_labels_say_what_is_measured.py`, `test_b7_distance_limits_record_the_regime.py`,
`test_b9_btc_supertrend_is_read_directly.py`,
`test_band_distance_is_from_the_midpoint.py`, `test_btc_is_reference_only.py`,
`test_btc_section_names_what_it_lacked.py`,
`test_candle_bodies_are_as_wide_as_their_spacing.py`, `test_clean_series_methods.py`,
`test_compared_value_text.py`, `test_direction_is_the_slow_trends_side.py`,
`test_each_deciding_part_changes_an_outcome.py`, `test_each_reading_is_printed_once.py`,
`test_engine_refuses_other_timeframes.py`, `test_fallback_leftovers_are_not_readings.py`,
`test_flat_candle_goes_to_its_bin.py`, `test_gates_6_to_8.py`,
`test_macro_reads_200_closed_daily_candles.py`, `test_main_takes_pairs.py`,
`test_names_say_what_they_measure.py`, `test_no_format_spec_ends_in_a_field.py`,
`test_no_regime_has_one_word.py`, `test_no_trend_no_trade.py`,
`test_one_name_one_meaning.py`, `test_panel_price_decimals_follow_the_price.py`,
`test_pinned_runs_keep_their_own_records.py`, `test_process_log_is_utf8.py`,
`test_quote_volume_reaches_the_frame.py`, `test_regime_from_volatility_alone.py`,
`test_round8_f9_claims_match_the_code.py`,
`test_run_tests_counts_argument_tests_apart.py`, `test_run_tests_leaves_a_record.py`,
`test_second_pinned_decision.py`, `test_stop_ignores_conviction.py`,
`test_stop_volatility_state_is_named.py`, `test_the_current_price_is_shown.py`,
`test_the_daily_frame_is_read_for_its_close_and_ema50.py`,
`test_the_engine_names_the_asset_it_runs.py`, `test_the_fetch_reads_okx.py`,
`test_the_floor_under_target_1.py`,
`test_the_hvn_in_the_way_refuses_the_side.py`,
`test_the_panel_says_an_action_is_untested.py`, `test_tier_lines.py`,
`test_untimed_frame_is_rejected.py`, `test_wrong_candles_are_read_for.py`.

**6 deleted,** under `tests/`:
`test_engine_core_confidence_score_not_duplicated.py`, `test_entry_score_reconciles.py`,
`test_trend_direction_source.py`, `test_trend_score_has_a_denominator.py`,
`test_validation_score_has_a_denominator.py`, `test_volume_agreement.py`.

**60 changed,** under `tests/` except `run_tests.py` and `test_live.py`:
`run_tests.py`, `test_live.py`, `conftest.py`, `test_bias_label.py`, `test_btc_correlation_alignment.py`,
`test_btc_degradation_stays_informational.py`, `test_clean_checkout.py`, `test_closed_candles.py`,
`test_code_fingerprint.py`, `test_data_integrity.py`, `test_decision_bar_integrity.py`, `test_decision_contract.py`,
`test_decision_log_backup.py`, `test_decision_log_record_format.py`,
`test_degraded_state.py`, `test_direction_source.py`, `test_engine_state_atomic_write.py`,
`test_entry_zone_is_measured.py`, `test_execution_surface.py`,
`test_explicit_configuration.py`, `test_fetch_and_import_hygiene.py`,
`test_fetch_reports_exchange_error.py`, `test_fingerprint_names_every_constant.py`,
`test_frame_ownership.py`, `test_golden_path.py`, `test_imports.py`, `test_lineage.py`,
`test_macro_agreement.py`, `test_macro_counts_once.py`, `test_minimum_bias_strength.py`,
`test_neutral_bias_prints_no_plan.py`, `test_no_circular_reasoning.py`,
`test_no_dead_columns.py`, `test_no_fabricated_defaults_remain.py`,
`test_no_fabricated_fallbacks.py`, `test_no_lookahead.py`,
`test_no_outlier_replacement.py`, `test_no_position_sizing.py`,
`test_no_risk_free_conviction.py`, `test_panel_no_fabricated_price_defaults.py`,
`test_panel_prints_only_what_was_computed.py`, `test_pinned_source.py`,
`test_plan_direction_and_side.py`, `test_plan_entry_is_the_decision_close.py`,
`test_real_log_directory_untouched.py`, `test_risk_fingerprint.py`,
`test_risk_regime_independence.py`, `test_risk_verdict_is_read_not_assumed.py`,
`test_router_btc_seam.py`, `test_router_no_fabricated_zero_defaults.py`,
`test_run_tests_filter_matching.py`, `test_signal_confirms.py`, `test_smoke.py`,
`test_stop_is_atr_only.py`, `test_structure_fallbacks.py`,
`test_summary_names_the_action_reason.py`, `test_swing_structure_is_not_invented.py`,
`test_timeframe_disagreement.py`, `test_traceability.py`,
`test_unwritable_log_dir.py`.

**Changed or added, and not in your package:** the test modules Section 4 says are left out;
the test data under `tests/fixtures/`, among it a second pinned series and the decision recorded
for it; the git hook `githooks/commit-msg`; the two files under `systemd/` that schedule the
project's runs, and the two under `.github/workflows/` that have GitHub run the tests; two README
files; the engine's decision-log backups under `decision_log_backups/`; and documents and scripts
under `docs/`.

---

## 5. On your own independence — stated honestly

**Say which model you are, in the first line of your report** — the family, and the version
if you know it. This document does not name the model it is sent to, because a revision
that did named the wrong one. The project's ledger is worth exactly what your answer is
worth.

Your package names earlier reviewers (Section 2), and none of its files names the model or
the lab this round is addressed to. If you are one of the models it does name, say so. Take
your answer from your own knowledge, not from any file.

The project keeps a written ledger of which model families have seen which documents, on
the principle that a model which has read the standard is no longer independent when
grading against it. Independence is tracked by laboratory, not by checkpoint.

**The lab this round is addressed to has, as far as the ledger records, had no exposure to
any part of this project.** ⟦SEND, reconciled again that week: The evidence is
the provider's own: its export of every request the project made through it from 22 August to
14 September 2026, 727 of them, and its record of each request an audit script has sent since.
Neither names a model of this lab. On 17 October the project's owner stated that none had been
sent anything from the project. A hosting service of the same company ran two of another lab's
models for 198 requests on 24 August, while the engine was being built; hosting is not counted
as exposure. Last reconciled on 25 December 2026. The lab says that its web data for the model was
collected up to May 2026 and its latest training data in November 2026 (its published summary
of the training content, read on 24 December 2026).⟧ You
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
  those rounds. None of their reports reaches you in either message. Findings, verdicts and
  some of their words do: in the comments and docstrings (Section 2), in this document, and
  in the second message (Section 12). Take them as influence you have been told of, not as
  evidence. If you are one of those models, say so; it is not disqualifying, but a reader
  has to be able to see it.
- **Claude wrote most of the engine and its fixes, the tests and this document, and chose
  which lab audits it.** Grok wrote a few small fixes in September, and models of
  DeepSeek's and Mistral's worked on the first code in August. A test suite written by the
  author of the code is not independent evidence that the code is right; Section 7.3 says
  what to do about that. A reviewer from another lab checked this document sentence by
  sentence against the code in December and found much of it incomplete or wrong. Claude
  corrected it, in its own words, and the corrected text has not been back to that
  reviewer. So its accuracy is a claim too.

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
| **Non-compliant** | You found specific evidence the rule is broken. Where it is met on some paths and broken on others, this is the verdict; name both. |
| **Not verifiable** | You could not determine this from what you were given — the Constitution's "Unknown". |

These are the Constitution's three; earlier revisions of this document had a fourth of their
own, for a rule met in part, which it does not have.

**"Not verifiable" is a real and respectable answer.** An audit that returns 44 confident
verdicts when six were guesses is less useful than one that returns 38 and says so, because
the reader cannot tell which six. Rules about process should be gradeable from the
version-control history; if that evidence is not enough, say Not verifiable and say what was
missing.

Every **Non-compliant** verdict is recorded with the nine fields of the Constitution's own
finding schema (Next Steps, "how a finding gets recorded"): Principle, Status, Severity,
Evidence, Impact, Required action, Effort, Verification and Re-audit. For Evidence, give
the file path and enough quoted code to find it exactly — the bundles carry no line
numbers, so quote rather than count — and for Impact a concrete scenario: these inputs,
this state, this wrong output, not "this could be a problem". **A Not verifiable verdict
gets the same fields when the rule, if it were broken, could matter to a decision**: the
Constitution lets an Unknown be rated Critical.

**Severity follows the Constitution's rubric** (the same table, its Severity row), not a
summary of it here. Apply it as written.

**Every Tier 1 finding also states, as a field of its own, whether it can reach a live
decision: yes or no, and by which path** — the chain, function by function, from the defect
to the action, entry, stop or targets the engine prints, on any path a live run can take, a
failed input and a degraded run included. "No" needs its reason too: what stops the defect
from getting there. If you cannot tell, say that, and what you would need. (DECISIONS,
"Ruling, 20 December 2026 — entry 23, C3 and C4 …", point 2.) State it separately from the
severity, even where the one decides the other: the project checks the two against each
other, and a finding whose path is wrong is worth correcting even when its severity is
right. The rubric's Critical row names a customer beside a live decision; that belongs to
the severity.

---

## 6a. Your output is limited — spend it on findings

Your reply to the first message can hold at most ⟦SEND, read again at the provider's
endpoint: 131,072⟧ tokens, and your reasoning is taken from the same limit: the provider's
documentation says so. A reply cut off before it ends counts as a
failed run. So:

- **Part 1 is one line per rule.** No reasons in the table; its last column names the place
  that shows the verdict.
- **Do not reproduce code at length.** Quote the line or two that locate a finding.
- **Write the Parts in order, and finish Part 5 before you spend words on Part 6's
  opinions.** If you see you are running short, end Part 6 with a line saying so, and what
  you would have added.
- A finding stated once, precisely, is worth more than the same finding argued three ways.

---

## 7. The six checks that matter most

One failure has come back in this codebase more than any other: **code that asserts things
which are not true** — a panel line reporting a file nothing wrote, a fallback
substituting an invented indicator value, a "validation" score that restated the thing it
claimed to validate, an action label naming a direction its own risk levels contradicted.
Aim your attention there first. Ordinary errors of logic and arithmetic have been found too,
and count the same.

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

One module, `second_reading.py`, decides again in arithmetic of its own, and
`test_a_second_reading_of_the_rules_decides_the_same.py` holds the engine to it. The same party
wrote it, so ask too whether it repeats a mistake of the engine's.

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
both timestamp indexes had been discarded, correct only by accident. Wherever two
collections are zipped, indexed together or assumed to be the same length, ask what
guarantees it and what the code does when the guarantee fails. Ask of any invariant: **what
input would break this, and does any fixture in the suite produce that input?** If not, say
so: tests that never see that input are no evidence for the invariant, however many appear
to cover it. An argument from the code may still be; judge that on its own.

---

## 8. What to hand back

**Part 1 — Verdict table.** All 44 rules, one line each: tier and number (or place in its
table), short name, verdict, and where the evidence is: a file and function, or the part of
your report that gives it.

**Part 2 — Findings.** Every Non-compliant verdict in full, per Section 6, the Tier 1
findings with their reach field. Ordered by severity, most severe first. The answer on the
stop (Section 4a) goes here too.

**Part 3 — Not verifiable.** Each one, with a sentence on what you would have needed, and the
fields of Section 6 where it could matter to a decision.

**Part 4 — Test suite assessment.** Section 7.3's results, and your overall judgement: does
this suite test the engine, or does it test that the engine has not changed?

**Part 5 — Release gate.** The Constitution's release gate reads: "No output of this engine
may be relied on for a real trading decision while any Tier 1 finding rated Critical stands
unresolved." It stands in your copy under "The release gate", after the Version History. Four of
the five passages left out stood around it (Section 2); the gate itself is whole. State whether
it is met, on your findings alone.

**Part 6 — Outside the Constitution.** Three labelled sections, kept apart:

- **6a — Defects no rule covers.** Each with its file and the line, quoted, what is wrong,
  and the scenario in which it matters. **These count as findings** (Section 2).
- **6b — Notes on your own reading.** For each rule with a prior judgement attached
  (Section 2), whether the comment moved you; claimed fixes you could not confirm; and any
  place where you noticed yourself relying on a comment rather than on the code.
- **6c — Your opinions.** Anything you think matters that is not a defect: a rule you think
  should exist, a design you would do differently, a disagreement with the Constitution
  itself. Labelled as opinion.

Part 7 comes afterwards, in the second message (Section 12). **Parts 1–6 are the report**,
complete without it, and Part 7 does not change them.

---

## 9. Two instructions about tone

**Do not be agreeable.** You are not being asked to confirm that the work is good. Earlier
audits of this project returned seventeen non-compliances; fifteen findings with five rated
Critical; three more Criticals in round 5, with seven more defects from its follow-up checks;
three findings in round 6; and ten in round 8, two of them later rated Critical by the
project. Others were found only by running the program. Since round 8's package the engine's
decision path has been redesigned and rebuilt (Section 4a), by the same party that wrote most
of what was there before. That is history, not a number to match. **The counts are given; the
content is not all given, and you should not ask for it.**

**Do not manufacture findings to seem rigorous either.** If a rule is genuinely met, say
Compliant and move on. A report that finds nothing is an honest one if it shows what was
read and what was not; it says that you found no defect, not that there is none. The
failure in both directions is the same: a verdict delivered for the sake of the report
rather than because the evidence supports it.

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
missed by every reader: it showed only when two data sources pointed in opposite directions,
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

The second message then brings your first reply, with your reasoning as far as the provider
returned it, so that you continue from your own work; the commit messages of every commit from
`6038283`, the first of the redesign, up to the commit this package was built from, that
changed the engine's Python files, which name earlier findings with their severities; and a
document the project wrote for the Part 7 pass, which the second message describes. The
messages of the engine's commits between `e186423` and the redesign are left out, so that the
second message fits beside your reply. Six of Section 4a's seven changes are among those
commits; the seventh changed only tests.

You may then produce **Part 7 — Plan versus execution**: places where the stated intent and
the shipped code differ, any claim in those messages or that document your own reading does
not support, and anything in them that changes a view you formed in Parts 1–6 — said as a
change, not written back into the earlier parts.

**The value of Parts 1–6 is that they were formed without that material.** Once you have read
it, you cannot un-read it, and there is no second chance to be independent.
