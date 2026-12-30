# Phase-7 Engine

A structural market-analysis engine for crypto, one pair at a time, built as a personal
project, together with the engineering constitution written to govern it.

This is the third build. The first two broke — the second on backtesting, which took
the live engine down with it. Early in the third I had a formal 44-rule engineering
specification drafted, and had independent AI models review it adversarially rather than
agree with it. That document is in [`docs/`](docs/) and is the main reason this
repository is public.

**One person made this, with AI. Claude, Anthropic's model, wrote most of this build's
code and text. I rule on what the engine should do, mostly by taking or refusing what
Claude suggests, and nothing goes in unless I land it.** Who did what, with the counts, is
in the [AI-Attribution Statement](docs/Phase7_AI_Attribution.pdf).

---

## Status: honest version

| | |
|---|---|
| Constitution | Version 1.1, in force since 24 December 2026; version 1.0 was ratified on 26 August. 44 rules in both, 21 / 7 / 10 / 6. Version 1.1 changes two of them, Items 7 and 16, in the words of a reviewer from another lab, GPT-6 Astra, and repairs text that had gone stale. |
| Independent audits | **Nine so far.** [The table below](#the-audits) says who made each, what came back and what it counts for. The last was round 8, on 4 October. The engine has changed since, most of all by the redesign merged on 22 November; each change is listed for the next full round, which Amazon's Ergo 1.0 is to run and which has not been sent. |
| Engine code | **Seventeen Criticals found, fifteen resolved, two open.** [All seventeen](#the-criticals). The redesign fixed both open ones in the code, and they stay open until the next independent audit has checked the fixes. All sixteen items of the first remediation plan are done. |
| Tests | 1325 pass with `pandas_ta` installed (1056 pass, 257 skip without it). The fixture-free runner (`run_tests.py`) reports 1247 passed, 0 failed, 0 errors and a number not run — the tests written with pytest fixtures or parameters, which that runner deliberately doesn't support and leaves to pytest; see its own docstring. That number is watched, and written in one place only: [`docs/PHASE7_NEXT.md`](docs/PHASE7_NEXT.md), under "Test suite". GitHub runs all three configurations on every push: [the runs](https://github.com/CaroluxRex1987/phase7-engine/actions/workflows/tests.yml). |
| Release gate | **Closed** since 20 October 2026, when I ruled the first of the two open Criticals; it opens when an independent audit has checked both fixes. It was open from 15 September, when the project was tagged `portfolio-v1`, to 5 October, and again from 17 to 20 October. |
| Backtesting | Not yet rebuilt, and closed. What opens it was ruled on 29 September: it may be built only once an independent auditor has rated Items 2, 3, 6 and 18 Compliant (or confirmed the fix of each gap), no Critical or Major finding is open, every other finding is ruled, every fix is confirmed by that auditor, and I declare it; a backtest may be run only once its harness is built and tested and the engine passes a known-good checkpoint. Not met yet: round 8 rated Items 2, 3 and 6 Partially compliant and 18 Compliant, and by my decision of 4 October none of its ratings count toward it. |
| Live trading | Read-only market access only. The engine cannot place orders — enforced by six guards, each verified by injecting its violation. |

**While the gate is closed, no output of this engine may be relied on for a real trading
decision.** It is closed while any Critical against a first-tier rule stands unresolved,
and unresolved means that the fix has not been audited again. That is a statement about
process, not about whether this is a good trading tool. It still hasn't been shown to
predict anything (see below), and running it to look at is fine — acting on it is not.

### The Criticals

Every finding that was rated or ruled Critical. *Resolved* means fixed, and that a later
independent audit has read the code with the fix in it.

| Found | By | What was wrong | Now |
|---|---|---|---|
| 27 August | Kimi K3 | **Item 3, data integrity.** Nothing detected missing candles, duplicates, impossible prices, bad timestamp order or stale data. Gaps were filled in rather than caught. | Resolved |
| 27 August | Kimi K3 | **Item 11, circular reasoning.** One quantity, trend health, was counted at least four times and shown as four agreeing signals. | Resolved |
| 27 August | Kimi K3 | **Item 13, failing safely.** A failed indicator was replaced by a confident constant with no mark on the panel: RSI 50, ADX 25, a *bullish* SuperTrend. | Resolved |
| 27 August | Kimi K3, as a Major; I raised it on 29 August | **Item 6, traceability.** Every run ended by saying that the trade was logged, to a file that nothing wrote. The repair was one line; the consequence was a tool that reported a safety step it had not taken. | Resolved |
| 30 August | GPT-5.6 Luna Pro | **Five.** Abnormal volume passed as valid (Item 3). A daily reading that had failed was shown as neutral (8 and 13). An indicator with no value on the decision candle passed as measured (13). Confidence rested on evidence that the bias had already counted (11). AGGRESSIVE was chosen with no separate look at risk (14). | Resolved |
| 2 September | running the engine on live prices | **A LONG printed over a short plan:** the stop above the price, and three falling targets. | Resolved |
| 12 September | GPT-6 Astra | **Three.** Measured volatility never reached the stop and the targets. Entry quality was scored for the wrong direction. An old indicator value was shown as current. | Resolved |
| 4 October | MiMo-V2.6-Pro, as a Major; I ruled it Critical on 7 November | **Item 14, risk is not conviction.** The risk regime read ADX, a measure of trend strength. It never decided a live run. | Resolved |
| 5 October | a review that I had Claude write beside round 8 | **Item 14.** The stop's distance depended on how convinced the engine was of its direction. | Resolved |
| 4 October | MiMo-V2.6-Pro, as a Major; I ruled it Critical on 20 October | **Item 11.** The daily trend could move a setup between LONG and CONSERVATIVE LONG. | **Open.** Fixed on 22 November |
| 25 October | Claude, by the precedent of that ruling | **Item 11.** So could a bonus for agreeing with the trend that the direction already comes from. | **Open.** Fixed on 22 November |

Until 27 December 2026 this page counted nine resolved. It had left out the audit of
30 August with its five, and the one of 2 September.

**What the engine does now.** A failed indicator drops its column, and the run goes on,
marked as degraded, with the missing input named. A degraded run cannot authorize a trade;
a failed reading that no gate uses is recorded and refuses nothing. There is no weighted
sum any more: the direction is EMA50's slope and the order of the two EMAs, every other
factor is a gate that can only refuse a trade, and the one score left, entry quality, is
printed beside the distances it is computed from. On 28 December 2026 I had one gate taken
out: it asked the last five closes to lean the trade's way, while the engine looks for a
pullback, in which they lean the other way. Each run records its decision, hashes its
input and keeps the raw candles for ninety days, so that a decision can be checked against
its own evidence.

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
plainly rather than implied away, so it is stated here.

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
  produces the findings; Claude answers each of them adversarially, including every finding
  against its own work; and where the two disagree, it comes to me to adjudicate rather
  than being resolved inside either party's head.

There is also an [engineering log](docs/Phase7_Engineering_Notes.pdf) recording decisions
as they were made, including the ones that were wrong and were corrected. Entries are never
rewritten — corrections are appended as new entries that reference the old ones by number.
The mistakes are still in there on purpose. It stops at 24 December 2026, but for
milestones; decisions since then are in [`PHASE7_DECISIONS.md`](docs/PHASE7_DECISIONS.md).

---

## The audits

| When | Auditor | What came back | Independent? |
|---|---|---|---|
| 27 August, run 1 | DeepSeek V4 Pro | From the source alone, not told that a standard existed: ten findings. | Not by the rule below: other DeepSeek models had worked on this code |
| 27 August, runs A to C | Kimi K3 | On all 44 rules: 21 Compliant, 17 Non-compliant, 6 Unknown. | Yes |
| 30 August | GPT-5.6 Luna Pro | On all 44 rules: fifteen findings, five of them Critical. | Yes, by the rule below |
| Round 2, 2 September | Qwen3.8-Max, then Kimi K3 | No report. The constitution never reached them in a form they could read, and they stopped. | — |
| Round 3, 5 September | GLM 5.3 Flash | Eleven findings, all Minor. A chat left on automatic routing sent it the package by accident. | **No:** its lab had written the plan that the fixes followed |
| Round 4, 5 September | Kimi K3 | Seven findings, none Critical. | Yes, by the rule below |
| Round 5, 12 September | GPT-6 Astra | Twelve findings, three of them Critical. | Yes, by the rule below, but for one gap |
| Round 6, 13 September | Meta's Muse Spark 1.3 | Three findings, none Critical. It checked their fixes the next day. | Yes |
| Round 7, 30 September | Poolside's Laguna S 2.1 | Two runs. An auditor is scored on four known defects, and it found none of them either time, so none of its ratings count. | Yes |
| Round 8, 4 October | Xiaomi's MiMo-V2.6-Pro | Two runs: none of the four, then two, with ten findings. I sent those to triage and decided that its ratings do not count toward opening backtesting. On 17 October it verified the fixes. | Yes |

**What counts as independent,** since 2 September. A model from a lab that has worked on this
code never does: independence is tracked at the lab, not the version, because treating a
version bump as a reset would make the safeguard ceremonial. A model that has only read the
project in an earlier conversation counts again in a fresh one, where its provider does not
train on what it is sent (`docs/PHASE7_DECISIONS.md`, "Ruling, 25 December 2026 — what is no
longer needed is deleted …", point 4). The gap in round 5: ChatGPT had read a draft of the
constitution in August, and whether OpenAI trains on that chat is not on record. Several of
these models could not name their own version from the inside, and round 8's called itself
Claude; which model answered rests on the provider's record, not on the model's word.

**The raw reports** are in [`docs/audit_reports/`](docs/audit_reports/), unedited, but for
30 August's, which is
[`docs/audit_package/luna_pro_audit_report.md`](docs/audit_package/luna_pro_audit_report.md).
Of round 2 only Kimi's reasoning is left. The first audit's were lost in August and found
again on a backup in September; that folder's README says what their hashes prove and what
they do not. [`docs/Phase7_Remediation_Plan.pdf`](docs/Phase7_Remediation_Plan.pdf) is
GLM 5.3's unedited plan for the first audit's findings.

**The most useful finding did not come from any of them.** After the first audit I had a
test harness built and the engine run. That found two defects that four audit runs by two
models had missed, and showed that a third, which run 1 had seen and taken for harmless,
kept the published repository from starting at all on a fresh clone. None of those audits
ran the code; they read it. A different *method* beat a different *model*.

That has kept being true. The harness has since caught defects the audits missed and
defects the remediation itself introduced, usually on the first run after a change — a
chart renderer drawing charts with no price candles, a `NameError` that killed every run,
and a test that contradicted the design it was written to check.

---

## How this was built

Claude wrote most of this build's code, its tests and its text. The first code came out of
sessions in Aider with five models: Claude Sonnet 4, DeepSeek V3, DeepSeek R1, Mistral Nemo
and Claude 3 Haiku. From 7 to 9 September Grok wrote a sweep of fourteen small fixes and two
patches more. So no model of DeepSeek's, Mistral's or xAI's can audit this engine, and none
of Anthropic's.

The rulings are mine, and how I make them has changed. The order used to be that I wrote my
position first and Claude criticised it. Since October I have mostly agreed to what Claude
suggested, and the technical decisions have been Claude's, each marked mine to reverse. The
entries in [`PHASE7_DECISIONS.md`](docs/PHASE7_DECISIONS.md) have said which it was since the
end of September. I try to be exact about that, because the whole point of the constitution
is that nobody — including me — gets to overstate what they did.

Fourteen models have read the constitution: Claude, a second Claude instance as a reviewer,
Copilot, Gemini, ChatGPT, Grok, Kimi K3, GPT-5.6 Luna Pro, GLM 5.3, GLM 5.3 Flash,
GPT-6 Astra, Muse Spark 1.3, Laguna S 2.1 and MiMo-V2.6-Pro. Ten have graded the engine's
source: the auditors in the table above but for Qwen, with GLM 5.3 and Claude.

---

## Installing and running it

[`docs/TESTER.md`](docs/TESTER.md) goes from a computer that has none of it to a first run, on
Windows, a Mac or Linux. It names the version made for a tester; leave `--branch` and the name
after it out of its step 3 for the newest one. GitHub follows the page's commands on a clean
machine of each kind when they, the code or a test change:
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
harmless ([docs/TESTER.md](docs/TESTER.md), step 7). 1325 with `pandas_ta` installed, 1056 (plus 257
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
