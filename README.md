# Phase-7 Engine

A structural market-analysis engine for crypto, one pair at a time, built as a personal
project, together with the engineering constitution written to govern it.

This is the third build. The first two broke — the second on backtesting, which took
the live engine down with it. Before starting the third, I wrote a formal 44-rule
engineering specification and had independent AI models review it adversarially rather
than agree with it. That document is in [`docs/`](docs/) and is the main reason this
repository is public.

**All of the work in this repository — three builds and the constitution — was done
by one person, with heavy AI assistance.**

---

## Status: honest version

| | |
|---|---|
| Constitution | Version 1.1, ratified 24 December 2026; version 1.0 was ratified on 26 August. 44 rules, 21 / 7 / 10 / 6, the same count in both. The scope freeze lifted on 27 August. Version 1.1 amends Items 7 and 16, after a review by a model from another lab, and repairs text that had gone stale. |
| Independent audit | **The original four-run audit, plus seven further rounds since** (2, 5, 5, 12 and 13 September, 30 September and 4 October). Of the first five, three were both independent and complete: round 2 produced no report, and round 3's reviewer was not independent (see below). Round 7 (Poolside's Laguna S 2.1) found none of the four known defects an auditor is scored on, in either of its two runs, so none of its ratings count. Round 8 (Xiaomi's MiMo-V2.6-Pro) found two of the four in its second run; I sent its findings to triage and decided its ratings do not count toward opening backtesting. The triage ruled one Critical, found by a review I had Claude write beside round 8, not by round 8 itself: the stop's distance depended on how convinced the engine was of its direction, a break of Item 14. The fix landed, round 8's auditor verified it, and I accepted that on 17 October. Every finding ruled Critical up to 17 October has a landed fix verified by an independent auditor. Of the three ruled since, one — round 8's F2, ruled on 7 November — was fixed and verified before it was ruled; the other two are open (see Engine code). The engine has changed since round 8 read it, most of all by the redesign merged on 22 November; each change is listed for the next full round, which Amazon's Ergo 1.0 is to run and which has not been sent. Full record in [`docs/audit_reports/`](docs/audit_reports/). |
| Engine code | **Two Criticals open**, both in the entry score and both breaking Tier 1 Item 11 by letting a setup move between LONG and CONSERVATIVE LONG: macro's push (round 8's F4, its third path), ruled on 20 October 2026, and a bonus for agreeing with the trend the trade's direction already comes from, rated on 25 October 2026 by Claude under a decision I delegated. Both were fixed in the code by the redesign merged on 22 November 2026, and stay open here until the next independent audit has verified the fixes. Nine are resolved — the original four, three more a later round found (see below), one from round 8's triage, and round 8's F2: the risk regime read ADX, a measure of trend strength, so a weak trend was labelled high risk and kept a setup out of AGGRESSIVE — a break of Item 14, fixed on 6 October, verified on 17 October, and ruled Critical by me on 7 November 2026, though it never decided a live run. All sixteen remediation-sequence items complete. |
| Tests | 1257 pass with `pandas_ta` installed (1008 pass, 240 skip without it). The fixture-free runner (`run_tests.py`) reports 1188 passed, 0 failed, 0 errors and a number not run — the tests written with pytest fixtures or parameters, which that runner deliberately doesn't support and leaves to pytest; see its own docstring. That number is watched, and written in one place only: [`docs/PHASE7_NEXT.md`](docs/PHASE7_NEXT.md), under "Test suite". GitHub runs all three configurations on every push: [the runs](https://github.com/CaroluxRex1987/phase7-engine/actions/workflows/tests.yml). |
| Release gate | **Closed** since 20 October 2026, when I ruled the first Critical above; it reopens once both fixes, which landed on 22 November, have been independently re-audited. Declared open 15 September 2026 and tagged `portfolio-v1` in this repository. Closed from 5 to 17 October while the Critical from round 8's triage was fixed and verified, then open until 20 October — see below. |
| Backtesting | Not yet rebuilt, and closed. What opens it was ruled on 29 September: it may be built only once an independent auditor has rated Items 2, 3, 6 and 18 Compliant (or confirmed the fix of each gap), no Critical or Major finding is open, every other finding is ruled, every fix is confirmed by that auditor, and I declare it; a backtest may be run only once its harness is built and tested and the engine passes a known-good checkpoint. Not met yet: round 8 rated Items 2, 3 and 6 Partially compliant and 18 Compliant, and by my decision of 4 October none of its ratings count toward it. |
| Live trading | Read-only market access only. The engine cannot place orders — enforced by five guards, each verified by injecting its violation. |

