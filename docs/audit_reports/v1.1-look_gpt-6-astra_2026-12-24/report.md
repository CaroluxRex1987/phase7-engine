Model: OpenAI GPT family (ChatGPT); the exact version is not available to me.

This review is based on the supplied texts, not the earlier review. I have not verified DECISIONS, source code, audit reports, or the PDF against its extraction. Below, **must change** identifies a substantive defect; **should change** identifies an editorial improvement.

## 1. Item 16 — complexity and demonstrated value

**What changes.** The original requirement to solve a demonstrated problem **or** provide measurable value remains. No weakening of that requirement is expressly authorized.

The change note nevertheless needs to describe the amendment against the **ratified rule**, not mainly against rejected C1. It adds obligations to:

- cover original and existing components, not just new additions;
- state each component’s purpose;
- demonstrate performance of that purpose;
- demonstrate a separate decision effect for decision-affecting components;
- distinguish recorded-run evidence from tests.

The decision-effect requirement is stronger than demonstrating value. A useful redundant component can fail a one-component-at-a-time removal test because another component supplies the same result. That consequence must be recorded, rather than treating the amendment as merely requiring evidence for an unchanged standard.

**Whether it can be applied.** Three expressions must change.

First, **“meant to affect a decision”** versus **“meant for something else, such as information, records or safety”** permits classification by description rather than actual use. A component supplying information to the decision calculation could be called “information” and avoid the decision-effect test. A safety component can also gate an action. Multiple purposes must not create a choice of the easier obligation.

Second, **“on the same inputs, which the whole engine can receive”** does not expressly require reachable starting state or an engine-level comparison. A test could use realistic raw inputs while injecting an impossible intermediate state. **“Without it”** also leaves the removal operation undefined: deleting a required component could produce an exception or missing output, which someone could count as a changed action.

Third, the rationale’s **“that is for Goal B and the paper-trading year to answer”** can be read as postponing all evidence of value. Functional influence does not itself establish the retained demonstrated-problem/measurable-value requirement.

**Contradictions.** There is no necessary conflict with Items 4, 5, 12 or 15. But Item 15 must continue to govern contrary empirical evidence; the reference to future evaluation cannot shelter a component already contradicted by measurements.

**Disposition: accept with this wording.** Retain the opening requirement and the non-decision-purpose requirement, but replace the decision-effect passage with:

> Each part’s stated purposes must reflect its actual uses. A part used to determine or gate the engine’s action, entry, stop or targets is decision-affecting, even if it also serves an informational, record-keeping or safety purpose. It must be shown able to change at least one of those outputs by comparing the engine with and without that part’s contribution, on the same inputs and from the same starting state reachable by the whole engine. Other code and configuration remain unchanged; an execution failure caused merely by removing the part does not count as the required difference. The demonstration uses recorded runs where they show the effect, and otherwise a test; the engine’s documents identify which was used.

Replace the final rationale sentences with:

> Showing that a part can change a decision does not by itself demonstrate that it solves a problem or provides measurable value. Whether it improves trading performance is a separate question for Goal B and the paper-trading year; existing contrary empirical evidence remains governed by Item 15.

The change note **must** record the expanded coverage and the separate decision-effect requirement, including its consequence for redundant components. The claimed AGGRESSIVE-tier finding remains an unverified DECISIONS claim.

## 2. Item 7 — displaying untested predictions

**What changes.** This is an express weakening of the prohibition on presenting an untested predictive component as predictive. It also:

- assigns a particular predictive meaning to LONG/SHORT;
- adds disclosure duties across human-facing outputs;
- limits transfer of test status between engine versions;
- exempts stored data records from display labels.

Those additions should be stated alongside the exception. Allowing display after an unfavourable test is not itself a new weakening: the ratified sentence required testing, not a favourable result. Other obligations, including Items 8 and 15, still apply.

**Whether it can be applied.**

1. **“A LONG or SHORT, in any of its forms”** needs a boundary. It must not allow any predictive confidence score, T2/T3 claim, or other forecast to inherit the exception merely by appearing beside LONG/SHORT.

2. **“Price reaches T1 before the stop”** leaves entry activation and outcome classification unspecified. Those definitions can come from Goal B, but the amendment must identify the intended specification. An unspecified, subsequently editable DECISIONS passage must not silently change the meaning of this constitutional exception.