**A release gate is in force, as it always has been:** no output of this engine may be
relied on for a real trading decision while any Critical Tier 1 finding stands
unresolved. As of 15 September 2026 that condition is met — every Critical raised
across the original audit and the five rounds since has a landed,
independently re-audited fix — and the project
was declared portfolio-ready and tagged `portfolio-v1` at that commit. It closed again
on 5 October, when round 8's triage ruled a Critical, and reopened on 17 October, once
round 8's auditor had verified the fix. It closed again on 20 October, when I ruled a
second of round 8's findings Critical, and a Critical of the same kind was found on
25 October. **The gate is closed.**

That is a statement about process, not about whether this is a good trading tool. It
still hasn't been shown to predict anything (see below), and running it to look at is
fine — acting on it is not.

The Criticals, stated plainly:

- ✅ **Item 3 — Data Integrity.** *Resolved.* Nothing detected missing candles,
  duplicates, impossible prices, bad timestamp ordering or stale data; defects were
  filled in by `ffill`/`bfill` rather than caught. A validator now rejects each defect
  class before it becomes analysis, and names which one it found.
- ✅ **Item 13 — Fail Safely.** *Resolved.* When an indicator failed, the engine
  substituted confident-looking constants with no marker — `RSI = 50` (dead centre),
  `ADX = 25` (the trend/no-trend boundary), `ST_Direction = 1.0` (**bullish**, a
  direction chosen by whoever wrote the fallback). A failed indicator now drops its
  column and reports what the engine lost by it; the run continues in an explicitly
  degraded state, with the missing input named, and **a degraded result cannot
  authorize a trade.** A failed reading that no gate uses is recorded and, since December,
  refuses nothing. (Until the redesign, confidence and trade quality were also
  capped in a degraded run; both quantities are gone, and the cap with them.)
- ✅ **Item 11 — No Circular Reasoning.** *Resolved.* One quantity (`trend_health`) had
  been counted at least four times and presented on the panel as four agreeing signals.
  Every duplicate counting was removed rather than reweighted. The redesign then removed
  the weighted sum that combined the factors, and trend health and confidence with it:
  the direction is EMA50's slope and the order of the two EMAs, each other factor is a
  gate that can only refuse a trade, and the one score left, entry quality, is printed
  beside the distances it is computed from.
- ✅ **Item 6 — Traceability.** *Resolved.* The panel used to print "Trade logged to
  `Logs/phase7_trade_log_<symbol>.csv`" on every run, and no code anywhere wrote that
  file — the engine reported a safety action that never happened.
  `core/decision_log.py` now actually writes that record, and `core/lineage.py` hashes
  each run's validated input and archives the raw candles (pruned at ninety days), so a
  decision can still be checked against its own evidence even once the archive itself
  has expired.

Three of these four came from the original ratification audit. Item 6 was raised from
Major to Critical afterward, on the principle that severity reflects consequence rather
than how much work a fix takes — the repair was one line, and the consequence was the
tool asserting a safety action that never occurred.