3. **“Gives that result”** retains the central ambiguity the draft says it has removed. Displaying only “POSITIVE” could satisfy those words while reporting a buy-and-hold comparison as though it answered the T1-before-stop prediction. The required result must identify the prediction’s measured outcome, separately from the comparative verdict.

4. **“Once the backtest … has a recorded result”** conflicts with **“A version that can decide differently … is untested”** unless applicability is made explicit. A historical result can exist while the current engine is untested.

5. **“A version that can decide differently”** needs comparison on the same inputs and starting state. It must also cover decision-affecting configuration and parameter changes, not just a changed version label. Item 4 already distinguishes inputs, configuration and code version.

6. **“A record kept as data … needs no label”** is too broad for dual-purpose files. A decision record can be stored as data and also supplied to a person as an action. The exemption must follow its use, not its filename.

**Contradictions.** Permission to **show** an action does not override page 35’s prohibition on **relying on** output while a Critical Tier 1 finding remains unresolved. Nor does it authorize confident output from invalid data under Item 13. These are compatible provisions, not further exceptions.

**Disposition: accept with this wording.** Keep the two ratified sentences. Replace the addition with:

> One exception applies to the engine’s LONG or SHORT prediction, however represented, that price reaches T1 before the stop, using the entry and outcome definitions in the Goal B specification identified in this amendment’s Version History entry. That prediction may be shown before testing if its test status accompanies it. This exception does not extend to other predictive claims.
>
> Every panel, chart, message or file that presents an engine action or trade side to a person must show that the prediction is untested unless an applicable Goal B result has been recorded. Where an applicable result exists, it must give the recorded T1-before-stop outcome measure and Goal B’s comparative verdict, identifying what each measures, favourable or not, and naming the engine version tested.
>
> A result is not applicable to changed decision behaviour: if code, configuration or parameter changes can make the engine decide differently on the same inputs and from the same starting state, the changed engine is untested by that result.
>
> A record stored solely as data, such as the decision log, needs no display label. That exemption does not apply when the record is rendered or supplied as a human-facing action or trade-side output.

The actual Goal B reference **must** be supplied before approval. Whether its outcome definitions and recorded measures support this wording depends on DECISIONS, which I do not have.

## 3. Starting-gate second check

**Accept.** No weakening, ambiguity or contradiction: the amendment aligns page 23 with pages 21, 31 and 32. The note should say Item 18’s existing second-check obligation becomes explicit here—not that it first gains that obligation.

## 4. Ratification stated as history

**What changes.** Removing the expired pre-ratification advice weakens nothing currently operative.

**Application and consistency.** **“This document was ratified on August 26, 2026”** becomes misleading when printed in v1.1. That is v1.0’s ratification date, not v1.1’s approval date. Also, declaring the entire sequence **“in force”** without distinguishing completed initial stages leaves “Principles v1.0” and “Version/freeze” looking like unfinished instructions.

**Disposition: accept with this wording:**

> Version 1.0 was ratified on August 26, 2026. The audit sequence below remains applicable; its initial ratification and scope-freeze stages are complete. Two items were already known well enough to flag before ratification, and each says what has become of it; the process refinements the original draft left implicit are marked “New”.

In the page 13 replacement, use **“when version 1.0 was ratified, on August 26, 2026”**. The recorded lifting date is established by the supplied Constitution itself.

## 5. Auditor selection

**What changes.** No independence requirement is weakened. Removing the named operational choice is consistent with the original substitution permission and page 30.

However, **“Viktor chooses it for each audit”** and **“DECISIONS … records the choice and its reasons”** make selection and documentation requirements more specific. **“No rule changes”** is therefore too categorical. The register count can remain unchanged while a process obligation becomes more specific.

**Application and consistency.** The distinction between different lineage and proven independent judgment is compatible with page 22. It does not establish that a same-family code audit is prohibited: the retained preceding paragraph still describes such a result as weaker. Page 34 separately prohibits Claude from supplying the required amendment review.

**Disposition: accept with this wording in the change note:**

> No auditor-independence obligation is weakened. The named operational plan is removed. The amendment expressly requires Viktor’s selection for each audit and recording the choice and reasons in DECISIONS.

**“Auditor or auditors”** should replace the singular where needed, so the wording does not obscure the panel arrangement already recorded on page 30.

## 6. Removed predictive feature

**Accept, conditional on the draft’s claim that the feature described on page 21 is the feature actually removed.** No live obligation is weakened by retiring that feature-specific discussion; the historical prefix prevents its old labelling advice from becoming another current exception. The replacement rationale is compatible with section 2. Removal and its date are not established by the supplied Constitution.

## 7. Other stale passages

**What changes.** No obligation is weakened, but **“None changes what a rule requires”** is inaccurate in two respects:

- **“Where anyone marks something Compliant”** broadens the express artifact-demand entitlement beyond Claude’s findings.
- **“Every module of the engine”** eliminates any reading that permits a package restricted to sixteen modules. It preserves the apparent original purpose, but broadens the literal coverage where the engine has grown.

These effects must be disclosed.

**Application and consistency.** **“Closed”** must distinguish retiring a pre-audit question about removed multipliers from resolving an audit finding. Removal alone does not establish the re-audit required by page 35 for a Critical finding. Likewise, **“Both items are closed now”** should not be read as declaring Items 7 and 11 compliant.

The historical correction to Claude’s audit role removes the conflict with the independent-auditor assignments. The remaining changes present no additional contradiction.

**Disposition: accept with this wording.** Use:

> Historical pre-audit question: the multipliers described here were removed in the November 2026 redesign. Entry quality became two distances with no multiplier. This retires the question about those multipliers; it does not itself resolve any recorded audit finding.

For page 22:

> Both feature-specific pre-audit questions are now retired. The reasoning below remains applicable to questions flagged before an audit.

Add to the change note:

> No obligation is weakened. The artifact-demand safeguard expressly covers every finding author, and the source-package requirement covers every engine module rather than a fixed count.

The redesign and current entry-quality description remain claims dependent on the missing project records.

## 8. Freeze passages and release-gate history

**What changes.** The initial freeze’s lifting is established by page 32. Removing present-tense assertions that it continues does not newly relax it. Removing **“No heavier process … is required”** reconciles page 33 with page 34.

**Application and consistency.** Two passages must change.

First, page 13’s **“the rest of the paragraph unchanged”** leaves:

> “Not adopting a good idea today … changing the rules before checking the engine … would be exactly the violation this rule exists to prevent.”

After the new opening, this can still present the expired initial freeze as a current reason to refuse amendments. Replace those concluding sentences with:

> Not adopting a candidate before the initial audit was not a judgment on the idea. It followed the freeze then in force: the engine was to be checked against the agreed rules before those rules changed.

Second, page 35’s **“Which findings stand unresolved now … While one does”** loses the governing restriction to **Critical Tier 1** findings. Read literally, it prohibits reliance while any finding remains unresolved, including a minor preference finding. That is an undisclosed broadening, not a historical repair.

**Disposition: accept with the page 13 wording above and this page 35 wording:**

> Which Tier 1 findings rated Critical remain unresolved is recorded in docs/PHASE7_DECISIONS.md. While any such finding remains unresolved, running the engine to look at is fine. Relying on its output for a real trading decision is not.

The initial scope freeze must remain distinguished from page 12’s continuing requirement that the principles stay fixed while the engine is being judged against them. Amendment control does not erase that requirement.

## The draft as a whole

### Are the ratified quotations and page references correct?

Against the supplied extraction, the substantive quotations and page references are correct, allowing for the declared removal of glossary markers and joining of lines. Section 5 correctly spans pages 21–22. Section 7 capitalizes **“Where Claude”**, where the source has lowercase **“where”** inside a sentence; that is not substantive.

Three descriptions should be corrected:

- Section 2 adds **four sentences**, not “one sentence.”
- Page 35 does not say the scope remains frozen; its repair concerns dated release-gate status.
- The introduction overstates page 34 as requiring outside review of **“every changed text.”** It requires outside review for Tier 1 and Tier 2 amendments, including wording changes; every amendment requires a disclosure of weakening or broadening. Reviewing all eight sections is permissible, but not the same as that being page 34’s universal requirement.

I cannot verify the extraction against the PDF or validate its supplied hash.