**A later, independent round (GPT-6 Astra, 12 September) found three more Critical
Tier 1 defects** after this remediation had already landed: measured volatility never
reaching the stop/target calculation, entry quality scored for the wrong trade
direction, and a stale indicator value presented as current at the decision bar. Each
was fixed as its own independently verified patch, and a further round (Meta Muse Spark
1.3, 13 September) re-audited all of it and found no Critical Tier 1 defect remaining.
That is the audit history behind the gate opening two days later.

**What the remediation has removed so far**, since the list is more interesting than the
count: two caches that never once returned a hit in any production path; four modules
quietly editing DataFrames they did not own; a function whose only use of its first
parameter was to modify it; an exit model whose five verdicts were computed every run and
discarded; a chart renderer that had been silently drawing charts with **no price
candles** whenever it met a NaN; a risk fallback that returned a stop 1% *below* price and
targets above it **regardless of trade direction**, inverted for a short and printed as a
real plan; and an entry-blocking gate that had never once fired because it compared
against labels nothing writes — while four modules acted on its result.

The engine has **not** been shown to predict anything: no part of it is empirically
validated. Under Tier 1, Item 7 of the constitution that status has to be stated
plainly rather than implied away, so it is stated here. (Until 9 October 2026 this
paragraph named one component, the BTC-Adjusted Prediction, as correctness-validated
but empirically unvalidated. It was removed then; the panel keeps its Bitcoin section
for reference only.)

Do not use this to trade. It is published as a working record and an engineering
artifact, not as a tool that works.

---

## What's actually interesting here

Probably not the engine. The constitution is the part worth reading, and the audit
record after it.

The constitution is a register of 44 rules across four tiers, written specifically to
constrain AI-assisted development — to stop both the assistant and me from quietly
lowering the bar when a result looked good. A few of the load-bearing ones:

- **Item 18 — Read-Only Market Access.** The engine must never hold credentials with
  trade-execution permissions. Not as a default setting; as the only permitted state.
  This moves the guarantee out of the code and into the exchange, where a fully
  compromised engine still cannot place a trade.
- **Item 8 — Epistemic Honesty.** The engine must distinguish, at all times, between
  what is observed, derived, interpreted, hypothesised, empirically validated, and
  simply unknown. "Unknown" is a legitimate result.
- **Item 17 — Backtesting Must Be Isolated.** Written because backtesting is what broke
  the previous build. The goal is not an unbreakable backtester — it is a blast radius:
  a backtesting failure must never be able to corrupt, destabilize or redefine the live
  engine, and when it fails, it must be possible to isolate what broke and return to a
  known-good state without ambiguity.
- **The audit is not self-certified.** The party that co-drafted the rules and helped
  build the engine cannot be the party that declares it compliant. An independent model
  produces the findings; I answer each of them adversarially, including every finding
  against my own work; disagreements go to me to adjudicate rather than being resolved
  inside either party's head.

There is also an [engineering log](docs/) recording decisions as they were made,
including the ones I got wrong and corrected. Entries are never rewritten — corrections
are appended as new entries that reference the old ones by number. The mistakes are
still in there on purpose.

---

## The audit, and what it found

Four runs through OpenRouter, roughly a dollar each, made up the original ratification
audit. Runs A, B and C were on a model with no prior involvement in the build. Run 1's
independence is weaker than that, for the reason set out under "How this was built"
below -- DeepSeek's lineage had worked on this codebase through Aider -- and this
README described all four as having no prior involvement until 20 September 2026:

| Run | Auditor | Scope |
|---|---|---|
| 1 | DeepSeek V4 Pro | Blind — source only, no constitution, no register |
| A | Kimi K3 | The Minimum Viable Audit gate: Items 2, 3, 6, 18 |
| B | Kimi K3 | The remaining 17 Tier 1 invariants |
| C | Kimi K3 | Tiers 2, 3 and 4 — 23 items |