### What was missed?

1. **Page 36, glossary note 17 — must change with section 1.**  
   **“Any new indicator, model, or extra layer”** retains the old scope. Use:

   > Complexity earning its place — Every indicator, model, calculation or layer, new or existing, must solve a demonstrated problem or provide measurable value and demonstrate its stated purpose, as Item 16 specifies.

2. **Page 36, glossary note 3, and page 1’s Date line.**  
   **“This document was ratified … August 26, 2026”** must identify v1.0 when included in v1.1. Approval metadata must distinguish the original ratification date from v1.1’s approval date. Updating only the status line and headers is insufficient.

3. **Pages 23–24, the original freeze trigger and numbered sequence.**  
   **“The scope freeze lifts…”**, **“Principles v1.0”** and **“Version/freeze”** should be explicitly identified as the initial sequence, with those stages completed. These are fulfilled conditions, not proof that the scope remains frozen. Do not remove page 12’s separate fixed-rules-during-audit protection.

4. **Page 2, “now revised eight times.”**  
   This should become a dated account of the eight pre-ratification revisions rather than a current revision count.

5. **Page 3, Contents.**  
   Amendment control and the release gate should be listed. Their omission makes operative controls harder to find.

6. **Page 35, “Revision 7 gave … a mechanical definition.”**  
   Pages 6 and 26 attribute that definition to Revision 3. The live explanation should say Revision 3. The erroneous attribution in the dated AUDITED row remains untouched.

7. **Page 25, “a small piece of independent validation.”**  
   This should change to **“convergence, not validation”** or equivalent. It repeats the inference from reviewer agreement that pages 10 and 22 expressly disavow.

8. **The proposed v1.1 audit copy.**  
   Merely announcing that Amendment control and the release gate are omitted does not make them available to an auditor. The package **must change** if it is to support an audit against the governing Constitution: omit historical outcome rows selectively, not all subsequent operative material. Otherwise its advertised remit must be expressly narrower. The current rules on amendments and reliance must not disappear simply because they follow audit-history rows.

Statements that backtesting is the **“next major build”** or has not begun—pages 14 and 20–21—also need checking against DECISIONS. The supplied material does not establish whether they are stale; an uncompleted backtest result does not establish that architecture work has not started.

### “Found and left as they are”

- **Revision accounts on pages 1 and 4–11:** retain them as historical accounts. Past auditor choices and pre-ratification gate counts need not be rewritten as current facts.
- **Version History rows:** leave unchanged; record corrections in new rows.
- **Page 12, “once this is ratified”:** the condition has been met. Changing it would improve readability, not alter enforceability.
- **Page 16, risk-tolerance “feature idea”:** no supplied evidence establishes that the idea or pointer is obsolete. “Idea” does not assert an installed capability.
- **Page 20, “the engine currently focuses on one asset”:** the stated defence—Goal B tests one pair—does not establish the engine’s scope. This should change now to the timeless formulation:

  > A result that only works for AEROUSDT’s specific history is weaker than one that would hold on a different symbol too.

  If the current factual assertion is false, its removal is mandatory.
- **Page 35, Item 20’s recorded gap:** leave the proposed substantive amendment pending. This review does not close it, and no replacement Item 20 has been submitted. The accompanying assertion that the engine holds no credentials remains a factual claim requiring current confirmation.

| Section | Disposition | What must change, if anything |
|---|---|---|
| 1 | Accept with wording | Define actual decision use and a meaningful reachable-state comparison; preserve the value requirement and disclose the stronger test. |
| 2 | Accept with wording | Bound the exception, identify Goal B, distinguish its outcomes, define result applicability, and restrict the data-record exemption. |
| 3 | Accept | No operative change needed; describe the second check as already required. |
| 4 | Accept with wording | Attribute August 26 ratification to v1.0 and distinguish completed initial stages. |
| 5 | Accept with wording | Disclose the more specific selection and recording obligations. |
| 6 | Accept, conditional | Acceptance depends on the claimed identity and removal of the feature. |
| 7 | Accept with wording | Separate retired questions from resolved findings; disclose broader artifact and module coverage. |
| 8 | Accept with wording | Historicize page 13’s remaining freeze rationale and restore the Critical Tier 1 qualifier on page 35. |