The raw output of those four runs is in
[`docs/audit_reports/round1_deepseek-v4-pro_kimi-k3_2026-08-27/`](docs/audit_reports/round1_deepseek-v4-pro_kimi-k3_2026-08-27/),
filed on 26 September 2026. It was never committed at the time, and Windows on this
machine was reinstalled, all drives wiped, on 30 August. On 20 September I searched the git
history, OpenRouter's request logs and a Claude data export, found nothing, and this
paragraph said the output "cannot be recovered" and that no copy "has been found anywhere
else". On 23 September I found it on a USB backup made before the reinstall. The folder's
README gives the hashes, and what they do and do not prove. This README also used to say
the output was published verbatim in `docs/Phase7_Audit_Findings_Complete.pdf`; that PDF
was built from it, never reached the repository, and has not been rebuilt.
[`docs/Phase7_Remediation_Plan.pdf`](docs/) is GLM 5.3's unedited prioritisation of the
findings.

That was not the last audit. Seven more rounds have run since: five from 2 to
13 September — 2 September, two on 5 September, 12 September (GPT-6 Astra) and
13 September (Meta Muse Spark 1.3, plus its own fix-verification pass on the 14th) —
then 30 September (Poolside's Laguna S 2.1, in two runs) and 4 October (Xiaomi's
MiMo-V2.6-Pro, in two runs; on 17 October it also verified the fixes that came out of
round 8's triage). Every raw report that exists is in
[`docs/audit_reports/`](docs/audit_reports/), unedited -- round 2 produced none, as the
next paragraph says. This sentence read "every raw report from every round" until
20 September 2026, which the same paragraph then contradicted. Two of the first five
need saying plainly. Round 2 (2 September) produced no report: every attempt stopped
before writing
one. What survives is Kimi K3's reasoning trace, filed there; a Qwen response from the
same day was never saved. Round 3 (5 September, GLM 5.3 Flash) was not independent. A
chat left on OpenRouter's Auto Router sent it the package meant for another model, and
GLM 5.3 — the same lab — had written this project's Remediation Plan on 28 August, so
round 3 reviewed work carried out under its own lab's plan. Its findings stand on their
own evidence; the round does not count as independent. The other three ran on models
that had never worked on the build. Where a model, or another model from its lab, had
read the project in an earlier chat session, that exposure is cleared by the project's
rule on session exposure (`docs/PHASE7_DECISIONS.md`, "Ruling, 25 December 2026 — what
is no longer needed is deleted …", point 4). A caveat worth stating rather than skipping: several of
these models
cannot confirm their own exact checkpoint from the inside, so "no prior exposure" rests
on the provider's session being genuinely fresh, not on the model itself vouching for
its own identity. Rounds 7 and 8 ran on labs never used on this project before; what
they found, and why neither's ratings count toward opening backtesting, is in the status
table above. Until 27 October 2026 this paragraph said five rounds, which stopped being
true on 30 September.

**The most useful finding did not come from any of them.** After the original audit
closed I built a test harness and ran the engine. It found three things four audit
passes across three models had all missed — including that, as published, the
repository did not start from a fresh clone. None of those audits ran the code; they
read it. A different *method* beat a different *model*.

That has kept being true. The harness has since caught defects the audits missed and
defects the remediation itself introduced, usually on the first run after a change — a
chart renderer drawing charts with no price candles, a `NameError` that killed every run,
and a test that contradicted the design it was written to check.

The reasoning behind the order of the remediation is in
[`docs/Phase7_Remediation_Plan.pdf`](docs/). The roadmap built from it was deleted on
25 December 2026, when its work was long done; git keeps it.

---

## How this was built

Drafted with Claude (Anthropic) under my direction. The rules, the judgment calls, and
the corrections are mine; most of the prose in the documents is not. I have tried to be
exact about that distinction throughout, because the whole point of the constitution is
that nobody — including me — gets to overstate what they did.

Fourteen models have now seen the constitution at various stages: Claude, Copilot,
Gemini, ChatGPT, a second Claude instance in a dedicated reviewer role, Grok, Kimi K3,
GPT-5.6 Luna Pro, GLM 5.3, GLM 5.3 Flash, GPT-6 Astra, Meta Muse Spark 1.3, Poolside's
Laguna S 2.1 and Xiaomi's MiMo-V2.6-Pro. Ten have graded the engine source: Claude,
Kimi K3, DeepSeek V4 Pro, GPT-5.6 Luna Pro, GLM 5.3, GLM 5.3 Flash, GPT-6 Astra,
Meta Muse Spark 1.3, Laguna S 2.1 and MiMo-V2.6-Pro — Luna Pro's own independence for
that round is a separate, weaker claim than the others', for reasons the engineering
log states plainly rather than smoothing over. Until 27 October 2026 these lists
stopped at round 6 and left out GLM 5.3 Flash, round 3's auditor.

One caveat I have to state rather than bury: five models ran through Aider during the
build itself — Claude Sonnet 4, DeepSeek V3, DeepSeek R1, Mistral Nemo and Claude 3
Haiku. Until 29 September 2026 this README named only the first three; OpenRouter's
activity export shows all five. That means DeepSeek's lineage had prior exposure to the
code it later reviewed blind, so Run 1's independence is weaker than it first appears,
and Mistral cannot audit this engine either. Independence is tracked at the lab level,
not the model-version level, because treating a version bump as a reset would make the
safeguard ceremonial.

---

## Installing and running it

[`docs/TESTER.md`](docs/TESTER.md) goes from a computer that has none of it to a first run, on
Windows, a Mac or Linux. It names the version made for a tester; leave `--branch` and the name
after it out of its step 3 for the newest one. GitHub follows the page's commands on a clean
machine of each kind when they change:
[the runs](https://github.com/CaroluxRex1987/phase7-engine/actions/workflows/install.yml).

---

## Running the tests

```
pip install -r requirements.txt -r requirements-dev.txt
pytest
```

Or with `run_tests.py` as the driver instead of pytest (pytest itself must still be
installed — see below):

```
python run_tests.py               # everything
python run_tests.py imports       # one file
python run_tests.py -q            # summary only
python run_tests.py --show-output # don't suppress passing tests' stdout
```

The runner exists to be independent of pytest as the *test driver* — no collection, no
fixtures, no plugins. It is not independent of pytest itself: most test files import
`pytest` at module scope (for `parametrize`, `skip`, `approx` and similar), so it still
has to be installed. An earlier version of this README said the runner needed nothing
but a Python interpreter; `run_tests.py`'s own docstring records the correction
(6 September 2026).

It discards a passing test's output and prints a failing one's, which is not a cosmetic
choice: two defects were found in output that a *passing* test had been burying, and one
of them was a chart renderer failing silently for as long as anyone can tell.

**All tests currently pass** on Linux and Windows; on a Mac one or three fail, known and
harmless ([docs/TESTER.md](docs/TESTER.md), step 7). 1257 with `pandas_ta` installed, 1008 (plus 240
skipped) without it. `run_tests.py` also reports tests it did not run — those written with
pytest fixtures (`monkeypatch`, `tmp_path`, and similar) or parameters, which this
fixture-free runner deliberately doesn't support, since supporting them would mean
re-implementing the part of pytest it exists to be independent of; pytest runs them.
Its own docstring explains the boundary; the count is watched and expected to stay flat
except when a test that takes a fixture is added or removed on purpose, or one is made
fixture-free. Its current
value is written in one place only, `docs/PHASE7_NEXT.md` ("Where things stand, right
now", under "Test suite"), so this page cannot fall behind it.

---

## Repository layout

```
phase7_engine/
├── main.py             entry point
├── live_trading.py     writes a run's decision to a file in an order's form;
│                       sends none (Item 18)
├── test_live.py
├── run_tests.py        fixture-free test runner
├── core/               config, engine_core, panel_render, decision_contract,
│                       decision_log, lineage, code_fingerprint,
│                       threshold_text
├── data/               data_fetcher, validation
├── indicators/         indicators, trend_readings, volume_profile
├── models/             bias_engine, btc_context, decision_model,
│                       entry_model, exit_model, risk_model, signal_router
├── structure/          structure
├── utils/              plotting, decision_log_backup
├── tests/              the suite, plus pinned fixtures and thirteen recorded runs
├── .github/workflows/  what GitHub runs: the tests on every push, and the
│                       installation when docs/TESTER.md changes
├── githooks/           pre-push hook: runs the session handover check;
│                       commit-msg hook: checks the staged tree against the
│                       commit's Verified-Tree line
├── systemd/            the timer that runs ten pairs every four hours, logging only
├── decision_log_backups/
│                       one committed copy of each live decision log and
│                       failure log, kept current by utils/decision_log_backup.py
├── logs/               the live decision log, its candle archive, and a
│                       record of each run that returned an error; runs
│                       on pinned data keep their own in logs/pinned/ —
│                       not tracked, see .gitignore
└── docs/               the constitution, audit record, engineering log, and the
    │                   project's own record (PHASE7_*.md — see below)
    └── build/          the reportlab scripts that generate the PDFs, and the
                        audit, handover-check and measuring tools
```

Twenty-three files across `core/`, `data/`, `indicators/`, `models/`, `structure/`
and `utils/`. Version 1.0 of the constitution, in its description of the audit package,
speaks of "all sixteen modules": that was the count when it was ratified (26 August 2026).
The seven added since are `core/decision_contract.py`, `core/decision_log.py`, `core/lineage.py`,
`core/code_fingerprint.py`, `core/threshold_text.py`, `data/validation.py` and
`utils/decision_log_backup.py`.
`main.py`, `live_trading.py` and `test_live.py` are entry points, not
modules, and sit outside that count. There is no `backtesting/` in the tree yet:
an earlier version was removed during development, and it was deliberately left
unbuilt until the Constitution's own condition for starting it — Items 2, 3, 6 and 18
all Compliant — is met, so that rebuilding it could not repeat the exact failure that
broke this engine's second build. That condition is not met yet — see the Status
table above.

`docs/build/` holds the scripts that generate every PDF in `docs/`, and beside them the
project's tools, among them the audit package builders and send scripts, the session
handover check the pre-push hook runs, and the scripts that count and measure recorded
runs. The PDF scripts are committed so the documents are reproducible from source rather
than existing only as rendered output — the constitution's own reproducibility rule applies
to its own documents too.

The project's working record is two plain-text files in `docs/`:
[`PHASE7_NEXT.md`](docs/PHASE7_NEXT.md) is the entry point — the current state and
what comes next, rewritten each session;
[`PHASE7_DECISIONS.md`](docs/PHASE7_DECISIONS.md) holds the standing rules,
specifications and rulings in force. Git keeps every earlier version of both. A third,
`PHASE7_HISTORY.md`, the dated record up to 24 December 2026, was deleted on 25 December
2026: `git show 8fd6edd:docs/PHASE7_HISTORY.md`. Before 18 September 2026 all three were one
file, `PHASE7_NEXT.md`, so older documents cite that name for content since moved.
What each part of the engine is for, and the recorded run or test that shows that it does
it, is in [`phase7_parts_list.md`](docs/audit_package/phase7_parts_list.md).

---

## Licence

Two licences apply, to different things:

- **Source code** (all `.py` files) — MIT. See [`LICENSE`](LICENSE).
- **Documentation** (everything in `docs/`) — CC BY 4.0. See [`docs/LICENSE`](docs/LICENSE).

If you reuse the constitution or any of the documentation, reproduce this notice:

> Phase-7 Engineering Constitution © 2026 by Viktor Ljungberg
> is licensed under CC BY 4.0.
> To view a copy of this license, visit
> https://creativecommons.org/licenses/by/4.0/

Use it, adapt it, strip out what doesn't apply to you. Attribution is the only condition.
