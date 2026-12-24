# Next step — read this first

*24 December 2026, in the session that opened at 16:21 that day, on Opus 5.6. Written by the
commit that follows `69409f6`: **Item 16's list is written** (DECISIONS, "Decision, 24 December 2026 —
Item 16's list …"): `docs/audit_package/phase7_parts_list.md` says what each part of the engine is
for and which recorded run or test shows that it does it, and a test makes the comparison. **It
found three rules that cannot change an outcome** (entry 88, Viktor's). No engine file changes.
**What the Constitution says is read in `docs/Phase7_Constitution_v1.1_full_text.txt`**, not in the
audit copy. Both duties v1.1 brought are now carried out; what Item 16 calls findings the list names.
**The project runs on Ubuntu since 22 December** (DECISIONS, "Decision, 22 December 2026 — the
project runs on Ubuntu …").
**The repository is `/home/msi/phase7_engine`**, a full clone with LF files; the files
kept outside it are in `/home/msi/Phase_7_Engine_Random_Files`; **every command uses
`/home/msi/phase7_venv/bin/python`**, Python 3.12.10 with the pinned requirements. A dated
record that names `E:\phase7_engine` or `G:\Phase_7_Engine_Random_Files` means those two
folders before the move. **The forward measurement goes on** by a systemd user timer
(`systemd/`), first run at 06:05 on 22 December.
It was paused from 10:01 on 22 December until 23 December, eight runs, and goes on since
18:05 that day (Open items).
**`69409f6`'s landing** was checked on 24 December at 17:53, off his disk and on GitHub, and holds.
**Next, Claude's:** nothing before the send itself (Open items, "Claude's, before Amazon's send").
**Next, Viktor's, none of it urgent:** entries 81 and 88; whether the four-hourly run moves to a rented server; Item
20's gap; and, when the send is near, whether the changed text of rev 10 goes back to an outside
reviewer (paid). **Rev 10 is not sendable.** A paid step waits for Viktor's yes to that step.
`code_hash` stays `e8a764c0eca754de263ef57e5d6369472afe60643e247f6710d5f9fde54e5db2`; the forward
measurement's first run on it, 18:05 on 24 December, wrote all ten pairs (Open items).
The counts are 1258 tests, six more than at `69409f6`. With `pandas_ta` 1258 passed, without it
1010 passed and 239 skipped (the new file is skipped whole), and `run_tests.py` 1189 / 0 / 0 with 31
not run (Linux sandbox). `run_hash` and the golden snapshots do not move.
**The patch-delivery skill** is current with DECISIONS at `d13f2ba`: eight entries added since, one
by this commit, and none changes a procedure that is not in it already. An edit to it was proposed
on 24 December (a rehearsal runs in a new `mktemp` folder and never sets git config). **Entry 76**
moves before the audit only if Viktor says so (his, Open items).
**Found on 20 December at 01:07, by Viktor:** `entry17_gate5_measurement_v1.md` is in
neither the repository nor the Random Files folder; Open items. **The tester
gets a version on 10 January 2027, labelled not yet re-audited; the range-trading mode
(entry 10) moves after Amazon's audit** (DECISIONS, "Ruling, 19 December 2026 — the tester
gets a version on 10 January 2027 …"). On 10 January the release gate stays closed, and the
audit is late January at the earliest, more likely February (DECISIONS, "Correction,
19 December 2026 — the 10 January plan …", Claude's estimate, not measured). The redesign is
built and merged (THE REDESIGN'S BUILD, below), and `master` runs it. `origin/redesign` is
still on GitHub: deleting it is his call. **The Engineering Notes** are current through Entry
#362, `0259ad1` (v1.48), and six commits behind: `d13f2ba`, `1498e36`, `8068bc8`, `dbce477`,
`69409f6` and the one that writes this line. The two that regenerated them, `9adadc9` and `cfc1726`, get no entry (Entry #144).
**The backup:**
`fd1d53f`'s copies hold the live records written before 02:00 on 22 December; a push
before about 29 December is not stopped for the backup (read from the rule, not run). The
lines this commit removed from the version at `69409f6` are in HISTORY, which points to
that whole version in git.
Viktor's open calls are in Open items.
This file is the project's current-state entry point: it states only what is true right
now and what to do next, and is rewritten each session, not appended to. Standing
rules, ratified specifications and rulings in force live in docs/PHASE7_DECISIONS.md.
The dated record — every line a rewrite of this file removes (since 4 November;
each whole previous version before that) — lives in docs/PHASE7_HISTORY.md. A
citation of this file written before the
18 September 2026 split — in the Engineering Notes, audit reports, handovers or any
other dated record — refers to content now in one of those two files; dated records are
not edited to say so (DECISIONS, "Ruling, 20 September 2026 — dated records are not
edited to follow a move").*

*Each code commit updates this file's own lines for its own landing, in the same
commit, so the file does not fall behind the tip.*

## THE REDESIGN'S BUILD — done and merged

**Seven stages on `redesign`, then the merge** (DECISIONS, "Decision, 14 November 2026 —
the redesign's code is cut into six stages; what stage 1 is", Claude's, amended by
"Ruling, 17 November 2026 — the redesign's build is seven stages …", Viktor's). Every
stage leaves the engine running and the three suites green, with a
live run from `E:\phase7_redesign` before its commit; each golden leaf moves once, to
its final value, but for `run_hash` and the archive path, which are digests and move
with what they hash.

1. **Inputs — landed, `6038283`.** `quote_volume` is
   kept by the fetch, checked by validation when a frame carries it, and so is in the
   input hash, the archive and the record's decision-bar row; the committed pinned
   set's `AEROUSDT_4h.csv` and the golden test's own set carry it as volume × close.
   H5's flat-candle fix is in. Entry 58's print helper, `core/threshold_text.py`, is
   in and nothing calls it. No decision reads any of it.
2. **Direction — landed, `c012e5b`** (DECISIONS,
   "Decision, 14 November 2026 — stage 2 of the redesign's build: what it is, six
   readings made building it, and three more errors in the draft"). `bias.raw` is
   EMA50's slope and the order of `EMA_20` and `EMA_50` (`models/bias_engine.py`,
   `direction_from_emas`), for the asset and for BTC; `bias.detailed` is the same
   word and `bias_label` is gone; the risk plan takes a side, not a score; the floor
   is the NEUTRAL direction, with its own sentence, and `MIN_ACTION_BIAS` is gone;
   the state file's key is `raw_bias`; the record gains `lineage.direction` and
   `lineage.risk_inputs.side`. Its live run is recorded in its commit message.
3. **Gates 6 to 8 — landed, `5e7e429`** (DECISIONS,
   "Decision, 15 November 2026 — stage 3 of the redesign's build: gates 6 to 8,
   eight readings made building them, and what the draft got right and wrong").
   No LONG while the daily trend is BEARISH (gate 6) and the decision candle's
   `quote_volume` at least `LIQUIDITY_FLOOR_USDT`, 10,000 (gate 7), are blockers
   on the confirmation signal's list, each with a label of its own, NO-TRADE
   (MACRO AGAINST) and NO-TRADE (THIN MARKET); the label a refused side takes is
   the first gate's, in order, that it does not pass, recorded as
   `entry.long_signal_refusal` and `entry.short_signal_refusal`. Gate 8 follows
   the signal: the decision candle closes beyond its open and the previous
   close, on a volume strictly above the median of the
   `TRIGGER_VOLUME_LOOKBACK`, 20, candles before it, or the action is WAIT. A
   frame without `quote_volume` is a degraded run. The panel prints TURNOVER,
   TRIGGER and TRIGGER VOLUME under STATUS. **The golden decision is a WAIT at
   gate 8.** Its live run is recorded in its commit message.
4. **Entry quality, the tiers and gate 9 — landed, `ebd98e50`** (DECISIONS, "Decision, 15 November 2026 — stage 4 of the redesign's
   build: entry quality D + H, the tiers, gate 9 and the second pinned decision
   …"). Entry quality is **D + H**: `80 × max(0, 1 − d / 3)` for the close's
   distance from the EMA band's midpoint in ATRs, plus `20 × max(0, 1 − h / 2)`
   for its distance from the HVN, with no multiplier and no clip. A part whose
   input is missing is NOT MEASURED — the score is None, the run is degraded with
   the input named, and gate 9 answers WAIT — never a neutral value. STATUS is
   the close's position against the band (INSIDE / ABOVE / BELOW THE BAND),
   printed from `entry.close_inside_band`, which is what AGGRESSIVE reads.
   **Gate 9 is the ladder's last gate**, after gate 8, and the only place a tier
   is chosen: at or above 70 an upper tier, AGGRESSIVE with the close inside the
   band and a NORMAL or LOW regime; at or above 50 CONSERVATIVE; under 50 a WAIT.
   `_determine_final_action` answers gates 0 to 2 and returns the bare side, so
   no sentence before gate 9 names a tier. H1's branch is gone. The second
   pinned decision is committed: `tests/fixtures/ohlcv_trade_4h.csv`, seed 32,
   with a snapshot of its own that pins a LONG. **The golden decision is
   unchanged — still a WAIT at gate 8.** Its live run is recorded in its commit
   message.
5. **The removals — landed, `f6fff24a`** (DECISIONS,
   "Decision, 15 November 2026 — stage 5 of the redesign's build: the removals —
   trend health, confidence and EV, validation, the exit watch's two flags and
   the weighted sum …"). Five groups go, and with them **sixty-six leaves of the
   record**: the weighted sum (`calculate_dynamic_bias`, its six `WEIGHT_*`,
   `RAW_BIAS_THRESHOLD`, `bias.score`, `lineage.bias_components`'s thirty-four
   and seven `module_constants`); confidence and EV (`_compute_confidence`,
   `_compute_ev`, `AVG_REWARD_R`, `EV_BREAKEVEN_BAND_R`, `risk.confidence_score`,
   `risk.ev_r`, `risk.assumed_win_rate`, `risk.avg_reward_r`); trade quality
   (`_compute_trade_quality` and `risk.trade_quality_proposed`, which was
   `entry.score` under a second name); validation (`volume_agreement` whole,
   `macro_agreement` reduced to its note, `risk.validation_score`,
   `risk.validation_state`, `risk.validation_note`); trend health
   (`indicators/trend_health.py` keeps ADX, the divergence and its degraded
   inputs and loses the score, the exhaustion flag, the continuation and
   reversal readings, `momentum_mode` and `trend_direction` —
   `trend.trend_health`, `trend.exhaustion`, `trend.momentum_mode`,
   `trend.trend_direction` and `btc_context.trend_health`); and the exit watch's
   exhaustion and reversal flags. **One leaf is added, `macro_note`**, a
   top-level sentence beside `macro_bias`: the macro note the draft's section 4
   keeps on the panel needed a home in the record to reach it.
   `explanation.reasons` moves again — three sentences go — and the panel loses
   its TREND, VALIDATION, CONFIDENCE and TRADE QUALITY lines and its Validation
   Notes section, gaining MACRO NOTE under MACRO TREND. **The degraded run's cap
   goes with what it capped**, and `DEGRADED_CONFIDENCE_CEILING` with it.
   `docs/build/indicator_overlap.py` is **deleted**: every variant it compared
   zeroed one of the weights. **Both golden decisions are unchanged** — the
   clean fixture's WAIT at gate 8 and the trade fixture's LONG, with
   `exit.action` and `explanation.summary` not moving on either. Its live run is
   recorded in its commit message.
6. **Reconciliation — landed, `4d2a036a`; no code**
   (DECISIONS, "Decision, 17 November 2026 — stage 6 of the redesign's build: the
   reconciliation …"). The draft's §13 and §14 against what stages 1 to 5 built, written
   into the draft's version 15 as §18, with §13 and §14 left as they were. **§13:** the
   golden snapshot went from 227 leaves at `e69d5bb` to 165 — 88 removed, 26 added, 14
   moved, against a predicted 85, 15 and 2 renamed — and every difference is one an
   earlier stage had already recorded. **§14:** 376 of its 467 verdicts matched what
   happened and 91 did not, 47 of those being tests it had rewritten that needed no
   edit; of the 407 tests it set aside, 12 moved. The held-back defects' replacements
   were ruled (below). Its live run is recorded in its commit message.
7. **The two unread columns and the module's name — landed, `4200f3b`**
   (DECISIONS, "Decision, 21 November 2026 — stage 7 of the redesign's
   build …"). `EMA20_Slope` and `VWMA` are no longer computed (Item 16), and
   `indicators/trend_health.py` and `compute_trend_health` are
   `indicators/trend_readings.py` and `compute_trend_readings` (round 8's F8); README's
   four stale passages and its test counts are rewritten. **Both golden decisions are
   unchanged**, each
   losing two leaves of `lineage.indicators_at_decision_bar`, 19 to 17, and nothing
   else. Its live run is recorded in its commit message. **Then the branch's last
   commit, the one that writes this file, and the merge** (below; the patch-delivery
   skill's section 11).

**The branch's `code_hash`:** `c4e45d7a…` since stage 7, `85c4c826…` at stages 5 and 6,
`322cdf66…` at stage 4,
`b8afef79…` at stage 3, `43d15cbb…` at stage 2, `a3d499df…` at stage 1,
`816d4951…` on `master` until the merge, `7034af1`, which brings `c4e45d7a…` to it, and
the BLESS commit moves it to `10402051…` (below); the branch's
last commit changes no `.py` file and moves nothing (`c4e45d7a…` on the tree before it
and on the tree after it, computed on both in the Linux sandbox under Python 3.12.3).
Computed in the Linux
sandbox on both trees at each stage; stage 1's to stage 4's are also on their live
records. Stage 5 moved the fingerprint of exactly the ten engine modules it
edited and of no other file, which was checked file by file rather than inferred
from the top-level hash; `docs/` and `tests/` are excluded by directory, so
deleting `docs/build/indicator_overlap.py` and six test files moves nothing. **Stage 6
changes no engine file and moves no hash:** `85c4c826…` on the tree before it and on the
tree after it, computed on both in the Linux sandbox under Python 3.12.3. **Stage 7 moves
the fingerprint of exactly five paths:** `core/engine_core.py`,
`indicators/indicators.py`, `data/validation.py` (its all-zero-volume message is a
string literal) and the rename, `indicators/trend_health.py` out and
`indicators/trend_readings.py` in; the six engine files it changes in comments or
docstrings only move nothing. Checked file by file in the Linux sandbox under Python
3.12.3, with `85c4c826…` read on the unchanged tree first.

**Ruled on 17 November, at stage 6** — both Viktor's, each by agreeing to Claude's
suggestion and not by writing his position first:

- **The build is seven stages** (DECISIONS, "Ruling, 17 November 2026 — the redesign's
  build is seven stages …"). Stage 6 changes no code; stage 7 makes the two code changes
  stage 5 left, on the branch, before the merge. Claude's reasons: both changes move
  `code_hash`, and by his ruling of 08:55 on 11 November the task counts a version from
  its first run, so landed after the merge they would discard the merged version's first
  counts; and the reconciliation should not share a commit with test movement of its
  own. **His "Agree." at 07:14 followed two suggestions; Claude read it as covering both
  and said so before building.** His to correct.
- **The held-back defects' replacements are H6, H7 and H8** (DECISIONS, "Ruling, 17
  November 2026 — the held-back defects' replacements are H6, H7 and H8 …"), so Amazon's
  audit is scored on H3 and these: `_safe_float` in `models/decision_model.py`, which
  nothing calls since stage 5; `render_panel`'s `trend` local in `core/panel_render.py`,
  which nothing reads since stage 5; and `DecisionModel`'s docstring, which gives
  `evaluate()` a `trend` input it no longer takes. Each is on the list ("Found after 22
  September", its last entries) and left as it is until after the audit. **Owed with it:
  a held-back defect that can move a reading**, which H5 could and none of the four can.
  **Searched again by stage 7, in the tree as it will merge, and one was put to
  Viktor; ruled at 16:26 on 25 November not to join the list** (DECISIONS, "Ruling,
  25 November 2026 — the daily-frame find does not join the held-back list …"): it
  touches Item 3, so it is entry 67 on the list, to be fixed with entry 61 (after the
  audit, until the ruling of 17 December put both right after entry 2),
  and the set stays H3, H6, H7 and H8, with the gap recorded.

**Ruled on 21 and 22 November, in the merge session** — both Viktor's, each by agreeing
to Claude's suggestion and not by writing his position first:

- **BLESSUSDT** (DECISIONS, "Ruling, 21 November 2026 — BLESSUSDT is run by command
  until the merge …", made at 23:48 on 21 November in the session before this one). He
  runs BLESSUSDT by command, `'BLESSUSDT'` after `'main.py'` in the live-run one-liner's
  `sys.argv`; one small commit after the merge makes it `config.SYMBOL`'s default and
  makes the panel's price decimals follow the price (BLESS is about $0.0138; the panel
  prints four decimals), measuring `code_hash`, the golden runs and any test expecting
  AEROUSDT, and re-checking H6, H7 and H8, `core/panel_render.py` being H7's file; the
  forward measurement's ten pairs stay as they are.
- **One window for the merge and the BLESS commit** (DECISIONS, "Ruling, 22 November
  2026 — the merge and the BLESS commit land inside one four-hour window …", 00:02). The
  BLESS commit moves `code_hash` (`core/config.py` and `core/panel_render.py` are
  fingerprinted), and the task counts a version from its first run, so both are pushed
  between two of the task's runs; if that cannot be done, the session stops before the
  merge, never between them. The task's last run read off his disk started at 22:05 on
  21 November. None ran after it until 14:05 on 22 November (his computer was off
  overnight). The merge, redone at 13:53:50, was uncommitted in the working tree for
  that run, which therefore recorded `c4e45d7a…` (above). The BLESS commit follows
  before the run of 18:05, so the gap is that one run.

**Stage 6's three corrections to what stage 5 recorded about the two columns** (the next
heading's first bullet, as stage 5 wrote it, said removing a column "moves the struct
input hash, `run_hash` and the nineteen `indicators_at_decision_bar` leaves"). Read in
the code at `f6fff24a`, not run: the struct input hash is of the frame copied before any
derived column exists (`core/engine_core.py`, line 581), so it does not move; `run_hash`
does not move, `VWMA_LENGTH` staying in the fingerprinted configuration because the
volume-spike guard still reads it; and two leaves leave `indicators_at_decision_bar`, 19
to 17, the other seventeen keeping their values. The removal costs two golden leaves and
`code_hash`. **One consequence no record had named:** `VWMA` is in the sweep that drops
an unusable column and degrades the run, so a frame whose VWMA cannot be computed is a
degraded run today and will not be, on that account, once the column is gone. Stage 7
predicts and measures all of it.

**Measured by stage 7, and held** (Linux sandbox, Python 3.12.3): two leaves leave
`indicators_at_decision_bar` on each golden run, `EMA20_Slope` and `VWMA`, and no leaf is
added or moves, so neither input hash, nor `run_hash`, nor either action moves; and the
behaviour change holds, for the macro frame as well as the 4h frame, which stage 6 did
not name. With the last twenty candles' volume zeroed on the pinned series, the run was
degraded ("VWMA" and "macro VWMA" named), not authorized, and a WAIT before stage 7, and
is clean and a WAIT at gate 8 after it. The stage's entry has the scope as measured.

**Closed by stage 7, from stage 5's list:**

- **The two indicator columns read by nothing, `EMA20_Slope` and `VWMA`, are no longer
  computed** and are gone from `lineage.indicators_at_decision_bar` (Item 16, by
  Viktor's ruling of 17 November). `tests/test_no_dead_columns.py` holds them among the
  deleted columns.
- **`indicators/trend_health.py` and `compute_trend_health` are
  `indicators/trend_readings.py` and `compute_trend_readings`** (round 8's F8) —
  Claude's choice of name, Viktor's to reverse. The module's header names its old name,
  so the dated comments elsewhere that cite `indicators/trend_health.py` resolve; the
  present-tense ones were changed. Every value it returns is the same.

**Found by stage 7, and not fixed:**

- **`config.VWMA_LENGTH` names a window that measures no VWMA.** It is read only as the
  volume-spike guard's window now. Renaming it moves `run_hash` and the record's config
  block, it being in `FINGERPRINTED_CONFIG`, which the ruling of 17 November did not
  give stage 7; recorded in `indicators/indicators.py` beside the guard. Can move no
  number. **17 December: renamed `VOLUME_SPIKE_WINDOW`** by the commit after `deddb2e`
  (DECISIONS, "Ruling, 17 December 2026 — wave 3 …").
- **README's test counts were stage 4's** (1061, 873 / 177, 992): stages 2 to 4 brought
  them current and stage 5 did not, and stage 6's handover check, which found the four
  passages, did not name them. Brought current by stage 7 — a fifth passage, Claude's
  addition, Viktor's to remove. README's "Two Criticals open" row is left as it is: it
  states the audit's and the gate's position in his voice, which the merge does not
  change until Amazon's audit.

**Left for a later stage on purpose, by stage 5** (the entry's readings, and
what it weakens):
- **Entry 58's helper still has its edge, found by stage 3 and not fixed:** a
  value equal to a line that needs more than two decimals prints above it. It
  cannot fire at gate 9's two lines, 70 and 50, which have no decimals, and a
  test holds that. No constant line in the engine has decimals.
- **The HVN is a bin's midpoint,** so `h` is known only to half a bin either way
  and entry quality to about ±2 to ±4 points. H5's fix, in since stage 1, removes the
  known defect that puts volume in the wrong bin; its replacement as a held-back defect
  was ruled at stage 6, with H1's and H2's (above).

**Closed by stage 5, from stage 4's list:**

- **The four numbers the panel printed that no gate read are gone** — trend
  health, confidence, EV and validation, with `validation_score`,
  `validation_state` and `validation_note`. The panel now prints no score the
  decision does not use.
- **`docs/build/indicator_overlap.py` is deleted rather than rebuilt.** Every
  variant it compared zeroed one of the six weights, so with the sum gone it has
  a baseline and nothing to compare it with; its headline figure, that removing
  the four disputed bias factors cut trade actions by 35.5%, is a measurement of
  a design that no longer exists. Whether the overlap question is worth asking
  again of the redesign's own path is new work, after the merge, and is named as
  such rather than smuggled in as a rebuild. `tests/test_indicator_overlap_tool.py`
  goes with it.

**Left for a later stage on purpose, by stage 3** (the entry's readings 1, 6 and 8):

- **The ladder's tiers were trend health's.** Closed by stage 4: they are entry
  quality's, at gate 9, and `explanation.reasons` moved there as this entry said
  it would. Gate 8's sentence, the summary it gives and the golden action did
  not move, which is what its reading 1 ruled of them.
- **Entry 58's helper has an edge, found and not fixed:** carried above, by
  stage 4, which prints entry quality against 70 and 50 through the helper.
- Hand-built test records that reach a trade carry a trigger that holds, by a
  constant in six files; stage 4 did the same for entry quality's inputs, by
  giving each such record a quality and a `close_inside_band`.

**Left for a later stage on purpose, by stage 2** (the entry's reading 1):

- **The weighted sum is still computed, and decides nothing.**
  `calculate_dynamic_bias`, its six weights, `RAW_BIAS_THRESHOLD`, `bias.score` and
  `lineage.bias_components` stay until stage 5, because confidence is the score's
  size and confidence leaves there; removed now, `risk.confidence_score` and its
  sentences would move twice. The label the sum returns is discarded, and it is no
  longer computed for BTC. **Until stage 5 a run on this branch can print a trade
  above a low confidence**, and its `bias.score` explains no direction.
- `docs/build/indicator_overlap.py` follows the engine's path, so its variants of the
  sum's weights now move the score and no action; it goes, or is rebuilt, with the
  sum in stage 5.
- Six test files still build decisions by hand with the label `BULLISH CONFIRMED` or
  `BEARISH CONFIRMED`, which the engine no longer writes
  (`test_an_absent_value_is_not_a_reading.py`, `test_btc_correlation_alignment.py`,
  `test_btc_is_reference_only.py`, `test_direction_source.py`,
  `test_each_reading_is_printed_once.py`, `test_router_btc_seam.py`). Each passes:
  the panel and the ladder print or ignore the word. The draft's section 14 has each
  rewritten or held in a later stage.

**Left for a later stage on purpose, by stage 1:**

- H5's replacement as a held-back defect: ruled at stage 6, with H1's and H2's — H6, H7
  and H8 (above).
- Stage 1's other three are closed by stage 3: an absent `quote_volume` is a
  missing input, and the test that held the old behaviour is moved
  (`tests/test_gates_6_to_8.py::test_on_the_engine_path_a_frame_without_quote_volume_degrades_the_run`);
  three engine modules print through the helper, and the test that held "none
  yet" now holds that list; and F is a constant, with a test that the golden
  series' smallest `quote_volume`, 10,650.0211, is at or over it.

**Stage 5's readings that are Viktor's to reverse** (all are; these five change
what a run prints or does beyond the rulings' own words, and the first changes
what one of his own rulings does):

- **The degraded run's cap is gone, and so is the clause it served.** The ruling
  of 29 August 2026 says "confidence and trade quality must be reduced
  accordingly"; both quantities leave the record here, so there is nothing left
  to reduce. Capping the one surviving score, entry quality, was **refused**: it
  is printed beside the D, the H and the two ATR distances it is computed from,
  so a capped value would contradict its own arithmetic on the same screen. The
  ruling's load-bearing sentence — a degraded result does not by itself
  authorize trading — is unchanged and is enforced by the NO-TRADE conversion
  and `degradation.trading_authorized`, which is stronger than any ceiling.
  **What it weakens: a degraded run's entry quality is now reported uncapped**,
  beside a refusal and a named missing input.
- **`risk.trade_quality_proposed` leaves the record**, which the draft's §13.2
  has moving rather than removed. It was `entry.score` under a second name, and
  the only thing distinguishing them was the cap above.
- **The macro note is recorded as a new top-level leaf, `macro_note`.** The
  draft's §4 keeps the note "on the panel as information beside gate 6" while
  `validation_note` leaves the decision; a sentence cannot reach the panel
  without travelling in the decision object, so it needed a home, and `risk` —
  where `validation_note` was — is the wrong block for a macro reading. §13.3
  does not list it. The router reads it directly rather than with a fallback: a
  note has no equivalent of the word UNKNOWN.
- **`models.bias_engine` leaves `FINGERPRINTED_MODULES` entirely** rather than
  staying as an empty entry, which is the open question §13.3 recorded. An empty
  dict beside the others would read as "this module has fingerprinted constants
  and none could be resolved".
- **The panel loses four score lines and a section, and gains one line.** TREND,
  VALIDATION, CONFIDENCE (decision) and TRADE QUALITY / Proposed Entry go with
  their readings, and the Validation Notes section at the foot of the panel goes
  with the volume note; MACRO NOTE prints under MACRO TREND. ENTRY QUALITY, with
  D, H and their two ATR distances, is the only score the panel prints.

**Stage 4's readings that are Viktor's to reverse** (all ten are; these five
change what a run prints or does beyond the rulings' own words):

- **Gate 9 is a gate of its own and runs last**, after gate 8, so a low quality
  beside an earlier failure is that gate's refusal and not gate 9's; and the
  tier is derived only once every earlier gate has passed.
- **No sentence written before gate 9 names a tier.** The refusals of gates 3 to
  7 read "No earlier gate refused the long, but …", as gate 8's does.
- **H1's branch is removed here rather than in stage 5**, with the ladder it
  belongs to; its three fields stay in the record until stage 5.
- **An entry quality that was not measured is None, in one spelling**, in the
  entry block, in `risk.trade_quality_proposed` and in the contract — not NaN
  and not zero, because zero is a real reading.
- **The summary of a plain LONG or SHORT names gate 9's sentence**, not gate
  2's. Found by running the second pinned decision before this commit.

**Stage 3's readings that are Viktor's to reverse** (all eight are; these four
change what a run prints or does beyond the rulings' own words):

- **A gate that could not be measured blocks, under the label SIGNAL UNCONFIRMED**
  for gates 6 and 7, and as a WAIT with its own sentence for gate 8; the run is
  degraded as well. It is never called MACRO AGAINST or THIN MARKET.
- **Under NEUTRAL no trigger is read:** `entry.trigger` is null and the panel says
  there is no side to read it for.
- **Two record fields and three panel lines the draft does not have:** the two
  `*_signal_refusal` labels, and TURNOVER, TRIGGER and TRIGGER VOLUME.
- **Gate 8's sentence prints the volume and its median and no price.**

**Stage 2's readings that are Viktor's to reverse** (all six are; these three change
something he ruled or would see):

- **B9's read is removed** (his ruling of 15 October). BTC's label no longer reads
  BTC's SuperTrend, so a failed one no longer takes the BTC section; a BTC direction
  that could not be measured does.
- **Under NEUTRAL the plan is drawn as a long's**, a fixed stand-in where the sum's
  sign was. The risk check reads only the stop's distance; the panel prints no plan.
- **The PLAN line under NEUTRAL** keeps the wording he ruled on 27 September and
  loses "(score X, inside ±20)".

**The draft's errors, as each stage found them; reconciled at stage 6 in the draft's
version 15, §18, which leaves §13 and §14 as they were written:**

- *Stage 1.* §5 has the golden run's `quote_volume` come from
  `docs/build/make_pinned.py`; the golden test derives its series from
  `tests/fixtures/ohlcv_clean_4h.csv` and never reads that script's output. Stage 1
  added the column in both places by one rule.
- *Stage 2, the same error again.* §2 and §13.2 have `btc_context.raw` flip from
  BEARISH to BULLISH on the golden run, computed from the committed
  `BTCUSDT_4h.csv`. The golden run's BTC series is the clean fixture reversed, and on
  it the rule gives BEARISH: `btc_context.raw` does not move, and
  `btc_context.detailed` moves to BEARISH. **Before each stage, every figure the
  draft gives for the golden run is recomputed from the golden test's own three
  series, not taken from §13;** done before stage 3 and before stage 4 (below),
  and owed before stage 5.
- *Stage 2.* §13.3's `lineage.direction` has a field for EMA20's slope, which the
  ruled rule does not read, and true-or-false fields that cannot tell falling from
  flat; three words are recorded instead.
- *Stage 2.* §14 misses `tests/test_b9_btc_supertrend_is_read_directly.py` and
  misclassifies four tests and one helper in four files; listed in the entry.
- *Stage 3.* §13.1's figures for gates 6 to 8 were recomputed from the golden
  test's own series before building and are right: the golden 4h series is the
  committed pinned one. §14 misclassifies or misses six tests and one set-up, and
  lists one as rewritten that holds; listed in stage 3's entry. §13.3 has no field
  for the label of a refused side.
- *Stage 5.* Every figure the draft gives for **both** golden runs was
  recomputed from the golden test's own three series, through the production
  path, before any code: on the clean run and the trade run, `bias.score`
  77.09945428836092 / 62.65215203528861 (which is `risk.confidence_score` and
  `risk.assumed_win_rate` exactly), `risk.ev_r` 1.3129836286508274 /
  0.8795645610586583, `trend.trend_health` 95.3475842150379 /
  83.84050678429537, `btc_context.trend_health` 96.99999999980207 /
  78.64771826245423, `validation_score` 35.0 on both and WEAK on both,
  `risk.trade_quality_proposed` 0.0 / 79.82563808648668, and ADX
  31.956320179198244 / 21.592822502305648, which does not move. **§13.2 is
  right about what leaves and wrong about two things:** it has
  `risk.trade_quality_proposed` MOVING to 0.0 rather than leaving the record
  (a reading, above), and its 81-removed / 15-moved counts are version 1's.
  Measured on the re-baselined snapshots: **222 leaves before and 165 after on
  both runs — 58 removed, 1 added, 5 moved.** The five are
  `explanation.reasons` and the four digest leaves, which are `run_hash` and
  the archive path twice each. §13.3 does not list `macro_note`. §14 is not
  compared here as a list: this stage's verdicts were taken from the code
  file by file, because §14 has misclassified tests at each of the last three
  stages, and what it cost each time is in those entries.
- *Stage 4.* §13.3's `distance_atr` 3.20703059 and `hvn_distance_atr`
  15.12021342 were computed from the golden snapshot's own
  `indicators_at_decision_bar`, which `_strip` has already rounded to eight
  decimals, and then rounded again. The engine computes both from the
  full-precision values: 3.20703073 and 15.12021411. §13.1's four-decimal
  figures and entry quality 0 are right. **The fourth figure the draft gives of
  the golden run that is not the golden run's.** §14 misclassifies four tests
  and misses one scanner, listed in stage 4's entry; its own caveat that the
  tests "were not read line by line" cost one restore, also listed there.
- *Stage 6.* §13 and §14 compared whole, the snapshot with `e69d5bb`'s and the tests
  with `696af24`'s (Linux sandbox, Python 3.12.3). **§13.2:** 88 removed against its 85,
  every leaf it predicted removed having left, the other three being the two it called
  renamed and `risk.trade_quality_proposed`; 14 moved against its 15, thirteen of its
  own and `entry.entry_status`; 26 added, twenty as §13.3 has them and six it does not
  have. **§13.1** is right in every verdict. No difference is new at stage 6. **§14:**
  376 of 467 verdicts matched and 91 did not — 47 rewritten that needed no edit, 20
  rewritten that were removed, 17 held that were edited, 4 held that were removed, both
  of its reversals removed instead, and one that was to go still there; and 12 of the
  407 tests it set aside moved, 9 gone and 3 changed. The lists are the draft's §18.2
  and §18.3.

**`4200f3b`'s landing.** Viktor's opening message of the merge session, sent at 23:51
on 21 November: stage 7 landed as `4200f3b522b7d2ec001338c27078d8606e1eba4e` (tree
`1ed16774…`), parent `4d2a036a`, committed at 23:44:43 and pushed by 23:45:12, and its
landing was checked at 23:45 and holds: "tree against Verified-Tree, message the
delivered one less CRs, all 29 changed files byte for byte an autocrlf checkout of the
tip, trend_health.py gone, root clean, master still 696af24…, and check_history_move on
the tip giving its recorded 145 lines in 20 runs." `code_hash` is `c4e45d7a…`. His live
run of 23:36:48, from the worktree: a WAIT at gate 8, not degraded, 17 indicators at the
decision bar.

Of stage 7 this session read from GitHub, by its clone of 23:58 on 21 November:
`redesign`'s tip is `4200f3b522b7d2ec001338c27078d8606e1eba4e`, its parent `4d2a036a`,
its tree `1ed167744d4cc76f00f4373054ee44015d032c5e`, and `master` is
`696af24919ba73eb676a996c58365abf94635bad`. On that tip, under Python 3.12.3,
`code_hash` read `c4e45d7a…` and the three suites gave the baselines under "Test suite".
Off his disk it staged this file, DECISIONS and HISTORY before building, and each is byte
for byte the tip's in an autocrlf checkout.

**The patch-delivery skill's update proposed at stage 7 was saved:** the skill this
session loaded is current with DECISIONS as of `4d2a036a` and gives the live run its own
`os.chdir` one-liner. Its section 11 describes the build; once the merge has landed and
the worktree is removed it no longer applies, and the next update of the skill says so.

**The branch's last commit and the merge.** This commit, the branch's eighth, changes
three files under `docs/`: DECISIONS gains the two entries above, this file is written as
it is to read on `master`, and HISTORY gains its entry. The merge, in `E:\phase7_engine`,
is `git merge --no-ff --no-commit redesign`, committed with a message whose
`Verified-Tree:` line names this commit's tree, which the merged tree equals while
`master` has not moved since `696af24` (the patch-delivery skill's section 11). From it
the scheduled task runs the redesign. **Merged by `7034af1`**, committed at 14:34:01 on
22 November, its tree `de1437cc…` and its message the delivered v2, read from GitHub by
the merge session at 14:34. How it went, off Viktor's disk (the times are the device
listing's and `.git\logs\HEAD`'s):

- **The first attempt, undone.** The merge was made at 11:22:56, uncommitted, with
  pytest after it at 11:26:42 and live runs of BLESSUSDT at 11:27:29, 12:30:54 and
  13:51:18. At 12:31 the session read the index as `de1437cc…` exactly, with
  `MERGE_HEAD` at `4eb71aa`. All three live records carry `c4e45d7a…`; the first two
  were read further, neither is degraded, and both are NO-TRADE (RISK TOO HIGH): the stop at BLESS's ATR lies more
  than 15% from the decision close. Its commit steps had not run at 13:51, and the BLESS
  patch could not land before the run of 14:05. So at Claude's suggestion it was undone
  with `git merge --abort` (the reflog's `reset: moving to HEAD`, 13:51:55). At 13:52
  the session read the index as `696af24`'s tree.
- **The redo, before the 14:05 run.** Claude gave the redo's steps with "start at 14:07
  or later" in the text. The merge was made again at 13:53:50. The task's run of 14:05
  (its ten logs written 14:05:10 to 14:05:34) executed the uncommitted merged working
  tree, so its ten records carry `c4e45d7a…` (read in ETHUSDT's log). That opened the
  gap the ruling of 00:02 exists to keep closed, for one run. **It is Claude's to
  carry:** a step that must wait for an event was given ahead of it, gated by a clock
  time in prose, the kind of instruction to be careful that his preference for
  structural fixes rules out. The structural form is to give such steps only after the
  event has been read off his disk. **The merge's commit message says "The 14:05 run ran
  `master`'s version as before". That is false.** It was written as a fact before the
  run, the shape of the lesson of 3 September; the commit is pushed and stays as it is,
  and DECISIONS' correction of 22 November records it.

**The BLESS commit**, `e022337`, `7034af1`'s child (DECISIONS, the
ruling of 23:48 on 21 November, point 2; made inside one window with the merge, the
ruling of 00:02). `core/config.py`: `SYMBOL` is `"BLESSUSDT"`. `core/panel_render.py`:
`_price_decimals(reference)` gives the panel's price decimals from the decision close —
at least four significant figures, never fewer than four decimals: $0.10 or more prints
four, as before, $0.01 to $0.10 five, $0.001 to $0.01 six, and an absent or unusable
close four. Every price line uses it: DECISION CLOSE, LIVE PRICE, STOP LOSS, TARGET 1
to 3, SWING STRUCT and the EMA band; the "at X ATR" figure is not a price and keeps
four. The rule is Claude's, Viktor's to reverse. `main.py`: two comments name the new
default. Tests: `tests/test_panel_price_decimals_follow_the_price.py`, five tests, no
fixtures; `tests/test_main_takes_pairs.py` compares the run naming no pair with a new
run E naming `config.SYMBOL`, on AEROUSDT's candles copied under the default's name
(no BLESSUSDT candles are pinned), and its pair-rule test reads `config.SYMBOL` rather
than "AEROUSDT". `code_hash` `c4e45d7a…` to
`10402051f922fbeba2112f6d2d5c069a8c049febebaf23bc58476965fdc88bf1`. Both golden
snapshots move in `run_hash` and the two archive paths named after it, four lines each,
and nothing else: `config.SYMBOL` is in `FINGERPRINTED_CONFIG`. The forward
measurement's records do not move on that account, `run_pair` setting `config.SYMBOL`
to each pair it runs. **H6, H7 and H8 re-checked on this commit's tree, all three
standing:** `models/decision_model.py`'s `_safe_float` is defined and called nowhere;
`render_panel` still assigns the decision's `trend` block at its top and reads it
nowhere (this commit's changes in that file are its new helper and the price lines);
`DecisionModel`'s docstring still names `trend` among its inputs. Its live run and
counts are in its commit message.

**After it.** The landings of `7034af1` and `e022337` were checked at 15:39 on
22 November and hold, on Viktor's statement; his commands then removed the worktree
`E:\phase7_redesign` and deleted the local branch `redesign`, and the session of 15:42
read both off his disk. `origin/redesign` stays on GitHub until he rules on it. The
patch-delivery skill marks its section 11 retired. The commit that writes this file
rebuilds the Engineering Notes once over the build, v1.44, Entries #289 to #306.

## PACE FIRST — read this before the rest of this file

Viktor judged, on his own, that 226 commits across 22 days had become hasty, and
ruled to slow down considerably (15 September 2026). **"Open items" below is not a
queue to clear:** one piece at a time, done properly.

**Since 1 November a session does not ask Viktor what to do next** (DECISIONS, "Ruling,
1 November 2026 — a session does not ask Viktor what to do next …"). After its opening
— the landing check, when it opens with a landing record — Claude chooses the work that
should be done first and starts it, saying in one line what it is and why it comes
first; he can redirect it at any point. What is marked his stays his to decide: Claude
may bring it to him as what comes first, and does not decide it. The rulings in force
bind the choice. Among them was no commit that moves `code_hash` before the reading of
14 November: that reading was taken on 11 November, by Viktor's ruling of that day
(DECISIONS,
"Ruling, 11 November 2026 — the reading of 14 November is taken on 11 November …"),
so that bar is passed: Claude's reading of the ruling of 19 October at first, and
Viktor's ruling since 08:55 on 11 November (DECISIONS,
"Ruling, 11 November 2026 — the bar on `code_hash` is passed …").
Until 1 November a session asked him what he wanted to do first. A
landing that went as predicted is never itself a commit owed: the next commit made
for its own reason records it (DECISIONS, "Correction, 4 November 2026 — a landing
that went as predicted is never itself a commit owed").

**The independent audit, Claude's since 4 October.** Viktor delegated it to Claude
outright and asked for no more questions or decisions on it (DECISIONS, "Delegation, 4
October 2026 — the next independent audit is Claude's to run"). Work on the audit goes
ahead without asking what he wants first; he runs the commands. Round 8 is finished:
triaged on 5 October, its fixes landed, and its fix verification — the last part of it,
Claude's under the delegation as Claude reads it — accepted by Viktor on 17 October
(DECISIONS, "Ruling, 17 October 2026 — round 8's fix verification accepted on the stop's
answer; the release gate reopens"). What is left under the delegation is running the next
audit, on the plan as ruled on 17 October, with its fallback (DECISIONS, "Ruling,
17 October 2026 — Amazon's audit …" and "… — if Amazon fails the check twice …"),
scored on the four held-back defects ruled on 18 October (DECISIONS, "Ruling,
18 October 2026 — the four held-back defects …") — Claude's reading, his to change.
The roster and ledger were
reissued on 17 October (Open
items, "The model roster and the independence ledger"). The
fixes were never under it: they were his triage rulings. The ruling of 1 November
leaves the delegation as it was.

## Where the project is

**Round 8 is over, and triaged.** Xiaomi's MiMo-V2.6-Pro audited the whole engine on
4 October, from the package built at the tag `round7-sent-2026-09-30` (`e186423`); it was
sent from `217ede6`, tagged `round8-sent-2026-10-04`. Run 1 found 0 of the 4 test bugs,
run 2 found 2 of 4 — a pass — and Part 7 went to run 2. Viktor accepted the result in a
narrow form: the findings go to triage, the ratings do not count toward opening
backtesting, and backtesting stays closed (DECISIONS, "Ruling, 4 October 2026 — round 8's
result …"). **He triaged it on the night of 4 to 5 October**, beside a review Claude
wrote that night at his request, of the engine, the Constitution and round 8 — not
independent, and counting toward no gate. `eb86846` filed the triage (DECISIONS,
"Ruling, 5 October 2026 — round 8 triaged …" and "Correction, 5 October 2026 — two of
rev 9's requirement sentences were wrong"). In short: the stop no
longer depends on conviction or trend health, a break of Item 14 ruled Critical
(confirmed by Viktor on 5 October); the release gate closed until that fix had landed
and round 8's auditor had verified it (it reopened on 17 October); the risk regime comes from volatility alone; no
trade under ADX 20 replaces the exhaustion flag; the trend score waits; test runs get a
log of their own; the BTC-adjusted confidence line goes; the label and record fixes are
made now; F4 stays on the list; and the freeze lifts. **Three fixes have landed: the
stop**, at `c2b07fb`, **the trend gate**, at `1b25f36`, **and the regime**, at
`fcb7823`. **The label and record batch is done:** B6, runs on pinned data keeping
records of their own, at `9e507b1`, N5, Bitcoin reference only, at `6469a67`, F3,
a frame with no readable time axis rejected, at `ae37795`, F5, the band distance
labelled from the band's midpoint, at `9d00d99`, F6, `clean_series` without its
look-ahead method, at `27d3ed5`, F8, one name for one meaning, at `9051ffd`, F9,
four claims the code did not support, at `e5ac20a`, the fallback sweep at
`797bdc9`, the two repeated readings at `69c92d6`, B4's labels at `22a9a35`, B7 at
`d77a8c4`, B9 at `64ad625`, B10 at `9ea1cf3`, and Part 4's three test shapes at
`f00bef6`. **On
12 October the panel's fallback readings and two
repeated readings joined the batch; on 13 October their shape, scope and order were
ruled** (DECISIONS, "Ruling, 13 October 2026 — the fallback sweep: the 12 October
additions' shape, scope and order"): a value only printed or recorded falls back to
the router's own word for an absent one, a value with no such word or one the engine
computes with is read directly, and every default in the panel and the router's
decision-building code is listed in a test; the REGIME line and the STRUCTURE line's
Vol field are gone, so each reading is printed once. **On 14 October B4's labels'
shape was ruled** (DECISIONS, "Ruling, 14 October 2026 — B4's labels: their shape"):
the sentences that print the momentum divergence say what is compared — this candle's
close and RSI against the close and RSI four candles back — and the volume label
VOLUME DIVERGENCE is FADING VOLUME, matched whole; every score is unchanged, and the
keys kept their names until 17 December. **On 15 October B7's shape was ruled** (DECISIONS, "Ruling,
15 October 2026 — B7: the distance limits record the regime"): the risk regime is
classified before the 15% limit and the 0.2% floor, and both record it where they
recorded UNKNOWN; every verdict and reason is unchanged, and the 15% limit stays.
**On 15 October B9 was ruled** (DECISIONS, "Ruling, 15 October 2026 — B9: Bitcoin's
SuperTrend is read directly"): the fallback sweep had already made all of it but
Bitcoin's SuperTrend, without naming B9; that is read directly, so a failed one makes
the BTC section unavailable for the run, and the asset's own SuperTrend read waits for
after the audit.
**On 15 October B10 was ruled** (DECISIONS, "Ruling, 15 October 2026 — B10: two outputs
agree with finding 4 and the action"): the simulated order records the band as
`ema_band`, its entry stays `current_price`, the decision log's name for it, and the
panel prints the note naming Target 1 only on a run whose action names a side — panel
only, as for finding 5; the three test shapes follow as one patch.
**On 15 October Part 4's three test shapes were ruled** (DECISIONS, "Ruling, 15 October
2026 — Part 4's three test shapes"): the golden coverage test fails when its baseline
is missing, and runs without `pandas_ta`; the non-finite test renders the golden
decision with each of its floats set to +inf, -inf and NaN in turn; the SuperTrend
level test, which Part 4 named beside it, runs the guard and asserts that SuperTrend
fails whole; and the watched error count is written as a number only in this file.
Tests and a docstring only: no decision, `code_hash` or golden field moves.
**On 16 October the fix verification was decided** (DECISIONS, "Decision, 16 October
2026 — round 8's fix verification: what is checked, what is sent, and to whom"),
Claude's under the delegation of 4 October, filed at `36de35d`.
The Critical's fix and round 8's fixed findings are checked against its own words;
every other change to code it read is checked for new defects; what was not fixed is
declared. MiMo-V2.6-Pro is pinned as in round 8, for one run, on a package close to
full size because the fixes touched most of the engine, and the commit sent from is
tagged first.
**On 17 October its tooling landed** (DECISIONS, "Decision, 17 October 2026 — the fix
verification's tooling"), Claude's under the same delegation, at `78ea37d`:
`docs/build/send_round8_fix_verification.py`, its instruction and its tests.
The package is built from git at the tagged commit, measured with MiMo's own tokenizer
at 341,082 tokens, and refused unless the probe is served by round 8's checkpoint. The
diffs start at `e186423`, the code round 8 read, not at `217ede6` as the decision of
16 October words it; the entry says why.
**The same morning it was sent and answered** (DECISIONS, "Fix verification, 17 October
2026 — round 8's auditor: the stop's fix holds, no new Critical; Viktor's to accept"),
filed at `d3188f2`. One run, from `78ea37d`, tagged
`round8-verify-sent-2026-10-17`, served by round 8's checkpoint on Xiaomi's endpoint.
The report: the stop's fix holds; no change adds a Critical; every fixed finding and
Part 4's three test shapes are fixed; no new defect in the nine other changes; none of
the items declared not fixed is worse. Claude checked twenty-three of its claims against
the code and found the code each describes; one quotation merges two passages. The reply is short for
its read — 7,309 reasoning tokens on 341,082, where round 8's run 2 had 68,464 on
430,820 — and it found nothing wrong anywhere. No second run (Claude's).
**Viktor accepted it at 09:37 the same morning** (DECISIONS, "Ruling, 17 October 2026 —
round 8's fix verification accepted on the stop's answer; the release gate reopens"), by
agreeing to Claude's suggestion: on A.1 alone, the stop's answer. A.2 — no new Critical
— is recorded rather than relied on, since the changes it names are eight of the
seventeen; sections B–F are triaged, noted, no action; there is no second run and no
other auditor now; and the next full audit names the stop's fix as its own question.
**The release gate is open again; backtesting is not.** What came next was Viktor's to
choose then (PACE FIRST, above, until 1 November), and what the triage left open is his
(Open items).
**Later the same morning, from 10:34**, asked what he wanted to do, Viktor asked for
Claude's suggestions and took them (DECISIONS, "Ruling, 17 October 2026 — the forward
measurement: ten pairs every four hours, and main.py takes them"). "Finished" needs 100
closed trades from one version, and nothing on record says how often the engine trades,
so it is to run every four hours on ten pairs, logging only, started by Windows Task
Scheduler on his machine. `main.py` takes the pairs and works from its own folder, at
`0491b84`; Viktor created the scheduled task after its push, and its first run, at 14:05,
wrote a record for each of the ten pairs (Open items, the forward measurement).
**In the afternoon, from 14:10**, Viktor asked for Claude's work first, as one docs-only
commit: new wording for README's three stale status rows, his to approve before it
landed, and the forward measurement's first checks, read from the logs on his disk, with
what its first records show of the trend score ("Found after 22 September", the
review's B1). He approved the wording at about 14:30, and `a235783` landed it. Asked
then whether he wanted to write his position on two of the questions of 6 October, he
answered one and asked for Claude's suggestion on the other, and at 16:58 agreed to
Claude's suggestions on both (DECISIONS, "Ruling, 17 October 2026 — Amazon's audit:
scored on four defects held back from the list, and its ratings are the ones that
count"): Amazon's audit is scored on four known minor defects held back from the list
for after the audit, and its ratings are the ones that count toward opening
backtesting, on conditions fixed before the send. At 17:44 he agreed to Claude's
suggestion for what follows if Amazon fails the check twice (DECISIONS, "Ruling,
17 October 2026 — if Amazon fails the check twice …"): a scoped round on Items 2, 3, 6
and 18 by a lab clean for scoped rounds, scored on the same four, and if that fails
too, backtesting stays closed until a lab that has never seen the project is
available.
**In the evening, from 18:43**, Viktor asked for the scheduled task's second run to be
filed, read from `logs/phase7_engine.log` on his disk: nothing ran at 18:00, so he
reads the run at 14:00 as a one-off (Open items, the forward measurement). He asked
next for the four held-back defects, under the rulings of 17 October; Claude proposed
them, with their "found means" sentences, in the message that delivered `fbd7877`'s
patch — Viktor's to accept or swap (Open items, the independent audit).
**On 18 October**, after pushing `fbd7877` at 05:36, Viktor asked at 07:56 for
Claude's suggestions on the four and at 07:58 agreed to them: H1 and H2 accepted, H4
replaced through a search of the files a scoped package would carry, H3 kept unless
the search found something clearly better. The search found H5, a flat candle
credited to the wrong volume bin, and at 09:28 he accepted it in H4's place
(DECISIONS, "Ruling, 18 October 2026 — the four held-back defects: H1, H2, H3 and
H5"). Under the plan of 6 October as changed on 17 October, the list for after the
audit, less the four, comes next — when he chooses to start it.
**On 19 October, from 09:08**, after pushing `8311167` at 08:49, Viktor asked for the
forward measurement's line on the 14:00 close of 18 October to be corrected, in the
session's first commit: his PC was not running at that close — nothing ran between
10:06 on 18 October and 02:05 on 19 October — so the question it was to answer needs
a later one (Open items, the forward measurement).
**On 19 October, from 10:19**, after pushing `d2dddf7` at 09:59, Viktor asked for the
sort of the list for after the audit first. Claude read the list's forty-five entries at
`d2dddf7` and put a table to him — kind, who decides, rough size and suggested order —
with six notes, and at 11:03 he agreed to Claude's suggestion (DECISIONS, "Ruling,
19 October 2026 — the list for after the audit, sorted: kind, who decides, size and
order"). Waves 0 and 1 — the rulings that steer the rest, and the work that moves no
`code_hash` — come first; no commit that moves `code_hash` lands before the forward
measurement's reading of 14 November; entry 1, S1, is worked after the audit, with the
four. Open, his: whether `bias_score`'s weighting joins the work before the audit, and
whether Fable 5.1 or Claude builds the list (Open items).
**On 19 October, from 18:16, going on into 20 October**, Viktor asked for the 14:00
reading first: nothing ran at the 14:00 close of 19 October, with the PC running, so
the run of 14:00:00.9 on 17 October did not come back (Open items, the forward
measurement). Asked on 20 October what was next, he asked for Claude's suggestions and
took them: wave 0 of the sort, entry 12 first. **At 06:47 he ruled F4's third path
Critical** (DECISIONS, "Ruling, 20 October 2026 — F4's third path is Critical …"), by
agreeing to Claude's suggestion, after the facts were put to him without a view:
macro's ×1.05 / ×0.90 on the entry score can move a setup across 70, between LONG and
CONSERVATIVE LONG, which breaks Tier 1 Item 11 and reaches live decisions. **The
release gate is closed again**; backtesting stays closed. The fix lands after the
reading of 14 November and before the send; its shape, and who re-audits it, are his
(Open items). **At 07:04 he ruled entries 38 and 22**, by agreeing to Claude's
suggestions: Claude builds the list, and Fable 5.1 waits until after Amazon's audit,
asked again at entry 10 (DECISIONS, "Ruling, 20 October 2026 — Claude builds the list
…"); and 4h only for now, with a guard that refuses any other timeframe, in wave 2
(DECISIONS, "Ruling, 20 October 2026 — B5: 4h only for now …"). Of wave 0, what is
left is his: whether `bias_score`'s weighting joins the work before the audit. Wave 1
can start when he chooses.
**On 20 October, from 09:18**, after pushing `391c338` at 09:13, Viktor asked for its
landing to be checked against his disk, then for Claude to decide what is next. Claude
split it by who decides. His, position first: whether `bias_score`'s weighting joins
the work before the audit — until he rules, the ruling of 22 September stands, and it
waits until after — and entries 26 and 31, Goal B's two rulings in wave 1. Claude's:
wave 1's five entries of its own, 13, 21 and 28 first as one commit, then 36 and 37, a
patch each. At 10:01 he said go. **Wave 1 has started:** `8360923` landed entries 13,
21 and 28 ("Found after 22 September", below), comments and docstrings only, so
`code_hash` and the golden snapshot held. It found two entries more: 47, BTC
structure's degradations are neither recorded nor logged; and 48, a tooling test that
pins a line of `models/risk_model.py`, found when that patch's first build broke it
(the same section). Claude suggested, in chat and not ruled, entry 48 next, then 36
and 37, a patch each, tests only.
**On 20 October, from 11:13**, after pushing `8360923` at 11:03, Viktor asked for its
landing to be checked against his disk, listed that suggestion, and asked Claude to
decide what is next. Wave 1's test gaps are Claude's under the sort of 19 October, so
Claude decided: entry 48 first. It is the one that fails the suite whenever a change
adds or removes a line above line 400 of `models/risk_model.py`, and the smallest;
entries 36 and 37 touch neither that file nor that test, so the order between them and
48 is Claude's choice, not forced. `ed005a0` landed entry 48 ("Found after
22 September", below), one test only, so `code_hash` and the golden snapshot held.
Entries 36 and 37 follow, a patch each. At 13:19, after `ed005a0`'s push had been read
off his disk, Viktor said go for entry 36. `e88e0dd` landed it (the same section), one
test only, so `code_hash` and the golden snapshot held.
**On 20 October, from 17:49**, after pushing `e88e0dd` at 14:23, Viktor asked for its
landing to be checked against his disk, then for entry 37, which Claude had decided on
in the session from 11:13, under the sort of 19 October: Part 4's other named tests
checked against round 8's Part 4, tests only. `d508b29` landed it (the same
section). Part 4 is right on each test it names as defective; six test files
change, ten controls are added, and `code_hash` and the golden snapshot hold. It found
two entries more: 49, `conftest.ENGINE_MODULES` is not every module in the engine; and
50, `README.md` writes the watched error count (the same section). `d508b29` was
pushed at 08:36 on 21 October.
**On 23 and 24 October, in the same session**, Viktor asked for a document of about 15
pages, for himself, on the most important questions about the engine: why it has the
indicators it has, which of them measure the same thing, where bias or circular
reasoning could still hide, and what to improve. Claude wrote it, measured from the
engine's own functions on the ten pairs' archived candles, and saved it outside the
repository (below). Viktor had ChatGPT and Gemini review version 1; Claude checked
their points against the code and the data, ran the decision-impact test one of them
asked for, and wrote version 2 with the corrections and the results. It is not
independent: Claude built most of the engine. Nothing was ruled; the decisions it
raises are Viktor's (Open items, "The engine's indicators"). `9f2f3d7` filed it, with
`d508b29`'s landing and the forward measurement's runs of 20 and 21 October, docs only,
pushed at 18:54 on 24 October. At 18:50 Viktor asked Claude to start on the tooling, the
second of the three things Claude had offered: `d410bfa` landed
`docs/build/indicator_overlap.py` and `tests/test_indicator_overlap_tool.py` (Open
items, "The engine's indicators"), pushed at 19:40 on 24 October. `34d8e3b` recorded
`d410bfa`'s landing, its test steps run after its commit, and GitHub's tips for
`9f2f3d7` and `d410bfa`: docs only, pushed at 20:14 on 24 October.
**On 24 October, from 20:16**, after pushing `34d8e3b`, Viktor asked for its landing
to be checked against his disk and recorded in the next commit, then which items in
Open items are his and which Claude's, and then for Claude's suggestion: entry 49,
`conftest.ENGINE_MODULES` held to the tree, Claude's under the sort of 19 October and
then the last of wave 1's entries that were Claude's. He agreed at 20:24. `ad34c02`
landed it ("Found after 22 September", below): tests only, so `code_hash` and the
golden snapshot held. It found one entry more: 51, the suite's file walk and
`code_hash`'s exclude different directories (the same section).
**On 25 October, from 15:20**, Viktor asked for `ad34c02`'s landing to be checked
against his disk and GitHub's tip to be fetched if the repository was reachable, both
recorded in the next commit (below). Asked what next, Claude suggested entry 51, or of
his items the questions on the engine's indicators first. He asked for suggestions on
those questions; asked whether to keep his rule of his position first, he kept it, and
Claude set out each question's options and what each would commit the engine to,
without a pick. At 16:30 he asked for Claude's suggestions, and at 16:34 accepted all
eight (DECISIONS, "Ruling, 25 October 2026 — the engine's indicators …"; Ruled — in
force). Filing them, Claude found that four of them reach three of the four held-back
defects, and that the entry score's trend multiplier has the shape of F4's third path;
asked how to file each, Viktor left both to Claude (DECISIONS, the two entries
"Decision, 25 October 2026 — …"). `89d2367` filed the three entries and recorded
`ad34c02`'s landing: docs and `README.md`, no code and no test.
**On 25 October, from 17:56**, after pushing `89d2367` at 17:47, Viktor opened the
session with its landing record, which Claude read off his disk again (below), and
asked for Claude's suggestion: entry 51, Claude's under the sort of 19 October, or of
his items entries 26 and 31, entry 50's shape or entry 47's place. He said go at
18:13. Reading the suite, Claude found a second walk of the engine with a list of
directories of its own, in `tests/test_no_fabricated_defaults_remain.py`, the same
defect, and told him before building that it would be fixed in the same commit, the
call being Claude's. `b387c03` landed entry 51 ("Found after 22 September", below):
tests only, so `code_hash` and the golden snapshot held. It found one entry more: 54,
the audit package's own list of the directories that are not the engine (the same
section).
**On 25 October, from 19:20, going on to 26 October**, after pushing `b387c03` at
19:18, Viktor opened the session with its landing record, as the session before had
written it for him. Claude read it against that session's checks and found two parts
saying more than the checks had shown: the commit message had been compared with its
line endings made the same — delivered CRLF, it is stored LF, as `git commit -F`
stores it — not byte for byte; and the session's first, failed comparison of GitHub's
files with his disk had added a CR to files its own `git archive` had already written
with CRLF, not to files GitHub holds as CRLF: GitHub holds the seven with LF (read
from GitHub that evening). The same overstatement was in this file for `89d2367`'s
commit message, written by `b387c03`: corrected below, Claude's error. On 26 October
at 09:36 Viktor asked for Claude's suggestion. GitHub asked the sandbox for
credentials, as for a repository that is not public, and attaching it failed, GitHub
not being linked to Claude; so the project's state was read off his disk. Claude
suggested entry 54, with the two corrections in the same commit, or of his items
entries 26 and 31, entry 50's shape or entry 47's place. He said go at 10:13.
`9862568` landed entry 54 ("Found after 22 September", below): a build script under
`docs/` and a test, so `code_hash` and the golden snapshot held. It found one entry
more: 55, the engine bundle's header (the same section).
**On 26 October, from 16:51**, after pushing `9862568` at 11:19, Viktor opened the
session with its landing record, as the session before had written it for him. Claude
read it off his disk and GitHub again (below): every part that could be read again
held, and two could not be. At 18:09 Viktor asked for Claude's suggestion: entry 55,
Claude's under the delegation of 4 October, or of his items entries 26 and 31, entry
50's shape or entry 47's place. He said go at 18:09. `3d7e6cb` landed entry 55
("Found after 22 September", below): a build script under `docs/` and a test, so
`code_hash` and the golden snapshot held. It found no entry more.
**On 26 October, from 18:56**, after pushing `3d7e6cb` at 18:44, Viktor opened the
session with its landing record, as the session before had written it for him. Claude
read it off his disk and GitHub again (below): every part that could be read again
held, and two could not be. At 18:59 Viktor asked for Claude's suggestion: entry 26,
his, position first, or stopping there. He said go at 19:00; shown what entry 26 asks,
he asked what leak, was told, and at 19:02 answered, "I don't understand. Just fix it
as you see fit." `78204ff` filed Claude's decision on entry 26 under that delegation
(DECISIONS, "Decision, 26 October 2026 — Goal B keeps a candle only once it has closed
at `t` (entry 26)"), docs only, and recorded `3d7e6cb`'s landing. Entry 31 was not
delegated and stayed his.
**On 26 October, from 19:43, going on to 27 October**, after pushing `78204ff` at
19:42, Viktor opened the session with its landing record, as the session before had
written it for him. Claude read it off his disk and GitHub again (below): every part
that could be read again held, and two could not be. At 19:49 Viktor asked for
Claude's suggestion: entry 31, his, position first, or stopping there. On 27 October
at 10:03 he said go; shown what entry 31 asks, he asked at 10:07 for Claude's
suggestion — a rule in Goal B's precondition 2, `clean_series` left as it is — and
said go at 10:07. `0d86fda` filed that ruling, his by agreeing to Claude's suggestion
(DECISIONS, "Ruling, 27 October 2026 — a backtest decides through the live path
(entry 31)"), docs only, and recorded `78204ff`'s landing.
**On 27 October, from 11:07**, after pushing `0d86fda` at 10:43, Viktor opened the
session with its landing record, as the session before had written it for him. Claude
read it off his disk and GitHub again (below): every part that could be read again
held, and four could not be — the tree verified before delivery, the commit message as
delivered, whether `run_tests.py` ran, and the session before's read of GitHub's tip at
11:06:33 — and whether the sandbox's network proxy adds credentials of its own was
still unchecked. At 11:29 Viktor asked how to solve them or move past them. Claude
answered each: the tree named in its commit by a `Verified-Tree:` line, with a
commit-msg hook as an option; for the message, keeping the file outside the repository
or accepting what can be read again; a last-run record for `run_tests.py`, after the
reading of 14 November; each read of GitHub dated, a later check adding its own; and
the proxy settled by a probe (below). At 11:43 he said, "We go with your suggestion."
Asked then about the two points the answer had left open, he took Claude's suggestion
on both — the hook, and accepting the message — and chose to start this commit at
once. `b8f88d8` filed that ruling, his by agreeing to Claude's suggestions (DECISIONS,
"Ruling, 27 October 2026 — a commit names the tree verified before delivery"), docs
only, and recorded `0d86fda`'s landing; it is the first commit to carry a
`Verified-Tree:` line.
**On 27 October, from 12:31**, after pushing `b8f88d8` at 12:22:59, Viktor opened the
session with its landing record, as the session before had written it for him. Claude
read it off his disk and GitHub again (below): every part that could be read again
held, the tree verified before delivery among them, and three could not: the commit
message as delivered, whose properties are read instead by the ruling of that morning,
and they held; the session before's read of GitHub's tip at 12:24:15; and whether
`run_tests.py` ran. At 12:40 Viktor asked for Claude's suggestion: entry 56, the
commit-msg hook, ruled next that morning, with one point in it his — what the hook
does with a message that has no `Verified-Tree:` line. He said start at 12:47. Asked
for his position first, at 12:40 and again after 12:47, he asked at 13:06 for Claude's
suggestion instead — stop it, as his pre-push ruling stops a push — and accepted it at
13:08. `a1c4218` landed the hook, filed that ruling, his by agreeing to Claude's
suggestion (DECISIONS, "Ruling, 27 October 2026 — the commit-msg hook stops a message
with no `Verified-Tree:` line"), and recorded `b8f88d8`'s landing.
**On 27 October, from 16:41**, after pushing `a1c4218` at 14:44:37, Viktor opened the
session with its landing record, as the session before had written it for him. Claude
read it off his disk and GitHub again (below): every part that could be read again
held, the tree verified before delivery among them, and four could not: the commit
message as delivered, whose properties are read instead, and they held; the
commit-msg hook's line at his commit; whether `run_tests.py` ran; and the session
before's read of GitHub's tip at 16:36:34. At 17:49 Viktor asked for Claude's
suggestion: entry 50, `README.md` writing the watched error count, the last item of
wave 1 still open, its shape his, position first. At 17:52 he said, "Do it." Claude
took that as handing it the shape, as on 26 October with entry 26, and did not ask
again. `713e084` landed entry 50, Claude's decision under that delegation (DECISIONS,
"Decision, 27 October 2026 — README does not write the watched error count (entry
50)"), docs only, his to reverse, and recorded `a1c4218`'s landing.
**On 27 October, from 18:28**, after pushing `713e084` at 18:25:33, Viktor opened the
session with its landing record, as the session before had written it for him. Claude
read it off his disk and GitHub again (below): every part that could be read again
held, the tree verified before delivery among them, and four could not: the commit
message as delivered, whose properties are read instead, and they held; the
commit-msg hook's line at his commit; whether `run_tests.py` ran; and the session
before's read of GitHub's tip at 18:26:12. At 18:39 Viktor asked for Claude's
suggestion: README's other stale passages (Open items), Claude's to draft and his to
approve, docs only, so neither `code_hash` nor the forward measurement's version
moves. At 18:42 he said, "Go." Checking the two lists of models against the model
roster and ledger of 17 October, read off G:, Claude found that both had left out
GLM 5.3 Flash, round 3's auditor, since `ebb0a46` brought them up to round 6 on
15 September; reading the whole of README, that the layout block's `build/` line and
the paragraph under the layout describe `docs/build/` as the PDF scripts alone. Claude
put the wording to him with both, and asked again about the paragraph `6469a67`
rewrote, his to keep, reword or reverse. At 18:52 he said, "Go." Claude took that as
approving all of the wording, the `build/` lines included, and as keeping the
paragraph `6469a67` rewrote as it stands, since he gave it no new wording. **Claude's
draft was wrong on one point**, found before anything was built: it took the second
list's GLM 5.3 for the Flash and put the Flash in its place. README has named GLM 5.3
among the graders since `7158a7f`, on 29 August, a week before round 3 ran, so the
name stands for GLM 5.3's own session of 28 August; whether that session graded the
source is README's claim, and not found in the record. Claude put the paragraph to him
again with the Flash added beside GLM 5.3 — ten graders, not nine — and at 19:03 he
asked for Claude's suggestion: build with it. At 19:09 he said, "Go." `134f85b`
landed that wording, docs only, and recorded `713e084`'s landing.
**On 27 October, from 19:31**, after pushing `134f85b` at 19:29:51, Viktor opened the
session with its landing record, as the session before had written it for him. Claude
read it off his disk and GitHub again (below): every part that could be read again
held, the tree verified before delivery among them, and nothing differed. Claude also
listed the four parts it could not read again, the same four as at every landing
since that morning. At 19:34 Viktor asked whether that was an issue, whether it
affected the project and why it happened, and said it should be fixed or got over.
Claude answered that none of the four leaves a gap in what is verified, that they
recur by the design of the report and are not findings, and suggested that a landing
check report a part it cannot read again only when it is new or bears on whether the
landing holds, the standing ones named once in DECISIONS. At 19:35 he said, "I
agree." `fad0588` filed that ruling, his by agreeing to Claude's suggestion
(DECISIONS, "Ruling, 27 October 2026 — a landing check does not report its standing
gaps"), docs only, and recorded `134f85b`'s landing.
**On 28 October, from 18:23**, after pushing `fad0588` at 15:23:12, Viktor opened the
session with its landing record, as the session before had written it for him. Claude
read it off his disk and GitHub again (below): every part that could be read again held,
and nothing differed. But the report also listed two of the four standing gaps, the
commit message as delivered and the session before's read of GitHub's tip, against the
ruling `fad0588` had filed. At 13:08 on 29 October Viktor asked what the issue was,
beyond the obvious, and said he wanted it prevented. A landing check follows the
patch-delivery skill, which is in his account, outside the repository, and does not read
DECISIONS; the skill's section 10 still said to report what cannot be read again. Claude
put an updated skill to him. At 13:41 and 13:44 he asked for Claude's suggestion:
compare the whole skill with DECISIONS, now, and have each session find what was filed
since by a command. At 13:44 he said, "Go." Apart from the standing gaps nothing
contradicted the skill, and four rulings were absent from it. At 13:46 he said, "Go." to
a skill carrying all of it and naming `fad0588` as the commit it was compared at, and at
13:51 that he had saved it. At 13:52 he asked for Claude's suggestion, filing it now,
and said, "go". `3dbd8dc` filed that ruling, his by agreeing to Claude's suggestions
(DECISIONS, "Ruling, 29 October 2026 — a ruling that changes how a patch is delivered
or checked changes the patch-delivery skill in the same session"), docs only, and
recorded `fad0588`'s landing.
**On 29 October, from 14:27**, after pushing `3dbd8dc` at 14:24:07, Viktor opened the
session with its landing record. Claude read it off his disk and GitHub again (below):
every part held, and nothing differed. The skill the session loaded names `3dbd8dc` as
the commit it was last compared with DECISIONS at, so he had saved the marker. At 14:29
he asked for Claude's suggestion on what to do: Claude named the count of a candle that
touches both the stop and T1, his to rule, the one open item that must be ruled before
any backtest result exists, with code work waiting for the reading of 14 November. At
14:52 he said, "Go." Claude set out the question for him to write his position first; at
14:58 he asked for Claude's suggestion instead, and Claude said that this reversed the
order he asks for on his own decisions, then gave it. At 14:58 he said, "Go." to a count
of the candles, and at 15:01, given the count, asked for Claude's suggestion on the
second half's case, and said, "Agreed." `a2ca918` filed that ruling, his by agreeing
to Claude's suggestions (DECISIONS, "Ruling, 29 October 2026 — a candle that touches both
the stop and T1 counts as the stop"), docs only, and recorded `3dbd8dc`'s landing.
**On 29 October, from 15:30**, after pushing `a2ca918` at 15:26:37, Viktor opened a
session with its landing record; it was checked against his disk and GitHub, and
nothing differed. Claude then set out question 6 of the position of 6 October, which
settings may be tuned after the paper-trading year, for him to write his position
first, and, asked for its suggestion, gave six points. At 16:06 he answered that these
were highly technical questions he could not answer: "you are the engineer and the
brain of this project. I am just the manager." The session closed with 7% of the
weekly usage limit left and nothing filed. **On 30 October, from 23:21**, he asked for it to be filed as
Claude's decision under that delegation, his to reverse, with the six points, and for
one line first on whether any of it needed his decision. One part did: the examples of
point 3, the stop's ATR multiple and the ADX floor, are values written into his rulings
of 5 October, which point 3 itself excluded. At 23:55 he asked for Claude's suggestion,
and at 23:58 he said, "B": a number inside a ruling may be named, what the ruling
decides stands. `d7d3ae0` filed the decision with that ruling (DECISIONS, "Decision,
30 October 2026 — what may be tuned after the paper-trading year: at most three
thresholds, named at the redesign, judged on fresh trades"), docs only, and recorded
`a2ca918`'s landing. In the same session, after `d7d3ae0`'s patch was delivered and
before he applied it, he asked whether volume should feed T1, T2 and T3; Claude said
it should not, and he agreed, then said volume should be implemented and asked which
kinds. Claude gave two gates and two exclusions, and at 00:55 on 31 October he said,
"Sounds good, we add in the next patch." He pushed `d7d3ae0` at 01:20:47; its landing
was checked in that session, GitHub's tip read at 01:52 with no credentials, and nothing
differed. **On 31 October, from 01:53**, he opened a session with that landing record and
the ruling to file. `b233c4a` filed it (DECISIONS, "Ruling, 31 October 2026 — volume
enters the redesign as two gates: a liquidity floor and volume confirming the
trigger"), docs only, and recorded `d7d3ae0`'s landing. He pushed `b233c4a` at
04:33:15; its landing was checked in a session of 31 October, GitHub's tip read at
12:12 with no credentials, and nothing differed. **On 31 October, from 12:15**, he
opened a session with that landing record. Asked what he wanted to do, he asked for
Claude's suggestion; Claude suggested the forward measurement's reading of 31 October,
due that day and Claude's to count, and at 12:17 he said, "Go". Given the count, Claude
suggested filing it after the 14:05 run, so that one commit carries whether anything
runs at 14:00 on a Saturday, and at 12:21 he said, "Go". `6d073f9` filed the reading
(Open items, the forward measurement), docs only, and recorded `b233c4a`'s landing. He
pushed `6d073f9` at 00:22:45 on 1 November; its landing was checked at 00:25, GitHub's
tip read with no credentials, and nothing differed. **On 1 November, from 00:26**, he
opened a session with that landing record. Its landing check ended by asking him what
he wanted to do, as the patch-delivery skill's section 10 then said; at 00:28 he wrote,
"Stop asking me what to do next and take your own initiative and do that which should
be done first". `8c810b1` filed that as his ruling (DECISIONS, "Ruling, 1 November
2026 — a session does not ask Viktor what to do next …"), docs only, and recorded
`6d073f9`'s landing. He pushed `8c810b1` at 15:48:44; its landing was checked at 15:49,
GitHub's tip read with no credentials, and nothing differed, and he saved the
patch-delivery skill with its marker moved to `8c810b1`. **On 1 November, from 15:52**,
he opened a session with that landing record. `248037d` recorded `8c810b1`'s landing
and the skill's save, docs only. During that session he ran the engine by hand on
AEROUSDT three times, at 15:54, 15:55 and 16:09, and read in Decision Reasoning "trend
strength 75/100 (down), below the 75 the SHORT tier needs" on a trend health of 74.52
(Found after 22 September, entry 58). He pushed `248037d` at 16:24:55; its landing was
checked at 16:25, GitHub's tip read with no credentials, and nothing differed. **On
1 November, from 16:26**, he opened a session with that landing record and that
finding. `e748b0b` recorded both, docs only, the finding as entry 58. He pushed
`e748b0b` at 17:46:52; its landing was checked at 17:47, GitHub's tip read with no
credentials, and nothing differed. That session had named the redesign's design draft
(entry 53) as the work to start after `e748b0b`; Viktor's opening of the next session
names it as still to start. **On 1 November, from 17:49**, he opened a session with
that landing record. `f6aa126` recorded it, docs only. He pushed `f6aa126` at
18:27:32, and its landing was checked in the same session. In that session, by the
ruling of 1 November, Claude started what comes first: the redesign's design draft
(entry 53), to be put to him after the reading of 14 November. `e69d5bb` filed
version 0, docs only, as `docs/redesign_entry53_draft.md`, and recorded `f6aa126`'s
landing. He pushed `e69d5bb` at 19:08:27; its landing was checked at 21:01, GitHub's
tip read with no credentials, and nothing differed. **On 1 November, from 21:02**, he
opened a session with that landing record and asked for the parts of the draft that
need no data from 14 November: every golden field and every test it moves, listed one
by one, and entries 14 and 19 read against its section 3.2. `e8b42b8` recorded the
landing and filed version 1, docs only. It is a draft: nothing in it is ruled, and its
gaps marked "to measure" wait for the reading of 14 November. He pushed `e8b42b8` at
22:43:11; its landing was checked at 22:43, GitHub's tip read with no credentials, and
nothing differed. **On 1 November, from 22:45**, he opened a session with that landing
record. `d6fba83` recorded it, docs only, and named Claude's choice of what came first
after it: no piece of Claude's could land before the reading of 14 November — waves 2
to 5 move `code_hash`, and the draft waits for the reading — so an item of his, the
Bedrock billing, the step of the plan after which the check of reach and fit is
Claude's. He pushed `d6fba83` at 23:18:08; its landing was checked at 23:18, GitHub's
tip read with no credentials, and nothing differed. **On 1 November, from 23:25, going
on to 2 November**, he opened a session with that landing record, saying that the
Bedrock billing is his and that the draft, version 1, waits for the reading of
14 November. `7c23886` recorded the landing, docs only, and named Claude's choice of
what came first after it: the draft's five measurements marked "to measure" (its §12,
point 1), named but not each with its computation and the result that would count
against the draft. He pushed `7c23886` at 11:21:56 on 2 November; its landing was
checked at 11:22, GitHub's tip read with no credentials, and nothing differed. **On
2 November, from 11:23**, he opened a session with that landing record, and with a
finding of that check: the process log's last line was from 22:05:32 on 1 November —
no run at 02:05, 06:05 or 10:05 on 2 November. Viktor's answer, at 11:30: "When
something doesn't run, the computer is off." In that session, by the ruling of
1 November, Claude did what had been chosen: `e939734` filed how the reading of
14 November computes the draft's five gaps and §12's point 4, the whole ladder, and
what result counts against the draft (DECISIONS, "Decision, 2 November 2026 — how the
reading of 14 November measures the redesign draft's gaps, and what result counts
against the draft"), set before any of that data was read for them — Claude's, as the
draft is, Viktor's to change, docs only, moving no `code_hash` — and recorded
`7c23886`'s landing. He pushed `e939734` at 12:05:01 on 2 November; its landing was
checked at 16:07, GitHub's tip read with no credentials, and nothing differed. **On
2 November, from 16:12**, he opened a session with that landing record. In it, by the
same ruling, Claude did what came first: `1b82ed0` added the
script that entry names, `docs/build/measure_draft_gaps.py`, written from it and
tested on synthetic records only (`tests/test_measure_draft_gaps.py`) — documentation
tooling, which the code fingerprint does not read — and recorded `e939734`'s landing.
The script has not been run on the live logs: it runs at the reading of 14 November,
on the logs staged off his disk then. The eleven choices the entry left to it are
listed in its docstring. One bears on the draft: the draft calls AGGRESSIVE's "close
inside the band" today's rule, but today's AGGRESSIVE reads ACTIVE ENTRY ZONE, which
reaches a whole band width either side of the band's midpoint; the script counts the
band itself, as the entry words it, and prints today's reading beside it, for the
draft's next version to choose. Nothing of Claude's that moves `code_hash` lands
before the reading — waves 2 to 5 — and the Bedrock billing stays his (Open items, the
positions of 6 and 7 October). He pushed `1b82ed0` at 18:23:34 on 2 November; its
landing was checked at 18:23, GitHub's tip read with no credentials, and nothing
differed but one deviation in its test steps: `run_tests.py`'s first run gave 862
passed / 1 failed / 31 errors, the failure the suite's guard on the real log
directory, because the scheduled run of 18:05 appended to five decision logs while the
suite ran; his re-run gave the predicted 863 / 0 / 31. The 14:05 run of 2 November was
missed, the computer off. **On 2 November, from 18:29**, he opened a session with that
landing record. `7ff8128` recorded the landing and the deviation, docs only, and
filed what the deviation found: the guard could not tell the scheduled task's write
from a test's (entry 59, "Found after 22 September"). He pushed it at 19:18:07; its
landing was checked at 19:18, and read again in the next session, and nothing
differed. A session opened at 19:25 that evening ended before any work: folder access
was declined, and nothing was written. **On 3 November, from 15:06**, he opened a
session with `7ff8128`'s landing record, and by the ruling of 1 November Claude chose
entry 59's fix as what comes first: tests only, so the rulings in force let it land
now. `5fe8522` landed it and recorded `7ff8128`'s landing: the guard now watches the
suite's processes, not the folder, so the scheduled task's writes cannot trip it and a
test's write is caught even while the task runs (entry 59). It came in two patches:
his first pytest step on Windows gave 932 passed / 1 failed, a control's expectation
true on Linux only, and the second patch fixed the control. He pushed it at 16:49:47;
its landing was checked at 16:49, and nothing differed but that recorded first-run
failure. **On 3 November, from 16:50**, he opened a session with that landing record,
and by the ruling of 1 November the commit owed comes first: `7b93769` recorded the
landing, docs only (this file said "the commit that writes this line" there from
`7b93769` to `7dac328`; corrected on 7 November). The reading of 14 November owes nothing more
before its date. Nothing of
Claude's that moves `code_hash` lands before the reading, and the Bedrock billing
stays his.

**The review and the comparison are outside the repository**, in
`G:\Phase_7_Engine_Random_Files\Docs\02_Reviews_and_Feedback`:
`Phase7_Claude_Self_Review_2026-10-05` (the full review) and
`Phase7_Self_Review_Short_2026-10-05` (the short version), and
`Phase7_Freqtrade_Comparison_2026-10-05`, written later the same night — each as .md and
.pdf. Of the comparison, only its first item has been ruled, on 29 October (Open items). In the same folder since
24 October: `Phase7_Engine_Understanding_2026-10-24` (version 1, 13 pages) and
`Phase7_Engine_Understanding_2026-10-24_v2` (version 2, 18 pages), each as .md and .pdf.

**Since 28–29 September the project has a finish line** — DECISIONS, "Ruling,
28 September 2026 — what "finished" means, and how the engine is judged". In short: a
trade's goal is T1 before the stop, with T1 netting at least 3% after fees; spot only,
no leverage, and on spot SHORT means sell to USDT; "finished" is at least 100 closed
trades from one engine version, at least 60% reaching T1 first, profit after fees, and
a better result than random longs with the same stop and T1; trends only for now;
paper trading in ten equal slices. Goal B's verdict is kept exactly as pre-registered,
with two lines added to its methodology (spot only; how a trade ends), a third on
29 October (a candle that touches both the stop and T1), and the finish criteria
reported beside it. The portfolio is now secondary; goal A stands as
achieved. It changes no code. Two new trading rules go on the list for after the audit
(below): the 3% floor and a range-trading mode.

**Nothing Claude does under the delegation decides the engine's trading rules.**
Findings 4–7, 16 and 18 were questions about what the engine should do, and were
Viktor's. G changed which trades are taken and was Claude's under the delegation: it was
scoped in full, the live log was replayed first, and the live run came before the
commit. What it weakens is in DECISIONS, "Work order G, 27 September 2026 — macro no
longer decides the CONSERVATIVE tier (finding 17)", for Viktor to reverse if he
disagrees. The fixes of 5 October are Viktor's rulings; Claude builds them, and only
their order is Claude's.

**The independent audit was paused until the closed list was done** — DECISIONS,
"Ruling, 21 September 2026 — the independent audit paused" and "Ruling, 22 September
2026 — when the audit resumes". **With G landed at `7d0024e`, that condition is met.**
**The Constitution's step 8 binds:** "Re-audit the items that changed — independent
auditor again, not a self-check by whoever made the fix. 9) Only then … build the
backtesting architecture." Round 8 read every engine change since the last independent
round (round 6 fix-verification, 14 September) — the whole engine as at `e186423` — but
its ratings do not count toward opening backtesting (DECISIONS, "Ruling, 4 October 2026
— round 8's result …"), and the fixes of 5 October change the engine again, so **no
backtesting yet.** What opens it is now ruled (DECISIONS, "Ruling, 29 September 2026 —
what opens backtesting"): building needs Items 2, 3, 6 and 18 rated Compliant or fixed
and confirmed, no Critical or Major finding open, every fix confirmed by the same
auditor, and Viktor's declaration; running needs Goal B's harness built and tested and a
known-good checkpoint. Claude's second point of 21 September — the rule exists only as
text — is answered inside it: the entry-point guard is built with the first backtest
code.

**The twenty-second to thirty-first sessions (29–30 September)** prepared round 7, sent
it and closed it. Their accounts are in HISTORY, in this file's earlier versions; the
last, as it stood at `1523e0c`, was moved there by `ff12e17`.

**The sessions of 4 October** (`ff12e17`, `4a4c6ce`, `217ede6`, `d27743f` to `040a529`,
and `9e42d30`) filed the delegation, built round 8's tooling, wrote rev 9, sent round 8's
two runs and Part 7, and filed Viktor's ruling on the result. Their accounts are in
HISTORY, in this file's versions from `ff12e17` to `9e42d30`, the last moved there by
`eb86846`; what was filed from Claude's memory notes rather than from a chat is marked
there.

**The session of the night of 4 to 5 October** landed no commit. Viktor asked for a full
read-only review of the engine, the Constitution and round 8's audit, its findings to go
to triage beside round 8's and the report to stay outside the repository. Claude read the
tip `9e42d30` (a clone, checked against `master` and `origin/master` off Viktor's disk),
ran the engine's code on his real AERO candles, rebuilt from the run archives, and wrote
the review; Viktor triaged both the same night, every point by agreeing to Claude's
suggestion. A comparison with Freqtrade followed, read from Viktor's copy on F:. The
record is a resume note, `Docs\01_Handovers_and_Resume_Prompts\Phase7_Resume_2026-10-05.md`
in `G:\Phase_7_Engine_Random_Files`, and the reports beside it (above).

**The session of 5 October that filed the triage** (`eb86846`, docs only) had Viktor
confirm point 1, re-derived the triage's figures from the live log, and named the ten
test records in it. Its account is in HISTORY, in this file's version at `eb86846`,
moved there by `c2b07fb`.

**The session of 5 October, evening** (`c2b07fb`) landed fix 1, the stop, scoped in full
before any diff and with its live run before the commit. Its account is in HISTORY, in
this file's version at `c2b07fb`, moved there by `1b25f36`.

**The session of the night of 5 to 6 October** (`1b25f36`) landed fix 2, the trend
gate, scoped in full before any diff and with its live run before the commit; its two
test steps ran after the live run. Its account is in HISTORY, in this file's version
at `1b25f36`, moved there by `fcb7823`.

**The session of 6 October, early evening** (`fcb7823`) landed fix 3, the regime,
scoped in full before any diff, with the live log replayed through the risk check on
the code before and after, and with its live run before the commit. Its account is in
HISTORY, in this file's version at `fcb7823`, moved there by `9e507b1`.

**The session of 9 October** (`6469a67`) landed N5, the second patch of the label and
record batch, scoped in full before any diff, with the 38 run archives replayed before
and after and its live run before the commit; it also filed the positions of 6 and
7 October in DECISIONS. Its account is in HISTORY, in this file's version at `6469a67`,
moved there by `ae37795`. The accounts of the sessions before it are in the versions
before that.

**The session of 10 October, afternoon** (`ae37795`) landed F3, the third patch of the
batch: the validator refuses a frame with no readable time axis. It ran the auditor's
reproduction before building and found its account of the outcome wrong (Work order,
item 4, F3). Its account is in HISTORY, in this file's version at `ae37795`, moved there
by `9d00d99`.

**The session of 10 October, evening** (`9d00d99`) landed F5, the fourth patch of the
batch: the BAND DISTANCE line names the band's midpoint. Its account is in HISTORY, in
this file's version at `9d00d99`, moved there by `27d3ed5`.

**The session of 11 October, evening** (`27d3ed5`) landed F6, the fifth patch of the
batch: `clean_series` accepts only methods that read no later row. Its account is in
HISTORY, in this file's version at `27d3ed5`, moved there by `9051ffd`.

**The session of 11 October, late evening** (`9051ffd`) landed F8, the sixth patch of
the batch: "VWMA" names only the engine's VWMA, and the momentum label is printed once.
Its account is in HISTORY, in this file's version at `9051ffd`, moved there by
`e5ac20a`.

**The session of 11 October, near midnight, to 12 October, early morning** (`e5ac20a`)
landed F9, the seventh patch of the batch: four claims the code did not support, and
the labels ruled in with them. Its account is in HISTORY, in this file's version at
`e5ac20a`, moved there by `ef65f46`.

**The session of 12 October, morning** (`ef65f46`, docs only) filed Viktor's ruling of
08:24: the panel's eleven fallback readings and the two repeated readings join the
batch. Its account is in HISTORY, in this file's version at `ef65f46`, moved there by
`797bdc9`. Its two test steps were skipped at the time; Viktor
ran both on Windows at 09:06 on 12 October, and both matched (pytest 792;
`run_tests.py` 721 / 0 / 32) — recorded here at his instruction.

**The session of 12 October, evening, to 13 October, night** (`797bdc9`), configured
for Claude Opus 5.5, opened at `ef65f46` — `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it — and asked Viktor first, as the pace rule says, between B4's
labels and the shape of the 12 October additions. Claude read the three fallbacks found
filing that ruling and showed that none can fire on the engine's path; a run of the
suite that recorded every `.get` default taken found 15 test files handing the panel
hand-built decisions, and no `engine_core` default taken. Claude's first lean, to
remove the fallbacks, was wrong, and was corrected to UNKNOWN once checked. Viktor
agreed to Claude's suggestions at 01:13 on 13 October and settled two questions the
rule left open by choosing the option Claude recommended (DECISIONS, "Ruling,
13 October 2026 — the fallback sweep …", which records Claude's three errors on the
way). It landed patch 1, the sweep, at `797bdc9`, with its live run before the
commit. Its account is in HISTORY, in this file's version at `797bdc9`, moved there by
`69c92d6`.

**The session of 13 October, night** (`69c92d6`) landed patch 2, the two repeated
readings, with its live run before the commit. Its pytest step ran on Windows before
the live run: the cache staged off Viktor's disk on 14 October was rewritten at 05:41
on 13 October and holds the five new tests' ids; the live record is from 05:50, the
commit from 06:05. Its account is in HISTORY, in this file's version at `69c92d6`,
moved there by `22a9a35`.

**The session that landed B4's labels** (`22a9a35`) ruled their shape at 06:23 on
14 October and landed them with the live run before the commit. Its file dated it "13
October, morning, to 14 October, morning"; from Viktor's disk, the apply was at 22:53
on 14 October, the pytest cache was rewritten at 22:55 and holds the eight new tests'
ids, the live record is from 23:00 on the new `code_hash`, and the commit from 23:09.
Its account is in HISTORY, in this file's version at `22a9a35`, moved there by
`d77a8c4`.

**The session that landed B7** (`d77a8c4`) ruled its shape at 02:12 on 15 October and
landed it with the live run before the commit. Its file dated it "14 October, night,
to 15 October, night"; from Viktor's disk, the apply was at 02:59 on 15 October, the
pytest cache was rewritten at 03:02 and holds the five new tests' ids, the live record
is from 03:49 on the new `code_hash`, and the commit from 03:52. Its account is in
HISTORY, in this file's version at `d77a8c4`, moved there by `64ad625`.

**The session that landed B9** (`64ad625`) ruled its two calls at 07:55 on 15 October
and landed B9 with the live run before the commit. Its file dated it "15 October, from
03:55"; as its commit message records from Viktor's disk, the apply was at 10:01 and
the pytest cache was rewritten at 10:03 and holds the five new tests' ids; the live
record is from 10:18 on the new `code_hash`, and the commit from 10:29. Its account is
in HISTORY, in this file's version at `64ad625`, moved there by `9ea1cf3`.

**The session that landed B10** (`9ea1cf3`) ruled its calls at 11:00 and 11:13 on
15 October and landed B10 with the live run before the commit. As its commit message
records from Viktor's disk, the apply was at 12:10 and the pytest cache was rewritten
at 13:05 and holds the ten new tests' ids; the live record is from 13:14 on the new
`code_hash`, and the commit from 13:30. Its account is in HISTORY, in this file's
version at `9ea1cf3`, moved there by `f00bef6`.

**The session that landed Part 4's three test shapes** (`f00bef6`) ruled their shapes
at 14:28 and 15:51 on 15 October and landed them without a live run, since they move
no `code_hash`. Its file dated it "15 October, from 13:33". From Viktor's disk, staged
on 16 October: the files it changed were written at 16:18:01, the pytest cache was
rewritten at 16:20:45, the commit is from 16:40:36 and `origin/master`'s ref from
16:40:48. Its account is in HISTORY, in this file's version at `f00bef6`, moved there
by `36de35d`.

**The session that decided the fix verification** (`36de35d`) opened on 15 October at
18:47 at `f00bef6`, paused at 18:56 for Viktor's weekly usage on Claude's advice, and
resumed at 04:27 on 16 October; with "Do it." at 04:28 Viktor agreed to splitting the
first stage in two. It filed the decision, docs only, committed at 05:30. Its account is
in HISTORY, in this file's version at `36de35d`, moved there by `78ea37d`.

**The session that sent the fix verification and filed its report** (`78ea37d`,
`d3188f2`) opened on 16 October at 05:44 at `36de35d`, configured for Claude Opus 5.5.
Viktor asked for a budget estimate first; with 13% of his weekly usage left, he paused
at 06:16 on Claude's advice and resumed at 06:17 on 17 October after the reset.
`78ea37d` landed the tooling: the apply was at 07:08, the pytest cache was rewritten 3
minutes later and holds the 25 new tests' ids, and the commit is from 08:39. Viktor's
dry run on Windows printed the sandbox's payload SHA-256 and token count exactly; the
tag was pushed; the send ran from 08:55 to 08:59. `d3188f2` filed the report and the
run's four files, and corrected three passages `78ea37d` left stale. From Viktor's disk,
staged in the session of 17 October from 09:24: the files its patch changed were
written at 09:15:45, the pytest
cache was rewritten at 09:18:24, and the commit is from 09:22:28. Its account is in
HISTORY, in this file's version at `d3188f2`, moved there by `67f6ec1`.

**The session that accepted the fix verification** (`67f6ec1`, docs only) opened on
17 October at 09:24 at `d3188f2`, configured for Claude Opus 5.5. Before Viktor wrote
anything, Claude named what its filed check of the report had missed — A.2's list. He
ruled at 09:37, by agreeing to Claude's suggestion (DECISIONS, "Ruling, 17 October 2026 —
round 8's fix verification accepted …", "How it was made"). `67f6ec1` filed the ruling
and corrected passages left stale. From Viktor's disk, staged in the session of
17 October from 10:34: the files its patch changed were written at 10:08:20, the
pytest cache was rewritten at 10:11:43, and the commit is from 10:19:51. Its account
is in HISTORY, in this file's version at `67f6ec1`, moved there by `0491b84`.

**The session that landed the forward measurement** (`0491b84`) opened on 17 October at
10:34 at `67f6ec1`, configured for Claude Opus 5.5. Asked what he wanted to do, Viktor
asked for Claude's suggestions at 10:50 and took them at 10:56; asked again at 11:42, he
agreed at 11:46 (DECISIONS, "Ruling, 17 October 2026 — the forward measurement …",
"How it was made"). Claude reissued the roster and ledger under the delegation. It
landed `main.py`'s change with its live runs before the commit, one per pair by hand,
recorded in its message. From Viktor's disk, staged in the session from 14:10: the
first patch's files were written at 13:14:04; the pytest cache was rewritten at 13:17:44, as that
session read it, and again at 13:54:08, 3 minutes 2 seconds after the second patch's
files were written at 13:51:06, and holds the nine new tests' ids; the live records
are from 13:27:45 to 13:29:16; the commit is from 13:59:27, and `origin/master`'s ref
from 13:59:43. Its account is in HISTORY, in this file's version at `0491b84`, moved
there by `a235783`.

**The session of 17 October, from 14:10**, configured for Claude Opus 5.5, opened at
`0491b84`, GitHub's tip, cloned; `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it, matched it, and so did every file its first commit changes,
byte for byte. Viktor asked for Claude's work first, as one docs-only commit. Claude drafted
README's three rows; Viktor approved them as drafted at about 14:30, with the two
sentences that would have contradicted them, and put the other stale passages Claude
found on the list (Open items). Claude read the forward measurement's first runs and
the trend scores from the logs on his disk and filed them (Open items, the forward
measurement; "Found after 22 September", B1), with his query of the scheduled task,
pasted at 14:28, and set how the measurement is counted before any reading (DECISIONS,
"Decision, 17 October 2026 — how the forward measurement is counted"). The session
paused at 14:44 at Viktor's word, with 3% of his session limit left and the patch and
its message already on his disk, and resumed at 16:26 after the reset. `a235783` landed
them, `README.md` and docs only: from Viktor's disk, the apply was at 16:27:35, the
pytest cache was rewritten at 16:31:18, the commit is from 16:48:25 and
`origin/master`'s ref from 16:48:39, and GitHub's tip matched the verified files byte
for byte. `8d5d64a` filed Viktor's rulings of 16:58 on two of the questions of
6 October, docs only: from his disk, the apply was at 17:08:32, the pytest cache was
rewritten at 17:12:10, the commit is from 17:29:56 and `origin/master`'s ref from
17:30:08, and GitHub's tip matched the verified files byte for byte. `a48d9e5` filed
his ruling of 17:44 on what follows if Amazon fails the check twice, docs only: from
his disk, staged in the session from 18:43, the apply was at 18:12:06, the pytest
cache was rewritten at 18:15:11, the commit is from 18:28:49 and `origin/master`'s ref
from 18:29:01, and GitHub's tip, cloned, matched his disk's two files byte for byte.

**The session of 17 October, from 18:43, going on into 18 October**, configured for
Claude Opus 5.5, opened at
`a48d9e5`, GitHub's tip, cloned; `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it, matched it, and so did both files its first commit
changes, byte for byte. Viktor asked for the scheduled task's second run to be filed, read from
`logs/phase7_engine.log` on his disk, and then for the four held-back defects. Claude
read the process log and the ten decision logs, staged off his disk at 18:46 and
19:12 (Open items, the forward measurement). `fbd7877` filed the first, docs only:
from his disk, the apply was at 05:18:51 on 18 October, the pytest cache was rewritten
at 05:22:59, the commit is from 05:36:29 and `origin/master`'s ref from 05:36:43, and
GitHub's tip, fetched, matched the verified files byte for byte. The session went on
on 18 October: Viktor ruled on the four at 07:58 and 09:28, after Claude's search of
the files a scoped package would carry, and `8311167` filed the ruling, docs only:
from his disk, staged in the session of 19 October, the apply was at 08:02:55 on
19 October, the pytest cache was rewritten at 08:05:56, the commit is from 08:48:57
and `origin/master`'s ref from 08:49:11, and GitHub's tip, cloned, matched his disk's
two files byte for byte.

**The session of 19 October, from 09:08**, configured for Claude Opus 5.5, opened at
`8311167`, GitHub's tip, cloned; `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it, matched it, and so did both files its commit changes, byte
for byte. Viktor asked for the forward measurement's line on the 14:00 close of
18 October to be corrected, in the session's first commit. Claude read the process
log, staged off his disk at 09:18 (Open items, the forward measurement). `d2dddf7`
made the correction, docs only: from his disk, staged in the session from 10:19, the
apply was at 09:51:49, the pytest cache was rewritten at 09:54:44, the commit is from
09:59:41 and `origin/master`'s ref from 09:59:56, and GitHub's tip, cloned, matched his
disk's two files byte for byte. Four points of that session stayed in chat, and Viktor
listed them at the start of the next: Claude's suggestion to sort the list for after
the audit, docs only, nothing filed until he approved it (ruled at 11:03, above); after
he sorts the Bedrock billing, Claude checks whether Nova 2 Pro can be reached and
whether the full package fits (Open items, the independent audit); his PC is now on day
and night, and the process log is read after 14:05 on 19 October for the 14:00
question (Open items, the forward measurement); and `d2dddf7`'s landing, not yet in
this file, was to be read off his disk. Its account is in HISTORY, in this file's
version at `d2dddf7`, moved there by `aa9e7ac`. (`391c338` left this sentence saying
"the commit that writes this line"; corrected on 20 October.)

**The session of 19 October, from 10:19**, configured for Claude Opus 5.5, opened at
`d2dddf7`, GitHub's tip, cloned; `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it, matched it, and so did all three files its commit changes,
byte for byte. Viktor asked for the sort of the list for after the audit first, and
agreed to it at 11:03 (above). `aa9e7ac` filed the ruling and `d2dddf7`'s landing, docs
only: from his disk, staged in the session from 18:16, the apply was at 11:42:43, the
pytest cache was rewritten at 11:45:34, the commit is from 11:55:08 and
`origin/master`'s ref from 11:55:23, and GitHub's tip, cloned, matched his disk's three
files byte for byte. Viktor had read the same times off his disk at 12:06 and left
them in chat, with the 14:00 reading not yet made; he listed both at the start of the
next session. Its account is in HISTORY, in this file's version at `aa9e7ac`, moved
there by `391c338`.

**The session of 19 October, from 18:16, going on into 20 October**, configured for
Claude Opus 5.5, opened at `aa9e7ac`, GitHub's tip, cloned; `master` and
`origin/master` on Viktor's disk, from `.git/refs` staged off it, matched it, and so
did every file its commit changes, byte for byte. Viktor asked for the 14:00 reading
first, read from the process log staged off his disk (Open items, the forward
measurement), and on 20 October for Claude's suggestions, which he took (above).
`391c338` filed the three rulings, the reading and `aa9e7ac`'s landing, with README's
"Engine code" and "Release gate" rows and the paragraph under its table, in wording
he approved, docs and `README.md`: from his disk, staged in the session of 20 October
from 09:18, the apply was at 08:57:41, the pytest cache was rewritten at 09:00:34, the
commit is from 09:13:11 and `origin/master`'s ref from 09:13:25, and GitHub's tip,
cloned, matched his disk's four files byte for byte. Viktor had read the same times off
his disk at 09:17 and left them in chat; he listed them at the start of the next
session. Its account is in HISTORY, in this file's version at `391c338`, moved there by
`8360923`.

**The session of 20 October, from 09:18**, configured for Claude Opus 5.5, opened at
`391c338`, GitHub's tip, cloned; `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it, matched it, and so did every file `391c338` changes and
every file `8360923` changes, byte for byte. Viktor asked for `391c338`'s landing
first, then for Claude to decide what is next, and at 10:01 for it to start (above).
`8360923` landed entries 13, 21 and 28 and recorded `391c338`'s landing: comments and
docstrings in `core/engine_core.py`, `models/risk_model.py`, `run_tests.py` and five
test files, and docs: from his disk, staged in the session from 11:13, the apply was at
10:44:24, the pytest cache was rewritten at 10:47:55, the commit is from 11:03:26 and
`origin/master`'s ref from 11:03:39, and GitHub's tip, cloned, is `8360923`. Claude had
read the same times off his disk after the push, in chat only; Viktor listed them, with
Claude's suggestion for what came next, at the start of the next session. Its account is in
HISTORY, in this file's version at `8360923`, moved there by `ed005a0`.

**The session of 20 October, from 11:13**, configured for Claude Opus 5.5, opened at
`8360923`, GitHub's tip, cloned; `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it, read `8360923`. Each of the eleven files `8360923` changes is,
on his disk, byte for byte an autocrlf checkout of GitHub's tip — the commit's blob with
every LF as CRLF, which is how git checks a text file out on Windows here (`* text=auto`);
compared with the raw blobs, every one differs by its CRs alone. Viktor asked for
`8360923`'s landing first, then for Claude to decide what is next (above). `ed005a0`
landed entry 48 and recorded `8360923`'s landing: one test in
`tests/test_send_round8_fix_verification.py`, and docs. From his disk, staged in that
session after the push: the apply was at 11:37:58, the pytest cache was rewritten at
11:42:14, the commit is from 11:53:21 and `origin/master`'s ref from 11:53:40; `master`
and `origin/master` read `ed005a0`, GitHub's tip, fetched, is `ed005a0`, and its four
files on his disk and on GitHub are byte for byte the tree that was verified.
`e88e0dd` landed entry 36 and recorded `ed005a0`'s landing: one test in
`tests/test_decision_bar_integrity.py`, and docs: from his disk, staged in that session
after the push, the apply was at 13:59:36, the pytest cache was rewritten at 14:04:12,
the commit is from 14:23:07 and `origin/master`'s ref from 14:23:19, and GitHub's tip,
fetched, is `e88e0dd`. Claude had read those times off his disk after the push, in chat
only, and had decided entry 37 next, in chat; Viktor listed both at the start of the
next session. Its account is in HISTORY, in this file's version at `e88e0dd`, moved
there by `d508b29`.

**The session of 20 October, from 17:49, going on to 24 October**, configured for
Claude Opus 5.5, opened at
`e88e0dd`, GitHub's tip, cloned; `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it, read `e88e0dd`. Each of the three files `e88e0dd` changes is,
on his disk, byte for byte an autocrlf checkout of GitHub's tip; compared with the raw
blobs, each differs by its CRs alone. The times above were read off his disk again:
the three files' mtimes, `.pytest_cache/v/cache/nodeids`, the commit date and `HEAD`'s
reflog, and `origin/master`'s reflog line "update by push". Viktor asked for
`e88e0dd`'s landing first, then for entry 37 (above). `d508b29` landed entry 37 and
recorded `e88e0dd`'s landing: six test files, `README.md`'s test counts, and docs. From
his disk, staged in that session after the push: the apply was at 08:29:24 on
21 October, the pytest cache was rewritten at 08:32:13 and holds the new tests' ids, the
commit is from 08:36:45 and `origin/master`'s ref from 08:36:58; `master` and
`origin/master` read `d508b29`, GitHub's tip, fetched, is `d508b29`, and its ten files on
GitHub are byte for byte the tree that was verified. `9f2f3d7` recorded that, the
forward measurement's runs of 20 and 21 October (Open items) and the document of
24 October (above): docs only. From his disk, staged in that session after its push: the
apply was at 18:47:23 on 24 October, the pytest cache was rewritten at 18:50:42, the
commit is from 18:54:34 and `origin/master`'s ref from 18:54:48; `master` and
`origin/master` read `9f2f3d7`, the commit message on his disk is the one delivered, and
`docs/PHASE7_NEXT.md` on his disk is the file built. GitHub could not be reached from
Claude's sandbox at first, because the repository had been made private; Viktor made it
public again that evening, and GitHub's `9f2f3d7`, fetched then, is byte for byte the
tree verified before that delivery (`d410bfa` left this paragraph saying its tip was
not fetched; corrected by `34d8e3b`). `d410bfa` landed the
overlap and decision-impact tool, with its tests and docs. From his disk, staged after
its push: the apply was at 19:39:43 on 24 October, the commit is from 19:40:11 and
`origin/master`'s ref from 19:40:22, its reflog line "update by push"; `master` and
`origin/master` read `d410bfa`, and GitHub's tip, fetched, is `d410bfa`, byte for byte
the tree verified before delivery, with the commit message delivered. Its two test steps
had not run before the commit: it came 28 seconds after the apply, and the pytest
cache on his disk was last written at 18:50:42, by `9f2f3d7`'s run. Claude asked for
them after the push, under their original numbers, to stop only if a count differed:
the cache was rewritten at 19:43:56 and holds the 13 new tests' ids, and Viktor
reported "Done. All good." `34d8e3b` recorded that, docs only. From his disk, staged
after its push in that session and read again in the session from 20:16: the apply
was at 20:06:09 on 24 October, the pytest cache was rewritten at 20:09:00, the commit is
from 20:14:19 and `origin/master`'s ref from 20:14:34, its reflog line "update by push";
`master` and `origin/master` read `34d8e3b`, and GitHub's tip, fetched, is `34d8e3b`,
byte for byte the tree verified before delivery. Claude had read those times off his
disk after the push, in chat only; Viktor listed them at the start of the next session.
Its account is in HISTORY, in this file's version at `34d8e3b`, moved there by
`ad34c02`.

**The session of 24 October, from 20:16**, configured for Claude Opus 5.5, opened at
`34d8e3b`, GitHub's tip, cloned; `master` and `origin/master` on Viktor's disk, from
`.git/refs` staged off it, read `34d8e3b`. Its one file, `docs/PHASE7_NEXT.md`, is on
his disk byte for byte an autocrlf checkout of GitHub's tip, and its mtime is still the
apply's. The times above were read off his disk again: the file's mtime,
`.pytest_cache/v/cache/nodeids`, the commit date and `HEAD`'s reflog, and
`origin/master`'s reflog line "update by push". And the cache's `lastfailed`, not read
before in this project, is `{}`, last written at 13:37:30 on 26 September, so the pytest
run of 20:09:00 recorded no failure: pytest 9.1.1 rewrites that file when a run's
failures differ from it and leaves it alone when they do not (an experiment in the
Linux sandbox, not on Windows). `run_tests.py` leaves no trace, so its count for
`34d8e3b` rests on Viktor's silence. GitHub's `34d8e3b` is the commit his `master`
reads, so its tree is the one his apply produced; the tree verified before that delivery
was in the sandbox of the session before and is not compared again here. Viktor asked
for `34d8e3b`'s landing first, then which Open items are his and which Claude's, then
for Claude's suggestion (above). `ad34c02` landed entry 49 and recorded `34d8e3b`'s
landing: two test files, `README.md`'s test counts, and docs. From his disk, staged in
the next session: the apply was at 21:34:19 on 24 October, the pytest cache was
rewritten at 21:39:04 and holds the new test's id, the commit is from 21:50:48 and
`origin/master`'s ref from 21:51:00, its reflog line "update by push"; `master` and
`origin/master` read `ad34c02`. GitHub's tip was not fetched in that session: the
sandbox was asked for credentials, the repository being private. Claude had read those
times off his disk after the push, in chat only; Viktor listed them at the start of the
next session. Its account is in HISTORY, in this file's version at `ad34c02`, moved
there by `89d2367`.

**The session of 25 October, from 15:20**, configured for Claude Opus 5.5, opened at
`ad34c02`. GitHub could not be read from Claude's sandbox at first: Viktor said at
15:21 that the repository was private, and attaching it to the session failed, GitHub
not being linked to Claude. He made it public again by 16:17; GitHub's tip, read with
`git ls-remote` and no credentials at 16:17:25 and again at his request at 16:20:54, is
`ad34c02`, and the sandbox cloned it. `master` and `origin/master` on his disk, from
`.git/refs` staged off it, read `ad34c02`; `.git/FETCH_HEAD` does not exist, so no
fetch has run in that clone and its `origin/master` is his git's record of the push.
Each of the six files `ad34c02` changes is on his disk byte for byte an autocrlf
checkout of GitHub's tip, CRLF throughout, and their mtimes are still the apply's,
21:34:19.192 to .200. The times above were read off his disk: those mtimes,
`.pytest_cache/v/cache/nodeids`, the commit object's date and `HEAD`'s reflog, and
`origin/master`'s reflog line "update by push". The cache holds
`tests/test_imports.py::test_engine_modules_is_every_module_in_the_tree`, which
`34d8e3b`'s `tests/test_imports.py` does not contain (read from GitHub's clone), so that
run collected the applied tree; its `lastfailed` is still `{}`, last written at
13:37:30 on 26 September, so the run recorded no failure. `run_tests.py` leaves no
trace, so its count for `ad34c02` rests on Viktor's silence. `89d2367` filed the
rulings and decisions above and recorded `ad34c02`'s landing: docs and `README.md`.
From his disk, staged in the next session: the apply was at 17:26:02 on 25 October,
the pytest cache was rewritten at 17:30:51, the commit is from 17:46:51 and
`origin/master`'s ref from 17:47:04, its reflog line "update by push"; `master` and
`origin/master` read `89d2367`. Claude had read those times off his disk after the
push, and found GitHub's tip and its four files byte for byte what was verified before
delivery, and its commit message the one delivered, line endings aside, in chat only;
Viktor listed them at the start of the next session, with the README wording approved
by his proceeding past its stop. (`b387c03` left this sentence saying the commit
message, too, was byte for byte what was verified. It was compared with its line
endings made the same and its ends trimmed: delivered CRLF, it is stored LF, as
`git commit -F` stores it — on git 2.43 in the sandbox, and in `89d2367`'s and
`b387c03`'s commit objects, made on Windows. Claude's error, corrected on
26 October.) Its account is in HISTORY, in this file's version at `89d2367`, moved
there by `b387c03`.

**The session of 25 October, from 17:56**, configured for Claude Opus 5.5, opened at
`89d2367`, GitHub's tip, cloned at 18:10 and read again with `git ls-remote` at 18:54;
`master` and `origin/master` on Viktor's disk, from `.git/refs` staged off it, read
`89d2367`. Each of the four files `89d2367` changes is on his disk byte for byte an
autocrlf checkout of GitHub's tip, and their mtimes are still the apply's, 17:26:02.733
to .744. The times above were read off his disk again: those mtimes,
`.pytest_cache/v/cache/nodeids`, the commit object's date and `HEAD`'s reflog, and
`origin/master`'s reflog line "update by push". The cache's `lastfailed` is still `{}`,
last written at 13:37:30 on 26 September, so the run of 17:30:51 recorded no failure.
`89d2367` changed no test, so the cache's ids cannot show which tree that run
collected; its time, 4 minutes 49 seconds after the apply, shows it ran after it.
`run_tests.py` leaves no trace, so its count for `89d2367` rests on Viktor's silence.
The tree verified before that delivery was in the sandbox of the session before and is
not compared again here. `b387c03` landed entry 51 and recorded `89d2367`'s landing:
three test files, `README.md`'s test counts, and docs. From his disk, staged in the
next session: the apply was at 19:10:28 on 25 October, the pytest cache was rewritten
at 19:13:22 and holds the new test's id, the commit is from 19:18:19 and
`origin/master`'s ref from 19:18:30, its reflog line "update by push"; `master` and
`origin/master` read `b387c03`. Claude had read those times off his disk after the
push, and found GitHub's tip, `b387c03`, and an autocrlf checkout of its seven files
byte for byte the tree verified before delivery and the files on his disk, and its
commit message the one delivered, line endings aside, in chat only. That session's
first comparison of GitHub's files with his disk failed: it added a CR to each line of
files its `git archive` had already written with CRLF, that clone's `core.autocrlf`
being `true`; redone, they matched. The record it wrote for Viktor called the commit
message byte-identical and put that failure down to GitHub's files being CRLF; neither
is what was shown (the session of 25 October, from 19:20, below). Its account is in
HISTORY, in this file's version at `b387c03`, moved there by `9862568`.

**The session of 25 October, from 19:20, going on to 26 October**, configured for
Claude Opus 5.5, opened at `b387c03`. GitHub's tip, read with a bare clone at the
start of the session on 25 October, is `b387c03`, its parent `89d2367`; its seven
files are stored with LF, no line of them ending in CRLF, and the messages of
`b387c03` and `89d2367` hold no CR. On 26 October GitHub asked the sandbox for
credentials, and attaching the repository failed, GitHub not being linked to Claude;
so the sandbox's repository was built from Viktor's own — the three packs and 76 loose
objects of `E:\phase7_engine\.git`, his branch, remote and tag refs, staged off his
disk: 350 commits, `git fsck --connectivity-only` reporting nothing missing, checked
out at `b387c03` with `core.autocrlf` true. `master` and `origin/master` on his disk,
from `.git/refs` staged off it, read `b387c03`. Each of the seven files `b387c03`
changes is on his disk byte for byte that checkout, and their mtimes are still the
apply's, 19:10:28.505 to .521. The times above were read off his disk again on
26 October: those mtimes, `.pytest_cache/v/cache/nodeids`, the commit object's date
and `HEAD`'s reflog, and `origin/master`'s reflog line "update by push". The cache's
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
19:13:22, 2 minutes 54 seconds after the apply, recorded no failure, and it holds
`tests/test_imports.py::test_the_suite_walks_the_files_code_hash_reads`, which only
the applied tree has. `run_tests.py` leaves no trace, so its count for `b387c03` rests
on Viktor's silence. `9862568` landed entry 54 and recorded `b387c03`'s landing: a
build script under `docs/`, one test file, `README.md`'s test counts, and docs. From
his disk, staged in the next session: the apply was at 11:08:47 on 26 October, the
pytest cache was rewritten at 11:12:15 and holds the new test's id, the commit is from
11:18:58 and `origin/master`'s ref from 11:19:48, its reflog line "update by push";
`master` and `origin/master` read `9862568`. Claude had read those times off his disk
after the push, and found GitHub's tip, `9862568` — read at 16:49, the repository
public again — an autocrlf checkout of its six files byte for byte the tree verified
before delivery and the files on his disk, GitHub's six blobs LF, and its commit
message the one delivered with its CRs removed, byte for byte, in chat only; Viktor
listed them at the start of the next session. Its account is in HISTORY, in this
file's version at `9862568`, moved there by `3d7e6cb`.

**The session of 26 October, from 16:51**, configured for Claude Opus 5.5, opened at
`9862568`. GitHub's tip, read with `git ls-remote` at 16:56:03 and again at 16:58:19
with every credential source in the sandbox switched off, is `9862568`, its parent
`b387c03`, and the sandbox cloned it at 16:56; at 18:10 GitHub asked the sandbox for
credentials again. `master` and `origin/master` on his disk, from `.git/refs` staged
off it, read `9862568`. The commit object, staged off his disk, hashes to that name
and is byte for byte GitHub's, with no CR in it. Each of the six files `9862568`
changes is on his disk byte for byte an autocrlf checkout of GitHub's tip, whose six
blobs hold no CR, and their mtimes are still the apply's, 11:08:47.570 to .585. The
times above were read off his disk again: those mtimes,
`.pytest_cache/v/cache/nodeids`, the commit object's date and `HEAD`'s and `master`'s
reflogs, and `origin/master`'s reflog line "update by push". The cache's `lastfailed`
is still `{}`, last written at 13:37:30 on 26 September, so the run of 11:12:15,
3 minutes 28 seconds after the apply, recorded no failure, and it holds
`tests/test_send_audit_round.py::test_the_package_reads_the_engine_code_hash_reads`,
which only the applied tree has. Neither delivery file is left in the repository's
root. `run_tests.py` leaves no trace, so its count for `9862568` rests on Viktor's
silence. The commit message was compared with the one delivered, and the six files
with the tree verified before delivery, by the session before, in its sandbox: the
delivered message was deleted by its step 14 and that sandbox is gone, so neither is
compared again here. `3d7e6cb` landed entry 55 and recorded `9862568`'s landing: a
build script under `docs/`, one test file, `README.md`'s test counts, and docs. From
his disk, staged in the next session: the apply was at 18:25:03 on 26 October, the
pytest cache was rewritten at 18:30:11 and holds the new test's id, the commit is from
18:44:33 and `origin/master`'s ref from 18:44:47, its reflog line "update by push";
`master` and `origin/master` read `3d7e6cb`. Claude had read those times off his disk
after the push, and found GitHub's tip, `3d7e6cb` — read at 18:56, the repository
public again — an autocrlf checkout of its six files byte for byte the tree verified
before delivery and the files on his disk, GitHub's six blobs LF, and its commit
message the one delivered with its CRs removed, byte for byte, in chat only; Viktor
listed them at the start of the next session. Its account is in HISTORY, in this
file's version at `3d7e6cb`, moved there by `78204ff`.

**The session of 26 October, from 18:56**, configured for Claude Opus 5.5, opened at
`3d7e6cb`. GitHub's tip, cloned by the sandbox at 18:57 and read with `git ls-remote`
at 18:58:39 with git's credential helper and prompts switched off, is `3d7e6cb`, its
parent `9862568`; whether the sandbox's network proxy adds credentials of its own was
not checked. `master` and `origin/master` on his disk, from `.git/refs` staged off it,
read `3d7e6cb`. The commit object, staged off his disk, hashes to that name and is
byte for byte GitHub's, with no CR in it, and `.git/COMMIT_EDITMSG` is byte for byte
its message. Each of the six files `3d7e6cb` changes is on his disk byte for byte an
autocrlf checkout of GitHub's tip, whose six blobs hold no CR, and their mtimes are
still the apply's, 18:25:03.677 to .687. The times above were read off his disk again:
those mtimes, `.pytest_cache/v/cache/nodeids` (18:30:11.807), the commit object's date
and `HEAD`'s reflog, the `master` ref (18:44:33.425), and `origin/master`'s ref
(18:44:47.758) and its reflog line "update by push". The cache's `lastfailed` is still
`{}`, last written at 13:37:30 on 26 September, so the run of 18:30:11, 5 minutes
8 seconds after the apply, recorded no failure, and it holds
`tests/test_send_audit_round.py::test_each_bundle_says_the_order_its_files_follow_in`,
which `9862568`'s test file does not have. Neither delivery file is left in the
repository's root: it holds no `.patch` file and no commit message file.
`run_tests.py` leaves no trace, so its count for `3d7e6cb` rests on Viktor's silence.
The commit message was compared with the one delivered, and the six files with the
tree verified before delivery, by the session before, in its sandbox: the delivered
message was deleted by its own step and that sandbox is gone, so neither is compared
again here. `78204ff` filed Claude's decision on entry 26 and recorded `3d7e6cb`'s
landing: docs only. From his disk, staged in the next session: the apply was at
19:26:51 on 26 October, the pytest cache was rewritten at 19:29:40, the commit is from
19:42:11 and `origin/master`'s ref from 19:42:25, its reflog line "update by push";
`master` and `origin/master` read `78204ff`. Claude had read those times off his disk
after the push, and found GitHub's tip, `78204ff` — read at 19:42:40, with no
credentials — its three files on his disk and GitHub's blobs, CRs aside, byte for byte
the tree verified before delivery, and its commit message the one delivered with its
CRs removed, byte for byte, in chat only; Viktor listed them at the start of the next
session. Its account is in HISTORY, in this file's version at `78204ff`, moved there by
`0d86fda`.

**The session of 26 October, from 19:43, going on to 27 October**, configured for
Claude Opus 5.5, opened at `78204ff`. GitHub's tip, cloned by the sandbox at 19:48 on
26 October and read with `git ls-remote` at 19:49:26, and again at 10:09:27 on
27 October with git's tokens, askpass, credential helper, prompts and configuration
files all removed from its environment, is `78204ff`, its parent `3d7e6cb`; whether the
sandbox's network proxy adds credentials of its own was not checked. `master` and
`origin/master` on his disk, from `.git/refs` staged off it, read `78204ff`. The commit
object, staged off his disk, hashes to that name and is byte for byte GitHub's, with no
CR in it, and `.git/COMMIT_EDITMSG` is byte for byte its message. Each of the three
files `78204ff` changes is on his disk byte for byte an autocrlf checkout of GitHub's
tip, whose three blobs hold no CR, and their mtimes are still the apply's, 19:26:51.263;
his `.git/index` lists the same 293 paths, modes and blobs as `78204ff`'s tree. The
times above were read off his disk again: those mtimes, `.pytest_cache/v/cache/nodeids`
(19:29:40.758), the commit object's date and `HEAD`'s reflog, the `master` ref
(19:42:11.776), and `origin/master`'s ref (19:42:25.104) and its reflog line "update by
push". The cache's `lastfailed` is still `{}`, last written at 13:37:30 on
26 September, so the run of 19:29:40, 2 minutes 49 seconds after the apply, recorded no
failure; `78204ff` changed no test, so there is no new test id to look for. Neither
delivery file is left in the repository's root: it holds no `.patch` file and no commit
message file. `run_tests.py` leaves no trace, so its count for `78204ff` rests on
Viktor's silence. The commit message was compared with the one delivered, and the three
files with the tree verified before delivery, by the session before, in its sandbox:
the delivered message was deleted by its own step and that sandbox is gone, so neither
is compared again here. `0d86fda` filed Viktor's ruling on entry 31 and recorded
`78204ff`'s landing: docs only. From his disk, staged in the next session: the apply was
at 10:23:44 on 27 October, the pytest cache was rewritten at 10:26:32, the commit is
from 10:43:02 and `origin/master`'s ref from 10:43:16, its reflog line "update by push";
`master` and `origin/master` read `0d86fda`. Claude had read those times off his disk
after the push, and found GitHub's tip, `0d86fda` — read at 11:06:33, with no
credentials — its three files on his disk and GitHub's blobs, CRs aside, byte for byte
the tree verified before delivery, and its commit message the one delivered with its
CRs removed, byte for byte, in chat only; Viktor listed them at the start of the next
session. Its account is in HISTORY, in this file's version at `0d86fda`, moved there by
`b8f88d8`.

**The session of 27 October, from 11:07**, configured for Claude Opus 5.5, opened at
`0d86fda`. GitHub's tip, read with `git ls-remote` at 11:09:04 with the sandbox's own
git credentials still in its environment, cloned by the sandbox at 11:10, and read again
at 11:17:53 and 12:03:12 with git's tokens, askpass, credential helper, prompts and
configuration files all removed from its environment, is `0d86fda`, its parent
`78204ff`. In that same environment GitHub answered a read of a repository that does
not exist, `CaroluxRex1987/phase7-engine-no-such-repo-probe` — once between 11:29 and
11:43, untimed, and again at 12:03:13 — with a request for credentials, so none
reached it on that request: the sandbox's network proxy added none of its own to it.
That GitHub answers "Repository not found" instead when valid credentials arrive is
known behaviour, not tested here: the control, the same read with the sandbox's own
credentials left in, got the same request for credentials, so the other answer was not
seen. `master` and `origin/master` on his disk, from `.git/refs` staged off it, read
`0d86fda`. The commit object, staged off his disk, hashes to that name and is byte for
byte GitHub's, with no CR in it, and `.git/COMMIT_EDITMSG` is byte for byte its
message. Each of the three files `0d86fda` changes is on his disk byte for byte an
autocrlf checkout of GitHub's tip, whose three blobs hold no CR, and their mtimes are
still the apply's, 10:23:44.128 to .137; his `.git/index` lists the same 293 paths,
modes and blobs as `0d86fda`'s tree. The times above were read off his disk again:
those mtimes, `.pytest_cache/v/cache/nodeids` (10:26:32.480), the commit object's date
and the reflogs of `HEAD` and `master`, the `master` ref (10:43:02.212), and
`origin/master`'s ref (10:43:16.057) and its reflog line "update by push". The cache's
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
10:26:32, 2 minutes 48 seconds after the apply, recorded no failure; `0d86fda` changed
no test, so there is no new test id to look for. No delivery file is left in the
repository's root, in `docs/` or in `Claude outputs/`: none holds a `.patch` file or a
commit message file. `run_tests.py` leaves no trace — a search of its code at `0d86fda`
finds no file written — so its count for `0d86fda` rests on Viktor's silence. The
commit message was compared with the one delivered, and the three files with the tree
verified before delivery, by the session before, in its sandbox: the delivered message
was deleted by its own step and that sandbox is gone, so neither is compared again
here. The read of 11:06:33 is the session before's; that session's reads are its own,
above. `b8f88d8` filed Viktor's ruling that a commit names the tree verified before
delivery and recorded `0d86fda`'s landing: docs only. From his disk, staged in the next
session: the apply was at 12:13:43 on 27 October, the pytest cache was rewritten at
12:16:35, the commit is from 12:22:45 and `origin/master`'s ref from 12:22:59, its
reflog line "update by push"; `master` and `origin/master` read `b8f88d8`. Claude had
read those times off his disk after the push, and found GitHub's tip, `b8f88d8` — read
at 12:24:15, with no credentials, the probe answered with a request for credentials —
its tree the one its `Verified-Tree:` line names, its three files on his disk and
GitHub's blobs, CRs aside, byte for byte the tree verified before delivery, and its
commit message the one delivered with its CRs removed, byte for byte, in chat only;
Viktor listed them at the start of the next session. Its account is in HISTORY, in
this file's version at `b8f88d8`, moved there by `a1c4218`.

**The session of 27 October, from 12:31**, configured for Claude Opus 5.5, opened at
`b8f88d8`. GitHub's tip, cloned by the sandbox at 12:33 with the sandbox's own git
credentials still in its environment, and read with `git ls-remote` at 12:34:39 with
git's tokens, askpass, credential helper, prompts and configuration files all removed
from its environment, is `b8f88d8`, its parent `0d86fda`. In that same environment,
also at 12:34:39, GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`9f69d94d4855631e07ee6dfe4c2fbc2d1cc6c8d3`, the one its `Verified-Tree:` line names,
read from GitHub alone: the first landing check to read the tree verified before
delivery again. `master` and `origin/master` on his disk, from `.git/refs` staged off
it, read `b8f88d8`. The commit object, staged off his disk, hashes to that name and is
byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for byte its
message, which ends with its `Verified-Tree:` line and its two attribution lines,
listed by `git interpret-trailers --parse` as its three trailers. Each of the three
files `b8f88d8` changes is on his disk byte for byte an autocrlf checkout of GitHub's
tip, whose three blobs hold no CR, and their mtimes are still the apply's,
12:13:43.178 to .188; his `.git/index` lists the same 293 paths, modes and blobs as
`b8f88d8`'s tree, and `git write-tree` from a copy of it gives that tree. The times
above were read off his disk again: those mtimes, `.pytest_cache/v/cache/nodeids`
(12:16:35.808), the commit object's date and the reflogs of `HEAD` and `master`, the
`master` ref (12:22:45.838), and `origin/master`'s ref (12:22:59.299) and its reflog
line "update by push". The cache's `lastfailed` is still `{}`, last written at
13:37:30 on 26 September, so the run of 12:16:35, 2 minutes 52 seconds after the
apply, recorded no failure; `b8f88d8` changed no test, so there is no new test id to
look for. No delivery file is left in the repository's root, in `docs/` or in
`Claude outputs/`: none holds a `.patch` file or a commit message file. `run_tests.py`
leaves no trace — his copy is byte for byte the tip's, unchanged since `0d86fda`, and
nothing in it writes a file — so its count for `b8f88d8` rests on Viktor's silence.
The commit message is not compared with the one delivered: by the ruling of that
morning its properties, above, are read instead. The read of 12:24:15 is the session
before's; that session's reads are its own, above. Claude's first comparison of his
index with the tree reported a difference at line 3: Claude's own script had split the
path `Claude outputs/…` at its space. Split on the tab instead, the two are identical,
and `git write-tree` agrees. `a1c4218` landed entry 56 and recorded `b8f88d8`'s
landing: a git hook and a test, with Viktor's ruling filed. From his disk, staged in
the next session: the apply was at 14:34:03 on 27 October, the pytest cache was
rewritten at 14:36:56, the commit is from 14:44:24 and `origin/master`'s ref from
14:44:37, its reflog line "update by push"; `master` and `origin/master` read
`a1c4218`. Claude had read those times off his disk after the push, and found GitHub's
tip, `a1c4218` — read at 16:36:34, with no credentials, the probe answered with a
request for credentials — its tree the one its `Verified-Tree:` line names, its seven
files on his disk and GitHub's blobs, CRs aside, byte for byte the tree verified
before delivery, and its commit message the one delivered with its CRs removed, byte
for byte, in chat only; Viktor listed them at the start of the next session. Its
account is in HISTORY, in this file's version at `a1c4218`, moved there by `713e084`.

**The session of 27 October, from 16:41**, configured for Claude Opus 5.5, opened at
`a1c4218`. GitHub's tip, cloned by the sandbox at 16:46:24 with the sandbox's own git
credentials still in its environment, and read with `git ls-remote` at 16:47:00 with
git's tokens, askpass, credential helper, prompts and configuration files all removed
from its environment, is `a1c4218`, its parent `b8f88d8`. In that same environment,
also at 16:47:00, GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`709421833cb78dff7055d77559370fecc183ba86`, the one its `Verified-Tree:` line names,
read from GitHub alone; no other line of its message begins with that key, in any case
or indentation. `master` and `origin/master` on his disk, from `.git/refs` staged off
it, read `a1c4218`, and `HEAD` names `master`. The commit object, staged off his disk,
hashes to that name and is byte for byte GitHub's, with no CR in it;
`.git/COMMIT_EDITMSG` is byte for byte its message, which ends with its
`Verified-Tree:` line and its two attribution lines, listed by
`git interpret-trailers --parse` as its three trailers. Each of the seven files
`a1c4218` changes is on his disk byte for byte an autocrlf checkout of GitHub's tip,
whose seven blobs hold no CR — `githooks/commit-msg`, pinned `eol=lf`, byte for byte
its blob — and their mtimes are still the apply's, 14:34:03.401 to .412; his
`.git/index` lists the same 295 paths, modes and blobs as `a1c4218`'s tree, the hook at
100755, and `git write-tree` from a copy of it gives that tree. The times above were
read off his disk again: those mtimes, `.pytest_cache/v/cache/nodeids`
(14:36:56.733), the commit object's date and the reflogs of `HEAD` and `master`, the
`master` ref (14:44:25.166), and `origin/master`'s ref (14:44:37.931) and its reflog
line "update by push". The cache holds the ids of the 11 tests `a1c4218` adds, the
eleven test functions of `tests/test_commit_msg_hook.py`, and its `lastfailed` is
still `{}`, last written at 13:37:30 on 26 September, so the run of 14:36:56,
2 minutes 53 seconds after the apply, collected them and recorded no failure. No
delivery file is left in the repository's root, in `docs/` or in `Claude outputs/`:
none holds a `.patch` file or a commit message file. `run_tests.py` leaves no trace —
his copy is byte for byte the tip's, and a search of it finds no call that writes a
file — so its count for `a1c4218` rests on Viktor's silence. So does the commit-msg
hook's line at his commit, which leaves no trace either; his `.git/config` sets
`core.hooksPath` to `githooks`, the folder the hook is in. The commit message is not
compared with the one delivered: by the ruling of that morning its properties, above,
are read instead. The read of 16:36:34 is the session before's; that session's reads
are its own, above. `713e084` landed entry 50 and recorded `a1c4218`'s landing: docs
and `README.md`. From his disk, staged in the next session: the apply was at 18:16:48
on 27 October, the pytest cache was rewritten at 18:20:10, the commit is from 18:25:13
and `origin/master`'s ref from 18:25:33, its reflog line "update by push"; `master`
and `origin/master` read `713e084`. Claude had read those times off his disk after the
push, and found GitHub's tip, `713e084` — read at 18:26:12, with no credentials, the
probe answered with a request for credentials — its tree the one its `Verified-Tree:`
line names, its four files on his disk and GitHub's blobs, CRs aside, byte for byte
the tree verified before delivery, and its commit message the one delivered with its
CRs removed, byte for byte, in chat only; Viktor listed them at the start of the next
session. Its account is in HISTORY, in this file's version at `713e084`, moved there
by `134f85b`.

**The session of 27 October, from 18:28**, configured for Claude Opus 5.5, opened at
`713e084`. GitHub's tip, read with `git ls-remote` between 18:33:29 and 18:34:51 with
git's tokens, askpass, credential helper, prompts and configuration files all removed
from its environment, outside any repository, is `713e084`, its parent `a1c4218`. In
that same environment, by 18:35:40, GitHub answered a read of a repository that does
not exist, `CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for
credentials, so none reached it on that request; the sandbox cloned the tip in that
environment too, from 18:35:39 to 18:35:49. The tip's tree is
`bccb9617be1a18fbec8c9aa89e03b6c49821d30e`, the one its `Verified-Tree:` line names,
read from GitHub alone; no other line of its message begins with that key, in any case
or indentation. `master` and `origin/master` on his disk, from `.git/refs` staged off
it, read `713e084`, and `HEAD` names `master`. The commit object, staged off his disk,
hashes to that name and is byte for byte GitHub's, with no CR in it;
`.git/COMMIT_EDITMSG` is byte for byte its message, which ends with its
`Verified-Tree:` line and its two attribution lines, listed by
`git interpret-trailers --parse` as its three trailers. Each of the four files
`713e084` changes — `README.md`, PHASE7_DECISIONS.md, PHASE7_HISTORY.md and this file —
is on his disk byte for byte an autocrlf checkout of GitHub's tip, CRLF on every line,
whose four blobs hold no CR, and their mtimes are still the apply's, 18:16:48.163 to
.175; his `.git/index` lists the same 295 paths, modes and blobs as `713e084`'s tree.
The times above were read off his disk again: those mtimes,
`.pytest_cache/v/cache/nodeids` (18:20:10.923), the commit object's date and the
reflogs of `HEAD` and `master` (18:25:13), the `master` ref (18:25:13.716), and
`origin/master`'s ref (18:25:33.607) and its reflog line "update by push". `713e084`
changes no file under `tests/` and no `.py` file, so the cache has no new test id to
hold; its `lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the
run of 18:20:10, 3 minutes 22 seconds after the apply, recorded no failure. No `.patch`
file or commit message file is left in the repository's root. `run_tests.py` leaves no
trace, so its count for `713e084` rests on Viktor's silence. So does the commit-msg
hook's line at his commit, which leaves no trace either; his `.git/config` sets
`core.hooksPath` to `githooks`, and run in the sandbox on the landed message, with the
landed tree staged in an index of its own, the hook prints the line predicted for it —
evidence about Linux that it accepts this commit, not that it ran on his. The commit
message is not compared with the one delivered: by the ruling of 27 October its
properties, above, are read instead. The read of 18:26:12 is the session before's;
that session's reads are its own, above. `134f85b` landed README's audit history and
layout block and recorded `713e084`'s landing: docs and `README.md`. From his disk,
staged in the next session: the apply was at 19:21:30 on 27 October, the pytest cache
was rewritten at 19:24:25, the commit is from 19:29:39 and `origin/master`'s ref from
19:29:51, its reflog line "update by push"; `master` and `origin/master` read
`134f85b`. Claude had read those times off his disk after the push, and found GitHub's
tip, `134f85b` — read at 19:30:31, with no credentials, the probe answered with a
request for credentials — its tree the one its `Verified-Tree:` line names, its three
files on his disk and GitHub's blobs, CRs aside, byte for byte the tree verified
before delivery, and its commit message the one delivered with its CRs removed, byte
for byte, in chat only; Viktor listed them at the start of the next session. Its
account is in HISTORY, in this file's version at `134f85b`, moved there by `fad0588`.

**The session of 27 October, from 19:31**, configured for Claude Opus 5.5, opened at
`134f85b`. GitHub's tip, cloned by the sandbox with the sandbox's own git credentials
still in its environment, and read with `git ls-remote` at 19:32:02 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `134f85b`, its parent `713e084`. In that same
environment, also at 19:32:02, GitHub answered a read of a repository that does not
exist, `CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for
credentials, so none reached it on that request. The tip's tree is
`068001124f6360568fca469ad6365d1451ef862b`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `134f85b`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the three files `134f85b` changes — `README.md`, PHASE7_HISTORY.md and
this file — is on his disk byte for byte an autocrlf checkout of GitHub's tip, CRLF on
every line, and, its CRs removed, hashes to the tip's blob; their mtimes are still the
apply's, 19:21:30.963 to .974. His `.git/index` lists the same 295 paths, modes and
blobs as `134f85b`'s tree, and `git write-tree` from a copy of it gives that tree. The
times above were read off his disk again: those mtimes,
`.pytest_cache/v/cache/nodeids` (19:24:25.689), the commit object's date and
`master`'s reflog (19:29:39), the `master` ref (19:29:40.225), its reflog's last line
"commit:", `713e084` to `134f85b`, and `origin/master`'s ref (19:29:51.931) and its
reflog line "update by push", the same pair. `134f85b` changes no file under `tests/`
and no `.py` file, so the cache has no new test id to hold; its `lastfailed` is still
`{}`, last written at 13:37:30 on 26 September, so the run of 19:24:25, 2 minutes
55 seconds after the apply, recorded no failure. No `.patch` file or commit message
file is left in the repository's root. Nothing differed, and no part this check could
not read again was new or bore on the landing (DECISIONS, "Ruling, 27 October 2026 — a
landing check does not report its standing gaps", filed by `fad0588`). Claude's
first comparison of his index with the tree reported a difference at line 3, the same
slip as in the session of 27 October from 12:31: Claude's own script had split the
path `Claude outputs/…` at its space. Split on the tab instead, the two are
identical, and `git write-tree` agrees.
`fad0588` filed that ruling and recorded `134f85b`'s landing: docs only. From his disk,
staged in the next session: the apply was at 15:05:44 on 28 October, the pytest cache
was rewritten at 15:08:39, the commit is from 15:22:59 and `origin/master`'s ref from
15:23:12, its reflog line "update by push"; `master` and `origin/master` read `fad0588`.
Claude had read those times off his disk after the push, and found GitHub's tip,
`fad0588` — read at 15:23:24, with no credentials, the probe answered with a request for
credentials — its tree the one its `Verified-Tree:` line names, its three files on his
disk and GitHub's blobs, CRs aside, byte for byte the tree verified before delivery, and
its commit message the one delivered with its CRs removed, byte for byte, in chat only;
Viktor listed them at the start of the next session. Its account is in HISTORY, in this
file's version at `fad0588`, moved there by `3dbd8dc`.

**The session of 28 October, from 18:23, and 29 October, from 13:08**, configured for
Claude Opus 5.5, opened at `fad0588`. GitHub's tip, read with `git ls-remote` at
18:23:39 on 28 October and again at 13:10:20 on 29 October with git's tokens, askpass,
credential helper, prompts and configuration files all removed from its environment,
outside any repository, is `fad0588`, its parent `134f85b`. In that same environment, at
both times, GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on those requests. The tip's tree is
`4d362d004aae5c3e45c3d81192aecacab0ad5ecf`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `fad0588`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the three files `fad0588` changes — PHASE7_DECISIONS.md,
PHASE7_HISTORY.md and this file — is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the apply's, 15:05:44.321 to .332. His `.git/index`
lists the same 295 paths, modes and blobs as `fad0588`'s tree. The times above were read
off his disk again: those mtimes, `.pytest_cache/v/cache/nodeids` (15:08:39.371), the
index and `.git/COMMIT_EDITMSG` (15:22:59.449), the commit object (15:22:59.684), the
`master` ref (15:22:59.687), its reflog's last line "commit:", `134f85b` to `fad0588`,
and `origin/master`'s ref (15:23:12.550) and its reflog line "update by push", the same
pair. `fad0588` changes no file under `tests/` and no `.py` file, so the cache has no
new test id to hold; its `lastfailed` is still `{}`, last written at 13:37:30 on 26
September, so the run of 15:08:39, 2 minutes 55 seconds after the apply, recorded no
failure. No `.patch` file or commit message file is left in the repository's root.
Nothing differed. **The report broke the ruling `fad0588` filed:** it also listed two
standing gaps, the commit message as delivered and the session before's read of GitHub's
tip, because the patch-delivery skill's section 10 still said to; Viktor caught it at
13:08 on 29 October (DECISIONS, "Ruling, 29 October 2026 — a ruling that changes how a
patch is delivered or checked changes the patch-delivery skill in the same session").
The three files were staged off his disk again on 29 October, before the patch was
built, and had not changed.
`3dbd8dc` filed that ruling and recorded `fad0588`'s landing: docs only. From his disk,
staged in the next session: the apply was at 14:11:01 on 29 October, the pytest cache
was rewritten at 14:14:04, the commit is from 14:23:52 and `origin/master`'s ref from
14:24:07, its reflog line "update by push"; `master` and `origin/master` read `3dbd8dc`.
Claude had read those times off his disk after the push, and found GitHub's tip,
`3dbd8dc` — read at 14:24:27, with no credentials, the probe answered with a request for
credentials — its tree the one its `Verified-Tree:` line names, its three files on his
disk and GitHub's blobs, CRs aside, byte for byte the tree verified before delivery, and
its commit message the one delivered with its CRs removed, byte for byte, in chat only;
Viktor listed them at the start of the next session. The skill's marker was put to him
after the push, moved to `3dbd8dc`. Its account is in HISTORY, in this file's version at
`3dbd8dc`, moved there by `a2ca918`.

**The session of 29 October, from 14:27**, configured for Claude Opus 5.5, opened at
`3dbd8dc`. GitHub's tip, read with `git ls-remote` at 14:28:08 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `3dbd8dc`, its parent `fad0588`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`9bd8e4e15f7bac578e10291b34df25479ba91df3`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `3dbd8dc`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the three files `3dbd8dc` changes — PHASE7_DECISIONS.md,
PHASE7_HISTORY.md and this file — is on his disk byte for byte an autocrlf checkout of
GitHub's tip, and, CRs removed, hashes to GitHub's blob; their mtimes are still the
apply's, 14:11:01.005 to .017. His `.git/index` lists the same 295 paths, modes and
blobs as `3dbd8dc`'s tree. The times above were read off his disk: those mtimes,
`.pytest_cache/v/cache/nodeids` (14:14:04.169), the index (14:23:52.646) and
`.git/COMMIT_EDITMSG` (.649), the commit object (.950), the `master` ref (.962), its
reflog's last line "commit:", and `origin/master`'s ref (14:24:07.624) and its reflog
line "update by push". `3dbd8dc` changes no file under `tests/` and no `.py` file, so
the cache has no new test id to hold; its `lastfailed` is still `{}`, last written at
13:37:30 on 26 September, so the run of 14:14:04, 3 minutes 3 seconds after the apply,
recorded no failure. No `.patch` file or commit message file is left in the
repository's root. Nothing differed. The patch-delivery skill this session loaded at
14:27 names `3dbd8dc` as the commit it was last compared with DECISIONS at: Viktor had
saved the marker. `git diff --stat 3dbd8dc HEAD -- docs/PHASE7_DECISIONS.md` was empty.
**The count behind the ruling**, made after 14:58 on 29 October in the Linux sandbox
from the candle archive on his disk, `logs/archive/` — 32 of AERO's archive files, 1,218
4h candles in two unbroken stretches, 1 January to 16 March 2025 and 23 June to
29 October 2026, and the
newest archive of each of the nine other pairs, 449 candles each, 15 August to
29 October. It counts candles, not trades, and none of it is Goal B's pinned dataset,
which is not in `data/` or `logs/`. A candle can touch both a stop `d` below an entry and
T1 `d` above it only if its high is at least `(1+d)/(1−d)` times its low: on AERO, 58
candles (4.8%) at a 3% stop, 11 (0.9%) at 5% and 2 (0.2%) at 8%; with the entry at the
previous candle's close, 8, 1 and 0 did. A candle can touch both T1 and the entry only if
its high is at least `1+d` times its low: on AERO, 363 (29.8%) at 3%, 113 (9.3%) at 5%
and 30 (2.5%) at 8%; on the nine others, from 2.9% (BNB) to 35.9% (SUI) at 3%. 10 of the
1,218 AERO candles had a range of 10% of their open or more; the Freqtrade comparison
had counted 9 of 594. The second count is why the ruling moves the stop to the entry at
the close of T1's candle, not within it.
The three files were staged off his disk again before the patch was built, and had not
changed.
`a2ca918` filed that ruling and recorded `3dbd8dc`'s landing: docs only. Its landing was
checked in the session of 29 October from 15:30 — GitHub's tip read at 15:34:42 with no
credentials — and nothing differed; that session's account was in chat only, and
Viktor listed it at the start of the next. Its account is in HISTORY, in this file's
version at `a2ca918`, moved there by `d7d3ae0`.

**The session of 30 October, from 23:21, going on to 31 October**, configured for Claude
Opus 5.5, opened at `a2ca918`. GitHub's tip, read with `git ls-remote` at 00:06:13 on
31 October with git's tokens, askpass, credential helper, prompts and configuration files
all removed from its environment, outside any repository, is `a2ca918`, its parent
`3dbd8dc`. In that same environment GitHub answered a read of a repository that does not
exist, `CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials,
so none reached it on that request. The tip's tree is
`31ea5fb7e21dff1b9d424c5ff0394ef015d7dcad`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `a2ca918`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the three files `a2ca918` changes — PHASE7_DECISIONS.md,
PHASE7_HISTORY.md and this file — is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the apply's, 15:16:15.930 to .943 on 29 October.
His `.git/index` lists the same 295 paths, modes and blobs as `a2ca918`'s tree, and
`git write-tree` on it gives that tree. The times above were read off his disk: those
mtimes, `.pytest_cache/v/cache/nodeids` (15:19:41.164), the index (15:26:23.345) and
`.git/COMMIT_EDITMSG` (.347), the commit object (.639), the `master` ref (.642), its
reflog's last line "commit:", `3dbd8dc` to `a2ca918`, and `origin/master`'s ref
(15:26:37.678) and its reflog line "update by push", the same pair. `a2ca918` changes no
file under `tests/` and no `.py` file, so the cache has no new test id to hold; its
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
15:19:41, 3 minutes 25 seconds after the apply, recorded no failure. No `.patch` file or
commit message file is left in the repository's root. Nothing differed. Claude's first
comparison of his index with the tree reported a difference at line 3, the same slip as
on 27 and 28 October: its own script had split the path `Claude outputs/…` at its space.
Split on the tab instead, the two are identical. The patch-delivery skill this session
loaded names `a2ca918` as the commit it was last compared with DECISIONS at: Viktor had
saved the marker. `git diff --stat a2ca918 HEAD -- docs/PHASE7_DECISIONS.md` was empty.
The three files were staged off his disk at 00:05 on 31 October, before the patch was
built, and matched the tip. `d7d3ae0` filed Claude's decision on what may be tuned after
the paper-trading year, with Viktor's ruling in its point 3, and recorded `a2ca918`'s
landing: docs only. At 00:55 on 31 October, before he applied it, Viktor ruled that
volume enters the redesign as two gates, to be filed in the next commit. `d7d3ae0`'s
landing was checked in that session after the push — GitHub's tip read at 01:52 on
31 October with no credentials — and nothing differed; that session's account was in
chat only, and Viktor listed it at the start of the next. Its account is in HISTORY, in
this file's version at `d7d3ae0`, moved there by `b233c4a`.

**The session of 31 October, from 01:53**, configured for Claude Opus 5.5, opened at
`d7d3ae0`. GitHub's tip, read with `git ls-remote` at 01:55:03 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `d7d3ae0`, its parent `a2ca918`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`fccb0285101f70bd1843084b201241f869969468`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `d7d3ae0`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the three files `d7d3ae0` changes — PHASE7_DECISIONS.md,
PHASE7_HISTORY.md and this file — is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the apply's, 01:12:01.813 to .825 on 31 October.
His `.git/index` lists the same 295 paths, modes and blobs as `d7d3ae0`'s tree. The
times above were read off his disk: those mtimes, `.pytest_cache/v/cache/nodeids`
(01:15:16.612), the index (01:20:33.931) and `.git/COMMIT_EDITMSG` (.933), the commit
object (01:20:34.191), the `master` ref (.195), its reflog's last line "commit:",
`a2ca918` to `d7d3ae0`, and `origin/master`'s ref (01:20:47.811) and its reflog line
"update by push", the same pair. `d7d3ae0` changes no file under `tests/` and no `.py`
file, so the cache has no new test id to hold; its `lastfailed` is still `{}`, last
written at 13:37:30 on 26 September, so the run of 01:15:16, 3 minutes 15 seconds after
the apply, recorded no failure. No `.patch` file or commit message file is left in the
repository's root. Nothing differed. The patch-delivery skill this session loaded names
`d7d3ae0` as the commit it was last compared with DECISIONS at: Viktor had saved the
marker. `git diff --stat d7d3ae0 HEAD -- docs/PHASE7_DECISIONS.md` was empty. The three
files were staged off his disk at 01:55 on 31 October, before the patch was built, and
matched the tip. Read from the code at `d7d3ae0` for the ruling: `data/data_fetcher.py`
drops MEXC's `quote_volume`, the decision declares volume as a label, and the candle
archive, as far as read, holds no `quote_volume` (the ruling has the detail). `b233c4a`
filed Viktor's ruling on volume and recorded `d7d3ae0`'s landing: docs only. Its landing
was checked in a session of 31 October after the push — GitHub's tip read at 12:12 with
no credentials — and nothing differed; that session moved the patch-delivery skill's
marker to `b233c4a`, its account was in chat only, and Viktor listed it at the start of
the next. Its account is in HISTORY, in this file's version at `b233c4a`, moved there by
`6d073f9`.

**The session of 31 October, from 12:15**, configured for Claude Opus 5.5, opened at
`b233c4a`. GitHub's tip, read with `git ls-remote` at 12:22:21 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `b233c4a`, its parent `d7d3ae0`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`a5ceb12c4edc900d14063e961040245a59dc9c69`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `b233c4a`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the three files `b233c4a` changes — PHASE7_DECISIONS.md,
PHASE7_HISTORY.md and this file — is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the apply's, 02:15:58.905 to .917 on 31 October.
His `.git/index` lists the same 295 paths, modes and blobs as `b233c4a`'s tree. The
times above were read off his disk: those mtimes, `.pytest_cache/v/cache/nodeids`
(02:19:19.930), the index (04:33:03.560) and `.git/COMMIT_EDITMSG` (.561), the commit
object and the `master` ref (04:33:03.824), its reflog's last line "commit:",
`d7d3ae0` to `b233c4a`, and `origin/master`'s ref (04:33:15.655) and its reflog line
"update by push", the same pair. `b233c4a` changes no file under `tests/` and no `.py`
file, so the cache has no new test id to hold; its `lastfailed` is still `{}`, last
written at 13:37:30 on 26 September, so the run of 02:19:19, 3 minutes 21 seconds after
the apply, recorded no failure. No `.patch` file or commit message file is left in the
repository's root. Nothing differed. The patch-delivery skill this session loaded names
`b233c4a` as the commit it was last compared with DECISIONS at: Viktor had saved the
marker. `git diff --stat b233c4a HEAD -- docs/PHASE7_DECISIONS.md` was empty. Claude
then read the forward measurement's logs off his disk and counted them (Open items, the
forward measurement, "The reading of 31 October"), and read the 14:00 close of that
Saturday from the process log after the 14:05 run: nothing ran then. The two files the
patch changes, and PHASE7_DECISIONS.md, were staged off his disk again at 14:11, before
the patch was built, and matched the tip. `6d073f9` filed the reading and recorded
`b233c4a`'s landing: docs only. Its landing was checked at 00:25 on 1 November after the
push — GitHub's tip read with no credentials — and nothing differed; that check's
account was in chat only, and Viktor listed it at the start of the next session. The
session's account is in HISTORY, in this file's version at `6d073f9`, moved there by
`8c810b1`.

**The session of 1 November, from 00:26**, configured for Claude Opus 5.5, opened at
`6d073f9`. GitHub's tip, read with `git ls-remote` at 00:27:07 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `6d073f9`, its parent `b233c4a`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`2afc59d39ddbae91732eed14b5b8c92230aac7b0`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `6d073f9`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the two files `6d073f9` changes — PHASE7_HISTORY.md and this file — is on
his disk byte for byte an autocrlf checkout of GitHub's tip; their mtimes are still the
apply's, 23:59:01.728 and .729 on 31 October. His `.git/index` lists the same 295 paths,
modes and blobs as `6d073f9`'s tree. The times above were read off his disk: those
mtimes, `.pytest_cache/v/cache/nodeids` (00:02:42.065 on 1 November), the index
(00:22:30.690) and `.git/COMMIT_EDITMSG` (.693), the commit object (.986) and the
`master` ref (.989), its reflog's last line "commit:", `b233c4a` to `6d073f9`, and
`origin/master`'s ref (00:22:45.370) and its reflog line "update by push". `6d073f9`
changes no file under `tests/` and no `.py` file, so the cache has no new test id to
hold; its `lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the
run of 00:02:42, 3 minutes 40 seconds after the apply, recorded no failure. No `.patch`
file or commit message file is left in the repository's root. Nothing differed. The
patch-delivery skill this session loaded names `b233c4a` as the commit it was last
compared with DECISIONS at, and `git diff --stat b233c4a HEAD --
docs/PHASE7_DECISIONS.md` was empty. The check ended by asking Viktor what he wanted to
do; at 00:28 he wrote that a session should stop asking and do first what should be
done first. Claude read the pace ruling of 15 September and this file's Open items,
filed his words as a ruling with Claude's reading of them, his to reverse, and changed
the patch-delivery skill's section 10 to follow it, to be put to him with the marker
moved after this commit's push. The three files the
patch changes were staged off his disk at 00:27 and 00:46, before the patch was built,
and matched the tip. `8c810b1` filed the ruling and recorded `6d073f9`'s landing: docs
only. Its landing was checked at 15:49 on 1 November after the push — GitHub's tip read
with no credentials — and nothing differed; that check's account was in chat only, and
Viktor listed it at the start of the next session, with the skill saved. The session's
account is in HISTORY, in this file's version at `8c810b1`, moved there by
`248037d`.

**The session of 1 November, from 15:52**, configured for Claude Opus 5.5, opened at
`8c810b1`. GitHub's tip, read with `git ls-remote` at 15:53:03 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `8c810b1`, its parent `6d073f9`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`d9b6eee373a6a8e5775d100577d8fc5ba47522b3`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `8c810b1`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the three files `8c810b1` changes — PHASE7_DECISIONS.md,
PHASE7_HISTORY.md and this file — is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the apply's, 15:41:31.571 on 1 November. His
`.git/index` lists the same 295 paths, modes and blobs as `8c810b1`'s tree. The times
above were read off his disk: those mtimes, `.pytest_cache/v/cache/nodeids`
(15:44:32.671), the index (15:48:29.482) and `.git/COMMIT_EDITMSG` (.484), the commit
object (.781) and the `master` ref (.783), its reflog's last line "commit:", `6d073f9`
to `8c810b1`, and `origin/master`'s ref (15:48:44.249) and its reflog line "update by
push", the same pair. `8c810b1` changes no file under `tests/` and no `.py` file, so the
cache has no new test id to hold; its `lastfailed` is still `{}`, last written at
13:37:30 on 26 September, so the run of 15:44:32, 3 minutes 1 second after the apply,
recorded no failure. No `.patch` file or commit message file is left in the
repository's root. Nothing differed. The patch-delivery skill this session loaded names
`8c810b1` as the commit it was last compared with DECISIONS at: Viktor had saved the
marker, and its section 10 carries the ruling of 1 November. `git diff --stat 8c810b1
HEAD -- docs/PHASE7_DECISIONS.md` was empty. The two files the patch changes were
staged off his disk again at 15:56, before the patch was built, and matched the
tip. `248037d` recorded `8c810b1`'s landing and the skill's save: docs only. Its landing
was checked at 16:25 on 1 November after the push — GitHub's tip read with no
credentials — and nothing differed; that check's account was in chat only, and Viktor
listed it at the start of the next session, with the finding of his hand run of 16:09.
The session's account is in HISTORY, in this file's version at `248037d`, moved there by
`e748b0b`.

**The session of 1 November, from 16:26**, configured for Claude Opus 5.5, opened at
`248037d`. GitHub's tip, read with `git ls-remote` at 16:28:00 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `248037d`, its parent `8c810b1`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`b0311ceaa125d39a8f9b14ae3283a19f9a95c34b`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `248037d`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the two files `248037d` changes — PHASE7_HISTORY.md and this file — is
on his disk byte for byte an autocrlf checkout of GitHub's tip; their mtimes are still
the apply's, 16:11:58.624 and .625 on 1 November. His `.git/index` lists the same 295
paths, modes and blobs as `248037d`'s tree. The times above were read off his disk:
those mtimes, `.pytest_cache/v/cache/nodeids` (16:15:16.964), the index (16:24:41.238)
and `.git/COMMIT_EDITMSG` (.240), the commit object (.534) and the `master` ref (.536),
its reflog's last line "commit:", `8c810b1` to `248037d`, and `origin/master`'s ref
(16:24:55.955) and its reflog line "update by push", the same pair. `248037d` changes
no file under `tests/` and no `.py` file, so the cache has no new test id to hold; its
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
16:15:16, 3 minutes 18 seconds after the apply, recorded no failure. No `.patch` file or
commit message file is left in the repository's root. Nothing differed. The
patch-delivery skill this session loaded names `8c810b1` as the commit it was last
compared with DECISIONS at; `git diff --stat 8c810b1 HEAD -- docs/PHASE7_DECISIONS.md`
was empty, so the marker stays. **The finding** (entry 58) was read in the clone, in
`models/decision_model.py` at `248037d`, which is on his disk byte for byte the clone's
(last written at 22:53:09 on 14 October), and in `logs/phase7_decision_log_AEROUSDT.jsonl`,
staged off his disk (last written at 16:09:14.173 on 1 November): 109 records, the last
three logged at 14:54:39, 14:55:20 and 15:09:14 UTC — his three hand runs — each with
`code_hash` `816d4951…`, each reading the decision candle that opened at 08:00 UTC and
closed at 12:00 UTC (MEXC's close time 12:00 UTC), each with trend health
74.51544804066864 and entry quality 92.19587321399177, and each with that sentence as
its first reason, so all three printed it, not only the run of 16:09. The two files the
patch changes were staged off his disk at 16:28, and again at 16:32 before the patch
was built, and matched the tip. `e748b0b` recorded `248037d`'s landing and the
finding, filed as entry 58: docs only. Its landing was checked at 17:47 on 1 November
after the push — GitHub's tip read with no credentials — and nothing differed; that
check's account was in chat only, and Viktor listed it at the start of the next
session. The session's account is in HISTORY, in this file's version at `e748b0b`,
moved there by `f6aa126`.

**The session of 1 November, from 17:49**, configured for Claude Opus 5.5, opened at
`e748b0b`. GitHub's tip, read with `git ls-remote` at 17:52:05 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `e748b0b`, its parent `248037d`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`61865c5e789c34f9f37970276ffdcfb01bcf97ea`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `e748b0b`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the two files `e748b0b` changes — PHASE7_HISTORY.md and this file — is
on his disk byte for byte an autocrlf checkout of GitHub's tip; their mtimes are still
the apply's, 17:25:43.631 and .632 on 1 November. His `.git/index` lists the same 295
paths, modes and blobs as `e748b0b`'s tree. The times above were read off his disk:
those mtimes, `.pytest_cache/v/cache/nodeids` (17:29:13.082), the index (17:46:26.037)
and `.git/COMMIT_EDITMSG` (.039), the commit object (.327) and the `master` ref (.329),
its reflog's last line "commit:", `248037d` to `e748b0b`, and `origin/master`'s ref
(17:46:52.185) and its reflog line "update by push", the same pair. `e748b0b` changes
no file under `tests/` and no `.py` file, so the cache has no new test id to hold; its
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
17:29:13, 3 minutes 29 seconds after the apply, recorded no failure. No `.patch` file or
commit message file is left in the repository's root. Nothing differed. The
patch-delivery skill this session loaded names `8c810b1` as the commit it was last
compared with DECISIONS at; `git diff --stat 8c810b1 HEAD -- docs/PHASE7_DECISIONS.md`
was empty, so the marker stays. The two files the patch changes were staged off his
disk at 17:51, and again at 17:54 before the patch was built, and matched the tip.
`f6aa126` recorded `e748b0b`'s landing: docs only. **`f6aa126`'s landing**, checked
at 18:33 in the same session, when Viktor said he thought he had pushed but was not
sure: GitHub's tip, read with `git ls-remote` at 18:33:18 in the same environment as
above, with the same probe answered by a request for credentials, is `f6aa126`, its
parent `e748b0b`; its tree is `87f1c9c9e3323b06f4776651c38169a508278f3f`, the one its
`Verified-Tree:` line names, read from GitHub alone. `master` and `origin/master` on
his disk read `f6aa126`. The commit object, staged off his disk, hashes to that name
and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which is the delivered message with its CRs removed. Each of the two
files it changes is on his disk byte for byte an autocrlf checkout of GitHub's tip;
their mtimes are the apply's, 18:12:55.027. His `.git/index` lists the same 295 paths,
modes and blobs as the tree. The times were read off his disk:
`.pytest_cache/v/cache/nodeids` (18:16:21.905, 3 minutes 27 seconds after the apply;
`lastfailed` still `{}`),
the index (18:27:20.969) and `.git/COMMIT_EDITMSG` (.971), the commit object (.227) and
the `master` ref (.230), its reflog's last line "commit:", `e748b0b` to `f6aa126`, and
`origin/master`'s ref (18:27:32.474) and its reflog line "update by push", the same
pair. No `.patch` file or commit message file is left in the root. Nothing differed.
The one file the patch of `e69d5bb` changes, this one, was
staged off his disk at 18:35, before that patch was built, and matched the tip; the
patch adds one file. (`e8b42b8`, `d6fba83`, `7c23886`, `e939734` and `1b82ed0` left
this sentence saying "the commit that writes this line"; corrected on 2 November.)
`e69d5bb` filed the draft, version 0, and recorded `f6aa126`'s landing: docs only.
Its landing was checked at 21:01 on 1 November after the push — GitHub's tip read with
no credentials — and nothing differed; that check's account was in chat only, and
Viktor listed it at the start of the next session. The session's account is in
HISTORY, in this file's version at `e69d5bb`, moved there by `e8b42b8`.

**The session of 1 November, from 21:02**, configured for Claude Opus 5.5, opened at
`e69d5bb`. GitHub's tip, read with `git ls-remote` at 21:04:41 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `e69d5bb`, its parent `f6aa126`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`37bb3b6dbe88c7c7216df60572a3fab63a610762`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `e69d5bb`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the two files `e69d5bb` changes — this file and
`docs/redesign_entry53_draft.md` — is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the apply's, 18:53:31.328 on 1 November. His
`.git/index` lists the same 296 paths, modes and blobs as `e69d5bb`'s tree — one more
than `f6aa126`'s, the draft. The times above were read off his disk: those mtimes,
`.pytest_cache/v/cache/nodeids` (18:56:49.141), the index (19:08:16.238) and
`.git/COMMIT_EDITMSG` (.241), the commit object (.546) and the `master` ref (.549), its
reflog's last line "commit:", `f6aa126` to `e69d5bb`, and `origin/master`'s ref
(19:08:27.079) and its reflog line "update by push", the same pair. `e69d5bb` changes
no file under `tests/` and no `.py` file, so the cache has no new test id to hold; its
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
18:56:49, 3 minutes 18 seconds after the apply, recorded no failure. No `.patch` file or
commit message file is left in the repository's root. Nothing differed. The
patch-delivery skill this session loaded names `8c810b1` as the commit it was last
compared with DECISIONS at; `git diff --stat 8c810b1 HEAD -- docs/PHASE7_DECISIONS.md`
was empty, so the marker stays. The three files the patch changes were staged off his
disk at 21:03, and again at 21:18 before the patch was built, and matched the tip.
`e8b42b8` recorded `e69d5bb`'s landing and filed the draft, version 1: docs only.
Its landing was checked at 22:43 on 1 November after the push — GitHub's tip read with
no credentials — and nothing differed; that check's account was in chat only, and
Viktor listed it at the start of the next session. The session's account is in
HISTORY, in this file's version at `e8b42b8`, moved there by `d6fba83`.

**The session of 1 November, from 22:45**, configured for Claude Opus 5.5, opened at
`e8b42b8`. GitHub's tip, read with `git ls-remote` at 22:49:05 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `e8b42b8`, its parent `e69d5bb`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`276e560d281d439c78688e05e55f6a1df364a241`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `e8b42b8`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the three files `e8b42b8` changes — PHASE7_HISTORY.md, this file and
`docs/redesign_entry53_draft.md` — is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the apply's, 22:29:06.342 and .343 on 1 November.
His `.git/index` lists the same 296 paths, modes and blobs as `e8b42b8`'s tree. The
times above were read off his disk: those mtimes, `.pytest_cache/v/cache/nodeids`
(22:32:30.040), the index (22:42:59.211) and `.git/COMMIT_EDITMSG` (.212), the commit
object (.512) and the `master` ref (.516), its reflog's last line "commit:", `e69d5bb`
to `e8b42b8`, and `origin/master`'s ref (22:43:11.953) and its reflog line "update by
push", the same pair. `e8b42b8` changes no file under `tests/` and no `.py` file, so
the cache has no new test id to hold; its `lastfailed` is still `{}`, last written at
13:37:30 on 26 September, so the run of 22:32:30, 3 minutes 24 seconds after the
apply, recorded no failure. No `.patch` file or commit message file is left in the
repository's root. Nothing differed. The patch-delivery skill this session loaded
names `8c810b1` as the commit it was last compared with DECISIONS at;
`git diff --stat 8c810b1 HEAD -- docs/PHASE7_DECISIONS.md` was empty, so the marker
stays. The two files the patch changes were staged off his disk at 22:46 and 22:50,
and again at 22:51 before the patch was built, and matched the tip.
`d6fba83` recorded `e8b42b8`'s landing: docs only.
Its landing was checked at 23:18 on 1 November after the push — GitHub's tip read with
no credentials — and nothing differed; that check's account was in chat only, and
Viktor listed it at the start of the next session. The session's account is in
HISTORY, in this file's version at `d6fba83`, moved there by `7c23886`.

**The session of 1 November, from 23:25, going on to 2 November**, configured for
Claude Opus 5.5, opened at `d6fba83`. GitHub's tip, read with `git ls-remote` at
10:34:59 on 2 November with git's tokens, askpass, credential helper, prompts and
configuration files all removed from its environment, outside any repository, is
`d6fba83`, its parent `e8b42b8`. In that same environment GitHub answered a read of a
repository that does not exist, `CaroluxRex1987/phase7-engine-no-such-repo-probe`,
with a request for credentials, so none reached it on that request. The tip's tree is
`815fe813c40e122a0cde1ad335e2086cdf8daa22`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `d6fba83`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the two files `d6fba83` changes — PHASE7_HISTORY.md and this file — is
on his disk byte for byte an autocrlf checkout of GitHub's tip; their mtimes are still
the apply's, 23:02:55.886 and .887 on 1 November. His `.git/index` lists the same 296
paths, modes and blobs as `d6fba83`'s tree. The times above were read off his disk:
those mtimes, `.pytest_cache/v/cache/nodeids` (23:06:25.611), the index (23:17:54.652)
and `.git/COMMIT_EDITMSG` (.655), the commit object (.951) and the `master` ref (.954),
its reflog's last line "commit:", `e8b42b8` to `d6fba83`, and `origin/master`'s ref
(23:18:08.078) and its reflog line "update by push", the same pair. `d6fba83` changes
no file under `tests/` and no `.py` file, so the cache has no new test id to hold; its
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
23:06:25, 3 minutes 30 seconds after the apply, recorded no failure. No `.patch` file
or commit message file is left in the repository's root. Nothing differed. The
patch-delivery skill this session loaded names `8c810b1` as the commit it was last
compared with DECISIONS at; `git diff --stat 8c810b1 HEAD -- docs/PHASE7_DECISIONS.md`
was empty, so the marker stays. The two files the patch changes were staged off his
disk between 10:35 and 10:37 on 2 November, and again at 10:50 before the patch was
built, and matched the tip.
`7c23886` recorded `d6fba83`'s landing: docs only.
Its landing was checked at 11:22 on 2 November after the push — GitHub's tip read with
no credentials — and nothing differed; that check's account was in chat only, and
Viktor listed it at the start of the next session. The session's account is in
HISTORY, in this file's version at `7c23886`, moved there by `e939734`.

**The session of 2 November, from 11:23**, configured for Claude Opus 5.5, opened at
`7c23886`. GitHub's tip, read with `git ls-remote` at 11:29:37 with git's tokens,
askpass, credential helper, prompts and configuration files all removed from its
environment, outside any repository, is `7c23886`, its parent `d6fba83`. In that same
environment GitHub answered a read of a repository that does not exist,
`CaroluxRex1987/phase7-engine-no-such-repo-probe`, with a request for credentials, so
none reached it on that request. The tip's tree is
`a7d133308ceca89c6349a9ad938d9189f8fbe2c7`, the one its `Verified-Tree:` line names,
read from GitHub alone. `master` and `origin/master` on his disk, from `.git/refs`
staged off it, read `7c23886`. The commit object, staged off his disk, hashes to that
name and is byte for byte GitHub's, with no CR in it; `.git/COMMIT_EDITMSG` is byte for
byte its message, which ends with its `Verified-Tree:` line and its two attribution
lines. Each of the two files `7c23886` changes — PHASE7_HISTORY.md and this file — is
on his disk byte for byte an autocrlf checkout of GitHub's tip; their mtimes are still
the apply's, 11:09:03.517 and .518 on 2 November. His `.git/index` lists the same 296
paths, modes and blobs as `7c23886`'s tree. The times above were read off his disk:
those mtimes, `.pytest_cache/v/cache/nodeids` (11:12:02.011), the index (11:21:35.593)
and `.git/COMMIT_EDITMSG` (.596), the commit object (.853) and the `master` ref (.857),
its reflog's last line "commit:", `d6fba83` to `7c23886`, and `origin/master`'s ref
(11:21:56.702) and its reflog line "update by push", the same pair. `7c23886` changes
no file under `tests/` and no `.py` file, so the cache has no new test id to hold; its
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
11:12:02, 2 minutes 59 seconds after the apply, recorded no failure. No `.patch` file
or commit message file is left in the repository's root. Nothing differed. The
patch-delivery skill this session loaded names `8c810b1` as the commit it was last
compared with DECISIONS at; `git diff --stat 8c810b1 HEAD -- docs/PHASE7_DECISIONS.md`
was empty, so the marker stays for this check. `e939734` adds an entry to
DECISIONS, a decision of Claude's that changes no procedure the skill describes; the
marker moved to it after its push, as it did for `a2ca918`, `d7d3ae0` and
`b233c4a`. The four files the patch changes were staged off his disk at 11:30 and
again at 11:31 on 2 November, the second before the patch was built, and matched the
tip.
`e939734` recorded `7c23886`'s landing and filed the decision of 2 November on the
reading of 14 November: docs only. Its landing was checked at 16:07 on 2 November
after the push — GitHub's tip read with no credentials — and nothing differed; that
check's account was in chat only, and Viktor listed it at the start of the next
session. The session's account is in HISTORY, in this file's version at `e939734`,
moved there by `1b82ed0`.

**The session of 2 November, from 16:12**, configured for Claude Opus 5.5, opened at
`e939734` with Viktor's record of its landing: pushed at 12:05:01; checked at 16:07 —
GitHub's tip `e939734`, read with no credentials, its tree
`dd5b3caa12baaf96ae2dc1c188813e7f1c5064dc`, the one its `Verified-Tree:` line names,
its message the delivered one less its CRs, his disk the tip in every part read, and
the pytest cache rewritten 3 minutes 21 seconds after the apply with `lastfailed`
`{}`; nothing differed. This session read GitHub again: `git ls-remote` at 16:40:09,
with git's tokens, askpass, credential helper, prompts and configuration files all
removed from its environment, outside any repository, gives `e939734` for `HEAD` and
`master`, and in that same environment a read of
`CaroluxRex1987/phase7-engine-no-such-repo-probe` was answered with a request for
credentials, so none reached it. An autocrlf clone made at 16:13:05 gives `e939734`'s
tree as `dd5b3caa…`. His disk was read again only for the files the patch changes
(below). The patch-delivery skill this session loaded names `e939734` as the commit it
was last compared with DECISIONS at; `git diff --stat e939734 HEAD --
docs/PHASE7_DECISIONS.md` was empty, and `1b82ed0` adds no
ruling or decision, so the marker stays. The five files the patch changes were staged
off his disk at 16:44 on 2 November, before the patch was built, and matched the
tip; neither of the two files it adds was there.
`1b82ed0` recorded `e939734`'s landing and added the script for the reading of
14 November's six computations, with its tests. Its landing was checked at 18:23 on
2 November after the push — GitHub's tip read with no credentials — and nothing
differed but one deviation in its `run_tests.py` step (below); that check's account
was in chat only, and Viktor listed it at the start of the next session. The
session's account is in HISTORY, in this file's version at `1b82ed0`, moved there by
`7ff8128`.

**The session of 2 November, from 18:29**, configured for Claude Opus 5.5, opened at
`1b82ed0` with Viktor's record of its landing: pushed at 18:23:34; checked at 18:23 —
GitHub's tip `1b82ed0`, read with no credentials, its tree
`016bd1013090f510d435034a3edbd2e2e54ce78f`, the one its `Verified-Tree:` line names,
its message the delivered one less its CRs, his disk the tip in every part read, the
pytest cache rewritten 4 minutes 13 seconds after the apply with the 20 new test ids
and `lastfailed` `{}`; one deviation, in the `run_tests.py` step (Test suite); and the
14:05 run of 2 November missed, the computer off. This session read it all again.
GitHub's tip, read with `git ls-remote` at 18:37:35, with git's tokens, askpass,
credential helper, prompts and configuration files all removed from its environment,
outside any repository, is `1b82ed0` for `HEAD` and `master`; in that same
environment a read of `CaroluxRex1987/phase7-engine-no-such-repo-probe` was answered
with a request for credentials, so none reached it. An autocrlf clone made at 18:29:57
gives `1b82ed0`'s tree as `016bd101…`, read from GitHub alone. `master` and
`origin/master` on his disk, from `.git/refs` staged off it, read `1b82ed0`. The
commit object, staged off his disk, hashes to that name and is byte for byte GitHub's,
with no CR in it; `.git/COMMIT_EDITMSG` is byte for byte its message, which ends with
its `Verified-Tree:` line and its two attribution lines. Each of the seven files
`1b82ed0` changes or adds is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the apply's, 17:56:11.054 to .076 on 2 November.
His `.git/index`, written as a tree, gives `016bd101…`. The times above were read off
his disk: those mtimes, `.pytest_cache/v/cache/nodeids` (18:00:23.911, holding the 20
ids of `tests/test_measure_draft_gaps.py`), the index (18:23:19.914) and
`.git/COMMIT_EDITMSG` (.916), the commit object (18:23:20.224) and the `master` ref
(.229), its reflog's last line "commit:", `e939734` to `1b82ed0`, and
`origin/master`'s ref (18:23:34.213) and its reflog line "update by push". Its
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the pytest
run of 18:00:23 recorded no failure. No `.patch` file or commit message file is left
in the repository's root. The deviation's account was read too: the ten decision logs,
staged off his disk at 18:37 and 18:38, each hold exactly one record logged after 22:05 on
1 November, the 18:05 run's — live, MEXC, `code_hash` `816d4951…`, the struct candle
that opened at 12:00 UTC — and their mtimes run from 18:05:22.264 (AEROUSDT) to
18:06:02.326 (SUIUSDT), BNBUSDT's 18:05:39.519 and DOGEUSDT's 18:05:43.806;
`logs/phase7_engine.log` has no line between 22:05 on 1 November and 18:05 on
2 November, and 60 for the 18:05 run. Nothing differed from the landing record. The
patch-delivery skill this session loaded names `e939734` as the commit it was last
compared with DECISIONS at; `git diff --stat e939734 HEAD -- docs/PHASE7_DECISIONS.md`
was empty, and `7ff8128` adds no ruling or decision, so the
marker stays. The two files the patch changes were staged off his disk at 18:36 and again
at 18:45 on 2 November, the second before the patch was built, and matched the tip.
`7ff8128` recorded `1b82ed0`'s landing, with the deviation in its test steps, and filed
entry 59: docs only. Its landing was checked at 19:18 on 2 November after the push —
GitHub's tip read with no credentials — and nothing differed; that check's account was
in chat only, and Viktor listed it at the start of the next session. The session's
account is in HISTORY, in this file's version at `7ff8128`, moved there by `5fe8522`.

**The session of 2 November, from 19:25** ended before any work: folder access was
declined, and nothing was written.

**The session of 3 November, from 15:06**, configured for Claude Opus 5.5, opened at
`7ff8128` with Viktor's record of its landing: pushed at 19:18:07; checked at 19:18 —
GitHub's tip `7ff8128`, read with no credentials, its tree
`2d6b4e6c5f502d9685e5c1e209eb50da5a9ca355`, the one its `Verified-Tree:` line names,
its message the delivered one less its CRs, his disk the tip in every part read, the
two files applied at 19:04:01, the pytest cache rewritten at 19:12:31 after the apply
with `lastfailed` `{}`, no patch or message file in the root; nothing differed. This
session read it all again. GitHub's tip, read with `git ls-remote` at 15:06:44, with
git's tokens, askpass, credential helper, prompts and configuration files all removed
from its environment, outside any repository, is `7ff8128` for `HEAD` and `master`;
in that same environment a read of `CaroluxRex1987/phase7-engine-no-such-repo-probe`
was answered with a request for credentials, so none reached it. An autocrlf clone made
at 15:06 gives `7ff8128`'s tree as `2d6b4e6c…`, read from GitHub alone. `master` and
`origin/master` on his disk, from `.git/refs` staged off it, read `7ff8128`. The commit
object, staged off his disk, hashes to that name and is byte for byte GitHub's, with no
CR in it; `.git/COMMIT_EDITMSG` is byte for byte its message, which ends with its
`Verified-Tree:` line and its two attribution lines. Each of the two files `7ff8128`
changes — PHASE7_HISTORY.md and this file — is on his disk byte for byte an autocrlf
checkout of GitHub's tip; their mtimes are still the apply's, 19:04:01.781 and .782 on
2 November. His `.git/index`, written as a tree, gives `2d6b4e6c…`. The times above
were read off his disk: those mtimes, `.pytest_cache/v/cache/nodeids` (19:12:31.256),
the index (19:17:41.315) and `.git/COMMIT_EDITMSG` (.317), the commit object (.611)
and the `master` ref (.614), its reflog's last line "commit:", and `origin/master`'s
ref (19:18:07.127) and its reflog line "update by push". `7ff8128` changes no file
under `tests/` and no `.py` file, so the cache has no new test id to hold; its
`lastfailed` is still `{}`, last written at 13:37:30 on 26 September, so the run of
19:12:31, 8 minutes 30 seconds after the apply, recorded no failure. No `.patch` file
or commit message file is left in the repository's root. Nothing differed. The
patch-delivery skill this session loaded names `e939734` as the commit it was last
compared with DECISIONS at; `git diff --stat e939734 HEAD -- docs/PHASE7_DECISIONS.md`
was empty, and `5fe8522` adds no ruling or decision, so the
marker stays. The six files the patch changes were staged off his disk at 15:49 and
again at 15:51 on 3 November, the second before the patch was built, and
matched the tip; the file it adds was not there. `5fe8522` recorded `7ff8128`'s
landing and landed entry 59's fix, in two patches: his first pytest step on Windows,
after the first patch's apply at 16:21:06, gave 932 passed / 1 failed, the
capitalised control's expectation true on Linux only, and a second patch, built on
his applied files staged off his disk first, applied at 16:39:44, fixed it (entry 59).
Its landing was checked at 16:49 on 3 November after the push — GitHub's tip read
with no credentials — and nothing differed but that recorded first-run failure; that
check's account was in chat only, and Viktor listed it at the start of the next
session. The session's account is in HISTORY, in this file's version at `5fe8522`,
moved there by `7b93769`.

**The session of 3 November, from 16:50**, configured for Claude Opus 5.5, opened at
`5fe8522` with Viktor's record of its landing: pushed at 16:49:47; checked at 16:49 —
GitHub's tip `5fe8522`, read with no credentials, its tree
`267b8b6321706fa562fd4378dfd378f6f02a4523`, the one its `Verified-Tree:` line names,
its message the delivered v2 less its CRs, his disk the tip in every part read, its
seven files written by the two applies, at 16:21:06 and 16:39:44, the pytest cache
rewritten at 16:43:14 after the second apply holding the four new test ids, with
`lastfailed` `{}`, no patch or message file in the root; nothing differed but the
recorded first-run failure. That session read it all again. GitHub's tip, read with
`git ls-remote` at 16:51:28, with git's tokens, askpass, credential helper, prompts and
configuration files all removed from its environment, outside any repository, is
`5fe8522` for `HEAD` and `master`; in that same environment a read of
`CaroluxRex1987/phase7-engine-no-such-repo-probe` was answered with a request for
credentials, so none reached it. An autocrlf clone made at 16:51:20 gives `5fe8522`'s
tree as `267b8b63…`, read from GitHub alone. `master` and `origin/master` on his disk,
from `.git/refs` staged off it, read `5fe8522`. The commit object, staged off his disk,
hashes to that name and is byte for byte GitHub's, with no CR in it;
`.git/COMMIT_EDITMSG` is byte for byte its message, which ends with its
`Verified-Tree:` line and its two attribution lines. Each of the seven files
`5fe8522` changes or adds is on his disk byte for byte an autocrlf checkout of
GitHub's tip; their mtimes are still the applies': `README.md`,
`docs/PHASE7_HISTORY.md`, `docs/audit_change_list.md` and `tests/conftest.py`
16:21:06.864 to .883, the first patch's, and this file,
`tests/suite_guard/sitecustomize.py` and `tests/test_real_log_directory_untouched.py`
16:39:44.991, the second's. His `.git/index`, written as a tree, gives `267b8b63…`.
The times above were read off his disk: those mtimes, `.pytest_cache/v/cache/nodeids`
(16:43:14.321, holding the ids of the four new controls in
`tests/test_real_log_directory_untouched.py`), the index (16:49:21.986) and
`.git/COMMIT_EDITMSG` (.988), the commit object (16:49:22.291) and the `master` ref
(.294), its reflog's last line "commit:", `7ff8128` to `5fe8522`, and
`origin/master`'s ref (16:49:47.472) and its reflog line "update by push", the same
pair. Its `lastfailed` is `{}`, written at 16:43:14.322, so the pytest run of
16:43:14, 3 minutes 29 seconds after the second apply, recorded no failure, and
rewrote the file because the first run's failure had left one in it. No `.patch` file
or commit message file is left in the repository's root. Nothing differed. The
patch-delivery skill that session loaded names `e939734` as the commit it was last
compared with DECISIONS at; `git diff --stat e939734 HEAD -- docs/PHASE7_DECISIONS.md`
was empty, and `7b93769` adds no ruling or decision, so the
marker stayed. The three files the patch changes were staged off his disk at 16:51 and
again at 16:54 on 3 November, the second before the patch was built, and matched the
tip; it adds no file. `7b93769` recorded `5fe8522`'s landing: docs only. Its landing was
checked at 00:21 on 4 November, in a session that made no commit, on purpose (below) —
GitHub's tip read with no credentials — and nothing differed; that check's account was
in chat only, and Viktor listed it at the start of the next session. The session's
account is in this file's version at `7b93769` (`git show 7b93769:docs/PHASE7_NEXT.md`);
the lines `b990c93` removed from it are in HISTORY, the first entry under the ruling of
4 November.

**The session of 4 November, to 00:21** checked `7b93769`'s landing and made no commit,
on purpose; its account, as Viktor gave it at the start of the next session, is in this
file's version at `b990c93`. It left Claude's correction of its reading of "first"
under the ruling of 1 November, and entry 60, to the next commit made for its own
reason.

**The session of 4 November, from 00:59**, configured for Claude Opus 5.5, opened at
`7b93769`, read GitHub's tip with no credentials at 01:07:36, and chose entry 60 first,
for its horizon; Viktor ruled its fix at 01:02, by agreeing to Claude's suggestion
(DECISIONS, "Ruling, 4 November 2026 — HISTORY keeps what each rewrite of
PHASE7_NEXT.md removes, not the whole file"). `b990c93` recorded `7b93769`'s landing,
filed the ruling and the correction, and landed entry 60: `docs/build/check_history_move.py`,
its 18 tests, and the first HISTORY entry in the new form. That session's account is in
this file's version at `b990c93`. **`b990c93`'s landing** was checked at 01:57 on
4 November, in a session that made no commit; from Viktor's record of it, at the start
of the next session: GitHub's tip `b990c93`, read with no credentials (the probe asked
for credentials); its tree `579154e4…`, the one its `Verified-Tree:` line names; its
message the one delivered, less its CRs; `python docs/build/check_history_move.py --base
b990c93~1` on the tip gives the line its message recorded, 46 lines in 23 runs; his
disk the tip in every part read — the eight files applied at 01:26:14–01:26:15, the
index writing the same tree, the commit object and `.git/COMMIT_EDITMSG` byte for byte
with no CR, the reflogs' "commit:" at 01:43:30 and "update by push" at 01:43:50; the
pytest cache rewritten at 01:29:41, after the apply, with the 18 new tests' ids,
`lastfailed` `{}`; no patch or message file in the root. Nothing differed.

**The session of 4 November, from 02:03**, configured for Claude Opus 5.5, opened at
`b990c93` with that record and did not check the landing again; the skill's marker at
`b990c93` confirmed Viktor's save of its card. Claude chose the Engineering Notes,
behind since `68c6191`, as the work that came first and moves no `code_hash`, in three
parts so that no part is more than a session's work — `e7a94d1` to `eb86846`, `c2b07fb`
to `67f6ec1`, and `0491b84` to the tip — and Viktor answered "Go" at 02:05. `f8805a6`
is the first part, v1.37, Entries #184–#203, and recorded `b990c93`'s landing. That
session's account is in this file's version at `f8805a6`.

**The session of 4 November, from 02:59**, configured for Claude Opus 5.5, opened at
`f8805a6`, checked its landing, in which nothing differed, and made the second part of
the Notes, as Viktor asked at its opening. `0a518fd` is the second part, v1.38, Entries
#204–#226, and recorded `f8805a6`'s landing. That session's account is in this file's
version at `0a518fd`.

**The session of 4 November, from 03:28, resumed 6 November at 23:00**, configured
for Claude Opus 5.5, opened with Viktor's record of the v1.38 commit as the tip, which
it was not yet: the v1.38 patch, on his disk since 03:27:29, had not been applied, and
its steps were given again. Claude said the third part of the Notes, forty-eight
commits, was more than one session's work and proposed two parts of twenty-four,
`0491b84` to `b8f88d8` and `a1c4218` to `f8805a6`, the hook's arrival the break;
Viktor did not object. Resumed on 6 November, it checked `0a518fd`'s landing, in which
nothing differed, and made the third part. `a0ca299` is the third part, v1.39, Entries
#227–#252, and recorded `0a518fd`'s landing. That session's account is in this file's
version at `a0ca299`.

**The session of 6 November, from 23:46**, configured for Claude Opus 5.5, opened at
`a0ca299`, checked its landing, in which nothing differed, and made the fourth and last
part of the Notes, `a1c4218` to `0a518fd`, chosen as what came first. `bc250fc` is the
fourth part, v1.40, Entries #253–#276, and recorded `a0ca299`'s landing. That session's
account is in this file's version at `bc250fc`.

**The session of 7 November, from 00:25**, configured for Claude Opus 5.5, opened at
`bc250fc`, checked its landing, in which nothing differed, and found what came first
an item of Viktor's, the severity of round 8's F2, which he ruled Critical at 00:33 by
agreeing to Claude's suggestion. `706e858` files that ruling and recorded `bc250fc`'s
landing. That session's account is in this file's version at `706e858`.

**The session of 7 November, from 01:13**, configured for Claude Opus 5.5, opened at
`706e858`, checked its landing, in which nothing differed, and chose work due by its
date: the reading of 14 November's forward count had no filed method. `4ab59d7` adds
`docs/build/count_forward_measurement.py` and its 24 tests, which on the window of
31 October give every figure that reading filed, and recorded `706e858`'s landing.
That session's account is in this file's version at `4ab59d7`.

**The session of 7 November, from 04:30**, configured for Claude Opus 5.5, opened at
`4ab59d7`, checked its landing, in which nothing differed, and chose Claude's work that
moves no `code_hash`: the redesign draft's section 12, point 5. `94b7e96` is the draft's
version 2, whose §16, what the design weakens and the case against, found that §2's
direction and the band of §3.1 and §4 cannot meet (§16.1), and recorded `4ab59d7`'s
landing. That session's account is in this file's version at `94b7e96`.

**The session of 7 November, from 05:14**, configured for Claude Opus 5.5, opened at
`94b7e96`, checked its landing, in which nothing differed, and chose work due by its
date: the draft's §12, point 7, which had to be filed before the reading of 14
November's data is read. Viktor ruled the redesign's direction at 05:34, EMA50's slope
and the EMAs' order, by agreeing to Claude's suggestion. `a11ffc4` files that ruling,
writes the draft's version 3, amends computation 1 of 2 November in place with
`measure_draft_gaps.py` and its test, and recorded `94b7e96`'s landing. That session's
account is in this file's version at `a11ffc4`.

**The session of 7 November, from 06:51**, configured for Claude Opus 5.5, opened at
`a11ffc4`, checked its landing, in which nothing differed, and chose Claude's work that
moves no `code_hash`: the draft's §12, point 6, its first half. `542085f` is the draft's
version 4, which distance STATUS reads, in two branches that follow Viktor's reading of
AGGRESSIVE, with version 1's statement of what sets STATUS corrected, and recorded
`a11ffc4`'s landing. That session's account is in this file's version at `542085f`.

**The session of 7 November, from 07:26**, configured for Claude Opus 5.5, opened at
`542085f`, checked its landing, in which nothing differed, and chose Claude's work that
moves no `code_hash`: the rest of the draft's §12, point 6, the second pinned decision's
candle, starting once Viktor said go at 07:48. `b874ec1` is the draft's version 5: no
cut of the pinned series is a sound one, a second seeded series is proposed, and entry
61 is filed; it recorded `542085f`'s landing. That session's account is in this file's
version at `b874ec1`.

**The session of 7 November, from 19:30**, configured for Claude Opus 5.5, opened at
`b874ec1`, checked its landing, in which nothing differed, and chose the Engineering
Notes; Viktor's ruling at 19:47 on which reading of AGGRESSIVE the redesign's §4 means,
a ruling of his to file and so a commit owed, came first. `82ea40e` files it, writes the
draft's version 6, and recorded `b874ec1`'s landing. That session's account is in this
file's version at `82ea40e`.

**The session of 7 November, from 20:47**, configured for Claude Opus 5.5, opened at
`82ea40e`, checked its landing, in which nothing differed, and chose the Engineering
Notes, seven commits behind. `9db4ae2` is v1.41, Entries #277 to #283, and recorded
`82ea40e`'s landing. That session's account is in this file's version at `9db4ae2`.

**The session of 7 November, from 21:56**, configured for Claude Opus 5.5, opened at
`9db4ae2`, checked its landing, in which nothing differed, and brought the draft's
§3.3 to Viktor as what came first; he ruled the structure multiplier removed at 22:19,
by agreeing to Claude's suggestion, with Claude's error in the case against recorded.
`7dac328` filed the ruling, wrote the draft's version 7 and recorded `9db4ae2`'s
landing. That session's account is in this file's version at `7dac328`.

**The session of 7 November, from 22:50**, configured for Claude Opus 5.5, going on
to 8 November, opened at `7dac328`, checked its landing, in which nothing differed, and
chose the CHOCH count, Claude's work due before the reading of 14 November. `340ee8d`
added it as computation 7, by Claude's amendment to the decision of 2 November, with
`docs/build/measure_draft_gaps.py` and two tests, and recorded `7dac328`'s landing.
That session's account is in this file's version at `340ee8d`.

**The session of 9 November, from 07:02**, configured for Claude Opus 5.5, opened at
`340ee8d`, checked its landing, in which nothing differed, and chose the Engineering
Notes, two commits behind, as Claude's work that the rulings in force let land now.
`82b824d` regenerated them at v1.42, Entries #284 and #285, and recorded `340ee8d`'s
landing. That session's account is in this file's version at `82b824d`.

**The session of 9 November, from 08:24**, configured for Claude Opus 5.5, opened at
`82b824d`, checked its landing, in which nothing differed, and brought Viktor the exit
watch's exhaustion and reversal flags, the only item of his in the redesign draft that
needed none of the reading's data. He ruled both removed at 08:38, by agreeing to
Claude's suggestion; `6bb82cc` filed the ruling, wrote the draft's version 8 and
recorded `82b824d`'s landing. That session's account is in this file's version at
`6bb82cc`.

**The session of 9 November, from 09:30**, configured for Claude Opus 5.5, opened at
`6bb82cc`, checked its landing, in which nothing differed, and brought Viktor the
Bedrock billing, an item of his on the audit's path. It was not set up; the reads that
followed changed the audit's route, and `e4363d5` filed Claude's decision of
9 November on the route and model of Amazon's audit and recorded `6bb82cc`'s landing.
That session's account is in this file's version at `e4363d5`.

**The session of 9 November, from 12:37**, configured for Claude Opus 5.5, opened at
`e4363d5`, checked its landing, in which nothing differed, and had a ruling of Viktor's
to file: at 12:38, his own position, Amazon's audit sends Nova 2 Lite through
OpenRouter's API. `a60d66b` filed it and recorded `e4363d5`'s landing. That session's
account is in this file's version at `a60d66b`.

**The session of 9 November, from 14:03**, opened at `a60d66b` and checked its landing,
by the patch-delivery skill's section 10. It made no commit, so its check is recorded
here, from the record Viktor carried into the next session; nothing in this paragraph
was read again. GitHub's tip, read with no credentials at 14:05:13 (the probe asked for
credentials), was `a60d66b`; its tree `ae6c65a1…` the one its `Verified-Tree:` line
names; its message with no CR and the attribution lines last; `python
docs/build/check_history_move.py --base a60d66b~1` on the tip gave 62 lines in 27 runs,
its recorded line. Viktor's disk: the three files the commit changed written at 13:14:28
and each byte for byte the tip; the index the tip's tree, 303 entries; the loose commit
object hashing to `a60d66b`, GitHub's bytes, with no CR; `.git/COMMIT_EDITMSG` the
message; `master` and `origin/master` `a60d66b`, the reflogs' last lines "commit:" at
13:49:59 and "update by push" at 13:50:13; the pytest cache's `nodeids` written at
13:17:51, `lastfailed` `{}`; no patch or message file in the root. Nothing differed.
`git diff a11ffc4 HEAD -- docs/PHASE7_DECISIONS.md` added six entries, none changing a
procedure the skill describes, so its marker stayed at `a11ffc4`. It chose the
Engineering Notes, v1.43, as what came first, and had not started building it.

**The session of 10 November, from 02:20**, configured for Claude Fable 5.2, opened at
`a60d66b` with that record, did not check the landing again, the tip not having moved,
and built the Engineering Notes at v1.43, Entries #286 to #288: `4cdad4e`, which also
recorded `a60d66b`'s landing. That session's account is in this file's version at
`4cdad4e`.

**The session of 10 November, from 23:53**, checked `4cdad4e`'s landing, and nothing
differed. It made no commit. Its check is recorded here from Viktor's words at the
opening of this session ("landing checked 10 November from 23:53, nothing differed");
this session did not read that check and did not repeat it. What this session read for
its own work agrees with it: GitHub's tip, cloned at 01:21 on 11 November by the
sandbox's own route, not the no-credentials read, is `4cdad4e`; on Viktor's disk the
reflogs' last lines are "commit:" at 23:53:21 and "update by push" at 23:53:36 on
10 November, both to `4cdad4e`; and the three files this commit changes were, on his
disk, byte for byte the tip.

**The session of 11 November, from 00:30**, took the forward measurement's second
reading. Nothing in this paragraph was witnessed by the session that writes it: it is
from Viktor's words at this session's opening and from `RUN.txt`, that run's own note,
on his disk. At 01:12 Viktor ruled "read today": the reading due on 14 November was
taken on 11 November (DECISIONS,
"Ruling, 11 November 2026 — the reading of 14 November is taken on 11 November …").
Both of the reading's scripts ran in that session, on the logs staged off his disk,
with the window ending at the candle that opened at 16:00 UTC on 10 November, Claude's
choice; their outputs and `RUN.txt` were written to `logs\reading_2026-11-11\`, which
git ignores, at 01:18:57 and 01:18:58 by his disk's clock. It made no commit.

**The session of 11 November, from 01:21**, configured for Claude Fable 5.2, opened at
`4cdad4e` with Viktor's instruction to file the reading from those files and not to run
the scripts again. `9cc48d7` filed his ruling of 01:12, the window's end and the
reading, and recorded `4cdad4e`'s landing. At 08:55, after its push, Viktor ruled three
things by agreeing to Claude's suggestions (the next paragraph; from his message, not
witnessed by the session that writes this). That session's account is in this file's
version at `9cc48d7`.

**The session of 11 November, from 08:55**, configured for Claude Fable 5.2, opened at
`9cc48d7` with Viktor's message: the three rulings of 08:55 to file, two things also
agreed, and the draft's version 9 to write and bring to him for the tier lines and F.
`a9b83a9` filed the rulings, wrote version 9 and recorded `9cc48d7`'s landing. At
09:41, after its push, Viktor ruled the tier lines and F by agreeing to Claude's
suggestion (the next paragraph; from his message, not witnessed by the session that
writes this). That session's account is in this file's version at `a9b83a9`.

**The session of 11 November, from 09:41**, configured for Claude Fable 5.2, opened at
`a9b83a9` with Viktor's message: his ruling of 09:41 to file, the draft's version 10
to write with the lines and F as ruled, and then the trigger candle brought to him.
It checked `a9b83a9`'s landing first, by the patch-delivery skill's section 10, and
nothing differed (Where things stand, the push of `66b5c50`). `66b5c50` filed the
ruling in DECISIONS ("Ruling, 11 November 2026 — the redesign's
tier lines are 70 and 50 …"), with his slice check recorded as open, wrote the
draft's version 10, and recorded `a9b83a9`'s landing. Found writing version 10: the
second pinned decision's seed, which no longer waits on the lines or F, waited on the
trigger. The message that delivered its patch brought him the trigger candle, with
four options and Claude's suggestion. At 10:07, after its push, he asked for Claude's
suggestions on what was open; Claude gave three, and at 10:08 he answered, "I agree."
Claude reads that as agreement to all three, his to correct. `b26e5c7` filed it
(DECISIONS, "Ruling, 11 November 2026 — the redesign's trigger is the candle that closes beyond its open and the previous close …"),
wrote the draft's version 11, and recorded `66b5c50`'s landing. It then put to him
whether a CHOCH against the side becomes a gate, with its suggestion, no gate (from
his message, not witnessed by the session that writes this). That session's account
is in this file's version at `b26e5c7`.

**The session of 11 November, from 10:30**, configured for Claude Fable 5.2, opened at
`b26e5c7` with Viktor's message: the landing to check, his answer on the CHOCH gate to
file with the draft's next version, then the second pinned decision's seed, then the
ADX floor and the stop's 1.2 as tunable brought to him. The message's place for his
answer was a blank, sent unfilled. Claude asked; he answered "Agree." at 10:31; Claude
read that as no gate and started, and twice misread his request for its suggestion
before giving it at 10:34, no gate, when he ruled: "then we do no gate"
(DECISIONS, "Ruling, 11 November 2026 — a CHOCH against the side is not a gate in the redesign").
It checked `b26e5c7`'s landing, by the patch-delivery skill's section 10, and nothing
differed (Where things stand, the push of `b26e5c7`). `6df23f4` filed the ruling, with
Claude's misreadings recorded in its entry, wrote the draft's version 12, and recorded
`b26e5c7`'s landing. While he ran its commands Claude searched the second pinned
decision's seed by the draft's §10.1, the method written down in the sandbox before
the search: seed 32 (Open items, the redesign). With that result it put to him the
ADX floor and the stop's 1.2 as tunable, a yes or no each, its suggestion yes to
both, and again at 11:00 after `6df23f4`'s landing was checked, nothing differing; he
answered "Agree", which Claude reads as yes to both, his to correct
(DECISIONS, "Ruling, 11 November 2026 — the ADX floor of 20 and the stop's 1.2 may be on the tunable list").
`dac70c1` filed it, wrote the draft's version 13 with the seed, and recorded
`6df23f4`'s landing. On 12 November at 07:31 it checked `dac70c1`'s landing, and
nothing differed (from Viktor's message, not witnessed by the session that writes
this). That session's account is in this file's version at `dac70c1`.

**The session of 12 November, from 07:32**, configured for Claude Fable 5.2, opened at
`dac70c1` with Viktor's message: this file's head block to read, then the redesign's
design as a whole brought to him as a short plain summary of what he is ruling on,
what it weakens and the case against, with Claude's suggestion, his ruling asked as a
question and nothing filed before his answer. Claude read the head block and the
draft's §0, §1, §4, §9, §12, §16 and §17 off his disk, not the draft's other
sections, said so, and suggested approving the design as drafted. At 07:33 he asked,
"Suggestion?", which the message before it already held; Claude gave it again, and he
answered, "Approved."
(DECISIONS, "Ruling, 12 November 2026 — the redesign's design is approved as a whole, as drafted in version 13").
It then checked `dac70c1`'s landing itself, by the patch-delivery skill's section 10,
and nothing differed (Where things stand, the push of `dac70c1`). `a3c863e` filed
the ruling, wrote the draft's version 14, and recorded `dac70c1`'s landing. Its
landing was checked on 12 November by two sessions, and nothing differed (from
Viktor's message, not witnessed by the session that writes this). That session's
account is in this file's version at `a3c863e`.

**This session (13 November, from 01:16)**, configured for Claude Fable 5.2, opened at
`a3c863e` with Viktor's message: this file's head block to read; a commit owed, his
ruling of 01:15 on 13 November, by agreeing to Claude's suggestion "B", that the
redesign's code is built over five to six sessions on a `redesign` branch in a second
git worktree, pushed after each session, with `master` and `E:\phase7_engine`
untouched until one merge; before filing, the procedure checked and designed —
whether `session_handover_check.py` and both hooks run in a worktree, where the
scheduled task runs from, how the final merge carries `Verified-Tree:`, and how docs
commits on `master` reach the branch; then one docs-only patch on `master`, the
patch-delivery skill's update proposed, and the worktree's setup commands; and a
budget estimate first. The suggestion and his answer were made in an earlier session,
whose exchange this one did not read. Claude gave the estimate, he answered "Go", and
it made the four checks in the Linux sandbox and off his disk, designed the procedure
and filed both
(DECISIONS, "Ruling, 13 November 2026 — the redesign's code is built on a `redesign` branch in a second worktree and reaches `master` in one merge").
It did not check `a3c863e`'s landing by the skill's section 10 a third time; what it
read of it is in "Where things stand", the push of `a3c863e`. The commit that writes
this line files the ruling and the procedure and records `a3c863e`'s landing. Docs
only: no engine code, no test, no tooling; it moves no `code_hash`.

## Ruled — in force

- **New, 24 December — Claude's, his to reverse before the send: Item 16's list, and how a part is
  shown** (DECISIONS, "Decision, 24 December 2026 — Item 16's list …"). A part that decides is shown
  by the whole engine with and without it, on a recorded run where one shows it, otherwise on altered
  candles. A new part that decides gets its row in the list and in
  `tests/test_each_deciding_part_changes_an_outcome.py` with the patch that brings it.

- **New, 24 December — Claude's, his to reverse before the send: how K6 is fixed** (DECISIONS,
  "Decision, 24 December 2026 — K6 is fixed …"). The panel's text, unchanged, in the process log's
  line, the simulated order and the chart of a run with a plan. A later place that shows a person an
  action or a side takes the same text.

- **New, 24 December, 15:22 — Viktor's, by agreeing to Claude's suggestion: version 1.1 of the
  Constitution is ratified** (DECISIONS, "Ruling, 24 December 2026 — v1.1 of the Constitution is
  ratified …"). Items 7 and 16 are GPT-6 Astra's text word for word. The count of rules stays 44.
  It carries out his ruling of about 11:42 that day, that v1.1 was corrected and looked at first.

- **New, 24 December — Claude's, his to reverse before the send: how v1.1 is built, and what follows
  from it** (DECISIONS, "Decision, 24 December 2026 — v1.1 is built …"). The auditor's copy is the
  whole document less five passages that say how August's audit came out. K6 is fixed before the
  send (done, above). Item 16's list is written before the send (done, above). The send scripts ask for the
  OpenRouter key themselves.

- **New, 24 December — Claude's, his to reverse before the send: how round 9 is sent** (DECISIONS,
  "Decision, 24 December 2026 — round 9's send …"). The checkpoint `amazon/ergo-1.0-20261201` on
  Amazon Bedrock alone; no reasoning effort, since Ergo has one; the first reply may take 131,072
  tokens and Part 7 what is then left, never under 40,960; the history counts documents instead of
  naming them, and Part 7's commit messages start at the redesign's first stage.

- **New, 24 December, 10:55 — Viktor's, by agreeing to Claude's suggestion: a patch is applied with
  `git apply --index`, and the command list has no `git add` steps** (DECISIONS, "Ruling,
  24 December 2026 — the command list applies a patch with `git apply --index` …").

- **New, 24 December, 10:18 — Viktor's: Amazon's audit sends Ergo 1.0, for Nova 2 Lite**
  (DECISIONS, "Ruling, 24 December 2026 — Amazon's audit sends Ergo 1.0 …"), on Claude's
  suggestion. Same lab and same route: OpenRouter, pinned to Amazon Bedrock. Every other ruling
  on Amazon's audit stands. Its tokenizer is public, so the ruling of 26 September can be met.

- **New, 23 December, 17:39 — Viktor's: a failed reading that no gate uses is recorded and
  refuses no trade** (DECISIONS, "Ruling, 23 December 2026 — entry 83 …"). It covers the 4h swing
  sequence, swing level and volume sentiment. A later change that lets one of them decide
  something has to make its failure refuse again.

- **New, 20 December, 14:21 — Viktor's: BLESSUSDT is the default pair again, for POWERUSDT**
  (DECISIONS, "Ruling, 20 December 2026 — BLESSUSDT is the default pair again, for POWERUSDT; the forward measurement's ten pairs stay").
  No rule changes, and the ten scheduled pairs stay. **Its code is in the commit that
  writes this line.**

- **17 December, 21:18 — Viktor's: POWERUSDT is the default pair, for BLESSUSDT**
  (DECISIONS, "Ruling, 17 December 2026 — POWERUSDT is the default pair, for BLESSUSDT; the forward measurement's ten pairs stay").
  No rule changes, and the limits that refused BLESSUSDT refuse this pair too while it
  moves as it does now. Its code is in `85e7fe3`; its first point is replaced by the
  ruling of 20 December, above.

- **New, 17 December, 21:18 — Viktor's, by agreeing to Claude's suggestion: the panel and
  the chart show the current price**
  (DECISIONS, "Ruling, 17 December 2026 — the panel and the chart show the current price").
  The LIVE PRICE line is CURRENT PRICE, first in the price block, its price highlighted;
  the chart draws a labelled line at it. Information only: no decision reads it. The
  record keeps its names, `live_price` for this price and `exit.current_price` for the
  decision close. **Its code is in the commit that writes this line.**

- **New, 17 December, 19:57 — Viktor's, by agreeing to Claude's suggestion: entry 2, a
  candle that is possible and still wrong is read for**
  (DECISIONS, "Ruling, 17 December 2026 — entry 2: a candle that is possible and still wrong is read for, by two exact checks and by a range with no volume behind it").
  A live series is refused when a candle does not open at the close before it, the
  forming one at the decision close; any series is when its turnover divided by its
  volume is not between the low and the high. The asset's 4h run is degraded while one of
  its last twenty closed candles ranges over 5 times the median of the twenty before it
  on under 2 times their median volume. 5 and 2 are starting values. **Its code landed at
  `f834c65`.**

- **New, 17 December, 19:57 — Viktor's, by agreeing to Claude's suggestion: entries 61
  and 67 are fixed right after entry 2, not after the audit**
  (DECISIONS, "Ruling, 17 December 2026 — entries 61 and 67 are fixed right after entry 2, not after the audit").
  In one patch: a daily problem refuses a trade only when it is in the last close or
  `EMA_50`, and a daily frame under 50 candles has no `EMA_50`. Amends point 2 of the
  ruling of 25 November. **Built by the commit that follows `85e7fe3`** (the head of this
  file; DECISIONS, "Decision, 18 December 2026 — entries 61 and 67: what the patch read
  into the ruling of 17 December").

- **New, 17 December, 00:18 — Viktor's, by agreeing to Claude's suggestion: wave 3, four
  names say what the engine measures**
  (DECISIONS, "Ruling, 17 December 2026 — wave 3: four names say what the engine measures").
  `REGIME_DEAD_BAND`, `price_rsi_disagreement`, `disagreement_direction` and
  `VOLUME_SPIKE_WINDOW`, for `REGIME_HYSTERESIS_THRESHOLD`, `momentum_divergence`,
  `divergence_direction` and `VWMA_LENGTH`. Names only. Records made before the commit
  that files it keep the old names and are not edited.

- **New, 16 December, 23:16 — Viktor's, by agreeing to Claude's suggestion: the stop
  stays as it is, ATR(14) × 1.2 × the volatility factor**
  (DECISIONS, "Ruling, 16 December 2026 — the stop stays as it is, ATR(14) × 1.2 × the volatility factor; the 1.2 is judged after the paper-trading year").
  The factor is 0.85, 1.0, 1.35 or 1.6, from low volatility to extreme. A base of 1.5
  was suggested and withdrawn; a stop behind the last swing was not chosen and not
  measured. On the ten pairs' 460 records from the merge to 18:05 on 11 December, the
  406 not at extreme volatility have stops of 1.66% to 6.47%, median 4.05%. Which base
  wins more often is not known. The 1.2 stays on the tunable list, judged after the
  paper-trading year.

- **New, 13 November, 01:15 — Viktor's, by agreeing to Claude's suggestion "B": the
  redesign's code is built on a `redesign` branch in a second worktree and reaches
  `master` in one merge**
  (DECISIONS, "Ruling, 13 November 2026 — the redesign's code is built on a `redesign` branch in a second worktree and reaches `master` in one merge").
  Five to six sessions, pushed after each; `master` and `E:\phase7_engine` untouched
  until the merge. Not chosen: a loose work-in-progress patch file, or stages straight
  onto `master`. **The procedure is Claude's, designed in the session that filed it,
  his to reverse** (the entry, "The procedure"): after the commit that files it,
  every commit — code, tests, tooling and docs, rulings included — goes to `redesign`
  in `E:\phase7_redesign`, by the same patch delivery and under the same two hooks,
  so no commit has to travel from `master` to the branch; the merge is
  `git merge --no-ff --no-commit redesign` in `E:\phase7_engine`, the suites and a
  live run on the merged tree, then `git commit -F` with a message whose
  `Verified-Tree:` line names the branch tip's tree. The scheduled task runs
  `E:\phase7_engine\main.py`, so it measures today's version until the merge.
  Checked in a Linux sandbox, git 2.43; Windows is shown by the setup's own steps.

- **New, 12 November, 07:33 — Viktor's, by agreeing to Claude's suggestion: the
  redesign's design is approved as a whole, as drafted in version 13**
  (DECISIONS, "Ruling, 12 November 2026 — the redesign's design is approved as a whole, as drafted in version 13").
  Code may be written from the draft. It is on the decision path: full scope, and a
  live run before its commit. The release gate and backtesting stay closed. With the
  design fixed the tunable list is named, Claude's under the decision of 30 October:
  the ADX floor, the stop's ATR multiple and F. He ruled on Claude's summary of seven
  of the draft's eighteen sections; the entry names them and what the ruling weakens.

- **New, 11 November, 11:00 — Viktor's, by agreeing to Claude's suggestion: the ADX
  floor of 20 and the stop's 1.2 may be on the tunable list**
  (DECISIONS, "Ruling, 11 November 2026 — the ADX floor of 20 and the stop's 1.2 may be on the tunable list").
  What the rulings of 5 October decide stands: no trade under the floor, and a stop
  from ATR and the volatility factor alone. With F the list's three places are
  taken: the ADX floor, the stop's ATR multiple and F; the trigger volume's margin
  stays at zero, untuned. The list is named when the design is fixed. His "Agree" to
  two questions is read as yes to both; his to correct.

- **New, 11 November, 10:34 — Viktor's, by agreeing to Claude's suggestion: a CHOCH
  against the side is not a gate in the redesign**
  (DECISIONS, "Ruling, 11 November 2026 — a CHOCH against the side is not a gate in the redesign").
  No gate, tier or score of the design's decision reads the swing sequence; the exit
  watch keeps its CHOCH flag, which warns and refuses nothing. On the reading's 4 of
  539, all LINKUSDT, none passing every other gate. A LONG on CHOCH BEARISH passes
  wherever the regime is still BULLISH TREND: the structure gate reads the regime
  only. When it is looked at again is not ruled.

- **New, 11 November, 10:08 — Viktor's, by agreeing to Claude's suggestions: the
  redesign's trigger is the candle that closes beyond its open and the previous
  close; F against his slice is ruled when the paper account's size is set; the count
  of the 92 is not made**
  (DECISIONS, "Ruling, 11 November 2026 — the redesign's trigger is the candle that closes beyond its open and the previous close …").
  (1) LONG: the decision candle closes above its open and above the previous candle's
  close; SHORT the mirror; no turn yet is a WAIT at gate 8. The trigger volume's
  details stay proposed. (2) F stays at 10,000 USDT; the tie to his slice has its
  time, not its answer. (3) How many of the 92 records at 70 and over pass the
  trigger is not counted. His "I agree." to three suggestions is read as covering
  each; his to correct.

- **New, 11 November, 09:41 — Viktor's, each by agreeing to Claude's suggestion: the
  redesign's tier lines are 70 and 50 and its three labels are kept; F is
  10,000 USDT, a starting value on the tunable list**
  (DECISIONS, "Ruling, 11 November 2026 — the redesign's tier lines are 70 and 50 …").
  (1) LONG / SHORT and AGGRESSIVE at entry quality 70 and over, CONSERVATIVE from 50
  to under 70, WAIT under 50; whether to collapse the labels is raised again only if
  LONG, SHORT and AGGRESSIVE are still empty after the redesign's own first reading,
  which has no date. (2) The liquidity floor is 10,000 USDT, the value the rule of
  2 November gives, and takes one of the tunable list's three places. **Not answered,
  open, his:** Claude's check of F against his slice (Open items).

- **New, 11 November, 08:55 — Viktor's, each by agreeing to Claude's suggestion: the
  bar on `code_hash` is passed; the scheduled task keeps running, with no third reading
  of this version; the patch-delivery skill's section 10 follows** (DECISIONS,
  "Ruling, 11 November 2026 — the bar on `code_hash` is passed …"). (1) No ruling
  holds back a commit that moves `code_hash` for the reading's sake; the live run
  before such a commit and every other rule on it stand. (2) The task goes on running;
  nothing reads this version, `816d4951…`, a third time; it measures the redesign's
  version from that version's first run, counted as the decision of 17 October sets,
  its readings not yet dated. (3) The skill's update for section 10 is accepted and
  its marker is `9cc48d7`. Also agreed: the replacements for H1, H2 and H5 are proposed
  when the redesign's code exists, which amends point 6 of the decision of 25 October
  (below); and `RUN.txt`'s "about 01:25" is the note's error.

- **New, 11 November — Viktor's: the reading of 14 November is taken on 11 November**
  (DECISIONS,
  "Ruling, 11 November 2026 — the reading of 14 November is taken on 11 November …").
  "read today", at 01:12 on 11 November. The name "the reading of 14 November" stands
  for it everywhere it is written. Its window ends at the candle that opened at 16:00
  UTC on 10 November, the last a scheduled run had read when the logs were staged: 147
  candles; Claude's choice, his to change. Nothing in how the count or the seven
  computations are made changed, and no threshold. Claude's reading of what follows,
  his to correct: the bar of 19 October, no commit that moves `code_hash` before the
  reading, is passed, and whatever a ruling places "after the reading of 14 November"
  comes after this one. Left his then, and ruled at 08:55 the same day (above): the bar
  as his ruling, and whether the scheduled task goes on running and is read again.

- **9 November — Viktor's: Amazon's audit sends Nova 2 Lite, through OpenRouter's
  API; the model replaced by his ruling of 24 December, above** (DECISIONS, "Ruling, 9 November 2026 — Amazon's audit sends Nova 2 Lite, through
  OpenRouter's API"). It replaces the model rule of Claude's decision below; Nova 2 Pro
  is not sought at the send. His reasons: Nova 2 Pro is not released, and OpenRouter
  hosts Nova 2 Lite; Vercel stays a backup only. The route, its pin to Amazon Bedrock
  and the checks before the send stand, and the Bedrock billing is off the audit's path
  entirely.

- **New, 9 November — Claude's, under Viktor's delegation of 4 October, his to reverse:
  Amazon's audit goes through OpenRouter to Amazon Bedrock** (DECISIONS, "Decision,
  9 November 2026 — Amazon's audit goes through OpenRouter to Amazon Bedrock …"). The
  provider is pinned to Amazon Bedrock with no fallbacks, and Vercel's gateway is the
  fallback route. Its rule choosing the model at the send, Nova 2 Pro if it could be
  reached then, otherwise Nova 2 Lite, is replaced by Viktor's ruling of the same day,
  above, and that by his ruling of 24 December. The Bedrock billing is off the audit's path.
  Reasoning counts against the cap (AWS's page, read 24 December). Claude's before the send: the
  endpoint's data policy, which the probe shows. The count is made with Ergo's own tokenizer.

- **New, 9 November — Viktor's, by agreeing to Claude's suggestion: the redesign's exit
  watch drops its exhaustion and reversal flags** (DECISIONS, "Ruling, 9 November 2026
  — the redesign's exit watch drops its exhaustion and reversal flags"). In the
  redesign's draft, §2: both flags go with trend health and nothing replaces them; the
  exit watch keeps the divergence, the CHOCH against the side, the HVN and LVN
  proximity, the SuperTrend and bias flips and the Target 1 note. Advisory only: no
  action, tier or gate moves, and the golden snapshot and the tests are unchanged. The
  rest of the design stays unruled.

- **New, 7 November — Viktor's, by agreeing to Claude's suggestion: the redesign's entry
  quality has no structure multiplier** (DECISIONS, "Ruling, 7 November 2026 — the
  redesign's entry quality has no structure multiplier"). In the redesign's draft,
  §3.3's BOS ×1.05 and CHOCH ×0.90 go, and entry quality is D + H, with no multiplier
  and no clip. The structure gate reads the regime only, so nothing in the design's decision
  reads a CHOCH (the exit watch's advisory CHOCH flag stays; corrected on 9 November);
  Viktor ruled on 11 November that no gate reads one (above), with
  the reading of 14 November's computation 7, the count of CHOCHs against the side,
  added before its data was read (the amendment of 7 November). The
  decision of 2 November's computation 2 is unchanged: it already computes entry quality
  with no multiplier. The rest of the design stays unruled.

- **New, 7 November — Viktor's, by agreeing to Claude's suggestion: the redesign's
  AGGRESSIVE reads the close inside the band** (DECISIONS, "Ruling, 7 November 2026 —
  the redesign's AGGRESSIVE reads the close inside the band"). In the redesign's draft,
  §4's AGGRESSIVE line needs the close between `EMA_20` and `EMA_50`, ends included,
  not today's ACTIVE ENTRY ZONE; the tier reads `entry.close_inside_band`, and STATUS
  is printed from it as a position (§3.1, branch (a)). The decision of 2 November is
  unchanged: its computation 2 already reads it so and counts today's reading beside
  it. The tier lines, 70 and 50, were ruled on 11 November (above); the rest of the
  design stays unruled.

- **New, 7 November — Viktor's, by agreeing to Claude's suggestion: the redesign's
  direction is EMA50's slope and the EMAs' order** (DECISIONS, "Ruling, 7 November
  2026 — the redesign's direction is EMA50's slope and the EMAs' order; computation 1
  of 2 November follows it"). In the redesign's draft, BULLISH when `EMA50_Slope > 0`
  and `EMA_20 > EMA_50`, BEARISH when both point down, else NEUTRAL; `EMA20_Slope` is
  not read. It reconciles the draft's §2, §3.1 and §4 (version 3, §16.4) and settles
  the strength floor, which the draft marks his. The decision of 2 November's
  computation 1 is amended in place to it, before the reading of 14 November's data
  is read, and `docs/build/measure_draft_gaps.py` follows. The rest of the design
  stays unruled; which reading of AGGRESSIVE the tier lines mean was ruled the same
  evening, and the lines themselves on 11 November (both above).

- **New, 7 November — Viktor's, by agreeing to Claude's suggestion: round 8's F2 is
  Critical** (DECISIONS, "Ruling, 7 November 2026 — round 8's F2 is Critical: the risk
  regime read ADX, a break of Item 14 that could reach a live decision"). Before
  `fcb7823`, an ADX under 20 made the risk regime HIGH VOLATILITY RISK, which refused
  AGGRESSIVE; that breaks Tier 1 Item 14 and could reach a live decision, though no
  live run's regime was decided by ADX. The fix landed at `fcb7823` and round 8's
  auditor verified it on 17 October, so the release gate does not change. README
  counts nine Criticals resolved and two open.

- **New, 2 November — Claude's, as the redesign's draft is, Viktor's to change: how the
  reading of 14 November measures the draft's gaps** (DECISIONS, "Decision, 2 November
  2026 — how the reading of 14 November measures the redesign draft's gaps, and what
  result counts against the draft"). One population, fixed in advance: the records the
  reading counts under the decision of 17 October, degraded ones apart; the record's
  own values, and the run's own archive only for what a record lacks. Six
  computations — direction, tiers, F, the trigger and its volume, H5's reach, the whole
  ladder — each with the result that counts against the draft, set before the data is
  read. Run by `docs/build/measure_draft_gaps.py`, added by `1b82ed0`, written from it
  and tested on synthetic records only; the choices it had to
  make are listed in its docstring, and where it and the entry differ, the entry
  holds. Computation 1's direction was amended in place on 7 November, before the data
  was read, by the ruling of that date on the redesign's direction, and the script
  follows it. Computation 7, the CHOCH count, was added in place the same day, also
  before, by Claude's "Amendment, 7 November 2026 — the reading of 14 November counts
  the CHOCHs against the side (computation 7)", Viktor's to change: the records with a
  CHOCH against their side and how many of them pass every other gate, with nothing
  counting against the draft; the script follows it.

- **New, 1 November — Viktor's: a session does not ask him what to do next** (DECISIONS,
  "Ruling, 1 November 2026 — a session does not ask Viktor what to do next: Claude does
  first what should be done first"). After its opening Claude chooses the work that
  should be done first and starts it, saying in one line what it is and why; what is
  marked his stays his to decide; the rulings in force bind the choice. It replaces the
  last sentence of the pace ruling of 15 September, and the rest of that ruling stands.
  The words are his; what follows from them is Claude's reading, his to reverse.

- **New, 31 October — Viktor's, by agreeing to Claude's suggestion: volume enters the
  redesign as two gates** (DECISIONS, "Ruling, 31 October 2026 — volume enters the
  redesign as two gates: a liquidity floor and volume confirming the trigger"). A
  liquidity floor — a minimum of USDT traded per candle, from MEXC's `quote_volume`,
  which the fetcher drops today — and volume confirming the trigger, the trend-resuming
  candle's volume above its recent median. Not a buy/sell split (MEXC's candles as
  fetched carry none) and not OBV-type indicators (direction counted twice). Volume
  stays out of T1, T2 and T3. The gates' design comes to him with the redesign's; their
  cutoffs are candidates for the at-most-three tunable settings. No code before
  14 November.

- **New, 30 October — Claude's, under Viktor's delegation of 29 October, his to reverse,
  with his ruling in point 3: what may be tuned after the paper-trading year** (DECISIONS,
  "Decision, 30 October 2026 — what may be tuned after the paper-trading year: at most
  three thresholds, named at the redesign, judged on fresh trades"). The principle now;
  at most three settings, named when the redesign's design is fixed, before Amazon's
  audit; only thresholds whose effect the year's records show directly, not indicator
  lengths and not what a ruling decides; a threshold moves for the result, never for the
  trade count; the year's trades tune, and the tuned version is judged on its own fresh
  100 closed trades paper traded forward, a held-out backtest window an earlier check
  once Goal B's harness exists, as a new phase; one round a year. **Viktor's, by
  agreeing to Claude's suggestion:** a number inside one of his rulings — the stop's 1.2,
  the ADX floor of 20 — may be named, what the ruling decides stands, and any ruled value
  on the list goes to him for a yes or no.

- **New, 29 October — Viktor's, by agreeing to Claude's suggestions: a candle that
  touches both the stop and T1 counts as the stop** (DECISIONS, "Ruling, 29 October
  2026 — a candle that touches both the stop and T1 counts as the stop"). Before T1, a
  candle that reaches both counts as the stop, and the trades it decided are reported
  beside the result with what it would be had they reached T1. At T1, the stop moves to
  the entry at the close of T1's candle, not within it; the T1 candles that also reached
  the entry are reported with the profit had those second halves closed there. Paper
  trading and the random-longs benchmark follow the same rule: on paper the stop is moved
  at that close, never at T1's fill. Goal B's data stays 4h; smaller candles would be a
  new phase. Added to Goal B's methodology.

- **New, 29 October — Viktor's, by agreeing to Claude's suggestions: a ruling that
  changes how a patch is delivered or checked changes the patch-delivery skill in the
  same session** (DECISIONS, "Ruling, 29 October 2026 — a ruling that changes how a
  patch is delivered or checked changes the patch-delivery skill in the same session").
  The skill names the commit at which it was last compared with DECISIONS, `b233c4a`
  since 31 October (`d7d3ae0`, `a2ca918`, `3dbd8dc` and `fad0588` before it), and every
  delivery and landing check begins
  with a diff of DECISIONS from that commit; the marker moves to the commit that files a
  ruling once it has landed.

- **New, 27 October — Viktor's, by agreeing to Claude's suggestion: a landing check does
  not report its standing gaps** (DECISIONS, "Ruling, 27 October 2026 — a landing check
  does not report its standing gaps"). Four parts that cannot be read again at any
  landing — whether `run_tests.py` ran, the commit-msg hook's line at his commit, the
  commit message as delivered, and an earlier session's read of GitHub's tip — are named
  there once, and a landing check reports a part it cannot read again only when it is
  new or bears on whether the landing holds. Added here on 29 October; `fad0588`, which
  filed it, left it out of this list.

- **New, 27 October — Claude's, under Viktor's delegation of the same day: README does
  not write the watched error count** (DECISIONS, "Decision, 27 October 2026 — README
  does not write the watched error count (entry 50)"). Entry 50: `README.md`'s Tests
  row and its paragraph "All tests currently pass" point to this file's "Test suite"
  line for `run_tests.py`'s error count instead of writing it, as point 5 of the ruling
  of 15 October has `run_tests.py`'s docstring do, and the paragraph names every way
  the count moves: a test that takes a fixture added or removed, or one made
  fixture-free. Point 5 is not amended. Viktor's to reverse.

- **New, 27 October — Viktor's, by agreeing to Claude's suggestion: the commit-msg hook
  stops a message with no `Verified-Tree:` line** (DECISIONS, "Ruling, 27 October 2026
  — the commit-msg hook stops a message with no `Verified-Tree:` line").
  `githooks/commit-msg`, landed by `a1c4218`, stops a commit
  whose staged tree is not the one its message's `Verified-Tree:` line names, and a
  message with no such line: a commit without it goes through only as
  `git commit --no-verify`, after a consult, the shape of the pre-push hook's option A.
  A message with two such lines, or one not written exactly as `Verified-Tree: ` and
  forty lowercase hex digits, is stopped too — Claude's, stated with the hook, his to
  overrule.

- **New, 27 October — Viktor's, by agreeing to Claude's suggestions: a commit names the
  tree verified before delivery** (DECISIONS, "Ruling, 27 October 2026 — a commit names
  the tree verified before delivery"). Every delivered commit message carries
  `Verified-Tree:` and the git hash of the tree verified before delivery, and a landing
  check compares it with the commit's own tree, from GitHub alone; `b8f88d8` is the
  first. A commit-msg hook refuses a commit whose staged tree is any other (entry 56,
  landed by `a1c4218`). A later session does not compare
  the commit message with the one delivered: it checks that the message holds no CR,
  ends with its attribution lines and is `.git/COMMIT_EDITMSG` byte for byte.
  `run_tests.py` gets a last-run record after the reading of 14 November (entry 57).
  Each read of GitHub's tip is dated, and a read with no credentials carries the probe
  of a repository that does not exist — Claude's, stated with the ruling, his to
  overrule.

- **New, 27 October — Viktor's, by agreeing to Claude's suggestion: a backtest decides
  through the live path** (DECISIONS, "Ruling, 27 October 2026 — a backtest decides
  through the live path (entry 31)"). Entry 31: the harness reaches the engine only
  through the single-decision path a live run takes, on the files truncated at `t`, and
  never computes an indicator once over the whole history; its record at `t` is what
  that path returns — a decision, a fallback or a refusal. Its test, once the harness
  exists: missing values planted at sampled decision bars, three seeds at least, each
  bar's record byte for byte the live path's. Precondition 2 and Goal B's verification
  list are added to in place; `clean_series` is not changed.

- **New, 26 October — Claude's, under Viktor's delegation of the same day: Goal B keeps
  a candle only once it has closed** (DECISIONS, "Decision, 26 October 2026 — Goal B
  keeps a candle only once it has closed at `t` (entry 26)"). Entry 26: at `t` a
  candle of any series is kept only when its open time plus one bar of its own
  timeframe is at or before `t` — the live engine's own rule, `_split_forming` — and
  the negative control's noise covers every candle so dropped, the daily candle still
  forming at `t` among them. Precondition 2's text is amended in place. Viktor's to
  reverse; entry 31, Goal B's other ruling, he ruled on 27 October (above).
- **New, 25 October — Viktor's, by agreeing to Claude's suggestions: the engine's
  indicators** (DECISIONS, "Ruling, 25 October 2026 — the engine's indicators: one
  direction source, gates for weights, and one redesign before Amazon's audit"). The
  trend-pullback hypothesis; one direction source, the EMA slope, with ADX, the
  structure regime and divergence as gates; macro a gate on LONG only; trend health
  removed; entry quality as distance from the EMA band in ATRs and HVN nearness;
  confidence and the EV line dropped for now; one redesign, after the reading of
  14 November and before Amazon's audit, with `bias_score`'s weighting and F4's fix in
  it — the multiplier removed, Amazon re-auditing it. Reverses the ruling of
  22 September on the weighting. The redesign is entry 53.
- **New, 25 October — Claude's, under Viktor's delegation of the same day: the
  held-back defects the redesign reaches** (DECISIONS, "Decision, 25 October 2026 — the
  held-back defects the redesign reaches are replaced or judged again, not protected").
  The redesign is designed on its merits; H1 is replaced, H2 kept only if the design
  keeps its parameter for its own reasons, H5 judged again once entry quality's weights
  are set, H3 kept. Replacements are proposed when the redesign's code exists (agreed
  on 11 November, amending "when the design is fixed, before its code is built");
  Claude proposes them and Viktor accepts or rejects. H5, judged again on the reading,
  is not minor: fixed in the redesign and replaced (the draft's §8, version 9).
- **New, 25 October — Claude's, under Viktor's delegation of the same day: the trend
  multiplier is Critical** (DECISIONS, "Decision, 25 October 2026 — the trend multiplier
  is Critical, by F4's precedent"). Entry 52: the same shape as F4's third path. Removed
  by the redesign and re-audited by Amazon. Two Criticals are open; the release gate
  reopens when both fixes have landed and been re-audited.
- **New, 20 October — Viktor's, by agreeing to Claude's suggestion: F4's third path is
  Critical** (DECISIONS, "Ruling, 20 October 2026 — F4's third path is Critical: macro
  moving the tier breaks Item 11, and the release gate closes"). Macro's ×1.05 / ×0.90
  on the entry score can move a setup between LONG and CONSERVATIVE LONG; that breaks
  Tier 1 Item 11 and reaches live decisions. The release gate is closed until its fix
  has landed and been re-audited; goal A stands and `portfolio-v1` stays. The fix lands
  after the reading of 14 November and before the send, with a live run before its
  commit. Its shape and who re-audits it were ruled on 25 October: the multiplier
  removed, in the redesign (entry 53), and Amazon re-audits it within its audit.
- **New, 20 October — Viktor's, by agreeing to Claude's suggestion: Claude builds the
  list for after the audit** (DECISIONS, "Ruling, 20 October 2026 — Claude builds the
  list for after the audit; Fable 5.1 waits until after the audit"). Entry 38. Fable
  5.1 waits until after Amazon's audit; the question is asked again at entry 10, the
  range-trading mode.
- **New, 20 October — Viktor's, by agreeing to Claude's suggestion: B5, 4h only for
  now** (DECISIONS, "Ruling, 20 October 2026 — B5: 4h only for now, and a guard refuses
  any other timeframe"). Entry 22. No timeframe but 4h is used until it has its own
  thresholds, ruled with evidence; a guard that refuses any other lands in wave 2.
- **New, 19 October — Viktor's, by agreeing to Claude's suggestion: the list for after
  the audit, sorted** (DECISIONS, "Ruling, 19 October 2026 — the list for after the
  audit, sorted: kind, who decides, size and order"). Each of the forty open entries
  has a kind, who decides it, a rough size and a place in the order: wave 0, the
  rulings that steer the rest; 1, what moves no `code_hash`; 2, code that changes no
  decision; 3, the renames; 4, the trading rules; 5, the range mode. No commit that
  moves `code_hash` lands before the forward measurement's reading of 14 November.
  Entry 1, S1, is worked after the audit with the four. Claude's reading of his words,
  his to correct, is in the entry.
- **New, 18 October — Viktor's: the four held-back defects are H1, H2, H3 and H5**
  (DECISIONS, "Ruling, 18 October 2026 — the four held-back defects: H1, H2, H3 and
  H5"). H1 and H2 accepted as Claude proposed them; H3 kept, by agreeing to Claude's
  suggestion; H5, found by a search he agreed to, in H4's place. Each has its "found
  means" sentence there. Work on the list leaves them as they are, Claude re-checks
  them at the tag before the send, and they are fixed after the audit. Where the
  redesign of 25 October reaches them, the decision of that day applies (above).
- **New, 17 October — Viktor's, by agreeing to Claude's suggestion: if Amazon fails the
  check twice** (DECISIONS, "Ruling, 17 October 2026 — if Amazon fails the check twice:
  a scoped round on Items 2, 3, 6 and 18, then a wait for a clean lab"). A scoped round
  on Items 2, 3, 6 and 18 by a lab clean for scoped rounds — Upstage, NVIDIA, Cohere or
  AI21 — scored on the same four held-back defects, its ratings counting on the same
  four conditions; if it fails too, backtesting stays closed until a lab that has never
  seen the project is available. The four now also sit in the files that scoped
  package would carry.
- **New, 17 October — Viktor's: Amazon's audit is scored on four defects held back from
  the list, and its ratings are the ones that count** (DECISIONS, "Ruling, 17 October
  2026 — Amazon's audit …"). Question 3 of 6 October by his position first ("Yes"),
  then Claude's critique, whose suggestions he agreed to; question 2 by agreeing to
  Claude's suggestion. Four known minor defects, outside Items 2, 3, 6 and 18 and not
  pointed at by the code's comments, are chosen before work on the list starts, left in
  for the audit and fixed after it; their "found means" sentences are committed before
  the send. Amazon's ratings count toward opening backtesting if the check passes, the
  provider's record shows the pinned model, the run finishes normally and Viktor checks
  the score; round 8's verified fixes do not count through condition 1's second path.
  What follows if it fails the check twice: the entry above.
- **New, 17 October — Claude's, under point 5 of the forward measurement's ruling: how
  it is counted** (DECISIONS, "Decision, 17 October 2026 — how the forward measurement
  is counted"). From the task's first run; the task's record is the one decision per
  pair per candle per version; refusals, failures and missed candles counted apart,
  failures from `main.py`'s line for each pair. Set before any reading; Viktor's to
  change.
- **New, 17 October — Viktor's, by agreeing to Claude's suggestion: the forward
  measurement** (DECISIONS, "Ruling, 17 October 2026 — the forward measurement: ten
  pairs every four hours, and main.py takes them"). The engine runs every four hours on
  ten pairs, logging only, started by one Windows scheduled task on his machine;
  `main.py` takes the pairs and works from its own folder, landed at `0491b84`. Claude
  counts at two and at four weeks. It changes no decision and is not the paper-trading
  year. Missing from this list in the version at `0491b84`, which filed the ruling.
- **New, 17 October — Viktor's, by agreeing to Claude's suggestion: round 8's fix
  verification accepted on the stop's answer; the release gate reopens** (DECISIONS,
  same title). Accepted on A.1 alone — the stop's fix holds — as point 2 of the triage
  asked; A.2 recorded, not relied on, since it names eight of the seventeen changes.
  Sections B–F go to his triage, as the instruction told the auditor, and are triaged:
  noted, no action; B's *fixed* is recorded as confirmed in one run, counting toward
  nothing until he rules what makes a round-8 rating count. No second run, and no other
  auditor now. The next full audit names the stop's fix as its own question and checks
  the seven fixes in B for new defects. Backtesting stays closed.
- **New, 16 October — Claude's, under the delegation of 4 October: round 8's fix
  verification** (DECISIONS, "Decision, 16 October 2026 — round 8's fix verification:
  what is checked, what is sent, and to whom"). MiMo-V2.6-Pro checks the fix of the
  Critical (point 1, the stop) and of its own F1, F2, F3, F5, F6, F8, F9 and Part 4's
  three test shapes, and checks every other change to code it read for new defects.
  F4, F7, F10, Part 4's other named tests and the Part 7 reply's §1(3) and §1(5) are
  declared not fixed. One request and one run (the cap of two in all, 30 September,
  still holds), Xiaomi's endpoint pinned, the commit sent from tagged first. Viktor's
  to reverse.
- **15 October — Viktor's, by agreeing to Claude's suggestions: Part 4's three
  test shapes** (DECISIONS, "Ruling, 15 October 2026 — Part 4's three test shapes").
  With no baseline, the golden coverage test fails, as the snapshot comparison does,
  and it runs without `pandas_ta`. The non-finite test renders the golden decision with
  each float field set to +inf, -inf and NaN, one at a time, after checking that the
  plan prints. The SuperTrend level test runs the guard with the level blanked at the
  decision bar and asserts that SuperTrend fails whole: neither column is written. The
  watched error count is written as a number only in this file; `run_tests.py`
  counting fixture-taking tests apart goes on the list for after the audit. **Landed at
  `f00bef6`.**
- **15 October — Viktor's, by agreeing to Claude's suggestions: B10, two outputs
  agree with finding 4 and the action** (DECISIONS, "Ruling, 15 October 2026 — B10: two
  outputs agree with finding 4 and the action"). The simulated order's `entry_zone` is
  `ema_band`, the panel's label for the band, with the same values; the order's entry
  stays `current_price`, the decision log's name for the decision close, so no field is
  added or copied. The panel prints the Exit Watch note naming Target 1 only on a run
  whose action names a side — not on a WAIT, any NO-TRADE or an absent action; panel
  only, as for finding 5: the decision object and the log keep the note, and under a
  leaning bias the plan still prints. B10 came first, as ordered on 13 October; the
  three test shapes follow as one patch. **Landed at `9ea1cf3`.**
- **15 October — Viktor's, by agreeing to Claude's suggestions: B9, Bitcoin's
  SuperTrend read directly** (DECISIONS, "Ruling, 15 October 2026 — B9: Bitcoin's
  SuperTrend is read directly"). Two calls. Bitcoin's SuperTrend direction is read by
  subscript, the 13 October shape, where a missing column read 0.0: a failed BTC
  SuperTrend makes the BTC section unavailable for the run, where the panel printed a
  BTC BIAS one factor short and the failure reached only the log. The asset's own read
  keeps its 0.0 — there a failure is a recorded degradation and authorizes no trade —
  and waits for after the audit (Found after 22 September). B9's router default and
  three of its BTC defaults had landed with the fallback sweep at `797bdc9`, which did
  not name B9. **Landed at `64ad625`.**
- **15 October — Viktor's, by agreeing to Claude's suggestion: B7, the distance
  limits record the regime** (DECISIONS, "Ruling, 15 October 2026 — B7: the distance
  limits record the regime"). Option A of two: `validate_risk_parameters` classifies
  the regime before the 15% limit and the 0.2% floor, and both return it where they
  returned UNKNOWN; their messages and their precedence are unchanged, so every verdict
  and every reason is what it was. The 15% limit stays, as the ruling of 27 September
  kept it — a check that cannot change a verdict while the 8% is below it, kept as a
  backstop. The 0.2% floor is in scope: Claude found it has the same shape. UNKNOWN is
  returned only where no regime can be computed. **Landed at `d77a8c4`.**
- **14 October — Viktor's, by agreeing to Claude's suggestion: B4's labels, their
  shape** (DECISIONS, "Ruling, 14 October 2026 — B4's labels: their shape"). Option B
  of three: the Exit Watch flag, the confirmation gate's blocker and the confirmation
  reason say "price/RSI disagreement over four candles", which is what
  `indicators/trend_health.py` compares; the volume label VOLUME DIVERGENCE is FADING
  VOLUME; `core/engine_core.py` matches FADING VOLUME and VOLUME EXHAUSTION whole, each
  with a note of its own, where it matched part of a word (and a WEAK no label
  contains). Every score unchanged. The keys `momentum_divergence` and
  `divergence_direction` keep their names (until 17 December, the entry at the top of
  this section); the rename is on the list for after the
  audit. Whether the divergence should veto is still Viktor's, not ruled. The wording
  is Claude's, Viktor's to reverse. **Landed at `22a9a35`.**
- **13 October — Viktor's, by agreeing to Claude's suggestions: the fallback
  sweep — the 12 October additions' shape, scope and order** (DECISIONS, "Ruling,
  13 October 2026 — the fallback sweep: the 12 October additions' shape, scope and
  order"). The three fallbacks found filing the 12 October ruling join, with STATUS's
  twin in the router. A value only printed or recorded falls back to the router's own
  value for an absent one; a value the engine computes with, and a router value whose
  type has no UNKNOWN, is read directly. `reversal_strength` at `engine_core`'s two
  bias calls is in. Patch 1 is the sweep of every default in the panel and the router's
  decision-building code — **landed at `797bdc9`**; patch 2 takes the REGIME line and
  the STRUCTURE line's Vol field out — **landed at `69c92d6`**;
  then B4's labels — **landed at `22a9a35`**. What
  the patch read into the rule (numbers to NaN; the Bitcoin block unavailable rather
  than an error; the exit watch "not computed") is Claude's, Viktor's to reverse.
- **12 October — Viktor's: the panel's fallback readings and two repeated
  readings join the label and record batch** (DECISIONS, "Ruling, 12 October 2026 —
  the panel's fallback readings and two repeated readings join the label and record
  batch"). The eleven fallbacks listed under "Found after 22 September" at `e5ac20a`,
  REGIME printed beside STRUCTURE with the same value, and `bias.volatility` printed
  on both the Vol field and the VOLATILITY line. Filed at `ef65f46`; the shape and
  order were ruled on 13 October (the entry above).
- **12 October — Viktor's, by agreeing to Claude's suggestion: F9's shape and
  scope** (DECISIONS, "Ruling, 12 October 2026 — F9's shape and scope"). F9(1) is
  option C, as for finding 18: the structure regime is a plain function of the frame,
  with the same output on the engine's path; `REGIME_HYSTERESIS_THRESHOLD` keeps its
  name and its comment says it is a dead band — the rename waits for after the audit
  (`REGIME_DEAD_BAND` since 17 December, the entry at the top of this section).
  In scope with F9's four: `trend_direction`'s failure label, and `_detect_regime`'s
  answer to a frame too short to read (UNKNOWN STRUCTURE). The panel's TREND-line
  fallbacks were in scope if they could not fire; they cannot (Work order, item 4,
  F9). Landed at `e5ac20a`.
- **New, 5 October — Viktor's, by agreeing to Claude's suggestion: round 8's triage**
  (DECISIONS, "Ruling, 5 October 2026 — round 8 triaged: three decision-path fixes and
  the label and record fixes now, the release gate closed, the freeze lifted"). Ruled
  on the night of 4 to 5 October; filed from the resume note. (1) The stop is ATR × 1.2
  × the volatility factor: trend health and the bias score no longer scale it — a
  break of Item 14, confirmed by Viktor on 5 October. (2) The release gate is closed
  until (1) has landed and round 8's auditor has verified it. (3) The risk regime
  comes from volatility alone. (4) ADX under 20 blocks both sides, replacing the
  exhaustion flag in the confirmation gate. (5) The trend score's scale waits for
  after the audit, decided before paper trading. (6) Test runs get their own log,
  archive and state; the test records in the live log are named. (7) The
  BTC-adjusted confidence line is removed. (8) The label and record fixes are made
  now. (9) F4 stays on the list. (10) The score check is declined. (11) The freeze
  lifts. Filed at `eb86846`. **(1) landed at `c2b07fb`, (4) at `1b25f36`, (3) at
  `fcb7823`, (6) at `9e507b1`, and (7) at `6469a67`; of (8), F3 at `ae37795`, F5
  at `9d00d99`, F6 at `27d3ed5`, F8 at `9051ffd`, F9 at `e5ac20a`, the fallback
  sweep the 12 October ruling added to it at `797bdc9`, its two repeated readings
  at `69c92d6`, B4's labels at `22a9a35`, B7 at `d77a8c4`, B9 at `64ad625`, B10 at
  `9ea1cf3`, and Part 4's three test shapes at `f00bef6`**; the fix verification
  (Work order, item 5) followed: decided at `36de35d`, its tooling landed at
  `78ea37d`, its report filed at `d3188f2`, and accepted by Viktor on 17 October
  (above). Point 4
  left to the patch how an ADX with no valid reading is treated: it blocks both sides
  too (Work order, item 2). Point 3 left to it how LOW VOLATILITY maps without the
  strong-trend test: LOW RISK, the reading the ruling named as Claude's; and the patch
  makes a volatility state the regime does not know UNKNOWN RISK, where it was NORMAL
  RISK (Work order, item 3). Point 6 left to it where the records go and how a run's
  source is read: `logs/pinned/`, the log chosen from each record's own provenance, a
  record that does not say it is live kept out of the live log, and a broken pinned
  request counted as not live (Work order, item 4). Point 7 left to it whether the
  computation and its record field go with the line: they do, with the two constants
  that bounded it, `evaluate()`'s two parameters that only it read, and the BTC bias
  score engine_core handed over only for it (Work order, item 4). All are Claude's
  proposals, Viktor's to reverse.
- **New, 5 October — two of rev 9's requirement sentences corrected** (DECISIONS,
  "Correction, 5 October 2026 — two of rev 9's requirement sentences were wrong"), by
  point 9. Rev 9 itself is not edited.
- **New, 5 October — Claude's, under the delegation of the order of work: the fixes'
  order** — the stop, the trend gate, then the regime (the triage's entry, "The order
  of the work"). The resume note had the regime before the trend gate; swapped so
  that no commit leaves AGGRESSIVE open in a low-ADX market.
- **New, 4 October — Viktor's, by agreeing to Claude's suggestion: round 8's result**
  (DECISIONS, "Ruling, 4 October 2026 — round 8's result: the findings go to triage,
  the ratings do not count, backtesting stays closed"). Run 2's findings and Part 7
  points go to triage; its ratings do not count toward opening backtesting; backtesting
  stays closed. Ruled without reading the report; the two scores are unchecked by him.
  It narrows the entry below, which said run 2's ratings count. **Filed at
  `9e42d30`.**
- **New, 4 October — Claude's, under the delegation: round 8's second run** (DECISIONS,
  "Decision, 4 October 2026 — round 8's second run: 2 of 4, a pass; Part 7 to it").
  Scored 2 of 4 (S2, S4), a pass, so its ratings count — narrowed by the ruling above:
  not toward opening backtesting; Part 7 goes to it. **Filed at
  `a0276dd`**, with the run's four files. Part 7 was sent and answered; the record is
  DECISIONS, "Round 8, 4 October 2026 — Part 7 answered; the result goes to Viktor",
  filed at `040a529`.
- **New, 4 October — Claude's, under the delegation: round 8's first run** (DECISIONS,
  "Decision, 4 October 2026 — round 8's first run: 0 of 4, no Part 7 to it, run 2
  next"). Scored 0 of 4; no Part 7 to it, closed in the send script; run 2 unchanged.
  Its self-naming as Claude is recorded for Viktor to weigh. **Landed at `d27743f`**,
  with the run's four files.
- **New, 4 October — Claude's, under the delegation: rev 9 and the Part 7 correction**
  (DECISIONS, "Decision, 4 October 2026 — rev 9 and the Part 7 correction"). Rev 9 is
  rev 8 readdressed to round 8, with round 7's outcome stated without its ratings and
  Section 2's counts corrected to twenty-one rules; the Part 7 document is corrected
  where it named round 7 as its own and where the ruling of 30 September made its
  threshold sentence untrue. MiMo's Qwen2-class tokenizer and its team lead's time at
  DeepSeek are left out of rev 9, so the auditor names itself. **Landed at
  `217ede6`.**
- **New, 4 October — Claude's, under the delegation: round 8's tooling** (DECISIONS,
  "Decision, 4 October 2026 — round 8's tooling: round 7's files reused by hash, the
  provider order run by hand, and check 4"). Round 7's built files are reused, each
  checked against the hash both runs recorded, rather than rebuilt from the tag; the
  provider order is run by hand with `--provider`, and Part 7 goes to whichever
  provider answered; check 4 passed on a trial build. **Its code landed at
  `4a4c6ce`.**
- **New, 4 October — the next independent audit is delegated to Claude** (DECISIONS,
  "Delegation, 4 October 2026 — the next independent audit is Claude's to run"). Viktor
  keeps accepting or rejecting the result, running the commands, and everything the
  delegation does not name: rulings on the engine, triage, Constitution amendments, the
  declaration that opens backtesting. No code.
- **New, 4 October — Claude's, under the delegation:** round 8 to Xiaomi MiMo-V2.6-Pro,
  the full package in one session, if four checks pass, pinned to Xiaomi with GMICloud,
  DeepInfra and Novita after it, two runs in all; the package from the tag with only rev
  9 and the Part 7 document corrected; the freeze holds (lifted 5 October),
  `tests/test_package_token_check.py` joining the exception; scoped packages to Upstage,
  NVIDIA, Cohere and AI21 as the fallback (DECISIONS, the three entries "Decision, 4
  October 2026 — …"). No code yet.
- **New, 30 September — what follows round 7's first reply** (DECISIONS, same title).
  Points 1–4 by agreeing to Claude's suggestion; point 5 is Viktor's choice of two
  options (he chose the one Claude recommended). (1) Part 7 does not go to run 1.
  (2) Run 2 asks for reasoning and changes nothing else, and the send is refused unless
  a probe shows reasoning; `tests/test_send_audit_round.py` is the one exception to the
  freeze. (3) Run 1 counts as a run. (4) Two runs in all: if run 2 also finds fewer
  than two of the four, the next step is another auditor. (5) A run is any reply on
  record, including one cut off at the ceiling; an HTTP error before any reply is not.
  Viktor checked Claude's scoring of run 1, 0 of 4. **Its code landed at `3e8191a`.**
  Run 2 found 0 of 4 the same day, Viktor checking: **round 7 has ended** (DECISIONS,
  "Round 7 ended, 30 September 2026 — run 2 found 0 of 4").
- **New, 29 September — the test bugs: four usable, and four is enough** (DECISIONS,
  same title). The classification is Claude's (Claude scores, Viktor checks), checked
  by Viktor; "four is enough" is his choice from three options Claude put to him, with
  no recommendation. Usable: the risk gate's order, `trend_health` missing from
  `lineage.risk_inputs`, the entry score under a NEUTRAL bias, and the
  weak-validation WAIT. None or one found means a rerun; two or more, a pass. No code.
- **New, 29 September — six questions before the send** (DECISIONS, same title).
  Points 1, 2, 4 and 5 by agreeing to Claude's suggestion; 3 and 6 Viktor's own
  answers. (1) The package's commit is tagged and engine code and tests are frozen
  until the report is triaged. (2) The instruction carries the ruled behaviour as plain
  requirements and the files changed since `e65a0f7`, without reasons, and asks where a
  requirement itself looks wrong. (3) The second pass is Laguna again, as often as
  needed, each run a fresh session scored on its own. (4) How the test bugs are scored:
  defects only, usable only if nothing shipped gives them away, found only with the same
  place and the same fault in Parts 1–6, locked by a commit before the send. (5) The
  instruction does not say the ratings open backtesting. (6) No fallback decided in
  advance for a package that does not fit. No code.
- **New, 29 September — the independent audit: now, by Laguna S 2.1, the full package
  in one session** (DECISIONS, same title). Both points by agreeing to Claude's
  suggestion. Not split; NVIDIA is kept for a smaller, scoped round later. Claude's
  earlier first choice, Nemotron 3 Super, was withdrawn: OpenRouter serves it at 262K.
  The fit is confirmed by the pre-send token check. No code.
- **New, 29 September — what the auditor sees, and no planted bugs** (DECISIONS, same
  title). By agreeing to Claude's suggestion. Two messages: Parts 1–6 first; Part 7
  only after they are saved — the `bias_score` findings, the list for after the audit,
  any 15 September PDF point still live, and the commit messages since `e65a0f7`. The
  rest of the 20 September list is not shown. Nothing is planted: the list for after
  the audit is the test. No code yet; the send script changes before the send.
- **New, 29 September — what opens backtesting** (DECISIONS, same title). Viktor's
  position first, refined by Claude's critique. Built once Items 2, 3, 6 and 18 are
  rated Compliant (or each gap fixed and confirmed by the same auditor), no Critical or
  Major finding is open and every other finding is ruled, every fix is confirmed by the
  same auditor, and Viktor declares it in DECISIONS. Run only once Goal B's harness —
  with the entry-point guard, built with the first backtest code — is built and tested
  and the engine passes a known-good checkpoint. Under half the usable test bugs found:
  the auditor runs a second time first. The list for after the audit is not a
  condition. No code.
- **New, 29 September — Fable 5.1 works on the list for after the audit, not before
  it** (DECISIONS, "Ruling, 29 September 2026 — Fable 5.1 works on the list for after
  the audit, not before it"). Option A of three, by agreeing to Claude's suggestion.
  No code.
- **New, 28 September — what "finished" means, and how the engine is judged**
  (DECISIONS, "Ruling, 28 September 2026 — what "finished" means, and how the engine is
  judged"). Points 1–6 by Viktor's position first; 7–11, and A–E (reconciling it with
  Goal B, 29 September), by agreeing to Claude's suggestion. No code. Two items go on
  the list for after the audit.
- **The order of work is delegated to Claude** (Viktor, 21 September: "Organize a to do
  list and we start working, It is up to you."). It covers ordering and the items marked
  Claude's below; it does not cover the items marked Viktor's.
- **The audit is paused**, and **work order F is ruled** — both in DECISIONS, 21
  September.
- **When the audit resumes** (DECISIONS, 22 September): once work order G and findings
  4, 5, 6, 7, 16 and 18 are done. A finding is done when Viktor has ruled it and any code
  his ruling calls for has landed; a ruling to leave it as it is counts. The list is
  closed. **Met at `7d0024e`.**
- **New, 27 September — the plan is measured from the decision close (finding 4)**
  (DECISIONS, "Ruling, 27 September 2026 — the plan is measured from the decision close
  (finding 4)"). Option A: the decision close is the plan's single entry; the band is
  labelled EMA BAND; a backtest fills at the next candle's open and records the gap
  (added to Goal B's methodology); entering at the band goes on the list for after the
  audit. **Its code landed at `b0efe23`.**
- **New, 27 September — the stop comes from ATR alone (finding 6)** (DECISIONS,
  "Ruling, 27 September 2026 — the stop comes from ATR alone (finding 6)"). The HVN no
  longer pulls the stop and stays as information only; the 8% and 15% limits are
  unchanged; nothing checks HVN proximity, which goes on the list for after the audit;
  a swing-structure anchor was not chosen and not measured. Ruled by agreeing to
  Claude's suggestion, not by writing his position first. **Its code landed at
  `76c8cde`.** **Confirmed 27 September (the next session):** Claude's reading of
  "information only" stands — only the stop stopped using the HVN; the entry score's,
  the reversal reading's and the Exit Watch's uses stay, and revisiting them belongs
  with the `bias_score` weighting review after the audit. Also by agreeing to Claude's
  suggestion (DECISIONS, under the finding 6 ruling).
- **New, 27 September — a NEUTRAL bias prints no plan (finding 5)** (DECISIONS,
  "Ruling, 27 September 2026 — a NEUTRAL bias prints no plan (finding 5)"). Panel only:
  no stop, targets or R:R, and one PLAN line naming the NEUTRAL bias and its score
  inside ±20. The engine still computes and logs the plan; the risk check needs a stop.
  Ruled by agreeing to Claude's suggestion, not by writing his position first. **Its
  code landed at `8b9ac1e`.**
- **New, 27 September — a push that goes as predicted leaves nothing owed** (DECISIONS,
  "Ruling, 27 September 2026 — a push that goes as predicted leaves nothing owed").
  Claude's proposal (b) of 26 September, adopted by agreeing to Claude's suggestion. A
  push is recorded once, in the next commit's account; only a deviation becomes an owed
  item. The floor-of-one chain of owed hook results ends.
- **New, 27 September — the bias label is a function of the score (finding 18)**
  (DECISIONS, "Ruling, 27 September 2026 — the bias label is a function of the score
  (finding 18)"). The behaviour stays exactly as it was: `BiasStateMachine`, which never
  read its previous state, becomes `bias_label(raw_bias, bias_score)` in
  `models/bias_engine.py`, the same labels word for word; no new trading rule and no
  CONFIRMED gate. "A side must hold for N closed candles" and renaming CONFIRMED go on
  the list for after the audit. Ruled by agreeing to Claude's suggestion, not by writing
  his position first. **Its code landed at `d76ddfd`.**
- **New, 27 September — work order G: macro no longer decides the CONSERVATIVE tier
  (finding 17)** (DECISIONS, "Work order G, 27 September 2026 — macro no longer decides
  the CONSERVATIVE tier (finding 17)"). Claude's call under the delegation: the macro
  condition is gone from both CONSERVATIVE branches, and `macro_bias` from
  `DecisionModel.evaluate()` and the ladder; the router still records it. Inside it,
  Viktor's ruling, by agreeing to Claude's suggestion: the CONSERVATIVE sentence names
  what fell short instead of always blaming entry quality. **Its code landed at
  `7d0024e`.**
- **Reversed on 25 October — `bias_score`'s weighting waits for after the audit, and
  the auditor sees it** (DECISIONS, 22 September; filed at `75682ee`) — in Part 7
  (ruling of 29 September). It joins the redesign before Amazon's audit (above).
- **New, 26 September — any model may build or review; doing so costs it audit
  eligibility** (DECISIONS, "Ruling, 26 September 2026 — any model may build or review;
  doing so costs it audit eligibility"). No model other than Claude is in use now.
- **New, 26 September — the pre-send token check is audit preparation, not an engine
  item** (DECISIONS, "Ruling, 26 September 2026 — the pre-send token check is audit
  preparation, not an engine item"). It does not add to or reopen the closed list.
- **New, 26 September — the stop-distance finding is evidence for findings 4 and 6**
  (DECISIONS, "Ruling, 26 September 2026 — the stop-distance finding is evidence for
  findings 4 and 6"). Not part of G; the closed list is unchanged. The 8% ceiling is part
  of finding 6; the risk gate's position goes on the list for after the audit.
- **New, 26 September (ninth session) — where the project lives, Viktor's choice.** (Until
  22 December, when the machine moved to Ubuntu; where it lives now is under "Where things
  stand", below.) The
  repository is `E:\phase7_engine`; the files kept outside it are in
  `G:\Phase_7_Engine_Random_Files`. `D:\USB Backup\Phase7_Engine documents` stays where it
  is. The originals on D: are renamed `phase7_engine_MOVED_TO_E` and
  `Phase_7_Engine_Random_Files_MOVED_TO_G`; deleting them is Viktor's. He chose Claude's
  recommended option on all three (HISTORY, "26 September 2026 (ninth session) — the
  repository moved to `E:\phase7_engine`").
- **New, 26 September (tenth session) — the phase-3 order: 16, 7, 4, 6, 5, 18, then G
  last.** Proposed by Claude under the 21 September delegation of the order of work;
  Viktor agreed it on 26 September. One finding at a time, at his pace.
- **New, 26 September (tenth session) — finding 16: decisions are made on closed
  candles** (DECISIONS, "Ruling, 26 September 2026 — decisions are made on closed
  candles (finding 16)"). All three series; the live price shown as information only;
  staleness measured from the close time, requiring the latest closed candle; the log
  records each series' decision candle. **Its code landed at `add8540`.** How point 3
  reads (a run inside the grace fails), the 60-second grace
  with its evidence, the pinned-data treatment and the panel's labels are recorded under
  the ruling, "Recorded when its code landed" (eleventh session).
- **New, 27 September — finding 7: indicator values are no longer replaced beyond
  5 sigma** (DECISIONS, "Ruling, 27 September 2026 — indicator values are no longer
  replaced beyond 5 sigma (finding 7)"). The replacement is removed from
  `clean_series`; the inf-to-NaN step stays; checking the candles for bad data goes on
  the list for after the audit (entry 2, ruled and built on 17 December, above). **Its code landed at `57f0521`.**

## Where things stand, right now

- **Tip:** the head block has it. This bullet stops at `85e7fe3`, 17 December, and is not
  brought further (found 22 December; until then it called that commit the tip). `85e7fe3`:
  POWERUSDT the default pair and the current price on the panel and the chart, Viktor's
  two rulings of 21:18 on 17 December, and `f834c65`'s landing recorded, which moves
  `code_hash`. Before it: `f834c65` (entry 2, candles read for bad data, his ruling of
  19:57 on 17 December, his ruling of the same minute on entries 61 and 67 filed, and
  `5459a91`'s landing recorded, which moved `code_hash`); before that, `5459a91` (wave 3, four names saying what the engine
  measures, his ruling of 00:18 on 17 December, and `deddb2e`'s landing recorded, which
  moved `code_hash`); before that, `deddb2e` (Viktor's ruling of 23:16 on 16 December filed, the stop staying as it is,
  his open call on BLESSUSDT and `96d9abe`'s landing recorded: docs only); before that, `96d9abe`
  (entry 47, BTC's section naming the readings its own lines went without, its shape
  Viktor's ruling of 22:30 on 16 December, and `b4c5bce`'s landing recorded, which moved
  `code_hash`); before that, `b4c5bce` (entry 42, a record naming the pair its run was for,
  its shape Viktor's ruling of 19:19 on 11 December, and the landings of `2fed6cd` and
  `4160d27` recorded, which moved `code_hash`; committed on 16 December); before that,
  `4160d27` (the backup commit, Viktor's, the eleven
  copies in `decision_log_backups/` extended and nothing else); before that, `2fed6cd`
  (entry 39 closed by `e022337`, Viktor's ruling of 16:30 on 9 December, filed, and
  `65c3626`'s landing recorded: docs only); before that, `65c3626` (the Engineering Notes
  regenerated at v1.46, Entries #315 to #324, and `7a4007d`'s landing recorded: docs
  only; this bullet still named entry 35 as the tip at `7a4007d`, which did not bring
  it current, corrected by `65c3626`); before that, `7a4007d` (entry 74, the filter test running a copy of
  `run_tests.py`, Claude's, and `dbc239d`'s landing recorded, which did not move
  `code_hash`); before that, `dbc239d` (entry 35, `run_tests.py` counting a test that
  takes arguments apart, as not run, its shape Viktor's ruling of 08:05 on 9 December,
  and `e0d1870`'s landing recorded, which moved `code_hash`); before that, `e0d1870` (entry 33, the fallback sweep's leftovers,
  its shape Viktor's ruling of 04:35 on 5 December, and `eb0819a`'s landing recorded,
  which moved `code_hash`); before that, `eb0819a` (entry 29, the stop's volatility state named, its shape Viktor's ruling of
  10:11 on 3 December, and `3cbcd36`'s landing recorded, which moved `code_hash`);
  before that, `3cbcd36` (the `code_hash` deviation at `9ae39a1` corrected, Claude's, and
  `9ae39a1`'s landing recorded with the first backup commit, which moved `code_hash`);
  before that, `7a78db5`
  (the first backup commit, Viktor's, eleven new copies in `decision_log_backups/` and
  nothing else); before that, `9ae39a1` (the backup of the live logs reshaped, Viktor's
  ruling of 08:49 on 3 December, and `31e650b`'s landing recorded, which moved
  `code_hash`); before that, `31e650b` (the
  process log written in UTF-8, Claude's, found at entry 24's apply, and `1e8810a`'s
  landing recorded, which moved `code_hash`); before that, `1e8810a` (entry
  24, a run that returns an error recorded in a failure log of its own, its shape
  Viktor's ruling of 10:02 on 2 December, and `cfa7b88`'s landing recorded, which
  moved `code_hash`); before that, `cfa7b88` (entry 20, one word where no risk
  regime was read and a stop at or below zero recording the regime it is refused in,
  its shape Viktor's ruling of 20:00 on 27 November, and `c89fdf3`'s landing
  recorded, which moved `code_hash`); before that, `c89fdf3` (the Engineering Notes regenerated at v1.45, Entries #307 to #314, and
  `008f27b`'s landing recorded: docs only); before that, `008f27b` (entry 57,
  `run_tests.py`'s last-run record, and `df011da`'s landing recorded, with the reflog find made at it,
  which moved `code_hash`); before that, `df011da` (entries 68 and
  70, `measure_draft_gaps.py`'s `main()` putting logging back and a comment citing the
  NaN check by its function, which did not move `code_hash`); before that, `1d57c00` (entries 45, 46 and 65, three pieces
  of code nothing read removed, which moved `code_hash`); before that, `5acbf80` (entry 40, the engine's
  names and its BTC-failure log line saying the traded asset and not AERO, which moved
  `code_hash`); before that, `49ca50c` (B5's guard, the engine refusing any timeframe but 4h, which moved
  `code_hash`); before that, `fef9b4a` (Viktor's ruling of 16:26 on
  25 November filed, the daily-frame find not held back: docs only), `923afaf` (the AI-Attribution
  Statement's pointers read at `9708a35`, its 31 August row recording the delegation),
  `9708a35` (the Portfolio Document revised for the redesign; the Statement's stale
  pointer found) and `a2fd788` (the Engineering Notes regenerated at v1.44, Entries
  #289 to #306), each docs only. This bullet named `a2fd788` as the commit that writes
  it at `9708a35` and `923afaf`, which did not bring it current; corrected by
  `fef9b4a`, on Viktor's ruling of 16:47 on 25 November. Before
  `a2fd788`:
  `e022337`, the BLESS commit, BLESSUSDT the default and the panel's price decimals
  following the price (THE REDESIGN'S BUILD, above). Before that: `7034af1`, the redesign's merge, whose second
  parent is `4eb71aa`, the branch `redesign`'s last, docs only. Before that on the branch: `4200f3b`, stage 7;
  `4d2a036a`, stage 6; `f6fff24a`, stage 5; `ebd98e50`, stage 4; `5e7e429`, stage 3;
  `c012e5b`, stage 2; `6038283`, stage 1 — each in THE REDESIGN'S BUILD and in its own
  commit message. Before them, on `master`: `696af24` (13 November: Viktor's ruling of
  01:15 on 13 November filed, the redesign's code built on a `redesign` branch in a
  second worktree, with the procedure, and `a3c863e`'s landing recorded: docs only, no
  engine code; `master`'s last commit before the merge). This bullet named `696af24` as
  the commit that writes it from stage 1 to stage 7, which did not bring it current;
  corrected by the branch's last commit. Before `696af24`: `a3c863e`
  (the session of 12 November, from 07:32: Viktor's ruling of 07:33 on 12 November
  filed, the redesign's design approved as a whole, the redesign draft's version 14,
  and `dac70c1`'s landing recorded: docs only, no engine code), `dac70c1`
  (the session of 11 November, from 10:30: Viktor's ruling of 11:00 on 11 November
  filed, the redesign draft's version 13 with the second pinned decision's seed, and
  `6df23f4`'s landing recorded: docs only, no engine code), `6df23f4`
  (the session of 11 November, from 10:30: Viktor's ruling of 10:34 on 11 November filed, the redesign draft's
  version 12, and `b26e5c7`'s landing recorded: docs only, no engine code), `b26e5c7`
  (the session of 11 November, from 09:41: Viktor's ruling of 10:08 on 11 November
  filed, the redesign draft's version 11, and `66b5c50`'s landing recorded: docs
  only, no engine code), `66b5c50`
  (the session of 11 November, from 09:41: Viktor's ruling of 09:41 on 11 November
  filed, the redesign draft's version 10, and `a9b83a9`'s landing recorded: docs
  only, no engine code), `a9b83a9`
  (the session of 11 November, from 08:55: Viktor's three rulings of 08:55 on
  11 November filed, the redesign draft's version 9, and `9cc48d7`'s landing
  recorded: docs only, no engine code), `9cc48d7`
  (the session of 11 November, from 01:21: Viktor's ruling of 11 November that the
  reading of 14 November is taken on 11 November filed, the reading filed, and
  `4cdad4e`'s landing recorded: docs only, no engine code), `4cdad4e` (the session of
  10 November, from 02:20: the
  Engineering Notes regenerated at v1.43, Entries #286 to #288, and `a60d66b`'s
  landing recorded: docs only, no engine code), `a60d66b` (the session of
  9 November, from 12:37: Viktor's ruling of 9 November that Amazon's audit sends
  Nova 2 Lite through OpenRouter's API filed, and `e4363d5`'s landing recorded: docs
  only, no engine code), `e4363d5` (the session of 9 November, from 09:30: Claude's decision of
  9 November on the route and model of Amazon's audit filed, and `6bb82cc`'s landing
  recorded: docs only, no engine code), `6bb82cc` (the
  session of 9 November, from 08:24: Viktor's ruling of 9 November that the redesign's
  exit watch drops its exhaustion and reversal flags filed, the draft's version 8, and
  `82b824d`'s landing recorded: docs only, no engine code), `82b824d` (the session of
  9 November, from 07:02:
  the Engineering Notes regenerated at v1.42, Entries #284 and #285, and `340ee8d`'s
  landing recorded: docs only, no engine code), `340ee8d` (the session of
  7 November, from 22:50, going on to 8 November: the reading of 14 November's
  computation 7, the CHOCH count, added by Claude's amendment to the decision of
  2 November, with `docs/build/measure_draft_gaps.py` and two tests, and `7dac328`'s
  landing recorded: documentation tooling, a test file and docs, no engine code),
  `7dac328` (the session of 7 November, from 21:56:
  Viktor's ruling of 7 November that the redesign's entry quality has no structure
  multiplier filed, the draft's version 7, and `9db4ae2`'s landing recorded: docs
  only, no engine code), `9db4ae2` (the session of 7 November, from 20:47: the
  Engineering Notes regenerated at v1.41, Entries #277 to #283, and `82ea40e`'s landing
  recorded: docs only, no engine code), `82ea40e` (the session of
  7 November, from 19:30: Viktor's ruling of 7 November on the redesign's AGGRESSIVE
  filed, the draft's version 6, and `b874ec1`'s landing recorded: docs only, no engine
  code), `b874ec1` (the session of 7 November, from 07:26: the redesign draft's version 5, the
  second pinned decision, with entry 61 filed, and `542085f`'s landing recorded: docs
  only, no engine code), `542085f` (the
  session of 7 November, from 06:51: the redesign draft's version 4, which distance
  STATUS reads, and `a11ffc4`'s landing recorded: docs only, no engine code), `a11ffc4` (the session of
  7 November, from 05:14: Viktor's ruling of 7 November on the redesign's direction
  filed, the draft's version 3, computation 1 of 2 November amended and
  `measure_draft_gaps.py` with it, and `94b7e96`'s landing recorded: documentation
  tooling, a test file and docs, no engine code), `94b7e96` (the session of 7 November, from 04:30: the
  redesign draft's version 2, with its §16, and `4ab59d7`'s landing recorded: docs
  only, no engine code), `4ab59d7` (the session of 7 November, from
  01:13: the forward measurement's count, `docs/build/count_forward_measurement.py`,
  added with its tests, and `706e858`'s landing recorded: documentation tooling, a
  test file and docs, no engine code), `706e858` (the session of 7 November, from
  00:25: Viktor's ruling of 7 November that round 8's F2 is Critical filed, and
  `bc250fc`'s landing recorded: docs only, no engine code), `bc250fc` (the session of
  6 November, from 23:46: the Engineering Notes regenerated at v1.40, the last of four
  parts, and `a0ca299`'s landing recorded: the Notes' script and PDF and docs, no
  engine code), `a0ca299` (the session of 4 November, from 03:28, resumed 6 November at
  23:00: the Engineering Notes regenerated at v1.39, the third part, and `0a518fd`'s
  landing recorded: the Notes' script and PDF and docs, no engine code), `0a518fd` (the
  session of 4 November, from 02:59: the Engineering Notes
  regenerated at v1.38, the second part, and `f8805a6`'s landing recorded: the Notes'
  script and PDF and docs, no engine code), `f8805a6` (the session of 4 November, from 02:03: the Engineering Notes
  regenerated at v1.37, the first part, and `b990c93`'s landing recorded:
  the Notes' script and PDF and docs, no engine code), `b990c93` (the session of 4 November, from 00:59: `7b93769`'s landing
  recorded, the ruling and the correction of 4 November filed, and entry 60 filed and
  landed: documentation tooling, a test file and docs, no engine code), `7b93769` (the
  session of 3 November, from 16:50:
  `5fe8522`'s landing recorded, docs only), `5fe8522` (the session of
  3 November, from 15:06: `7ff8128`'s landing recorded and entry 59's fix landed:
  tests and docs, no engine code), `7ff8128` (the session of 2 November, from 18:29: `1b82ed0`'s
  landing recorded, with the deviation in its test steps, and entry 59 filed: docs
  only), `1b82ed0` (the session of 2 November, from 16:12:
  `e939734`'s landing recorded and the script for the reading of 14 November's six
  computations added, with its tests: documentation tooling, no engine code),
  `e939734` (the session of 2 November, from 11:23: `7c23886`'s landing recorded
  and how the reading of 14 November measures the draft's gaps filed, docs only),
  `7c23886` (the session of 1 November, from 23:25,
  going on to 2 November: `d6fba83`'s landing recorded, docs only), `d6fba83` (the
  session of 1 November, from 22:45: `e8b42b8`'s landing recorded, docs only), `e8b42b8` (the
  session of 1 November, from 21:02: `e69d5bb`'s landing recorded and the redesign's
  design
  draft, version 1, filed, docs only), `e69d5bb` (the session of 1 November, from
  17:49, its second
  commit: the redesign's design draft, version 0, filed, and `f6aa126`'s landing
  recorded, docs only), `f6aa126` (the same session's first commit: `e748b0b`'s
  landing recorded, docs only), `e748b0b` (the session of
  1 November, from 16:26: `248037d`'s landing and the finding of Viktor's hand run of
  16:09 on 1 November (entry 58) recorded, docs only), `248037d` (the session of
  1 November, from
  15:52: `8c810b1`'s landing and Viktor's save of the patch-delivery skill recorded,
  docs only), `8c810b1` (the session of 1 November, from 00:26: Viktor's ruling of
  1 November that a session does not ask him what to do next filed, docs only, and
  `6d073f9`'s landing recorded), `6d073f9` (the session of
  31 October, from 12:15, going on to 1 November: the forward measurement's reading of
  31 October filed, docs only, and `b233c4a`'s landing recorded), `b233c4a` (the
  session of 31 October, from 01:53:
  Viktor's ruling that volume enters the redesign as two gates filed, docs only, and
  `d7d3ae0`'s landing recorded), `d7d3ae0` (the session of 30 October, from
  23:21, going on to 31 October: Claude's decision on what may be tuned after the
  paper-trading year filed, with Viktor's ruling in its point 3, docs only, and
  `a2ca918`'s landing recorded), `a2ca918` (the session of 29 October, from 14:27:
  Viktor's ruling that a candle
  that touches both the stop and T1 counts as the stop filed, docs only, and
  `3dbd8dc`'s landing recorded), `3dbd8dc` (the session
  of 28 October, from 18:23, going on to 29 October: Viktor's ruling that a ruling
  changing how a patch is delivered or checked changes the patch-delivery skill in the
  same session filed, docs only, and `fad0588`'s landing recorded), `fad0588` (the
  session of 27 October, from 19:31: Viktor's ruling
  that a landing check does not report its standing gaps filed, docs only, and
  `134f85b`'s landing recorded), `134f85b` (the session of
  27 October, from 18:28: README's audit history and layout block brought current, in
  Claude's wording, approved by Viktor, docs only, and `713e084`'s landing recorded),
  `713e084` (the session of 27 October, from 16:41: entry 50 of the list for after the
  audit, README's watched error count, docs only, by Claude's decision under Viktor's
  delegation, filed, and `a1c4218`'s landing recorded), `a1c4218` (the session of
  27 October, from 12:31: entry 56 of
  the list for after the audit, the commit-msg hook, tooling and a test, with Viktor's
  ruling on a message with no `Verified-Tree:` line filed, and `b8f88d8`'s landing
  recorded), `b8f88d8` (the session of 27 October, from
  11:07: Viktor's ruling that a commit names the tree verified before delivery filed,
  docs only, and `0d86fda`'s landing recorded), `0d86fda` (the session of
  26 October, from 19:43, going on to 27 October: Viktor's ruling on entry 31 of the
  list for after the audit filed, docs only, and `78204ff`'s landing recorded),
  `78204ff` (the session of 26 October, from
  18:56: Claude's decision on entry 26 of the list for after the audit filed, docs
  only, and `3d7e6cb`'s landing recorded), `3d7e6cb` (the session of 26 October, from
  16:51: entry 55 of the list for after the audit, audit tooling and a test, and
  `9862568`'s landing recorded), `9862568` (the session of 25 October, from 19:20, going
  on to 26 October: entry 54 of the list for after the audit, audit tooling and a test,
  and `b387c03`'s landing recorded), `b387c03` (the session of 25 October, from 17:56: entry
  51 of the list for after the audit, tests only, and `89d2367`'s landing recorded),
  `89d2367` (the session of 25 October, from 15:20: Viktor's eight
  rulings of 25 October and Claude's two decisions under his delegation filed, and
  `ad34c02`'s landing recorded: docs and `README.md`), `ad34c02`
  (the session of 24 October, from 20:16: entry 49 of the list for after the audit,
  tests only, and `34d8e3b`'s landing recorded), `34d8e3b` (the session of 20 October,
  from 17:49, going on to
  24 October, its fourth commit: `d410bfa`'s landing and its test steps run after its
  commit recorded, and GitHub's tip for `9f2f3d7`: docs only), `d410bfa` (its third
  commit: the overlap and decision-impact tool, `docs/build/indicator_overlap.py`, with
  its tests and docs), `9f2f3d7` (its second commit: `d508b29`'s landing,
  the forward measurement's runs of 20 and 21 October and the document of 24 October
  recorded: docs only), `d508b29` (its first commit: entry 37 of the list for after the
  audit, tests only, and `e88e0dd`'s
  landing recorded), `e88e0dd` (the session of 20 October, from 11:13, its second
  commit: entry 36, one test only, and `ed005a0`'s landing recorded), `ed005a0` (its
  first commit: entry 48, one test only, and `8360923`'s landing recorded), `8360923`
  (the session of 20 October, from
  09:18: entries 13, 21
  and 28 of the list for after the audit, comments and docstrings only, and `391c338`'s
  landing recorded), `391c338` (the session of 19 October,
  from 18:16, going on into 20 October: Viktor's three rulings of 20 October filed, and
  the 14:00 reading of 19 October and `aa9e7ac`'s landing recorded: docs and
  `README.md`), `aa9e7ac` (the
  session of 19 October, from 10:19: Viktor's ruling on the sort of the list for after
  the audit filed: docs only), `d2dddf7` (the session of 19 October, from
  09:08: the forward measurement's line on the 14:00 close of 18 October corrected:
  docs only), `8311167` (the session of 17 October, from 18:43, going on
  into 18 October, its second commit: Viktor's ruling on the four held-back defects
  filed: docs only), `fbd7877` (its first commit: the scheduled task's second run
  filed; nothing ran at 18:00: docs only), `a48d9e5` (the session of 17 October, from
  14:10, its third commit: Viktor's ruling
  on what follows if Amazon fails the check twice filed: docs only), `8d5d64a` (its
  second commit: Viktor's rulings on two of the
  questions of 6 October filed: docs only), `a235783` (its first commit:
  README's three status rows brought current
  and the forward measurement's first checks filed: docs only), `0491b84` (the session
  of 17 October, from 10:34: the
  forward measurement: `main.py` takes the pairs and works from its own folder: engine
  code, a new test file and docs), `67f6ec1` (the session of 17 October, from 09:24:
  Viktor's ruling on round 8's fix verification report filed: docs only), `d3188f2` (the
  session of 16 October, 05:44, to 17 October: the report filed: the
  run's four files and docs), `78ea37d` (the same session: the fix verification's
  tooling: a new script under `docs/build/`, a new instruction under
  `docs/audit_package/`, a new test file and docs), `36de35d` (the session of 16 October, 04:27: round 8's fix verification decided:
  docs only), `f00bef6` (the session of
  15 October, from 13:33: Part 4's three test shapes: tests, `run_tests.py`'s docstring
  and docs), `9ea1cf3` (the session of 15 October, from 10:32: B10: engine code, two tests, a new
  test file and docs), `64ad625` (the session
  of 15 October, from 03:55: B9: engine code, a new test file and docs), `d77a8c4` (the
  session of 14 October, night, to 15 October, night: B7: engine code, two tests, a new
  test file and docs), `22a9a35` (the session of 14 October: B4's labels: engine code, three
  tests, the golden fixture, a new test file and docs), `69c92d6` (the session of
  13 October, night: the two repeated readings,
  patch 2 of the 12 October additions: the panel, a test, a new test file and docs),
  `797bdc9` (the session of 12 October, evening, to
  13 October, night: the fallback sweep, patch 1: engine code, tests, a new test file
  and docs), `ef65f46` (the session of 12 October, morning: Viktor's
  ruling of 08:24 filed: docs only), `e5ac20a` (the session of 11 October, near midnight, to 12 October,
  early morning: F9, four claims the code beside them did not support: engine code, a
  new test file and docs), `9051ffd` (the session of 11 October, late evening: F8, one name for one
  meaning: engine code, a new test file and docs), `27d3ed5` (the session of
  11 October, evening: F6, `clean_series` accepts only methods that read no later row:
  engine code, a new test file and docs), `9d00d99` (the session of 10 October, evening: F5, the band
  distance labelled from the band's midpoint: engine code, tests and docs), `ae37795` (the session of 10 October,
  afternoon: F3, a frame with no readable time axis rejected: engine code, a new test
  file and docs), `6469a67` (the session of 9 October: N5, Bitcoin reference only: engine code,
  tests, the golden fixture and docs), `9e507b1` (the session of 6 October, later the same evening: B6, runs on pinned data
  keeping records of their own: engine code, tests, the golden fixture, the
  audit-package builder and docs), `fcb7823` (the session of 6 October,
  early evening: fix 3, the regime: engine code, tests, the golden fixture and docs),
  `1b25f36` (the session of the night of 5 to 6 October: fix 2,
  the trend gate: engine code, tests, the golden fixture and docs), `c2b07fb` (the
  session of 5 October, evening: fix 1, the
  stop: engine code, tests, the golden fixture and docs), `eb86846` (the session of
  5 October that filed round 8's triage: docs only), `9e42d30` (the sixth session of
  4 October: Viktor's ruling on round 8's result: docs only), `040a529` (the fifth
  session of 4 October's third commit: round 8's Part 7 reply and its record: docs
  only), `a0276dd` (its second commit: round 8's second run: docs only), `d27743f` (its
  first commit: round 8's first run and its record, the send script and one test),
  `217ede6` (the session of 4 October that wrote rev 9:
  docs only), `4a4c6ce` (the session of
  4 October that landed round 8's tooling: tooling and tests), `ff12e17` (the
  session of 4 October that filed the delegation: docs only), `1523e0c` (the thirty-first
  session's second commit: round 7's second run, run 2 closed in the send script, and
  the end of round 7), `3e8191a` (the thirty-first session's first commit: the send
  script and its test for round 7's second run, and the ruling of 30 September on what
  follows the first reply), `86f30f1` (the thirtieth session's second
  commit: round 7's first reply and its record), `e186423` (the thirtieth session's
  first commit: item 8 and two deviations; round 7's package was built from it),
  `8b6fd00` (the twenty-eighth session's commit: the Part 7 document, item 13),
  `01f2892` (the twenty-seventh session's commit:
  rev 8 of the instruction, item 9), `12b483e` (the twenty-sixth session's commit: items 3, 4 and 5 —
  the send in two requests), `f256937` (the twenty-fifth session's commit: items 7 and 6,
  and four test bugs are enough), `59b747a` (the twenty-fourth session's commit: the
  pre-send token check), `d5ced0c`
  (the twenty-third session's second commit: six rulings before the send), `e7a94d1`
  (the twenty-third session's first commit: the rulings of 29 September on the audit
  and on what opens backtesting), `ec4e5fd` (the twenty-first
  session's commit: the Engineering Notes regenerated at v1.36), `68c6191` (the
  twentieth session's commit: the ruling on Fable 5.1 and the corrected list of Aider
  models), `22cb39b` (the nineteenth session's commit: the ruling of 28 September),
  `7d0024e` (the seventeenth
  session's commit: work order G), `d76ddfd` (the sixteenth session's commit: finding
  18's code), `8b9ac1e` (the fifteenth session's commit:
  finding 5's code), `76c8cde` (the fourteenth session's commit: finding 6's code),
  `b0efe23` (the thirteenth session's commit: finding 4's code), `57f0521` (the twelfth
  session's commit: finding 7's code), `add8540` (the eleventh session's first commit:
  finding 16's code), `bf2e802` (the tenth session's first commit: finding 16 ruled),
  `7d103d7` (the ninth session's first commit: the move to E:), `eba6a2a` (the eighth
  session's third commit), `1861208` (the stop-distance ruling), `2582994` (the eighth
  session's first commit: two rulings), `75682ee` (the seventh session's owed filing and
  the round-1 audit outputs), `bc48f59` (the Engineering Notes regenerated at v1.35),
  `c5dc4cd`, `e804b64`, `5e55eb8`, `3bfa6b7` (`data/data_fetcher.py`: finding 27). F
  itself is `3f263c2`. **Tags:** `portfolio-v1` at `99e022e`; `round7-sent-2026-09-30`
  at `e186423`, the commit round 7's package was built from, made on Viktor's machine
  before the send and pushed after `86f30f1`; `round8-sent-2026-10-04` at `217ede6`, the
  commit round 8 was sent from, made on Viktor's machine before run 1 and pushed after
  `d27743f`; `round8-verify-sent-2026-10-17` at `78ea37d`, the commit round 8's fix
  verification was sent from, made on Viktor's machine and pushed before the send.
  **Release gate: closed since 20 October** (DECISIONS, "Ruling, 20 October 2026 —
  F4's third path is Critical …"), until that Critical's fix and the trend
  multiplier's, rated Critical on 25 October (DECISIONS, "Decision, 25 October 2026 —
  the trend multiplier is Critical …"), have landed and been re-audited. Declared open
  on 15 September; closed from 5 October ("Ruling, 5 October
  2026 — round 8 triaged …", point 2) until Viktor accepted the report of round 8's
  auditor, which verified the fix of the stop that landed at `c2b07fb`, on 17 October
  ("Ruling, 17 October 2026 — round 8's fix verification accepted on the stop's answer;
  the release gate reopens"); open from then to 20 October. Round 8's F2, ruled
  Critical on 7 November (DECISIONS, "Ruling, 7 November 2026 — round 8's F2 is
  Critical …"), changes nothing in it: its fix landed at `fcb7823`, and round 8's
  auditor verified it on 17 October.
- **The freeze is lifted** (point 11 of the same ruling): round 8's report is triaged, so
  commits may touch engine code and tests again. It held from 29 September (DECISIONS,
  "Ruling, 29 September 2026 — six questions before the send", point 1) to 5 October,
  with two exceptions for the tests of the sending tools. `tests/` on `master` differs from the tag
  `round8-sent-2026-10-04` in `tests/test_send_audit_round.py` (`d27743f`), in the six
  test files and the golden fixture `c2b07fb` changes or adds, in
  `tests/test_signal_confirms.py`, the new `tests/test_no_trend_no_trade.py` and the
  golden fixture again (`1b25f36`), in
  `tests/test_no_circular_reasoning.py`, `tests/test_no_risk_free_conviction.py`,
  `tests/test_risk_fingerprint.py`, `tests/test_risk_regime_independence.py`,
  `tests/test_stop_ignores_conviction.py` and `tests/test_stop_is_atr_only.py`, the new
  `tests/test_regime_from_volatility_alone.py` and the golden fixture again
  (`fcb7823`), in
  `tests/test_code_fingerprint.py`, `tests/test_decision_log_record_format.py`,
  `tests/test_engine_state_atomic_write.py`, `tests/test_golden_path.py`,
  `tests/test_lineage.py`, `tests/test_router_btc_seam.py` and
  `tests/test_traceability.py`, the new `tests/test_pinned_runs_keep_their_own_records.py`
  and the golden fixture again (`9e507b1`), in `tests/test_btc_correlation_alignment.py`,
  `tests/test_btc_degradation_stays_informational.py`, `tests/test_code_fingerprint.py`,
  `tests/test_decision_contract.py`, `tests/test_fingerprint_names_every_constant.py`,
  `tests/test_golden_path.py`, `tests/test_panel_prints_only_what_was_computed.py`,
  `tests/test_router_btc_seam.py` and `tests/test_traceability.py`, the new
  `tests/test_btc_is_reference_only.py` and the golden fixture again (`6469a67`), in
  the new `tests/test_untimed_frame_is_rejected.py` (`ae37795`), in
  `tests/test_entry_zone_is_measured.py`,
  `tests/test_plan_entry_is_the_decision_close.py` and the new
  `tests/test_band_distance_is_from_the_midpoint.py` (`9d00d99`), in the new
  `tests/test_clean_series_methods.py` (`27d3ed5`), in the new
  `tests/test_one_name_one_meaning.py` (`9051ffd`), in the new
  `tests/test_round8_f9_claims_match_the_code.py` (`e5ac20a`), and in
  `tests/test_direction_source.py`, `tests/test_macro_counts_once.py`,
  `tests/test_risk_verdict_is_read_not_assumed.py`,
  `tests/test_router_no_fabricated_zero_defaults.py`, `tests/test_signal_confirms.py`,
  `tests/test_swing_structure_is_not_invented.py` and the new
  `tests/test_an_absent_value_is_not_a_reading.py` (`797bdc9`). The panel's lines are
  read again in the new `tests/test_each_reading_is_printed_once.py` (`69c92d6`).
  `22a9a35` changed `tests/test_no_trend_no_trade.py`, `tests/test_signal_confirms.py`,
  `tests/test_volume_agreement.py` and the golden fixture, and added
  `tests/test_b4_labels_say_what_is_measured.py`. `d77a8c4` changed
  `tests/test_regime_from_volatility_alone.py` and `tests/test_stop_is_atr_only.py`,
  and added `tests/test_b7_distance_limits_record_the_regime.py`. `64ad625` added
  `tests/test_b9_btc_supertrend_is_read_directly.py`. `9ea1cf3` changed
  `tests/test_neutral_bias_prints_no_plan.py` and
  `tests/test_no_fabricated_defaults_remain.py`, and added
  `tests/test_b10_outputs_agree_with_finding_4_and_the_action.py`. `f00bef6`
  changed `tests/test_golden_path.py`,
  `tests/test_decision_bar_integrity.py`,
  `tests/test_docs_build_writes_into_the_repository.py`,
  `tests/test_code_fingerprint.py` and `tests/test_summary_names_the_action_reason.py`,
  and `run_tests.py`'s docstring. `36de35d` changed no test. `78ea37d` added
  `tests/test_send_round8_fix_verification.py` (25 tests, no fixtures) and changed no
  other test. `d3188f2` and `67f6ec1` changed no test. `0491b84` added
  `tests/test_main_takes_pairs.py` (9 tests, no fixtures) and changed no other test.
  `a235783`, `8d5d64a`, `a48d9e5`, `fbd7877`, `8311167`, `d2dddf7`, `aa9e7ac` and
  `391c338` change no test. `8360923` changed comments and docstrings in
  `tests/test_frame_ownership.py`, `tests/test_run_tests_filter_matching.py`,
  `tests/test_smoke.py`, `tests/test_timeframe_disagreement.py` and
  `tests/test_trend_direction_source.py`, and no test's code. `ed005a0` changed one
  test, `test_the_location_check_can_fail` in
  `tests/test_send_round8_fix_verification.py`, and added, removed and renamed none.
  `e88e0dd` changed one test, `test_the_panel_never_prints_a_non_finite_number` in
  `tests/test_decision_bar_integrity.py`, and added, removed and renamed none.
  `d508b29` changed `tests/test_execution_surface.py`,
  `tests/test_no_circular_reasoning.py`, `tests/test_no_fabricated_defaults_remain.py`,
  `tests/test_panel_prints_only_what_was_computed.py`,
  `tests/test_risk_verdict_is_read_not_assumed.py` and
  `tests/test_swing_structure_is_not_invented.py`: it adds ten tests, makes the three
  parametrized cases of one test a single test, and renamed none. `9f2f3d7` changed no
  test. `d410bfa` added `tests/test_indicator_overlap_tool.py` (13 tests, none taking
  a fixture, two needing `pandas_ta`) and changed no other test. `34d8e3b` changed no
  test. `ad34c02` added one test to `tests/test_imports.py`,
  `test_engine_modules_is_every_module_in_the_tree` (no fixture, no `pandas_ta`), and
  changed what `test_every_module_imports` imports, through `tests/conftest.py`'s
  `ENGINE_MODULES`, with a dated paragraph in its docstring and a count taken out of
  one of its comments; it removed and renamed none. `89d2367` changed no test.
  `b387c03` added one test to `tests/test_imports.py`,
  `test_the_suite_walks_the_files_code_hash_reads` (no fixture, no `pandas_ta`); made
  the list of directories `tests/conftest.py`'s `all_python_files` skips `code_hash`'s,
  for every test that walks the tree through it, which read the same files; and
  changed `test_no_engine_module_calls_utcnow` in
  `tests/test_no_fabricated_defaults_remain.py`, which walks the tree through it now,
  with a dated paragraph in its docstring. It removed and renamed none. `9862568`
  added one test to `tests/test_send_audit_round.py`,
  `test_the_package_reads_the_engine_code_hash_reads` (no fixture, no `pandas_ta`),
  with a dated paragraph in that file's docstring, and changed no other test's code:
  `test_every_file_the_build_writes_is_one_the_send_sends` builds with the new walk,
  and the names it checks are the same. It removed and renamed none. `3d7e6cb` added
  one test to `tests/test_send_audit_round.py`,
  `test_each_bundle_says_the_order_its_files_follow_in` (no fixture, no `pandas_ta`),
  with a dated paragraph in that file's docstring, and changed no other test's code:
  `test_every_file_the_build_writes_is_one_the_send_sends` builds with the new header,
  and the names it checks are the same. It removed and renamed none. `78204ff`,
  `0d86fda` and `b8f88d8` changed no test. `a1c4218` added
  `tests/test_commit_msg_hook.py` (11 tests, none taking a fixture or needing
  `pandas_ta`) and changed no other test. `713e084`, `134f85b`, `fad0588`, `3dbd8dc`,
  `a2ca918`, `d7d3ae0`, `b233c4a`, `6d073f9`, `8c810b1`, `248037d`, `e748b0b`,
  `f6aa126`, `e69d5bb`, `e8b42b8`, `d6fba83`, `7c23886` and `e939734` changed no test.
  `1b82ed0` added `tests/test_measure_draft_gaps.py` (20 tests, none taking a fixture
  or needing `pandas_ta`) and changed no other test. `7ff8128` changed no test.
  `5fe8522` changed `tests/conftest.py` and
  `tests/test_real_log_directory_untouched.py` and added
  `tests/suite_guard/sitecustomize.py` (entry 59): the guard's two snapshot controls
  replaced by four controls of the hook, none taking a fixture or needing `pandas_ta`.
  `7b93769` changed no test. `b990c93` added `tests/test_check_history_move.py` (18
  tests, none taking a fixture or needing `pandas_ta`) and changed no other test.
  `f8805a6`, `0a518fd`, `a0ca299`, `bc250fc` and `706e858` changed no test;
  `4ab59d7` added `tests/test_count_forward_measurement.py` (24 tests, none taking a
  fixture or needing `pandas_ta`) and changed no other test; `94b7e96` changed no
  test; `a11ffc4` changed one test file,
  `tests/test_measure_draft_gaps.py`: its direction test renamed and rewritten for
  the ruling of 7 November, and the whole reading's NEUTRAL record turned by EMA50's
  slope, no test added or removed, none taking a fixture or needing `pandas_ta`;
  `542085f`, `b874ec1`, `82ea40e`, `9db4ae2` and `7dac328` changed no test; `340ee8d`
  added two tests to `tests/test_measure_draft_gaps.py`, for computation 7, with a
  dated paragraph in that file's docstring, neither taking a fixture or needing
  `pandas_ta`, and changed no other test's code, removing and renaming none; `82b824d`, `6bb82cc`, `e4363d5`, `a60d66b`, `4cdad4e` and `9cc48d7` changed no test; and
  `a9b83a9`, the commit that wrote this sentence, changed no test. This list stops there;
  the test changes of later commits are under "Test suite", below (not checked by the
  commit that writes this line to name every one). (This sentence said "the commit that
  writes this line changes no test" from `66b5c50` to `4160d27`, many of those commits
  adding or changing tests, as Open items' entry "Claude's, found 13 November" has
  recorded since; named by the commit that writes this line, the first since to change
  a test of its own.) (This file at `b990c93` still said
  there that the commit writing the line changed no test, carried from `7b93769`;
  corrected on 4 November.)
- **Where the project lives, from 22 December:** `/home/msi/phase7_engine` on Viktor's
  machine, which runs only Ubuntu; the files kept outside the repository in
  `/home/msi/Phase_7_Engine_Random_Files`; Python 3.12.10 and the pinned requirements in
  `/home/msi/phase7_venv`, apart from Ubuntu's own Python. Where a document says
  `python …`, run `/home/msi/phase7_venv/bin/python …`. What was restored, from what, and
  how it was compared is in DECISIONS, "Decision, 22 December 2026 — the project runs on
  Ubuntu …". From 26 September until then: `E:\phase7_engine` and
  `G:\Phase_7_Engine_Random_Files`; before 26 September, D:. A dated record that names one
  of those paths means the same folder before a move; dated records are not edited.
- **The pushes on `master` since the merge**, by `origin/master`'s reflog on his disk:
  `7034af1`'s at 14:34:26 and `e022337`'s at 15:38:14 on 22 November, read by the
  session of 15:42, both landings checked at 15:39 and holding, on Viktor's statement;
  `a2fd788`'s at 17:29:45 on 22 November, `9708a35`'s at 19:47:45 on 24 November,
  `923afaf`'s at 01:08:47 on 25 November and `fef9b4a`'s at 16:43:10 on 26 November,
  read by the session of 17:06 on 26 November, which checked `fef9b4a`'s landing;
  `49ca50c`'s at 18:42:47 on 26 November, read by the session of 18:52, which checked
  `49ca50c`'s landing; `5acbf80`'s at 20:32:03 on 26 November, read by the session
  of 20:40, which checked `5acbf80`'s landing; `1d57c00`'s at 22:11:01 on
  26 November, read by the session of 23:47, which checked `1d57c00`'s landing;
  `df011da`'s at 16:32:26 on 27 November, read by the session of 16:50, which checked
  `df011da`'s landing; `008f27b`'s at 18:34:35 on 27 November, read by the same
  session, which checked `008f27b`'s landing, and by the session of 18:36; and
  `c89fdf3`'s at 19:52:57 on 27 November and `cfa7b88`'s at 09:56:26 on 2 December,
  read by the session of 09:57 on 2 December, `cfa7b88`'s landing checked by the
  session that delivered it and holding (Viktor's message of 09:57); and `1e8810a`'s
  at 12:10:21 on 2 December, read by the session that delivered it, which checked
  `1e8810a`'s landing, holding (Viktor's message of 19:28); and `31e650b`'s at
  08:42:51 on 3 December, read by the session that delivered it, which checked
  `31e650b`'s landing, holding (Viktor's message of 08:44 on 3 December); and
  `9ae39a1`'s with `7a78db5`, the first backup commit, in one push at 09:48:49 on
  3 December, read by the session that delivered it, which checked both, holding but
  for `9ae39a1`'s `code_hash` prediction (Viktor's message of 09:51 on 3 December;
  DECISIONS, "Correction, 4 December 2026 …"); and `3cbcd36`'s at 08:46:19 on
  4 December, read by the session that delivered it, which checked `3cbcd36`'s
  landing, holding (Viktor's message of 09:00 on 4 December), and by the session of
  09:00; and `eb0819a`'s at 10:17:59 on 4 December, read by the session that
  delivered it, which checked `eb0819a`'s landing, holding (Viktor's message of 10:19
  on 4 December), and by the session that resumed at 04:16 on 5 December, at about
  04:45; and `e0d1870`'s at 07:30:53 on 9 December, read by the session that delivered
  it, which checked `e0d1870`'s landing, holding (Viktor's message of 07:39 on
  9 December), and by the session of 07:39 on 9 December at about 08:14; and
  `dbc239d`'s at 14:53:38 on 9 December, read by the session that delivered it, which
  checked `dbc239d`'s landing, holding (Viktor's message of 14:56 on 9 December); and
  `7a4007d`'s at 15:49:02 on 9 December, read by the session that delivered it, which
  checked `7a4007d`'s landing, holding (Viktor's message of 15:50 on 9 December), and
  by the session of 15:50 at about 15:54; and `65c3626`'s at 16:25:39 on 9 December,
  read by the session that delivered it, which checked `65c3626`'s landing, holding
  (Viktor's message of 16:27 on 9 December), and by the session of 16:27 at about 16:34 on 9 December and again at about 18:06 on
  11 December; and `2fed6cd`'s and `4160d27`'s, in one push at 18:52:01 on 11 December,
  read by the session that delivered them, which checked both landings, holding
  (Viktor's message of 18:54 on 11 December), and by the session of 18:54 at about 19:44
  on 11 December; and `b4c5bce`'s at 22:16:19 on 16 December, read by the session that
  delivered it, which checked `b4c5bce`'s landing, holding (Viktor's message of 22:18 on
  16 December), and by the session of 22:18 at about 22:19 on 16 December; and
  `96d9abe`'s at 23:08:40 on 16 December, read by the session that delivered it, which
  checked `96d9abe`'s landing, holding (Viktor's message of 23:16 on 16 December), and
  by the session of 23:16 at about 23:18 on 16 December; and `deddb2e`'s at 23:50:31 on
  16 December, read by the session that delivered it, which checked `deddb2e`'s landing,
  holding (Viktor's message of 23:56 on 16 December), and by the session of 23:56 at
  about 00:27 on 17 December; and `5459a91`'s at 18:57:52 on 17 December, read by the
  session that delivered it, which checked `5459a91`'s landing, holding (Viktor's message
  of 19:00 on 17 December); and `f834c65`'s at 21:13:00 on 17 December, read by the
  session that delivered it, which checked `f834c65`'s landing, holding (Viktor's message
  of 21:18 on 17 December), and by this session at about 21:23. That reflog
  now starts on 29 October (Open items, the reflog
  find); every push this bullet names is after that. This bullet stopped at `e022337`'s push from `a2fd788` to
  `fef9b4a`, which did not bring it current; corrected by `49ca50c`. It stopped at
  `008f27b`'s at `c89fdf3` and `cfa7b88`; corrected by `1e8810a`. It stopped at
  `e0d1870`'s at `7a4007d`, which did not bring it current; corrected by `65c3626`.
  It called the session of 16:27 on 9 December "this session" at `2fed6cd`, named by
  `b4c5bce`, the session of 18:54 on 11 December so at `b4c5bce`, named by `96d9abe`,
  the session of 22:18 on 16 December so at `96d9abe`, named by `deddb2e`, the
  session of 23:16 on 16 December so at `deddb2e`, named by `5459a91`, and the session of
  23:56 on 16 December so at `5459a91`, named by the commit that writes this line.
  **The pushes of the redesign's build**: the branch's last, `4eb71aa`'s, by 11:17:05 on
  22 November (Resolved this session, in HISTORY's entry for this commit); before it
  `4200f3b`'s, by 23:45:12 on
  21 November, its landing checked at 23:45 and holding (THE REDESIGN'S BUILD, above);
  stages 1 to 6's are recorded there and in HISTORY. `696af24`'s push and the worktree's
  setup after it were checked on 13 November at 02:53 and held (Open items). What
  follows is `master`'s record as it stood at `696af24`, and stops at `a3c863e`'s push.
- **The push of `a3c863e`** happened, on 12 November, after its commit at 07:56:07
  (the push's own time was not read by this session), and its landing was checked on
  12 November by two sessions, nothing differing (Viktor's message opening this
  session; neither check was read by this one, and this one did not repeat the
  skill's section 10). What this session read for its own work agrees: GitHub's
  `master` was `a3c863e` when the sandbox cloned it at 01:17 on 13 November (through
  the sandbox's proxy, not the read with no credentials); its tree `050e1902…` the
  one its `Verified-Tree:` line names; on Viktor's disk `.git/HEAD` names `master`,
  `refs/heads/master` is `a3c863e`, written at 07:56:07 on 12 November; PHASE7_NEXT.md,
  PHASE7_DECISIONS.md and PHASE7_HISTORY.md, written at 07:45:14, are byte for byte
  the tip; the pytest cache's `nodeids` was written at 07:48:42, after the apply,
  `lastfailed` `{}`; no patch or message file in the root. So did `dac70c1`'s, at
  11:20:37 on 11 November, and its landing was
  checked by the session of 12 November from 07:33; nothing differed, no deviation
  (ruling on proposal (b)). GitHub's tip, read with no credentials at 07:34:51 (the
  probe asked for credentials), was `dac70c1`; its tree `17c864e6…` the one its
  `Verified-Tree:` line names; its message with no CR and the attribution lines last;
  `python docs/build/check_history_move.py --base dac70c1~1` on the tip gave 33 lines
  in 16 runs, its recorded line. Viktor's disk: the four files the commit changed
  written at 11:10:10 and each byte for byte the tip; the index the tip's tree, 303
  entries; the loose commit object hashing to `dac70c1`, GitHub's bytes, with no CR;
  `.git/COMMIT_EDITMSG` the message; `master` and `origin/master` `dac70c1`, the
  reflogs' last lines "commit:" at 11:20:23 and "update by push" at 11:20:37; the
  pytest cache's `nodeids` written at 11:13:12, after the apply, `lastfailed` `{}`; no
  patch or message file in the root. Viktor's message opening the session of
  12 November: the
  session that delivered it had checked the landing at 07:31 on 12 November, nothing
  differing; that check was not read by that one. So did `6df23f4`'s, at 10:59:19 on
  11 November, and its landing was
  checked by the session of 10:30 from 10:59; nothing differed, no deviation (ruling on
  proposal (b)). GitHub's tip, read with no credentials at 11:00:15 (the probe asked
  for credentials), was `6df23f4`; its tree `4b006242…` the one its `Verified-Tree:`
  line names; its message with no CR, the attribution lines last, and the delivered
  one less its CRs; `python docs/build/check_history_move.py --base 6df23f4~1` on the
  tip gave 58 lines in 23 runs, its recorded line. Viktor's disk: the four files the
  commit changed written at 10:50:15 and each byte for byte the tip; the index the
  tip's tree, 303 entries; the loose commit object hashing to `6df23f4`, GitHub's
  bytes, with no CR; `.git/COMMIT_EDITMSG` the message; `master` and `origin/master`
  `6df23f4`, the reflogs' last lines "commit:" at 10:59:05 and "update by push" at
  10:59:19; the pytest cache's `nodeids` written at 10:53:16, after the apply,
  `lastfailed` `{}`; no patch or message file in the root. So did `b26e5c7`'s, at
  10:30:03 on 11 November, and its landing was
  checked by the session of 10:30 from 10:31; nothing differed, no deviation (ruling on
  proposal (b)). GitHub's tip, read with no credentials at 10:33:15 (the probe asked
  for credentials), was `b26e5c7`; its tree `92fec4cd…` the one its `Verified-Tree:`
  line names; its message with no CR and the attribution lines last; `python
  docs/build/check_history_move.py --base b26e5c7~1` on the tip gave 31 lines in 16
  runs, its recorded line. Viktor's disk: the four files the commit changed written at
  10:16:01 and each byte for byte the tip; the index the tip's tree, 303 entries; the
  loose commit object hashing to `b26e5c7`, GitHub's bytes, with no CR;
  `.git/COMMIT_EDITMSG` the message; `master` and `origin/master` `b26e5c7`, the
  reflogs' last lines "commit:" at 10:29:48 and "update by push" at 10:30:03; the
  pytest cache's `nodeids` written at 10:19:33, after the apply, `lastfailed` `{}`; no
  patch or message file in the root. Viktor's message opening the session of 10:30: the
  session that delivered it had fetched the tip at 10:30 and found the tree and
  message as delivered; that check was not read by that one. So did `66b5c50`'s, at
  10:07:03 on 11 November, and its landing was
  checked by the session of 09:41 from 10:08; nothing differed, no deviation (ruling on
  proposal (b)). GitHub's tip, read with no credentials at 10:08:57 (the probe asked
  for credentials), was `66b5c50`; its tree `f5738d44…` the one its `Verified-Tree:`
  line names; its message with no CR, the attribution lines last, and the delivered
  one less its CRs; `python docs/build/check_history_move.py --base 66b5c50~1` on the
  tip gave 54 lines in 20 runs, its recorded line. Viktor's disk: the four files the
  commit changed written at 09:56:47 and each byte for byte the tip; the index the
  tip's tree, 303 entries; the loose commit object hashing to `66b5c50`, GitHub's
  bytes, with no CR; `.git/COMMIT_EDITMSG` the message; `master` and `origin/master`
  `66b5c50`, the reflogs' last lines "commit:" at 10:06:47 and "update by push" at
  10:07:03; the pytest cache's `nodeids` written at 10:00:09, after the apply,
  `lastfailed` `{}`; no patch or message file in the root. So did `a9b83a9`'s, at
  09:39:32 on 11 November, and its landing was
  checked by the session of 09:41 from 09:43; nothing differed, no deviation (ruling on
  proposal (b)). GitHub's tip, read with no credentials at 09:43:26 (the probe asked
  for credentials), was `a9b83a9`; its tree `83839aa9…` the one its `Verified-Tree:`
  line names; its message with no CR and the attribution lines last; `python
  docs/build/check_history_move.py --base a9b83a9~1` on the tip gave 74 lines in 25
  runs, its recorded line. Viktor's disk: the four files the commit changed written at
  09:23:24 and each byte for byte the tip; the index the tip's tree, 303 entries; the
  loose commit object hashing to `a9b83a9`, GitHub's bytes, with no CR;
  `.git/COMMIT_EDITMSG` the message; `master` and `origin/master` `a9b83a9`, the
  reflogs' last lines "commit:" at 09:39:18 and "update by push" at 09:39:32; the
  pytest cache's `nodeids` written at 09:26:30, after the apply, `lastfailed` `{}`; no
  patch or message file in the root. Viktor's message opening the session of 09:41: the
  session that delivered it had checked the landing from 09:40, nothing differing;
  that check was not read by that one. So did `9cc48d7`'s, at 08:54:49 on
  11 November, and its landing was
  checked by the session of 08:55 from 08:56; nothing differed, no deviation (ruling on
  proposal (b)). GitHub's tip, read with no credentials at 09:07:08 (the probe asked
  for credentials), was `9cc48d7`; its tree `f3b246c7…` the one its `Verified-Tree:`
  line names; its message with no CR and the attribution lines last; `python
  docs/build/check_history_move.py --base 9cc48d7~1` on the tip gave 50 lines in 22
  runs, its recorded line. Viktor's disk: the three files the commit changed written at
  08:45:30 and each byte for byte the tip; the index the tip's tree, 303 entries; the
  loose commit object hashing to `9cc48d7`, GitHub's bytes, with no CR;
  `.git/COMMIT_EDITMSG` the message; `master` and `origin/master` `9cc48d7`, the
  reflogs' last lines "commit:" at 08:54:34 and "update by push" at 08:54:49; the
  pytest cache's `nodeids` written at 08:48:39, after the apply, `lastfailed` `{}`; no
  patch or message file in the root. So did `4cdad4e`'s, at 23:53:36 on 10 November
  (the reflog on his disk, read by the session of 01:21 on 11 November): its landing
  was checked from 23:53 on 10 November by the session of that hour, and nothing
  differed — Viktor's words at the opening of the session of 01:21, that check not read
  by it. GitHub's tip was `4cdad4e` when that session cloned it, at 01:21 on
  11 November, by the sandbox's own route. So did `a60d66b`'s, at 13:50:13 on
  9 November: GitHub's tip,
  read with no credentials at 14:05:13 on 9 November by the session of 14:03, was
  `a60d66b`, Viktor's disk the tip in every part that check read, and its tree the one
  its `Verified-Tree:` line names. GitHub's tip was still `a60d66b` when the session of
  02:20 on 10 November cloned it, at 02:21. So did
  `e4363d5`'s, at 12:36:41 on 9 November: GitHub's tip, read with no credentials at
  12:39:08 on 9 November, was `e4363d5`, Viktor's disk the tip in every part that check
  read, and its tree the one its `Verified-Tree:` line names. So did
  `6bb82cc`'s, at 09:21:33 on 9 November: GitHub's tip, read with no credentials at
  09:33:40 on 9 November, was `6bb82cc`, Viktor's disk the tip in every part that check
  read, and its tree the one its `Verified-Tree:` line names. So did
  `82b824d`'s, at 08:13:39 on 9 November: GitHub's tip, read with no credentials at
  08:28:58 on 9 November, was `82b824d`, Viktor's disk the tip in every part that check
  read, and its tree the one its `Verified-Tree:` line names. So did
  `340ee8d`'s, at 06:17:38 on 8 November: GitHub's tip, read with no credentials at
  07:03:16 on 9 November, was `340ee8d`, Viktor's disk the tip in every part that check
  read, and its tree the one its `Verified-Tree:` line names. So did
  `7dac328`'s, at 22:46:43 on 7 November: GitHub's tip, read with no credentials at
  22:50:43, was `7dac328`, Viktor's disk the tip in every part that check read, and its
  tree the one its `Verified-Tree:` line names. So did `9db4ae2`'s, at 21:47:27 on
  7 November: GitHub's tip, read with no credentials at 22:01:49, was `9db4ae2`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `82ea40e`'s, at 20:46:36 on
  7 November: GitHub's tip, read with no credentials at 20:48:30, was `82ea40e`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `b874ec1`'s, at 19:29:01 on
  7 November: GitHub's tip, read with no credentials at 19:31:10, was `b874ec1`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `542085f`'s, at 07:25:47 on
  7 November: GitHub's tip, read with no credentials at 07:27:56, was `542085f`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `a11ffc4`'s, at 06:49:00 on
  7 November: GitHub's tip, read with no credentials at 06:53:02, was `a11ffc4`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `94b7e96`'s, at 04:58:29 on
  7 November: GitHub's tip, read with no credentials at 05:14:49, was `94b7e96`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `4ab59d7`'s, at 04:28:34 on
  7 November: GitHub's tip, read with no credentials at 04:30:34, was `4ab59d7`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `706e858`'s, at 01:03:15 on
  7 November: GitHub's tip, read with no credentials at 01:14:56, was `706e858`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `bc250fc`'s, at 00:21:41 on
  7 November: GitHub's tip, read with no credentials at 00:27:21, was `bc250fc`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names (this file at `706e858` had no line for it). So did
  `a0ca299`'s, at 23:40:32 on 6 November: GitHub's tip, read
  with no credentials at 23:49:24, was `a0ca299`, Viktor's disk the tip in every part
  that check read, and its tree the one its `Verified-Tree:` line names.
  So did `0a518fd`'s, at 23:00:29 on
  6 November: GitHub's tip, read with no credentials at 23:00:42, was `0a518fd`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `f8805a6`'s, at 02:53:12 on
  4 November: GitHub's tip, read with no credentials at 03:07:07, was `f8805a6`,
  Viktor's disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `b990c93`'s, at 01:43:50 on
  4 November: GitHub's tip, read with no credentials at 01:57, was `b990c93`, Viktor's
  disk the tip in every part that check read, and its tree the one its
  `Verified-Tree:` line names. So did `7b93769`'s, at 17:33:48 on
  3 November: GitHub's tip, read at 00:21 on 4 November and at 01:07:36 in the next
  session, was `7b93769`, Viktor's disk the tip in every part the check of 00:21 read,
  and its tree the one its `Verified-Tree:` line names. So did
  `5fe8522`'s, at 16:49:47 on 3 November: GitHub's tip, read
  at 16:49 that day and at 16:51:28 in the next session, is `5fe8522`, Viktor's disk
  is the tip in every part read, and its tree is the one its `Verified-Tree:` line
  names; no deviation reported beyond the one its own message records, his first
  pytest run's 932 / 1 before the second patch (Test suite, below; entry 59). So did
  `7ff8128`'s, at 19:18:07 on 2 November, GitHub's tip read at 19:18 that day and at
  15:06:44 on 3 November in the next session, Viktor's disk the tip in every part read
  and its tree the one its `Verified-Tree:` line names, no deviation reported,
  `1b82ed0`'s, at 18:23:34
  on 2 November, GitHub's tip read at 18:23 that day and at 18:37:35 in the next
  session, Viktor's disk the tip in every part read and its tree the one its
  `Verified-Tree:` line names, with one deviation reported, in its test steps before
  the commit: `run_tests.py`'s first run gave 862 / 1 / 31, and his re-run the
  predicted 863 / 0 / 31 (Test suite, below; entry 59), `e939734`'s, at 12:05:01 on
  2 November, GitHub's tip read at 16:07 that day and at 16:40:09 in the next session,
  Viktor's disk the tip in every part the check of 16:07 read and its tree the one its
  `Verified-Tree:` line names, no deviation reported (ruling on proposal (b)),
  `7c23886`'s, at 11:21:56 on 2 November, GitHub's tip read at 11:22 that day and
  at 11:29:37 in the next session, its two files on his disk byte for byte an autocrlf
  checkout of it and its tree the one its `Verified-Tree:` line names, `d6fba83`'s, at
  23:18:08 on 1 November, GitHub's tip read at 23:18 that day and at 10:34:59 on
  2 November in the next session, its two files on his disk byte for byte an autocrlf
  checkout of it and its tree the one its `Verified-Tree:` line names, `e8b42b8`'s, at
  22:43:11 on 1 November, GitHub's tip read at 22:43 that day and at 22:49:05 in the
  next session, its three files on his disk byte for byte an autocrlf checkout of it and
  its tree the one its `Verified-Tree:` line names, `e69d5bb`'s, at
  19:08:27 on 1 November, GitHub's tip read at 21:01 that day and at 21:04:41 in the
  next session, its two files on his disk byte for byte an autocrlf checkout of it and
  its tree the one its `Verified-Tree:` line names, `f6aa126`'s, at
  18:27:32 on 1 November, GitHub's tip read at 18:33:18 in the same session, its two
  files on his disk byte for byte an autocrlf checkout of it and its tree the one its
  `Verified-Tree:` line names, `e748b0b`'s, at
  17:46:52 on 1 November, GitHub's tip read at 17:47 that day and at 17:52:05 in the
  next session, its two files on his disk byte for byte an autocrlf checkout of it and
  its tree the one its `Verified-Tree:` line names, `248037d`'s, at
  16:24:55 on 1 November, GitHub's tip read at 16:25 that day and at 16:28:00 in the
  next session, its two files on his disk byte for byte an autocrlf checkout of it and
  its tree the one its `Verified-Tree:` line names, `8c810b1`'s, at
  15:48:44 on 1 November, GitHub's tip read at 15:49 that day and at 15:53:03 in the
  next session, its three files on his disk byte for byte an autocrlf checkout of it and
  its tree the one its `Verified-Tree:` line names, `6d073f9`'s, at
  00:22:45 on 1 November, GitHub's tip read at 00:25 that day and at 00:27:07 in the
  next session, its two files on his disk byte for byte an autocrlf checkout of it and
  its tree the one its `Verified-Tree:` line names, `b233c4a`'s, at
  04:33:15 on 31 October, GitHub's tip read at 12:12 that day, in a session of its own,
  and at 12:22:21 in the next, its three files on his disk byte for byte an autocrlf
  checkout of it and its tree the one its `Verified-Tree:` line names, `d7d3ae0`'s, at 01:20:47 on 31 October, GitHub's tip read at 01:52 that day, in
  the session that delivered it, and at 01:55:03 in the next, its three files on his
  disk byte for byte an autocrlf checkout of it and its tree the one its
  `Verified-Tree:` line names, `a2ca918`'s, at 15:26:37 on 29 October, GitHub's tip read at 15:34:42 that day,
  in the next session, and at 00:06:13 on 31 October, its three files on his disk byte
  for byte an autocrlf checkout of it and its tree the one its `Verified-Tree:` line
  names, `3dbd8dc`'s, at 14:24:07 on 29 October, GitHub's tip read at 14:24:27 that day
  and at 14:28:08 in the next session, its three files on his disk byte for byte an
  autocrlf checkout of it, its tree the one its `Verified-Tree:` line names, and its
  three files and GitHub's blobs read, CRs aside, byte for byte what was verified before
  delivery and its commit message the one delivered with its CRs removed, `fad0588`'s,
  at 15:23:12 on
  28 October, GitHub's tip read at 15:23:24 that day, at 18:23:39 in the next session
  and at 13:10:20 on 29 October, its three files on his disk byte for byte an autocrlf
  checkout of it, its tree the one its `Verified-Tree:` line names, and its three files
  and GitHub's blobs read, CRs aside, byte for byte what was verified before delivery
  and its commit message the one delivered with its CRs removed, `134f85b`'s, at 19:29:51 on 27 October, GitHub's tip read at
  19:30:31 that day and at 19:32:02 in the next session, its three files on his disk
  byte for byte an autocrlf checkout of it, its tree the one its `Verified-Tree:` line
  names, and its three files and GitHub's blobs read, CRs aside, byte for byte what
  was verified before delivery and its commit message the one delivered with its CRs
  removed, `713e084`'s, at 18:25:33 on 27 October, GitHub's tip read at 18:26:12 that
  day and at 18:34:51 in the next session, its four files on his disk byte for byte an
  autocrlf checkout of it, its tree the one its `Verified-Tree:` line names, and its
  four files and GitHub's blobs read, CRs aside, byte for byte what was verified
  before delivery and its commit message the one delivered with its CRs removed,
  `a1c4218`'s, at 14:44:37 on 27 October, GitHub's tip read at 16:36:34 that
  day and at 16:47 in the next session, its seven files on his disk byte for byte an
  autocrlf checkout of it, its tree the one its `Verified-Tree:` line names, and its
  seven files and GitHub's blobs read, CRs aside, byte for byte what was verified
  before delivery and its commit message the one delivered with its CRs removed,
  `b8f88d8`'s, at 12:22:59 on 27 October, GitHub's tip read at 12:24:15 that
  day and at 12:34 in the next session, its three files on his disk byte for byte an
  autocrlf checkout of it, its tree the one its `Verified-Tree:` line names, and its
  three files and GitHub's blobs read, CRs aside, byte for byte what was verified
  before delivery and its commit message the one delivered with its CRs removed,
  `0d86fda`'s, at 10:43:16 on 27 October, GitHub's tip read at 11:06:33 that
  morning and at 11:09, 11:17 and 12:03 in the next session, its three files on his
  disk byte for byte an autocrlf checkout of it, and its three files and GitHub's blobs
  read, CRs aside, byte for byte what was verified before delivery and its commit
  message the one delivered with its CRs removed, `78204ff`'s, at 19:42:25 on
  26 October, GitHub's tip read at
  19:42:40 that evening and at 19:49 and, on 27 October, 10:09 in the next session, its
  three files on his disk byte for byte an autocrlf checkout of it, and its three files
  and GitHub's blobs read, CRs aside, byte for byte what was verified before delivery
  and its commit message the one delivered with its CRs removed, `3d7e6cb`'s, at
  18:44:47 on 26 October, GitHub's tip read at
  18:57 and 18:58 in the next session, its six files on his disk byte for byte an
  autocrlf checkout of it, and an autocrlf checkout of GitHub's six files read byte for
  byte what was verified before delivery and its commit message the one delivered with
  its CRs removed, `9862568`'s, at 11:19:48 on
  26 October, GitHub's tip read at 16:49 that day and at 16:56 and 16:58, its six files
  on his disk byte for byte an autocrlf checkout of it, and an autocrlf checkout of
  GitHub's six files read byte for byte what was verified before delivery and its
  commit message the one delivered with its CRs removed,
  `b387c03`'s, at 19:18:30 on 25 October, GitHub's tip read that evening, its seven
  files on his disk byte for byte an autocrlf checkout of it, and an autocrlf checkout
  of GitHub's seven files read byte for byte what was verified before delivery and its
  commit message the one delivered, line endings aside, `89d2367`'s, at 17:47:04 on
  25 October, GitHub's tip read at 18:10 and
  18:54 that day, its four files on his disk byte for byte an autocrlf checkout of it,
  and GitHub's four files read byte for byte what was verified before delivery and its
  commit message the one delivered, line endings aside (`b387c03` wrote "byte for
  byte" of the commit message too; corrected on 26 October, "Where the project is"),
  `ad34c02`'s, at 21:51:00 on 24 October,
  GitHub's tip read on 25 October and its six files on his disk byte for byte an
  autocrlf checkout of it, `34d8e3b`'s, at
  20:14:34 on 24 October, GitHub's tip fetched and its tree byte for byte the one
  verified before delivery, `d410bfa`'s, at 19:40:22 on 24 October, GitHub's tip
  fetched and its tree byte for byte the one verified before delivery, `9f2f3d7`'s, at
  18:54:48 on 24 October,
  GitHub's tip fetched later that evening, once the repository was public again, and its
  tree byte-identical to the one verified before delivery, `d508b29`'s, at 08:36:58 on
  21 October,
  GitHub's tip fetched and its ten files byte-identical to the tree verified before
  delivery, `e88e0dd`'s, at 14:23:19
  on 20 October, its three files on his disk byte-identical to an autocrlf checkout of
  GitHub's tip, `ed005a0`'s, at
  11:53:40 on 20 October, its four files on his disk byte-identical to an autocrlf
  checkout of GitHub's tip, `8360923`'s, at
  11:03:39 on 20 October, its eleven files on his disk byte-identical to an autocrlf
  checkout of GitHub's tip, `391c338`'s, at 09:13:25 on 20 October, `aa9e7ac`'s, at 11:55:23 on 19 October,
  `d2dddf7`'s, at 09:59:56 on 19 October,
  `8311167`'s, at 08:49:11 on 19 October,
  `fbd7877`'s, at 05:36:43 on 18 October, `a48d9e5`'s, at 18:29:01 on 17 October,
  `8d5d64a`'s, `a235783`'s and `0491b84`'s.
  The same holds for the push of the
  commit that writes this line unless it deviates. Earlier pushes and deviations are
  recorded in this file's previous versions, in HISTORY.
- **Before this commit**, the fifteen files its patch modifies were staged off
  Viktor's disk, from `E:\phase7_engine`, at about 21:23 on 17 December, and matched an
  autocrlf checkout of `f834c65` byte for byte, before the patch was generated; it adds
  one, `tests/test_the_current_price_is_shown.py`. (This bullet named `dbc239d`'s twenty-one files at `7a4007d`, which did not
  bring it current; corrected by `65c3626`. It
  named `1d57c00` at `008f27b`, which did not bring it current; corrected
  by `c89fdf3`. It named `e022337` from
  `a2fd788` to `fef9b4a`, which did not bring it current; corrected by `49ca50c`. It
  named `9cc48d7` from `a9b83a9` to stage 7; corrected by the
  branch's last commit.)
- **code_hash:** **`218b97a05fa75fa90c85171b41ff7d60134822c946d582b3333a0917d99ca4c7`
  from the commit that writes this line, computed under Python 3.12.3 in the Linux
  sandbox**: the file fingerprints of `core/decision_contract.py`, `core/engine_core.py`
  and `indicators/indicators.py` move, and no other of the 34, on `85e7fe3`'s tree and on
  the applied tree. Its delivery's `code_hash` step prints it under 3.12.10 on his
  machine before the commit, and the live run before the commit records it; that run is
  read in this commit's message. It starts a new version for the scheduled task, whose
  count starts from zero (the rulings of 17 October and 11 November). Before it
  **`b81ed179823b05d570a66207f92e0ac31a7e08e8207037e5552c8540f261335e`
  from `85e7fe3`, the current price, computed under Python 3.12.3 in the Linux
  sandbox**: the file fingerprints of `core/config.py`, `core/engine_core.py`,
  `core/panel_render.py` and `utils/plotting.py` move, and no other of the 34, on
  `f834c65`'s tree and on the applied tree; `main.py`'s change is a comment, which the
  fingerprint strips. Its delivery's `code_hash` step prints it under 3.12.10 on his
  machine before the commit, and the live run before the commit records it; that run is
  read in this commit's message. It starts a new version for the scheduled task, whose
  count starts from zero (the rulings of 17 October and 11 November). Before it
  **`5d86c30bf145c087bb3af9fef7a957538994d5eb47b1e3337c46dc92e638ccd6`
  from `f834c65`, entry 2, computed under Python 3.12.3 in the
  Linux sandbox**: the file fingerprints of `core/decision_log.py`,
  `core/engine_core.py`, `data/data_fetcher.py`, `data/validation.py` and
  `indicators/indicators.py` move, and no other of the 34, on `5459a91`'s tree and on the
  applied tree. His live runs of 21:04:21 on 17 December, BLESSUSDT, before the commit,
  and of 21:13:13, POWERUSDT, after it, record it, under 3.12.10 (his message of 21:18;
  the two records read off his disk by this session). It started a new version for the
  scheduled task, which had no run of it by about 21:23 that day; `a8297ba6…` has thirty
  scheduled records, 02:05, 14:05 and 18:05 on 17 December. Before it
  **`a8297ba690591a1650388fb774889b5cece12b7e7644fdf6af8350616116ad8f`
  from `5459a91`, wave 3, computed under Python 3.12.3 in the
  Linux sandbox**: the file fingerprints of `core/config.py`,
  `core/decision_contract.py`, `core/decision_log.py`, `core/engine_core.py`,
  `indicators/indicators.py`, `indicators/trend_readings.py`, `models/entry_model.py`,
  `models/exit_model.py`, `models/signal_router.py` and `structure/structure.py` move,
  and no other of the 34, on `deddb2e`'s tree and on the applied tree. His live run of
  00:46:43 on 17 December, before the commit, records it, under 3.12.10, as do the thirty
  scheduled records of that day (his message of 19:00). It started a new version for the
  scheduled task. Before it
  **`b224923f9b8311623725b450df96465af0e10310834c29b7fbc46b2377fd60ce`
  from `96d9abe`, entry 47, computed under Python 3.12.3 in the Linux
  sandbox**: the file fingerprints of `core/decision_contract.py`,
  `core/engine_core.py`, `models/btc_context.py` and `models/signal_router.py` move, and
  no other of the 34, on `b4c5bce`'s tree and on the applied tree. His live run of
  23:03:40 on 16 December, before the commit, records it (read off his disk by the
  session that opened at 23:16 that day), under 3.12.10 (his message of 23:16). It
  started a new version for the scheduled task, whose count started from zero; no
  scheduled run had recorded it at 00:15 on 17 December, the task's last on his disk
  being 14:05 on 16 December. `deddb2e`, docs only, did not move it: computed
  under 3.12.3 on `96d9abe`'s tree and on its applied tree. Before it
  **`692c1f7ecb45a8d8b1ecbe4c536dde4d7492b33b53527f692af185b50ae8fb8b`
  from `b4c5bce`, entry 42, computed under Python 3.12.3 in the Linux sandbox**: the file
  fingerprints of `core/decision_log.py` and `core/engine_core.py` move, and no other of
  the 34, on `4160d27`'s tree and on the applied tree; `main.py`'s change is a docstring,
  which the fingerprint strips. All 131 live records written between its apply and 14:05
  on 16 December carry it under 3.12.10, his live run of 20:31:47 on 11 December and the
  scheduled runs from 22:05 that day, which ran the applied tree before the commit
  (Viktor's message of 22:18 on 16 December, from the session that checked its landing).
  Before it
  **`5dc60b70a3628302dfa9f669a0334ce3750a52f9e70eb8577b38f89eee1b7c8c`
  from `dbc239d`, entry 35, computed under Python 3.12.3 in the Linux sandbox**:
  `run_tests.py`'s file fingerprint moves, `172e2063…` to `c29f25fe…`, and no other
  of the 34, on `e0d1870`'s tree and on the applied tree. Its delivery's `code_hash`
  step printed it under 3.12.10 on his machine before the commit, and he proceeded
  (Viktor's message of 15:50 on 9 December). Read off his disk on 11 December at about
  18:06: the first record written after `65c3626`'s push, his BLESSUSDT run of 16:43:06
  on 9 December, carries it, its archive naming Python 3.12.10, and so does every
  record of the six scheduled runs from 10:05 on 10 December to 18:05 on 11 December,
  ten pairs each, the newest ETHUSDT record's archive naming 3.12.10 too; the scheduled
  run of 18:05 on 9 December left no record.
  `7a4007d`, tests only, `65c3626` and `2fed6cd`, docs only, and `4160d27`, backup
  copies only, do not move it: computed under 3.12.3 on each of those trees, not
  assumed, `4160d27`'s by the session that opened at 18:54 on 11 December. (This bullet named
  entry 35 "the commit that writes this line" at `7a4007d`, which did not bring it
  current; corrected by `65c3626`.) Before it
  **`8f3a0e95fbdade5bc094695f3b708a528fcd9da0f1b94163cf269d4943483a45`
  from `e0d1870`, entry 33, one value under both interpreters**, recorded on his
  machine in the live run of 07:03:14 on 9 December (BLESSUSDT, its archive naming
  Python 3.12.10), the newest record of the BLESSUSDT log; the other ten logs' newest,
  of 06:05 on 9 December, before its apply, carry `693bb82f…` (read on 9 December):
  four file fingerprints move, `core/engine_core.py` `95d15c9d…` to
  `87c6695e…`, `models/signal_router.py` `d360607d…` to `44c3d21b…`,
  `models/exit_model.py` `4bc6a4fa…` to `647d9f05…` and `indicators/indicators.py`
  `203414b4…` to `43530431…`, and no other of the 34, on `eb0819a`'s tree and on the
  applied tree. Before it
  **`693bb82fb88537754c0f37a6f8822a6409a72004773cdbe3c00fd299db507d57`
  from `eb0819a`, entry 29, one value under both
  interpreters**, recorded on his machine in the newest record of each of the eleven
  live logs, the latest written at 18:05:36 on 4 December (read on 5 December):
  `models/risk_model.py`'s file fingerprint moves, `bee8f1a3…` to
  `4142bc7b…`, and no other, computed under Python 3.12.3 in the Linux sandbox on
  `3cbcd36`'s tree and on the applied tree. `4142bc7b…` is that file's digest under
  3.12.10 too, read in the archive of entry 29's first live run, of 10:59:42 on
  3 December (`meta.code.files`), and every other file is `3cbcd36`'s, whose hash his
  machine printed as the sandbox's. Before it
  **`2f749fd317921128d63fc7666651a6cbf0dbfd8ab43b282e367db91edbb39d3e`
  from `3cbcd36`, one value under both interpreters**:
  `utils/decision_log_backup.py`'s file fingerprint moves, `f5daa8e7…` under Python
  3.12.3 and `53fb677c…` under Viktor's 3.12.10, to `16070932…` under both, and no
  other (`core/code_fingerprint.py`'s change is its docstring), computed under Python
  3.12.3 in the Linux sandbox on `7a78db5`'s tree and on the applied tree, and with the
  one parse difference between the two releases reproduced (DECISIONS, "Correction,
  4 December 2026 …"). Before it
  **`36d84f7f85e16da85dc5eb4ac9c03f5264bdd30af8c58578f5f9db756b86746d` under 3.12.3,
  `362082f2bef08549f900c0bcb5491bcb73aea90473e0789a0b2bc4dbb0e6dbb3` on Viktor's
  machine, from `9ae39a1`, the backup reshaped, unchanged by `7a78db5`** (this bullet
  gave only the first until `3cbcd36`):
  `utils/decision_log_backup.py`'s file fingerprint moves, `6172b6a6…` to `f5daa8e7…`
  (`53fb677c…` under 3.12.10), and no other, computed under Python 3.12.3 in the Linux
  sandbox on `31e650b`'s tree and on the applied tree. Before it
  **`290a3e9caf9fce75d7971873e6c18315a0aba6272a5795d97bc187f0abd98333`
  from `31e650b`, the process log written in UTF-8**:
  `main.py`'s file fingerprint moves, `0697b157…` to `b8c6f15f…`, and no other,
  computed under Python 3.12.3 in the Linux sandbox on `1e8810a`'s tree and on the
  applied tree. Before it
  **`772f029f19ef568fffa2ad6e7f454800210ece0f0af810469fd0078e2f1995cd`
  from entry 24, `1e8810a`**: `core/decision_log.py`'s file
  fingerprint moves, `5929f7e8…` to `93bbb1de…`, and `models/signal_router.py`'s,
  `93143999…` to `d360607d…`, and no other — `main.py`'s and `core/engine_core.py`'s
  changes are comments — computed under Python 3.12.3 in the Linux sandbox on
  `cfa7b88`'s tree and on the applied tree. Before it
  **`dee608e40a487bd21bbcb296f5d39914282eb8e507751c8a6042f9ea89ec2eed`
  from entry 20, `cfa7b88`**: `models/risk_model.py`'s file
  fingerprint moves, `400f990a…` to `bee8f1a3…`, and no other —
  `core/decision_contract.py`'s change is a comment — computed under Python 3.12.3 in
  the Linux sandbox on `c89fdf3`'s tree and on the applied tree. Before it
  **`5201eac640c8f8afcc029ba168b1951a1a5665ff768f6d61430e8670a80a1c8b`
  from entry 57, `008f27b`, unchanged by `c89fdf3`**, docs only. At `008f27b`, `run_tests.py`'s file fingerprint
  moves, `191735be…` to `172e2063…`, and no other, computed under Python 3.12.3 in the
  Linux sandbox on both trees (`run_tests.py` is inside the walk on purpose; tests/
  and docs/ are not, so the new test and `session_handover_check.py` move nothing). Before it
  **`041a3d1a9c023dc230b26c9164bcfe97ee1380fae25a0a8f0c9d1634e77e2d6e`
  from entries 45, 46 and 65, `1d57c00`, unchanged by `df011da`**, entries 68 and 70: `code_fingerprint` reads neither `docs/` nor `tests/`, and
  `indicators/indicators.py`'s change is a comment, its file fingerprint `203414b4…`
  before and after, computed under Python 3.12.3 in the Linux sandbox on the applied
  tree. At `1d57c00` the file
  fingerprints of `data/validation.py`, `models/entry_model.py` and `utils/plotting.py`
  move and no other, computed under Python 3.12.3 in the Linux sandbox on the applied
  tree. Before it
  **`4fa7c2783db0c59b8593a851fe4f4489c8e5705029bb5f56d598d62bf6e99936` from entry 40,
  `5acbf80`**: the file fingerprints of `core/engine_core.py` and
  `models/btc_context.py` moved, `models/decision_model.py`'s change being a docstring.
  Before that
  **`34a008c81c8549f67a0e916fb126a142c80f4f1381344cc46e09dffd422ea23a` from B5's guard,
  `49ca50c`**: `core/engine_core.py`'s file fingerprint alone moved, `core/config.py`'s
  change being a comment. Before that
  **`10402051f922fbeba2112f6d2d5c069a8c049febebaf23bc58476965fdc88bf1` from the BLESS
  commit, `e022337`**, unchanged by `a2fd788`, `9708a35`, `923afaf` and `fef9b4a`, which
  change no `.py` file; before that
  `c4e45d7a783248901ee60e0eb5f26047406eccd6c2fa9b387ea9bd008ee1a41e` on the branch from
  stage 7 and on `master` from the merge, `7034af1`**; each stage's value is in THE REDESIGN'S BUILD, above. This bullet
  named stage 3's `b8afef79…` from stage 3 to stage 7, which did not bring it current;
  corrected by the branch's last commit. What follows is the record of `master`'s
  before the merge, which the scheduled task ran until it:
  `816d4951bb0322763ec4abc4b9ed8161d5b902372823350e5272f2fb7176e380`,
  set by `0491b84` from `bc1b9c2c…` — `main.py` alone — and confirmed on Windows: its
  eleven hand-run records and the ten of each of the first two scheduled runs carry it.
  Unchanged by `a235783`, `8d5d64a`, `a48d9e5`, `fbd7877`, `8311167`, `d2dddf7`,
  `aa9e7ac` and `391c338`, which change no `.py` file, by `8360923`, which changed
  comments and docstrings only — in `core/engine_core.py`, `models/risk_model.py` and
  `run_tests.py`, which the fingerprint reads with both stripped, and in `tests/`, which
  it does not read — by `ed005a0`, `e88e0dd` and `d508b29`, each of which changed
  files under `tests/` and `docs/`, which it does not read, the last also `README.md`,
  which is not a `.py` file, by `9f2f3d7`, which changed one file under `docs/`, by
  `d410bfa`, which added files under `docs/` and `tests/` and changed `README.md`, by
  `34d8e3b`, which changed one file under `docs/`, by `ad34c02`, which changed files
  under `docs/` and `tests/`, which it does not read, and `README.md`, which is not a
  `.py` file, by `89d2367`, which changed files under `docs/` and `README.md`, by
  `b387c03`, which changed files under `tests/` and `docs/` and `README.md`, by
  `9862568` and `3d7e6cb`, each of which changed files under `docs/` and `tests/` and
  `README.md`, by `78204ff`, `0d86fda` and `b8f88d8`, each of which changed files under
  `docs/` only, by `a1c4218`, which changed files under `docs/` and `tests/`, which it
  does not read, and `README.md` and `githooks/commit-msg`, which are not `.py` files,
  by `713e084` and `134f85b`, each of which changed files under `docs/` and
  `README.md`, which is not a `.py` file, by `fad0588`, `3dbd8dc`, `a2ca918`,
  `d7d3ae0`, `b233c4a`, `6d073f9`, `8c810b1`, `248037d`, `e748b0b`, `f6aa126`,
  `e69d5bb`, `e8b42b8`, `d6fba83`, `7c23886`, `e939734`, `7ff8128` and `7b93769`, each
  of which changed files under `docs/` only, by `1b82ed0`,
  which
  changed files under `docs/` and `tests/`, which it does not read, and `README.md`,
  which is not a `.py` file, by `5fe8522`, which changed files under `docs/` and
  `tests/`, which it does not read, and `README.md`, which is not a `.py` file, by
  `b990c93`, which changed files under `docs/` and `tests/`, which it does not read,
  and `README.md`, which is not a `.py` file, by `f8805a6`, `0a518fd`, `a0ca299` and
  `bc250fc`, which changed files under `docs/` only, by `706e858`, which changed files
  under `docs/` and `README.md`, which is not a `.py` file, by `4ab59d7`, which
  changed files under `docs/` and `tests/`, which it does not read, and `README.md`,
  which is not a `.py` file, by `94b7e96`, which changed files under `docs/` only, by
  `a11ffc4`, which changed files under `docs/` and `tests/`, which it does not read, by
  `542085f`, `b874ec1`, `82ea40e`, `9db4ae2` and `7dac328`, which changed files under
  `docs/` only, by `340ee8d`, which changed files under `docs/` and `tests/`, which it
  does not read, and `README.md`, which is not a `.py` file, by `82b824d`, `6bb82cc`, `e4363d5` and `a60d66b`, which
  changed files under `docs/` only, and by the commit that
  writes this line, which changes files under `docs/` only:
  computed
  on clones of `0491b84`,
  `a235783`, `8d5d64a`, `a48d9e5`, `fbd7877`, `8311167`, `d2dddf7`, `aa9e7ac`,
  `391c338`, `8360923`, `ed005a0` and `e88e0dd` and on the applied trees, under Python
  3.12.3; the trees of `d508b29`, `9f2f3d7`, `d410bfa`, `34d8e3b`, `ad34c02`,
  `89d2367`, `b387c03`, `9862568`, `3d7e6cb`, `78204ff`, `0d86fda`, `b8f88d8`,
  `a1c4218`, `713e084`, `134f85b`, `fad0588`, `3dbd8dc`, `a2ca918`, `d7d3ae0`,
  `b233c4a`, `6d073f9`, `8c810b1`, `248037d`, `e748b0b`, `f6aa126`, `e69d5bb`,
  `e8b42b8`, `d6fba83`, `7c23886`, `e939734`, `1b82ed0`, `7ff8128`, `5fe8522`,
  `7b93769`, `b990c93`, `f8805a6`, `0a518fd`, `a0ca299`, `bc250fc`, `706e858`,
  `4ab59d7`, `94b7e96`, `a11ffc4`, `542085f`, `b874ec1`, `82ea40e`, `9db4ae2`,
  `7dac328`, `340ee8d`, `82b824d`, `6bb82cc`, `e4363d5`, `a60d66b`, `4cdad4e` and `9cc48d7` and the applied tree of the commit
  that writes this line give the same (`bc250fc`'s, `706e858`'s, `4ab59d7`'s, `94b7e96`'s, `a11ffc4`'s,
  `542085f`'s, `b874ec1`'s, `82ea40e`'s, `9db4ae2`'s, `7dac328`'s and `340ee8d`'s
  computed on 7 November, `82b824d`'s, `6bb82cc`'s, `e4363d5`'s and `a60d66b`'s on
  9 November, `4cdad4e`'s on 10 November and again on 11 November, and `9cc48d7`'s
  and the applied tree of `a9b83a9`, the commit that wrote this sentence, on 11 November,
  under Python 3.12.3); on
  6 November it was computed again on
  each of `67f6ec1` and the twenty-four trees `0491b84` to `b8f88d8`, for the Notes'
  v1.39: `bc1b9c2c…` at `67f6ec1`, this value on all twenty-four; and on 6 November
  again on `b8f88d8` and the twenty-five trees `a1c4218` to `0a518fd`, for v1.40: this
  value on all twenty-six; and on 7 November again on `bc250fc` and the seven trees
  `706e858` to `82ea40e`, for v1.41: this value on all eight; and on 9 November again
  on `9db4ae2`, `7dac328` and `340ee8d`, for v1.42: this value on all three; and on
  10 November again on `82b824d`, `6bb82cc`, `e4363d5` and `a60d66b`, for v1.43: this
  value on all four.
  `bc1b9c2c…` was
  set by `9ea1cf3`, confirmed on Windows by its live run, and held through `f00bef6`,
  `36de35d`, `78ea37d`, `d3188f2` and `67f6ec1`, which changed only files under `docs/`
  and `tests/`, `README.md` and `run_tests.py`'s docstring.
- **code_hash is only comparable within one Python patch release.** It hashes
  `ast.dump` output, a CPython implementation detail (`core/code_fingerprint.py`,
  "WHAT IT DOES NOT SURVIVE"), and that differs between 3.12.3 and 3.12.10 for a
  format spec that ends in a nested field (DECISIONS, "Correction, 4 December 2026 —
  `code_hash` is the same only under one Python patch release …"; this bullet said
  "minor version" until `3cbcd36`). **Every `code_hash` claim
  about this project is computed under Python 3.12.3 in the Linux sandbox; Viktor runs
  3.12.10.** The one difference known is kept out of the hashed files by
  `tests/test_no_format_spec_ends_in_a_field.py`. Another would show as a recorded
  `code_hash` that is not the predicted one, and the per-file digests in that run's
  archive (`meta.code.files`) against the sandbox's name the file.
- **Golden snapshot:** neither moved by the commit that writes this line (Linux sandbox,
  Python 3.12.3, on the applied tree): since `b4c5bce`, entry 42, `run_hash` is computed
  from the run's own pair, so the default pair does not reach the pinned runs, which are
  TESTUSDT's; the panel and the chart are not in the record. **Both moved by `f834c65`,
  entry 2**, by the
  three numbers `provenance.module_constants` gains for `indicators.indicators`, `run_hash`
  twice and the archive path named after it twice, and nothing else, re-baselined with
  `PHASE7_UPDATE_SNAPSHOT=1` and CRLF restored by hand: `c5bc551c…` becomes `0d55eb85…` and
  `488cdd23…` becomes `71d13c94…` (Linux sandbox, Python 3.12.3). No reading, gate or
  action moves in either. **Both moved by `5459a91`, wave 3**, seven
  lines each and nothing else, re-baselined with `PHASE7_UPDATE_SNAPSHOT=1` and CRLF
  restored by hand: `trend`'s two keys and `provenance.module_constants`' key for the
  dead band, each with the value it had, `run_hash` twice and the archive path named
  after it twice. `51564bab…` becomes `c5bc551c…` and `a4828d0a…` becomes `488cdd23…`:
  the names of the settings `run_hash` is computed from changed, and no setting's value
  (Linux sandbox, Python 3.12.3). Neither moved by `deddb2e`, docs only,
  nor by `96d9abe`, entry 47, on each applied tree (Linux sandbox, Python
  3.12.3): at `96d9abe` their BTC sections have every reading, so the list is empty and
  the stress a boolean, as before. **`run_hash`
  moved in both by `b4c5bce`,
  entry 42**, with the two archive paths named after it, four lines each and nothing
  else, re-baselined with `PHASE7_UPDATE_SNAPSHOT=1` and CRLF restored by hand: the
  pinned runs are TESTUSDT's, and SYMBOL in the settings `run_hash` is computed from is
  now the run's pair, where it was `config.SYMBOL`'s BLESSUSDT. `b18a2e88…` becomes
  `51564bab…` and `421647ed…` becomes `a4828d0a…`, each the value `4160d27`'s code
  computes with `config.SYMBOL` set to TESTUSDT, as `main.py` would set it (Linux
  sandbox, Python 3.12.3). Before it, **`run_hash` moved in both by the BLESS commit,
  `e022337`**, with the
  two archive paths named after it, four lines each and nothing else: `config.SYMBOL` is
  in `FINGERPRINTED_CONFIG`. No commit between them moved either: `4160d27` changes
  backup copies only (the golden tests passed on its tree in the baseline of the session
  that opened at 18:54 on 11 December, Linux sandbox); `2fed6cd` and `65c3626` are docs only (both snapshots unchanged on each applied tree,
  Linux sandbox); `7a4007d` changes one test file; `dbc239d` changes `run_tests.py`,
  which the engine does not import and neither `FINGERPRINTED_MODULES` nor
  `FINGERPRINTED_CONFIG` names (this bullet said that of "the commit that writes this
  line" at `7a4007d`, which did not bring it current; corrected by `65c3626`); `e0d1870` changes `core/engine_core.py`,
  `models/signal_router.py` and
  `models/exit_model.py`, none in `FINGERPRINTED_MODULES`, and
  `indicators/indicators.py`, whose entry names `SPIKE_RATIO` alone, which it does not
  change, and no path a pinned run takes (both snapshots unchanged on the applied tree,
  Linux sandbox); `eb0819a` changes `models/risk_model.py`, whose entry in
  `FINGERPRINTED_MODULES` names ten constants, none of which it changes, and both pinned runs' volatility
  state is MEDIUM VOLATILITY (`lineage.risk_inputs.volatility_state` in both
  snapshots), whose factor it names as the 1.0 it had by falling through; `3cbcd36`
  changes `utils/decision_log_backup.py`, which the engine does not import, and a
  docstring in `core/code_fingerprint.py`; `7a78db5` changes no code; `9ae39a1`
  changes `utils/decision_log_backup.py` and `docs/build/session_handover_check.py`;
  `31e650b` changes the encoding of `main.py`'s process-log handler, which no record
  holds; `1e8810a` changes `core/decision_log.py` and `models/signal_router.py`,
  neither in `FINGERPRINTED_MODULES`, and a run that decides passes none of the code it
  adds (this bullet said that of "the commit that writes this line" at `31e650b` and
  `9ae39a1`, which did not bring it current; corrected by `3cbcd36`); `cfa7b88`
  changes `models/risk_model.py`, whose entry in `FINGERPRINTED_MODULES`
  names ten constants, none of which it changes, and both pinned runs record NORMAL
  RISK, a regime computed, which no branch it changes returns; `c89fdf3` is docs only;
  and `008f27b` changes no module the engine imports (`run_tests.py`,
  `.gitignore`, `docs/build/session_handover_check.py` and a new test); at `df011da`, the
  one change in a module the engine imports is a comment in
  `indicators/indicators.py`; at `1d57c00`, `models.entry_model`'s entry in
  `FINGERPRINTED_MODULES` names seven constants, none of which that commit changes, and
  `data.validation` and `utils.plotting` are not among them; at `5acbf80`, `core.engine_core` is not among them, and
  `models.btc_context`'s entry names `CORRELATION_WINDOW` alone, which entry 40 does not
  change, so `run_hash` holds; and a 4h run passes B5's guard (`49ca50c`). Before `e022337`, **two leaves
  removed from each snapshot by `4200f3b`, stage 7** —
  `lineage.indicators_at_decision_bar`'s `EMA20_Slope` and `VWMA`, 19 to 17 — and
  nothing else (THE REDESIGN'S BUILD, stage 7); untouched by the branch's last commit
  and by stage 6, which change no code. **Re-baselined by `f6fff24a`, stage 5
  of the redesign's build, with `PHASE7_UPDATE_SNAPSHOT=1` — both snapshots, the
  clean fixture's and the trade fixture's, and identically: 58 leaves removed, 1
  added and 5 moved on each, 165 leaves from 222. `exit.action` and
  `explanation.summary` do NOT move on either**, so the clean run is still a WAIT
  at gate 8 and the trade run still a LONG, and `entry.score` is still 0.0 and
  79.82563809. Removed: `bias.score`, `btc_context.trend_health`,
  `lineage.bias_components`'s thirty-four, seven
  `provenance.module_constants.models.bias_engine` entries and three
  `models.decision_model` ones (`DEGRADED_CONFIDENCE_CEILING`, `AVG_REWARD_R`,
  `EV_BREAKEVEN_BAND_R`), `risk`'s eight (`confidence_score`,
  `trade_quality_proposed`, `validation_state`, `validation_score`,
  `validation_note`, `ev_r`, `assumed_win_rate`, `avg_reward_r`) and `trend`'s
  four (`trend_health`, `exhaustion`, `momentum_mode`, `trend_direction`). Added:
  `macro_note` ("The higher timeframe agrees with this bias." on both). Moved:
  `explanation.reasons` (three sentences gone — confidence's, entry quality's
  restatement and EV's — leaving 3 on the clean run and 4 on the trade one);
  `lineage.run_hash` and `provenance.run_hash` (`c2cded78…` → `fd8eddb2…` on the
  clean run, `3e00088e…` → `023552b7…` on the trade one), `lineage.archive.path`
  and `provenance.archive_path` (the same sixteen digits each). Predicted before
  the run, leaf by leaf, and every line held; nothing else moved. The updater
  writes LF, so CRLF and the absent final newline were restored by hand before
  diffing. `provenance.module_constants` has no `models.bias_engine` key at all,
  rather than an empty one. Linux sandbox; the Windows run is his pytest step.
  **This bullet named stage 3 until this commit, and stage 4 re-baselined both
  snapshots without bringing it current** — found rewriting it, recorded rather
  than quietly fixed, and the stage-4 account below is written in now. **Before
  this, re-baselined by `ebd98e50`, stage 4: on the clean snapshot 28 leaves
  removed, 11 added and 8 moved, 222 leaves from 239; `exit.action` and
  `explanation.summary` did not move, which is what stage 3's reading 1 ruled of
  them. `tests/fixtures/golden_trade_decision.json` is new with it, the second
  pinned decision's own snapshot, pinning a LONG at entry quality
  79.82563809.** **Before that, re-baselined by `5e7e429`, stage 3: 7 leaves moved
  and 9 were new, 239 leaves from 230; `exit.action` moved from CONSERVATIVE LONG
  to WAIT, at gate 8.** Moved: `exit.action`; `explanation.summary` ("WAIT — No earlier gate refused
  the long, but there is no resumption candle yet: …"); `explanation.reasons` (gate
  8's sentence added third, and the EV sentence gaining its "(this is hypothetical,
  since no trade is actually being suggested right now)"); `lineage.run_hash` and
  `provenance.run_hash` (`3d2e7758…` → `de8256d4…`), `lineage.archive.path` and
  `provenance.archive_path` (the same sixteen digits). New: `entry.quote_volume`
  (67901.6508), `.liquidity_floor` (10000.0), `.trigger` (false), `.trigger_volume`
  (84693.7281), `.trigger_volume_median` (179247.8923), `.long_signal_refusal`
  (null), `.short_signal_refusal` (NO-TRADE (SIGNAL UNCONFIRMED)), and the module
  constants `models.entry_model.LIQUIDITY_FLOOR_USDT` and
  `.TRIGGER_VOLUME_LOOKBACK`. Predicted before the run, leaf by leaf, and every
  line held; nothing else moved. `explanation.reasons` moves again in stages 4 and
  5 (THE REDESIGN'S BUILD, above). Linux sandbox; the Windows run is his pytest
  step. **Before it, re-baselined by `c012e5b`, stage 2, 6 leaves moved, 4 new and
  2 removed, 230 leaves from 228; `exit.action` was still CONSERVATIVE LONG, and
  `explanation` did not move.** Moved: `bias.detailed` (BULLISH CONFIRMED → BULLISH),
  `btc_context.detailed` (BEARISH CONFIRMED → BEARISH), `lineage.run_hash` and
  `provenance.run_hash` (`5eb672e1…` → `3d2e7758…`), `lineage.archive.path` and
  `provenance.archive_path` (the same sixteen digits). New:
  `lineage.direction.ema50_slope` (RISING), `.ema20_vs_ema50` (ABOVE) and `.result`
  (BULLISH), and `lineage.risk_inputs.side` (LONG). Removed:
  `lineage.risk_inputs.bias_score` and
  `provenance.module_constants.models.decision_model.MIN_ACTION_BIAS`. **One line of
  the prediction made before the run did not hold:** it had `btc_context.raw` move
  to BULLISH and `btc_context.detailed` with it, from the draft's §13.2; the raw
  label did not move and the detailed one moved to BEARISH. The work stopped there
  until the cause was read: the draft's error, not the code's (THE REDESIGN'S BUILD,
  above). Every other line held. Linux sandbox; the Windows run is his pytest step.
  **Before it, re-baselined by `6038283`, stage 1, 7 leaves moved and 1 new.** Moved: `lineage.inputs.struct.columns` (gains
  `quote_volume`), `lineage.inputs.struct.sha256` and `provenance.input_hashes.struct`
  (`208ab83f…` → `1c7082f0…`), `lineage.run_hash` and `provenance.run_hash`
  (`40dcdc72…` → `5eb672e1…`), `lineage.archive.path` and `provenance.archive_path`
  (the same sixteen digits). New: `lineage.indicators_at_decision_bar.quote_volume`,
  67901.6508. 228 leaves, from 227; no decision field moves, and `exit.action` is
  still CONSERVATIVE LONG. These are the draft's §13 moves for the column, all of
  them, and its new field. Linux sandbox; the Windows run is his pytest step. What
  follows is the record up to `696af24`, whose `run_hash` was `40dcdc72…`.
  Unchanged by `696af24` and by `9cc48d7`,
  each of which changes docs and no code or test, by `4cdad4e`, which changed
  the Notes' build script and documents and no code or test, by `6bb82cc`, `e4363d5`
  and `a60d66b`, which changed docs and no code or test, by
  `82b824d`, which changed the Notes' build script and
  documents and no code or test, by `340ee8d`, which
  changed a script under `docs/`, its test — the new test reading the fixture without
  writing it — `README.md`'s counts and docs, by `7dac328`, which changed docs and no code or
  test, by `9db4ae2`, which changed the Notes' build script and
  documents and no code or test, by `82ea40e`, `b874ec1`
  and `542085f`, which changed docs and no code or test, by `a11ffc4`, which changed a
  script under `docs/`, its test and docs, the test reading the fixture without
  writing it, by `94b7e96`, which changed docs and no code or test, by `4ab59d7`, which added a script under `docs/` and a
  test, neither reading the fixture, and changed `README.md`'s counts and docs, by
  `706e858`, which changed `README.md`'s wording and
  docs and no code or test, by `bc250fc`, `a0ca299`, `0a518fd` and `f8805a6`, which
  changed docs and no code or test, by
  `b990c93`, which added a script under `docs/` and a
  test, neither reading the fixture, and changed `README.md` and docs, by `7b93769`, which changed docs and no code or test, by
  `5fe8522`, which changed two test files and added a
  third, none reading the fixture, and changed `README.md`'s counts and docs, by
  `7ff8128`, which changed docs and no code or test, by `1b82ed0`, which added a script under `docs/` and a
  test that reads the golden fixture without writing it, and changed `README.md` and
  docs, by `e939734`, `7c23886`, `d6fba83`, `e8b42b8`, `e69d5bb`, `f6aa126`,
  `e748b0b`,
  `248037d`, `8c810b1`, `6d073f9`, `b233c4a`,
  `d7d3ae0`, `a2ca918`, `3dbd8dc` and `fad0588`, each of which changed docs and no code
  or test, by
  `134f85b` and `713e084`, each of which changed
  `README.md`'s wording and docs and no code or test, by `a1c4218`, which added a git
  hook and one test file, read no fixture, and changed `README.md`'s counts and layout
  line and docs, by `b8f88d8`, `0d86fda` and `78204ff`, each of which changed docs and
  no code or test,
  by `3d7e6cb`, which changed a build script under `docs/`,
  one test file, `README.md`'s counts and docs, and read no fixture,
  by `9862568`, which changed a build script under `docs/`, one test file,
  `README.md`'s counts and docs, and read no fixture, by `b387c03`, which changed three test files, `README.md`'s counts and
  docs, and read no fixture, by `89d2367`,
  which changed docs and `README.md` and no code or test, by `ad34c02`, which changed
  two test files,
  `README.md`'s counts and docs, and read no fixture, by `34d8e3b`, which
  changed one file under `docs/`, by `d410bfa`, whose new test reads the fixture and the golden
  test's pinned set without writing either, by `9f2f3d7`, which changed one file under
  `docs/`, by `d508b29`, which changed six test
  files, `README.md`'s counts
  and docs, and read no fixture, by `e88e0dd`, which
  changed one test and docs and read the fixture without writing it, by `ed005a0`, which
  changed one
  tooling test and docs, by `8360923`, which changed comments and docstrings only, by
  `391c338`, by `aa9e7ac`, by `d2dddf7`, by
  `8311167`, by `fbd7877`, by `a48d9e5`, by `8d5d64a` and by `a235783`, which change no
  code and no test, and by `0491b84`, as predicted: it changed `main.py`, which the
  golden test does not run (it calls the router directly), and no fingerprinted name or
  value, so `run_hash` (`40dcdc72…`) holds. Unchanged by `67f6ec1`, `d3188f2`, `78ea37d`, `36de35d`, `f00bef6`, `9ea1cf3`,
  `64ad625` and `d77a8c4` too. Last
  re-baselined at
  `22a9a35`, 4 leaves (the confirmation reason, `volume_sentiment` twice and
  `validation_note`'s volume half: VOLUME DIVERGENCE → FADING VOLUME); before that at
  `6469a67`, 8 leaves.
- **Test suite** — **1195 passed / 0 failed, no warnings line** with `pandas_ta`;
  **968 passed / 223 skipped** without it; `run_tests.py` **1126 passed / 0 failed /
  0 errors, 31 not run** (20 December 2026, wave 4's code patch; these three counts
  stood at `52db05e`'s until this commit, three commits behind the head block, which
  carried each commit's): the 31 tests that take arguments, a fixture or a parametrize
  mark's values, which it does not call since `dbc239d` (entry 35) and pytest
  runs. Until then they were its 31 errors, all
  fixture-collection `TypeError`s: the 32 of `e88e0dd` less
  `test_no_module_defaults_a_missing_risk_verdict_to_a_pass`. This is meant to be the
  one place the watched counts are written as numbers (DECISIONS, "Ruling,
  15 October 2026 — Part 4's three test shapes", point 5, and "Ruling, 9 December
  2026 — entry 35 …", point 2); `README.md` wrote the error count too until `713e084`
  (entry 50).
  **The commit that writes this line adds
  `tests/test_the_daily_frame_is_read_for_its_close_and_ema50.py`, nine tests** with no
  fixtures, all nine needing `pandas_ta` (the function's two and the engine path's seven),
  so nine more with it, nine more skipped without it, and nine more passed in
  `run_tests.py`, the not-run count unmoved; **and re-baselines the two golden
  snapshots**, one leaf each. From 1133 / 0, 930 / 199 and 1064 / 0 / 0 with 31 not run at
  `85e7fe3` (the first read in the Linux sandbox on 18 December, the other two from this
  file; 930 passed and 1064 passed were not re-run before the change, and held after it),
  counted in the Linux sandbox under Python 3.12.3. Against `85e7fe3`'s code eight of the
  nine fail: six on behaviour (an EMA_50 on 49 candles, the failure unnamed, a daily spike
  that degrades the run, a 49-candle daily, 4h and BTC frame that do not degrade or cost
  what they now do) and two only because `lineage.macro_unread` is not there; the ninth,
  that the same spike in the 4h frame still refuses, is the control and passes. Three
  negative controls: the guard reverted fails five (the two function tests and the three
  short-frame tests), the split reverted fails the spike test, and the list left
  unfilled fails the spike test. `README.md`'s Tests row and its paragraph "All tests
  currently pass" brought to the new counts in the same commit.
  **`85e7fe3` added
  `tests/test_the_current_price_is_shown.py`, eleven tests** with no fixtures, two of them
  needing `pandas_ta` (the engine path), so eleven more with it, nine more passed and two
  more skipped without it, and eleven more passed in `run_tests.py`, the not-run count
  unmoved; **and changes five test files**, none added to or taken from: five tests of
  three files look for the line under its new name, and two files' docstrings are brought
  to the new line and the new default. From 1122 / 0, 921 / 197 and 1053 / 0 / 0 with 31
  not run at `f834c65`, counted in the Linux sandbox under Python 3.12.3; `README.md`'s
  Tests row and its paragraph "All tests currently pass" brought to the new counts in the
  same commit. Against `f834c65`'s code ten of the eleven fail:
  six because a new name is not there (four `TypeError`s, one `AttributeError`, one
  `KeyError`) and four on behaviour; the eleventh is a control that holds on both.
  **`f834c65`, entry 2, added
  `tests/test_wrong_candles_are_read_for.py`, twenty-seven tests** with no fixtures,
  thirteen of them needing `pandas_ta` (the third check and the engine path), so
  twenty-seven more with it, fourteen more passed and thirteen more skipped without it,
  and twenty-seven more passed in `run_tests.py`, the not-run count unmoved; **and changes
  five test files**, none added to or taken from: the made-up candles of four opened at
  1.00 after a close of 1.05, and two held a turnover their prices could not have. From
  1095 / 0, 907 / 184 and 1026 / 0 / 0 with 31 not run at `5459a91`, counted in the Linux
  sandbox under Python 3.12.3; `README.md`'s Tests row and its paragraph "All tests
  currently pass" brought to the new counts in the same commit. Against `5459a91`'s code
  nineteen of the twenty-seven fail: nine because a new name is not there (seven
  `ImportError`s, one `AttributeError`, one `KeyError`) and ten on behaviour; the other
  eight are controls that hold on both. The live path of its engine tests is
  `fetch_ohlc` reading replies built from the pinned series: none of them reaches MEXC.
  **`5459a91`, wave 3, added
  `tests/test_names_say_what_they_measure.py`, eight tests** with no fixtures, one of
  them needing `pandas_ta` (the volume-spike guard), so eight more with it, seven more
  passed and one more skipped without it, and eight more passed in `run_tests.py`, the
  not-run count unmoved; **and changes eighteen test files**, none added to or taken
  from: the new names where they used the old, dated notes where they tell what was, and
  one test renamed with its subject,
  `test_module_snapshot_reaches_the_structure_dead_band`
  (`tests/test_code_fingerprint.py`). From 1087 / 0, 900 / 183 and 1018 / 0 / 0 with 31
  not run at `deddb2e`, counted in the Linux sandbox under Python 3.12.3;
  `README.md`'s Tests row and its paragraph "All tests currently pass" brought to the
  new counts in the same commit. Against `deddb2e`'s code seven of the eight fail: two
  on the parse tree (the old names in use, and a sentence that still said divergence),
  four because a new name is not there (two `KeyError`s on the trend readings' keys, one
  on the config snapshot's, one `AttributeError` on the window), and one on behaviour
  (the regime not reading the dead band it is given); the eighth is the control on the
  search. `deddb2e` changed no test and moved no count (docs only).
  **`96d9abe`, entry 47, adds
  `tests/test_btc_section_names_what_it_lacked.py`, ten tests** with no fixtures, five
  of them needing `pandas_ta` (pinned engine runs), so ten more with it, five more
  passed and five more skipped without it, and ten more passed in `run_tests.py`, the
  not-run count unmoved; **and changes three tests in two files**, none added or
  removed: `tests/test_btc_degradation_stays_informational.py`'s two failure tests,
  whose BTC-only failure was a missing ADX on the trend readings' second call, a call
  the engine no longer makes, and is now BTC's structure regime, each checking that it
  happened; and `tests/test_fallback_leftovers_are_not_readings.py`'s BTC test, of the
  structure's list where it was the trend readings', renamed with it. Without those
  changes two of the three fail against the new code, one on behaviour (ADX not named,
  as ruled) and one on the count of calls, and the third passes with nothing failing in
  it, which is why it now checks. Docstrings only in `tests/test_no_trend_no_trade.py`.
  From 1077 / 0, 895 / 178 and 1008 / 0 / 0 with 31 not run at `b4c5bce`, counted in the
  Linux sandbox under Python 3.12.3 on `b4c5bce`'s tree and on the applied tree;
  `README.md`'s Tests row and its paragraph "All tests currently pass" brought to the
  new counts in the same commit. Against `b4c5bce`'s code nine of the ten new tests
  fail: seven on behaviour, one on the parse tree (the trend readings are called twice)
  and one on an `ImportError`, `name_missing_readings` being new; the tenth is the
  healthy run, the control. The three changed tests fail there too, on behaviour.
  **`b4c5bce`, entry 42, adds
  `tests/test_a_record_names_its_own_pair.py`, five tests** with no fixtures, two of
  them needing `pandas_ta` (pinned engine runs), so five more with it, three more
  passed and two more skipped without it, and five more passed in `run_tests.py`, the
  not-run count unmoved; **and changes one test,
  `tests/test_explicit_configuration.py`'s
  `test_a_missing_fingerprinted_name_is_recorded_not_dropped`**, whose call of
  `config_snapshot` now names a pair, and which fails against the new code without
  that change on the missing argument, a `TypeError`, not on behaviour; from 1072 / 0,
  892 / 176 and 1003 / 0 / 0 with 31 not run at `4160d27`, counted in the Linux sandbox
  under Python 3.12.3 on `4160d27`'s tree and on the applied tree; `README.md`'s Tests
  row and its paragraph "All tests currently pass" brought to the new counts in the same
  commit. Against `4160d27`'s code all five new tests fail: three on behaviour (the
  record names BLESSUSDT for a decision on another pair, twice, and the two ways of
  running give different `run_hash`es), one on the signature (`config_snapshot` takes
  no pair) and one on the missing argument, a `TypeError`. **`2fed6cd`, `4160d27` and
  `65c3626` change no test and move no count** (docs and backup copies only; counted in
  the Linux sandbox under Python 3.12.3 on `65c3626`'s and `2fed6cd`'s applied trees by
  the sessions that delivered them, and on `4160d27`'s tree by the session that opened
  at 18:54 on 11 December). **`7a4007d` changes one test file,
  `tests/test_run_tests_filter_matching.py`** (entry 74), its three tests the same
  in number and name, each now running a copy of `run_tests.py` in a temporary folder,
  **and moves no count**: the same three at `dbc239d` and on the applied tree, counted
  in the Linux sandbox under Python 3.12.3; `README.md` unchanged. **`dbc239d`
  adds `tests/test_run_tests_counts_argument_tests_apart.py`, five tests** with no
  fixtures, needing no `pandas_ta`, so five more to each count, **and changes one
  test, `tests/test_run_tests_leaves_a_record.py`'s
  `test_a_run_writes_its_finish_time_and_its_counts`**, which pinned the record's five
  fields and its 1 / 1 / 1 and fails against the new code without the change, on
  behaviour; **the 31 errors become 0 errors and 31 not run**; from 1067 / 0, 887 / 176
  and 998 / 0 / 31 at `e0d1870`, counted in the Linux sandbox under Python 3.12.3 on
  the applied tree, and `README.md`'s Tests row and its paragraph "All tests currently
  pass" brought to the new ones in the same commit. **`e0d1870` adds
  `tests/test_fallback_leftovers_are_not_readings.py`, nine tests** with no fixtures,
  five of them needing `pandas_ta` (a pinned engine run), so nine more with it, four
  more passed and five more skipped without it, and nine more passed in
  `run_tests.py`, **and changes one call of `_build_decision_object` in each of five
  test files**, a helper or a call, which now passes the inputs that lost their
  defaults: twenty-four tests run through them, each of which fails against the new
  code without that change on the missing arguments, a `TypeError`, and none on
  behaviour, **and the error count does not move**; from 1058 / 0, 883 / 171 and 989 /
  0 / 31 at `eb0819a`, counted in the Linux sandbox under Python 3.12.3 on the applied
  tree, and `README.md`'s Tests row brought to the new ones in the same commit.
  **`eb0819a` adds
  `tests/test_stop_volatility_state_is_named.py`, six tests** with no fixtures, needing
  no `pandas_ta`, so six more to each count, **and changes eighteen in six files**,
  none new or gone, by their bodies or a helper or list they read: eleven that ran on
  the old default or on "NORMAL" and fail against the new code without the change,
  four that check an old keyword is refused, which now pass the state too, and three
  that pass either way, **and the error count does not move**; from 1052 / 0, 877 / 171
  and 983 / 0 / 31 at `3cbcd36`, counted in the Linux sandbox under Python 3.12.3 on
  the applied tree, and `README.md`'s Tests row brought to the new ones in the same
  commit. **`3cbcd36` adds
  `tests/test_no_format_spec_ends_in_a_field.py`, two tests** with no fixtures, needing
  no `pandas_ta`, so two more to each count, **and the error count does not move**;
  from 1050 / 0, 875 / 171 and 981 / 0 / 31 at `7a78db5`, counted in the Linux sandbox
  under Python 3.12.3 on the applied tree, and `README.md`'s Tests row brought to the
  new ones in the same commit; `7a78db5` changes no test. **`9ae39a1` rewrites
  `tests/test_decision_log_backup.py`, its eight tests replaced by nineteen, and adds
  `tests/test_session_handover_check_backup.py`, seven** — all 26 with no fixtures,
  needing no `pandas_ta` — so eighteen more to each count, **and the error count does
  not move**; from 1032 / 0, 857 / 171 and 963 / 0 / 31 at `31e650b`, counted in the
  Linux sandbox under Python 3.12.3 on the applied tree, and `README.md`'s Tests row
  brought to the new ones in the same commit. **`31e650b` adds one test to
  each** (`tests/test_process_log_is_utf8.py`, no fixtures, needing no `pandas_ta`)
  **and rewrites one** (`test_main_takes_pairs.py`'s failed-pair test, which reads the
  process log as UTF-8 again), **and the error count does not move**; from 1031 / 0,
  856 / 171 and 962 / 0 / 31 at `1e8810a`, counted in the Linux sandbox under Python
  3.12.3 on the applied tree, and `README.md`'s Tests row brought to the new ones in
  the same commit. **Entry 24, `1e8810a`, adds ten
  tests** — `tests/test_a_failed_run_is_recorded.py`'s nine, no fixtures, eight
  needing no `pandas_ta`, and §1(3)'s in `tests/test_panel_prints_only_what_was_computed.py`,
  which needs it — so ten to the first count and to `run_tests.py`'s, eight to the
  second and two to its skips; **it rewrites four** (three that held a refused or
  failed run to writing nothing now hold it to its failure record alone, and
  `test_main_takes_pairs.py`'s failed-pair test, renamed
  `test_a_failed_pair_leaves_its_error_and_the_rest_still_run`) and extends one (the
  malformed-pair test: no failure record either), **and the error count does not
  move**; from 1021 / 0, 848 / 169 and 952 / 0 / 31 at `cfa7b88`, counted in the
  Linux sandbox under Python 3.12.3 on the applied tree, and `README.md`'s Tests row
  brought to the new ones in the same commit. **Entry 20, `cfa7b88`, adds four
  tests to each** (`tests/test_no_regime_has_one_word.py`, no fixtures, needing no
  `pandas_ta`) **and rewrites one** (`test_b7_distance_limits_record_the_regime.py`'s
  `test_unknown_only_where_no_regime_can_be_computed`, to the new word and the regime
  computed), **and the error count does not move**; from 1017 / 0, 844 / 169 and
  948 / 0 / 31 at `c89fdf3`, which changed no test, counted in the Linux sandbox under
  Python 3.12.3 on the applied tree, and `README.md`'s Tests row brought to the new
  ones in the same commit. **Entry 57, `008f27b`, adds six tests to each** (`tests/test_run_tests_leaves_a_record.py`, no fixtures, needing no
  `pandas_ta`; one needs git), **and the error count does not move**; from 1011 / 0,
  838 / 169 and 942 / 0 / 31 at `df011da`, counted in the Linux sandbox under Python
  3.12.3 on the applied tree, and `README.md`'s Tests row brought to the new ones in
  the same commit. **From `008f27b` on, `run_tests.py` writes its counts to
  `.run_tests_cache/last_run.json` on his disk** (entry 57); first read at its landing:
  948 / 0 / 31, `filters` `[]`, finished 18:05:52 on 27 November. **Entries 68 and 70,
  `df011da`, add one test to each** (`tests/test_measure_draft_gaps.py`), from 1010 / 0,
  837 / 169 and 941 / 0 / 31 at `1d57c00`, the error count unchanged. **Entries 45, 46
  and 65, `1d57c00`, add no test and move no count.** **Entry 40, `5acbf80`, adds two
  tests to each**
  (`tests/test_the_engine_names_the_asset_it_runs.py`, no fixtures: one needs
  `pandas_ta` and skips without it, the other reads the parse tree and runs in all
  three), **and the error count does not move**; from 1008 / 0, 836 / 168 and
  939 / 0 / 31 at `49ca50c`, both counted in the Linux sandbox under Python 3.12.3,
  and `README.md`'s Tests row brought to the new ones in the same commit. **B5's
  guard, `49ca50c`, adds four tests to each**
  (`tests/test_engine_refuses_other_timeframes.py`, no fixtures: three need `pandas_ta`
  and skip without it, the fourth reads the source and runs in all three), **and the
  error count does not move**; from 1004 / 0, 835 / 165 and 935 / 0 / 31 at `fef9b4a`,
  both counted in the Linux sandbox under Python 3.12.3. `README.md`'s Tests row,
  which writes the first two and `run_tests.py`'s passed count, is brought to the new
  ones in the same commit. **The BLESS commit adds five tests to each**
  (`tests/test_panel_price_decimals_follow_the_price.py`, no fixtures, needing no
  `pandas_ta`), **and the error count does not move.** **Stage 7 takes one test out of
  each, and the error count does not move:** `tests/test_decision_bar_integrity.py`'s three VWMA tests become two
  (DECISIONS, stage 7's entry), each skipped without `pandas_ta` and run by
  `run_tests.py`; two tests are renamed, which moves no count. Stage 6 moved none of
  the three. **`f6fff24a`, stage 5 of the
  redesign's build, takes the suite from 1061 to 1000, from 873 / 177 to 830 / 166,
  and from 992 / 0 / 31 to 931 / 0 / 31 — the first stage of the redesign to remove
  more tests than it adds, which is what a stage of removals should do.** Minus 61
  in all: **39 with six files deleted whole** —
  `tests/test_volume_agreement.py` (8), `test_trend_direction_source.py` (7),
  `test_engine_core_confidence_score_not_duplicated.py` (3),
  `test_trend_score_has_a_denominator.py` (4),
  `test_validation_score_has_a_denominator.py` (4) and
  `test_indicator_overlap_tool.py` (13), which goes with the tool — and **22 net
  from six surviving files**: `test_no_circular_reasoning.py` 14 → 1 (Item 11's
  thirteen instances go with the paths they guarded; one, on structure's regime,
  survives), `test_summary_names_the_action_reason.py` 10 → 5 (the EV sentence's
  five), `test_round8_f9_claims_match_the_code.py` 10 → 7,
  `test_b4_labels_say_what_is_measured.py` 8 → 7,
  `test_one_name_one_meaning.py` 6 → 5, and
  `test_panel_prints_only_what_was_computed.py` 9 → **10**, the one test this
  stage adds: that the four score lines and the Validation Notes section stay
  removed even on a stale decision object carrying their readings. No new test
  takes a fixture, so the errors stay 31. **The per-file collected count was
  compared against the base tree before delivery**, as it was at stage 4 where it
  caught a real mistake; this time only those twelve files changed count and no
  unrelated test was lost. Forty-four files change, six are deleted and
  `docs/build/indicator_overlap.py` with them; no file is new. From the Linux
  sandbox, Python 3.12.3, pinned requirements, on the patch applied to an autocrlf
  clone of `ebd98e50` at `redesign`. `ebd98e50`, stage 4 of the
  redesign's build, took the suite from 1058 to 1061, from 869 / 178 to 873 / 177,
  and from 990 / 0 / 31 to 992 / 0 / 31: 19 tests in two new files,
  `tests/test_tier_lines.py` (14) and `tests/test_second_pinned_decision.py` (5),
  and 2 in `tests/test_golden_path.py`, against 12 removed with
  `tests/test_entry_score_reconciles.py`, which goes whole, and 6 removed from five
  files — the RSI part's, the two not-measured constants', the ladder's
  trend-strength sentence, F9's trend multiplier and two of ruling 1's three
  sentence tests. None of the new tests takes a fixture, so the errors stay 31;
  three of them run the engine and skip without `pandas_ta`. Nine tests are
  renamed where what they hold survived the change and their name did not.
  **The per-file collected count was compared against the base tree before
  delivery, and caught a real mistake:** removing one test of
  `test_panel_prints_only_what_was_computed.py` by its following definition took
  four unrelated tests with it, all of which passed where they were, so no failing
  test could have shown it. Restored word for word. Twenty existing test files
  change, two are new and one is deleted. From the Linux sandbox, Python 3.12.3,
  pinned requirements, on the patch applied to an autocrlf clone of `5e7e429` at
  `redesign`. `5e7e429`, stage 3 of the redesign's build, took the suite from 1018
  to 1058, from 833 / 174 to 869 / 178, and from 950 / 0 / 31 to 990 / 0 / 31: 40
  tests in one new file, `tests/test_gates_6_to_8.py`, none taking a fixture; four
  of them run the engine and skip without `pandas_ta`. `c012e5b`, stage 2 of the
  redesign's build, took the suite from 1009 to 1018, from 833 / 165 to 833 / 174,
  and from 941 / 0 / 31 to 950 / 0 / 31: 12 tests in one new file,
  `tests/test_direction_is_the_slow_trends_side.py`, 5 more in three files
  (`test_plan_direction_and_side.py` 2, `test_b9_btc_supertrend_is_read_directly.py`
  2, `test_golden_path.py` 1) and 8 fewer in three (`test_bias_label.py` 4,
  `test_minimum_bias_strength.py` 2, `test_neutral_bias_prints_no_plan.py` 2), none
  taking a fixture, so the errors stay 31. Without `pandas_ta` as many pass as
  before and nine more skip. Fifteen existing test files change and one is new. From the Linux
  sandbox, Python 3.12.3, pinned requirements, on the patch applied to an autocrlf
  clone of `6038283` at `redesign`. `6038283`, stage 1 of the
  redesign's build, added 32 tests in three new files, none taking a fixture, so each
  count rose by 32 and the errors stayed 31; it changed five existing test files
  (three assertions on the frame's columns, two set-ups that write pinned files) and
  `tests/conftest.py`'s list of modules, and removes no test. From the Linux sandbox, Python 3.12.3,
  pinned requirements, on the patch applied to an autocrlf clone of `696af24`
  checked out at `redesign`; before the change that clone gave 977, 801 / 165 and
  909 / 0 / 31. Of the 32, on the code before it: 13 fail by assertion, the 9 of
  `test_compared_value_text.py` cannot be collected (the module is new, which proves
  only that), and 10 pass. `696af24` changed no test, and the three counts held: from
  the Linux sandbox, Python 3.12.3, pinned requirements, on an
  autocrlf clone of `a3c863e`, in a second worktree of that clone, and on the patch
  applied to another clone. `a3c863e` changed
  no test, and the three counts held: from the Linux sandbox, on the patch applied to
  an autocrlf clone of `dac70c1`; its pytest step ran on Windows after
  the apply (read off his disk by this session: the cache was written at 07:48:42 on
  12 November, after its files were written at 07:45:14; its `lastfailed` is
  `{}`), and Viktor went on to the commit. `dac70c1` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `6df23f4` and on the patch applied to another; its pytest step ran on Windows after
  the apply (read off his disk by the session of 12 November: the cache was written at 11:13:12 on
  11 November, after its four files were written at 11:10:10; its `lastfailed` is
  `{}`), and Viktor went on to the commit. `6df23f4` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `b26e5c7` and on the patch applied to another; its pytest step ran on Windows after
  the apply (read off his disk by the session of 10:30: the cache was written at 10:53:16 on
  11 November, after its four files were written at 10:50:15; its `lastfailed` is
  `{}`), and Viktor went on to the commit. `b26e5c7` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `66b5c50` and on the patch applied to another; its pytest step ran on Windows after
  the apply (read off his disk by the session of 10:30: the cache was written at 10:19:33 on
  11 November, after its four files were written at 10:16:01; its `lastfailed` is
  `{}`), and Viktor went on to the commit. `66b5c50` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `a9b83a9` and on the patch applied to another; its pytest step ran on Windows after
  the apply (read off his disk by the session of 09:41: the cache was written at 10:00:09 on
  11 November, after its four files were written at 09:56:47; its `lastfailed` is
  `{}`), and Viktor went on to the commit. `a9b83a9` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `9cc48d7` and on the patch applied to another; its pytest step ran on Windows after
  the apply (read off his disk by the session of 09:41: the cache was written at 09:26:30 on
  11 November, after its four files were written at 09:23:24; its `lastfailed` is
  `{}`), and Viktor went on to the commit. `9cc48d7` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `4cdad4e` and on the patch applied to another; its pytest step ran on Windows after
  the apply (read off his disk by the session of 08:55: the cache was written at 08:48:39 on
  11 November, after its three files were written at 08:45:30; its `lastfailed` is
  `{}`), and Viktor went on to the commit. `4cdad4e` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `a60d66b` and on the patch applied to another; its pytest step ran on Windows after
  the apply (read off his disk by the session of 01:21: the cache was written at 02:43:39 on
  10 November, after `docs/PHASE7_NEXT.md` and `docs/PHASE7_HISTORY.md` were written at
  02:40:08; its `lastfailed` is `{}`), and Viktor went on to the commit. `a60d66b` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `e4363d5` and on the patch applied to another; its pytest step ran on Windows after
  the apply (by the record of the session of 14:03: the cache on his disk was written
  at 13:17:51 on 9 November, after its three files were written at 13:14:28; its
  `lastfailed` is `{}`), and Viktor went on to the commit. `e4363d5` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `6bb82cc` and on the patch applied to another; its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 12:23:59 on 9 November, after its
  three files were written at 12:20:25; its `lastfailed` is `{}`), and Viktor went on
  to the commit. `6bb82cc` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `82b824d` and on the patch applied to another; its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 09:07:19 on 9 November, after its
  four files were written at 09:02:13; its `lastfailed` is `{}`), and Viktor went on
  to the commit. `82b824d` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `340ee8d` and on the patch applied to another; its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 08:00:07 on 9 November, after its
  four files were written at 07:55:44; its `lastfailed` is `{}`), and Viktor went on
  to the commit. `340ee8d` added two
  tests, both in `tests/test_measure_draft_gaps.py`, neither with a fixture nor needing
  `pandas_ta`, and the three counts moved by two each, as predicted, from 975, 799 / 165
  and 907 / 0 / 31: from the Linux sandbox, on the patch applied to an autocrlf clone
  of `7dac328`; its pytest step ran on Windows after the apply (the cache on his disk
  was rewritten at 06:09:00 on 8 November, after its eight files were written at
  06:05:50, and holds both new tests' ids; its `lastfailed` is `{}`), and Viktor went
  on to the commit. `7dac328` changed no test, and the
  three counts held: from the Linux sandbox, on an autocrlf clone of `9db4ae2` and on
  the patch applied to another; its pytest step ran on Windows after the apply (the
  cache on his disk was rewritten at 22:39:23 on 7 November, after its four files were
  written at 22:36:08; its `lastfailed` is `{}`), and Viktor went on to the commit.
  `9db4ae2` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `82ea40e` and on the patch applied to another; its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 21:08:45 on 7 November, after its
  four files were written at 21:05:20; its `lastfailed` is `{}`), and Viktor went on
  to the commit. `82ea40e` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `b874ec1` and on the patch applied to another; its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 20:08:26 on 7 November, after its
  four files were written at 20:05:15; its `lastfailed` is `{}`), and Viktor went on
  to the commit. `b874ec1` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `542085f` and on the patch applied to another; its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 19:14:59 on 7 November, after its
  three files were written at 19:11:49; its `lastfailed` is `{}`), and Viktor went on
  to the commit. `542085f` changed
  no test, and the three counts held: from the Linux sandbox, on an autocrlf clone of
  `a11ffc4` and on the patch applied to another; its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 07:16:39 on 7 November, after its
  three files were written at 07:13:35; its `lastfailed` is `{}`), and Viktor went on
  to the commit. `a11ffc4` changed
  one test file and added and removed no test, and the three counts held: from the
  Linux sandbox, on an autocrlf clone of `94b7e96` and on the patch applied to another;
  its pytest step ran on Windows after the apply (the cache on his disk was rewritten
  at 06:24:10 on 7 November, after its seven files were written at 06:20:40, and holds
  the renamed test's id; its `lastfailed` is `{}`), and Viktor went on to the commit.
  `94b7e96` changed no test, and the three counts held:
  from the Linux sandbox, on an autocrlf clone of `4ab59d7` and on the patch applied to
  another; its pytest step ran on Windows after the apply (the cache on his disk was
  rewritten at 04:54:00 on 7 November, after its three files were written at
  04:50:39; its `lastfailed` is `{}`), and Viktor went on to the commit. `4ab59d7` added `tests/test_count_forward_measurement.py`, 24 tests, none taking a
  fixture and none needing `pandas_ta`, so each passed count moved by 24 and the error
  count held: from the Linux sandbox, the patch applied to an autocrlf clone of
  `706e858`; its pytest step ran on Windows after the apply (the cache on his disk was
  rewritten at 04:18:33 on 7 November, after its seven files were written at
  04:14:59, and holds the 24 new tests' ids; its `lastfailed` is `{}`), and Viktor
  went on to the commit. `706e858` changed no test, and the three counts held: run
  again on an autocrlf clone of it in the sandbox of the session from 01:13, 951,
  775 / 165 and 883 / 0 / 31; its pytest step ran on Windows after the apply (the cache on his disk
  was rewritten at 00:55:55 on 7 November, after its four files were written at
  00:52:46; its `lastfailed` is `{}`), and Viktor went on to the commit. `bc250fc`
  changed no test, and the three counts held: from the Linux sandbox, the patch
  applied to an autocrlf clone of `a0ca299`; its pytest step ran on Windows after the
  apply (the cache on his disk was rewritten at 00:14:46 on 7 November, after its four
  files were written at 00:11:22), and Viktor went on to the commit (this file at
  `706e858` still gave `bc250fc`'s sentence here as the commit's own). `a0ca299`
  changed no test, and
  the three counts held: from the Linux sandbox, the patch applied to an autocrlf
  clone of `0a518fd`; its pytest step ran on Windows after the apply (the cache on his
  disk was rewritten at 23:31:58 on 6 November, after its four files were written at
  23:28:49; its `lastfailed` is `{}`), and Viktor went on to the commit. `0a518fd`
  changed no test, and
  the three counts held: from the Linux sandbox, the patch applied to an autocrlf
  clone of `f8805a6`; its pytest step ran on Windows after the apply (the cache on his
  disk was rewritten at 22:52:33 on 6 November, after its four files were written at
  22:49:08; its `lastfailed` is `{}`), and Viktor went on to the commit. `f8805a6`
  changed no test, and
  the three counts held: from the Linux sandbox, the patch applied to an autocrlf
  clone of `b990c93`; its pytest step ran on Windows after the apply (the cache on his
  disk was rewritten at 02:48:04 on 4 November, after its five files were written at
  02:45:01; its `lastfailed` is `{}`), and Viktor went on to the commit. `b990c93` added
  `tests/test_check_history_move.py`, 18 tests, none taking a fixture and none needing
  `pandas_ta`, so each passed count moved by 18 and the error count held: from the
  Linux sandbox, Python 3.12.3, pinned requirements, the patch applied to an autocrlf
  clone of `7b93769`; its pytest step ran on Windows after the apply (the cache on his
  disk was rewritten at 01:29:41 on 4 November, after its eight files were written at
  01:26:14–01:26:15, and holds the 18 new tests' ids; its `lastfailed` is `{}`), and
  Viktor went on to the commit. `7b93769` changed no test, and the three counts held: from the
  Linux sandbox, Python 3.12.3, pinned requirements, the patch applied to an autocrlf
  clone of `5fe8522`; its pytest step ran on Windows after the apply (the cache on his
  disk was rewritten at 17:14:28 on 3 November, after its three files were written at
  17:10:53, and its `lastfailed` is `{}`), and Viktor went on to the commit.
  `5fe8522` replaced the guard's
  two snapshot controls with four controls of the hook (entry 59), none taking a
  fixture and none needing `pandas_ta`, so each passed count moved by 2 and the error
  count held: from the Linux sandbox, Python 3.12.3, pinned requirements, the patch
  applied to an autocrlf clone of `7ff8128`, each of the three runs made while a
  separate process, started without the suite's environment, appended to a real
  `logs/` in the clone every 2 seconds — the scheduled task's stand-in. The same
  stand-in against `7ff8128` itself gives `run_tests.py` 862 / 1 / 31, the failure
  the guard's, as on 2 November. On Windows his first pytest run gave 932 / 1, the
  capitalised control's expectation Linux-only (entry 59); the second patch fixed
  the control, and the counts above are the predicted ones after it. Its pytest step
  ran on Windows after the second apply (the cache on his disk was rewritten at
  16:43:14 on 3 November, 3 minutes 29 seconds after the second patch's files were
  written, at 16:39:44, and holds the four new controls' ids, and its `lastfailed`,
  rewritten at the same time, is `{}`, so that run recorded no failure), and Viktor
  went on to the commit, which confirms 933 by proceeding. `7ff8128`
  changed no test, and the three counts held:
  from the Linux sandbox, Python 3.12.3, pinned requirements, the patch applied to an
  autocrlf clone of `1b82ed0`. Its pytest step ran on Windows after the apply (the
  cache on his disk was rewritten at 19:12:31 on 2 November, 8 minutes 30 seconds
  after its files were written, at 19:04:01, and its `lastfailed` was left as it was,
  `{}`, so that run recorded no failure), and Viktor went on to the commit, which
  confirms 931 by proceeding. `1b82ed0` added 20 tests, none
  taking a fixture and none needing `pandas_ta`, so each passed count moved by 20 and
  the error count held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `e939734`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 18:00:23 on 2 November, 4 minutes
  13 seconds after its files were written, at 17:56:11, and holds the 20 new tests'
  ids, and its `lastfailed` was left as it was, `{}`, so that run recorded no failure),
  and Viktor went on to the commit, which confirms 931 by proceeding. **Its
  `run_tests.py` step deviated, and he reported it:** the first run gave 862 passed /
  1 failed / 31 errors, the failure
  `tests/test_real_log_directory_untouched.py::test_the_real_log_directory_was_not_written_to_or_deleted`,
  because the scheduled run of 18:05 appended a record to AEROUSDT's, ETHUSDT's,
  SOLUSDT's, XRPUSDT's and BNBUSDT's decision logs — the last written at 18:05:39.5 —
  after conftest took its snapshot and before the guard read the directory, which it
  did before DOGEUSDT's, at 18:05:43.8 (the landing record's account; the mtimes read
  off his disk in this session agree). His re-run gave 863 / 0 / 31, as predicted. No
  test reached the real record: each of the ten logs gained exactly one record since
  22:05 on 1 November, the scheduled run's own. The guard cannot tell the two apart
  (entry 59). `e939734` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `7c23886`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten 3 minutes 21 seconds after the apply,
  and its `lastfailed` was `{}`, so that run recorded no failure), and Viktor went on to
  the commit, which confirms 911 by proceeding. `7c23886` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `d6fba83`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 11:12:02 on 2 November, 2 minutes
  59 seconds after its files were written, at 11:09:03, and its `lastfailed` was left as
  it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `d6fba83` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `e8b42b8`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 23:06:25 on 1 November, 3 minutes
  30 seconds after its files were written, at 23:02:55, and its `lastfailed` was left as
  it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `e8b42b8` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `e69d5bb`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 22:32:30 on 1 November, 3 minutes
  24 seconds after its files were written, at 22:29:06, and its `lastfailed` was left as
  it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `e69d5bb` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `f6aa126`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 18:56:49 on 1 November, 3 minutes
  18 seconds after its files were written, at 18:53:31, and its `lastfailed` was left as
  it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `f6aa126` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `e748b0b`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 18:16:21 on 1 November, 3 minutes
  27 seconds after its files were written, at 18:12:55, and its `lastfailed` was left as
  it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `e748b0b` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `248037d`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 17:29:13 on 1 November, 3 minutes
  29 seconds after its files were written, at 17:25:43, and its `lastfailed` was left as
  it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `248037d` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `8c810b1`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 16:15:16 on 1 November, 3 minutes
  18 seconds after its files were written, at 16:11:58, and its `lastfailed` was left as
  it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `8c810b1` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `6d073f9`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 15:44:32 on 1 November, 3 minutes
  1 second after its files were written, at 15:41:31, and its `lastfailed` was left as
  it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `6d073f9` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `b233c4a`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 00:02:42 on 1 November, 3 minutes
  40 seconds after its files were written, at 23:59:01 on 31 October, and its
  `lastfailed` was left as it was, `{}`, so that run recorded no failure), and Viktor
  went on to the commit, which confirms 911 by proceeding. `b233c4a` changed no test,
  and the three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements,
  the patch applied to an autocrlf clone of `d7d3ae0`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 02:19:19 on 31 October, 3 minutes
  21 seconds after its files were written, at 02:15:58, and its `lastfailed` was left
  as it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `d7d3ae0` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `a2ca918`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 01:15:16 on 31 October, 3 minutes
  15 seconds after its files were written, at 01:12:01, and its `lastfailed` was left
  as it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `a2ca918` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `3dbd8dc`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 15:19:41 on 29 October, 3 minutes
  25 seconds after its files were written, at 15:16:15, and its `lastfailed` was left
  as it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `3dbd8dc` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `fad0588`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 14:14:04 on 29 October, 3 minutes
  3 seconds after its files were written, at 14:11:01, and its `lastfailed` was left
  as it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `fad0588` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `134f85b`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 15:08:39 on 28 October, 2 minutes
  55 seconds after its files were written, at 15:05:44, and its `lastfailed` was left
  as it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `134f85b` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `713e084`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 19:24:25 on 27 October, 2 minutes
  55 seconds after its files were written, at 19:21:30, and its `lastfailed` was left
  as it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `713e084` changed no test, and the
  three counts held: from the Linux sandbox, Python 3.12.3, pinned requirements, the
  patch applied to an autocrlf clone of `a1c4218`. Its pytest step ran on Windows after
  the apply (the cache on his disk was rewritten at 18:20:10 on 27 October, 3 minutes
  22 seconds after its files were written, at 18:16:48, and its `lastfailed` was left
  as it was, `{}`, so that run recorded no failure), and Viktor went on to the commit,
  which confirms 911 by proceeding. `a1c4218`
  added 11 tests, none taking a fixture or needing `pandas_ta`: pytest rose by 11 in
  both configurations, and `run_tests.py` passed 11 more with its error count
  unchanged: from the Linux sandbox, Python 3.12.3, pinned requirements, the patch
  applied to an autocrlf clone of `b8f88d8`. Its pytest step ran on Windows after the
  apply (the cache on his disk was rewritten at 14:36:56 on 27 October, 2 minutes 53
  seconds after its files were written, at 14:34:03, and holds the ids of its 11 new
  tests, and its `lastfailed` was left as it was, `{}`, so that run recorded no
  failure), and Viktor went on to the commit, which confirms 911 by proceeding.
  `b8f88d8` changed no test, and the three counts held: from the Linux sandbox, Python 3.12.3,
  pinned requirements, the patch applied to an autocrlf clone of `0d86fda`. Its pytest
  step ran on Windows after the apply (the cache on his disk was rewritten at 12:16:35
  on 27 October, 2 minutes 52 seconds after its files were written, at 12:13:43, and
  its `lastfailed` was left as it was, `{}`, so that run recorded no failure), and
  Viktor went on to the commit, which confirms 900 by proceeding. `0d86fda` changed no
  test, and the three counts
  held: from the Linux sandbox, Python 3.12.3, pinned requirements, the patch applied
  to an autocrlf clone of `78204ff`. Its pytest step ran on Windows after the apply
  (the cache on his disk was rewritten at 10:26:32 on 27 October, 2 minutes 48 seconds
  after its files were written, at 10:23:44, and its `lastfailed` was left as it was,
  `{}`, so that run recorded no failure), and Viktor went on to the commit, which
  confirms 900 by proceeding. `78204ff` changed no test, and the three counts
  held: from the Linux sandbox, Python 3.12.3, pinned requirements, the patch applied
  to an autocrlf clone of `3d7e6cb`. Its pytest step ran on Windows after the apply
  (the cache on his disk was rewritten at 19:29:40 on 26 October, 2 minutes 49 seconds
  after its files were written, at 19:26:51, and its `lastfailed` was left as it was,
  `{}`, so that run recorded no failure), and Viktor went on to the commit, which
  confirms 900 by proceeding. `3d7e6cb` added one test, taking no fixture and
  not needing `pandas_ta`: pytest rose by 1 in both configurations, and `run_tests.py`
  passes 1 more with its error count unchanged: from the Linux sandbox, Python 3.12.3,
  pinned requirements, the patch applied to an autocrlf clone of `9862568`. Its pytest
  step ran on Windows after the apply (the cache on his disk was rewritten at 18:30:11
  on 26 October, 5 minutes 8 seconds after its files were written, at 18:25:03, and
  holds the new test's id, and its `lastfailed` was left as it was, `{}`, so that run
  recorded no failure), and Viktor went on to the commit, which confirms 900 by
  proceeding. `9862568`
  added one test, taking no fixture and not needing `pandas_ta`: pytest rose by 1 in
  both configurations, and `run_tests.py` passes 1 more with its error count unchanged:
  from the Linux sandbox, Python 3.12.3, pinned requirements, the patch applied to an
  autocrlf checkout of `b387c03` made from his repository's objects. Its pytest step
  ran on Windows after the apply (the cache on his disk was rewritten at 11:12:15 on
  26 October, 3 minutes 28 seconds after its files were written, at 11:08:47, and
  holds the new test's id, and its `lastfailed` was left as it was, `{}`, so that run
  recorded no failure), and Viktor went on to the commit, which confirms 899 by
  proceeding. `b387c03` added one test, taking no fixture and not
  needing `pandas_ta`: pytest rose by 1 in both configurations, and `run_tests.py`
  passes 1 more with its error count unchanged: from the Linux sandbox, Python 3.12.3,
  pinned requirements, the patch applied to an autocrlf clone of `89d2367`. Its pytest
  step ran on Windows after the apply (the cache on his disk was rewritten at 19:13:22
  on 25 October, 2 minutes 54 seconds after its files were written, at 19:10:28, and
  holds the new test's id, and its `lastfailed` was left as it was, `{}`, so that run
  recorded no failure), and Viktor went on to the commit, which confirms 898 by
  proceeding. `89d2367` changed no test, and the three counts held: from the Linux
  sandbox, Python 3.12.3,
  pinned requirements, the patch applied to an autocrlf clone of `ad34c02`. Its pytest
  step ran on Windows after the apply (the cache on his disk was rewritten at 17:30:51
  on 25 October, 4 minutes 49 seconds after its files were written, at 17:26:02, and
  its `lastfailed` was left as it was, `{}`, so that run recorded no failure), and
  Viktor went on to the commit, which confirms 897 by proceeding. `ad34c02` added one
  test, taking no fixture and not
  needing `pandas_ta`: pytest rose by 1 in both configurations, and `run_tests.py`
  passes 1 more with its error count unchanged: from the Linux sandbox, Python 3.12.3,
  pinned requirements, the patch applied to an autocrlf clone of `34d8e3b`. Its pytest
  step ran on Windows after the apply (the cache on his disk was rewritten at 21:39:04
  on 24 October, 4 minutes 45 seconds after its files were written, at 21:34:19, and
  holds the new test's id, and its `lastfailed` was left as it was, `{}`, so that run
  recorded no failure), and Viktor went on to the commit, which confirms 897 by
  proceeding. `34d8e3b`
  changed no test; its pytest step ran on Windows after the apply (the cache on his
  disk was rewritten at 20:09:00 on 24 October, 2 minutes 51 seconds after its file was
  written, at 20:06:09, and its `lastfailed` was left as it was, `{}`, so that run
  recorded no failure), and Viktor went on to the commit, which confirms 896 by
  proceeding.
  `d410bfa` added 13 tests, none taking a fixture, two needing `pandas_ta`: pytest rose
  by 13 with it, by 11 passed and 2 skipped without it, and `run_tests.py` passes 13
  more with its error count unchanged: from the Linux sandbox, Python 3.12.3, pinned
  requirements, the patch applied to the tree of `9f2f3d7`. Its two test steps ran on
  Windows only after its commit and push, at Claude's request: the pytest cache on his
  disk was rewritten at 19:43:56 on 24 October and holds the 13 new tests' ids, and
  Viktor reported "Done. All good." to a request to stop only if a count differed, which
  confirms 896 and 828 / 0 / 31. `9f2f3d7` changed no test; its pytest step ran on
  Windows after the
  apply (the cache on his disk was rewritten at 18:50:42 on 24 October, 3 minutes
  19 seconds after its file was written, at 18:47:23), and Viktor went on to the
  commit, which confirms 883 by proceeding. `d508b29` added ten tests, none taking a
  fixture and none needing `pandas_ta`, and
  made that test, parametrized over three files, one test that takes no argument:
  pytest rose by 8 in both configurations (3 ids become 1), `run_tests.py` passes 11
  more — the ten, and the test it had counted as a fixture error and never run — and
  its error count fell by that one: from the Linux sandbox, Python 3.12.3, pinned
  requirements, the patch applied to an autocrlf clone of `e88e0dd`. Its pytest step
  ran on Windows after the apply: the cache on his disk was rewritten at 08:32:13 on
  21 October, 2 minutes 49 seconds after its files were written, at 08:29:24, and holds
  the new tests' ids; Viktor went on to the commit, which confirms 883 by proceeding.
  `e88e0dd` and `ed005a0` each changed the body of one test, which takes no
  fixture; `8360923` changed comments and
  docstrings in five test files and `run_tests.py` and no test's code; `391c338`,
  `aa9e7ac`, `d2dddf7`, `8311167`, `fbd7877`, `a48d9e5`, `8d5d64a` and `a235783`
  changed no test; and the pytest step of each ran on Windows after its apply — the
  cache on his disk was rewritten at 14:04:12 on 20 October, 4 minutes 36 seconds after
  `e88e0dd`'s files were written, at 11:42:14, 4 minutes 16 seconds after
  `ed005a0`'s files were written, at 10:47:55, 3 minutes
  31 seconds after `8360923`'s files were written, at 09:00:34, 2 minutes 53 seconds
  after `391c338`'s files were written, at 11:45:34 on 19 October, 2 minutes
  51 seconds after `aa9e7ac`'s
  files were written, at 09:54:44, 2 minutes 55 seconds after `d2dddf7`'s, at 08:05:56,
  3 minutes 1 second after `8311167`'s, at
  05:22:59 on 18 October, 4 minutes 8 seconds after `fbd7877`'s, at 18:15:11 on
  17 October, 3 minutes 5 seconds after `a48d9e5`'s, at 17:12:10, 3 minutes
  38 seconds after `8d5d64a`'s, and at 16:31:18, 3 minutes 43 seconds after
  `a235783`'s — and Viktor went on to each commit, which confirms 875 by proceeding.
  `0491b84`
  added 9 tests, none taking a fixture and every one needing `pandas_ta` (each runs the
  engine): the first and third counts rose by 9, the skips by 9, and the error count
  held. Its pytest step ran on Windows after each of its two patches: the cache on his
  disk was rewritten at 13:17:44, 3 minutes 40 seconds after the first patch's files
  were written, and again at 13:54:08, and holds the 9 new ids; Viktor reported no
  difference from the predictions. `67f6ec1` changed no test; its pytest
  step ran on Windows after the apply — the cache on his disk was rewritten at
  10:11:43, 3 minutes 23 seconds after the files were written — and Viktor went on to
  the commit, which confirms the predicted 866 by proceeding. `d3188f2` changed no test
  either. Its pytest step ran on Windows after the apply: the
  cache on his disk was rewritten at 09:18:24, 2 minutes 39 seconds after the files
  were written, and Viktor went on to the commit, which confirms the predicted 866 by
  proceeding. `78ea37d` added 25 tests, none taking a fixture and none needing
  `pandas_ta`, so each count rose by 25 and the error count held. `78ea37d`'s pytest
  step ran on Windows after the apply (its cache holds the 25 new ids), and Viktor
  reported no difference from the predicted 866 or 795 / 0 / 32. `36de35d`'s were 841;
  676 / 154; 770 / 0 / 32, the same as `f00bef6`'s; whether its pytest step ran is not
  checked
  (docs only). `f00bef6`
  added no test and changed 3: the golden coverage test, which has run without
  `pandas_ta` since then (hence 675 / 155 to 676 / 154), the non-finite test and the
  SuperTrend level test. Its pytest step ran on Windows after the apply: the cache on
  his disk was rewritten at 16:20:45 on 15 October, 2 minutes 44 seconds after the
  files were written. `run_tests.py` leaves no trace. `9ea1cf3`'s were 841; 675 / 155;
  770 / 0 / 32. `64ad625`'s were 831;
  668 / 152; 760 / 0 / 32. `d77a8c4`'s were 826; 668 / 147; 755 / 0 / 32.
  `22a9a35`'s were 821; 663 / 147; 750 / 0 / 32.
  `69c92d6`'s were 813; 656 / 146; 742 / 0 / 32. `797bdc9`'s
  were 808; 651 / 146; 737 / 0 / 32. `ef65f46`'s test steps were skipped at the time,
  then run on Windows at 09:06 on 12 October: both matched (792; 721 / 0 / 32). One test,
  `test_the_commit_messages_up_to_the_tag_are_round_7s_to_the_byte`, runs `git log` up
  to the tag `round7-sent-2026-09-30`: it needs the tag, which a full clone has.
- **Engineering Notes:** through Entry #362 (v1.48), which covers `0259ad1`; **six commits are
  behind, `d13f2ba`, `1498e36`, `8068bc8`, `dbce477`, `69409f6` and the one that writes this line.** v1.48 is `cfc1726`, which as a regeneration has no
  entry. It covers the nineteen commits from `45c8257` to `0259ad1`, one entry each, the
  second of two batches; the backup commit `fd1d53f` has an entry of its own. Each is written
  from its commit's own message, read whole in the session of 08:25 on 24 December; no DECISIONS
  entry was read for them, and none is re-checked against the code or the running engine.
  `code_hash` was computed on every one of the nineteen trees under Python 3.12.10 (Linux
  sandbox), and every value is its commit's message's; four moves, and neither golden fixture
  changed in the range. **v1.47** is `9adadc9`, which as a regeneration has no entry. It covers the
  nineteen commits from `2fed6cd` to `7c8c799`, one entry each, the first of two batches; the
  two backup commits, `4160d27` and `fc2d4d1`, have an entry of their own as `7a78db5` did.
  Each is written from its commit's own message, read whole in the session of 07:35 on
  24 December; no DECISIONS entry was read, and none is re-checked against the code or the
  running engine. `code_hash` was computed on every one of the nineteen trees under Python
  3.12.10 (Linux sandbox), and every value is its commit's message's.
  **v1.46** is `65c3626`, which as
  the regeneration has no entry (a commit that regenerates the Notes cannot cover itself, Entry #144); every
  later commit adds one until the next regeneration. It covers the ten commits from
  `cfa7b88` to `7a4007d`, one entry each: `cfa7b88`, entry 20, `1e8810a`, entry 24,
  `31e650b`, the process log in UTF-8, `9ae39a1`, the backup reshaped, `7a78db5`, the
  first backup commit, Viktor's, with an entry of its own because every commit gets
  one (Claude's call, his to reverse), `3cbcd36`, `code_hash` one value under both
  interpreters, `eb0819a`, entry 29, `e0d1870`, entry 33, `dbc239d`, entry 35, and
  `7a4007d`, entry 74. Each is written from its commit's own message, read whole in the
  session of 15:50 on 9 December, and #319 from its diff too; no DECISIONS entry was
  read. None is re-checked against the code or the running engine; no live record was
  re-read, except `run_tests.py`'s record and the reflogs #324 names, read off his
  disk that session. `code_hash` was recomputed under Python 3.12.3 on `c89fdf3` and
  the ten trees, and every value matched its commit's message: `5201eac6…` at
  `c89fdf3`, `dee608e4…` at `cfa7b88`, `772f029f…` at `1e8810a`, `290a3e9c…` at
  `31e650b`, `36d84f7f…` at `9ae39a1` (unchanged at `7a78db5`; his 3.12.10 recorded
  `362082f2…`, Entry #320), `2f749fd3…` at `3cbcd36`, `693bb82f…` at `eb0819a`,
  `8f3a0e95…` at `e0d1870` and `5dc60b70…` at `dbc239d` (unchanged at `7a4007d`),
  eight moves; neither golden fixture changed in the range, read from git log of the
  fixtures. The PDF's extracted text differs from v1.45's only by the ten entries and
  the v1.46 row, with the Document History's header line repeated on the row's new
  page, footers and page numbers aside (231 pages to 242; pages 1 to 210 identical);
  v1.45's script rebuilt unchanged first gave the committed v1.45 text exactly. Linux
  sandbox, Python 3.12.3, reportlab 5.1.2. Pages 211, 220 and 242 were rendered and
  looked at; the others were read as extracted text only.
  v1.45, at `c89fdf3`, which is the regeneration and has none, covers the
  eight commits from `9708a35` to `008f27b`, one entry each, each written from its
  commit's own message, read whole in the session of 18:36 on 27 November; the
  DECISIONS entry `fef9b4a` files was read by its heading and in part, not whole. None
  is re-checked against the code or the running engine, except #307's sentence on the
  4h guard, read in the Portfolio Document's script at `9708a35` (the Portfolio
  Document, below); no live record was re-read, except `run_tests.py`'s record and the
  reflogs #314 names, read off his disk that session. `code_hash` was recomputed under
  Python 3.12.3 on `a2fd788` and the eight trees, and every value matched its commit's
  message: `10402051…` through `fef9b4a`, `34a008c8…` at `49ca50c`, `4fa7c278…` at
  `5acbf80`, `041a3d1a…` at `1d57c00` (unchanged at `df011da`) and `5201eac6…` at
  `008f27b`, four moves; neither golden fixture changed in the range, read from git
  log of the fixtures. The PDF's extracted text differs from v1.44's only by the eight
  entries and the v1.45 row, footers and page numbers aside (223 pages to 231; pages 1
  to 203 identical); v1.44's script rebuilt unchanged first gave the committed v1.44
  text exactly. Linux sandbox, Python 3.12.3, reportlab 5.1.2. Pages 204 and 231 were
  rendered and looked at; the others were read as extracted text only. This bullet
  said none was behind from `9708a35` to
  `fef9b4a`, which did not bring it current; corrected by `49ca50c`.
  v1.44, at `a2fd788`, which is the regeneration and has none, covers
  the eighteen commits from `9cc48d7` to `e022337`, one entry each, rebuilt once over the
  redesign's whole build after the merge, as Claude's reading of the batching rule put
  it, Viktor's to reverse. The Notes had stood eighteen behind, not rebuilt since before
  stage 1; the count stood at eleven through stages 4 and 5, which did not bring it
  current, corrected on 17 November, on Viktor's opening message. The gap
  left by v1.36 was closed in four regenerations: v1.37 at `f8805a6` covered `e7a94d1`
  to `eb86846`, v1.38 at `0a518fd` `c2b07fb` to `67f6ec1`, v1.39 at `a0ca299` `0491b84`
  to `b8f88d8`, and v1.40 at `bc250fc` `a1c4218` to `0a518fd`. v1.41, at `9db4ae2`,
  covered the seven commits `706e858` to `82ea40e`, v1.42, at `82b824d`, the two
  commits `7dac328` and `340ee8d`, and v1.43, at `4cdad4e`,
  covers the three commits `6bb82cc`, `e4363d5` and `a60d66b`, one entry each, and
  v1.44 the eighteen above.
  `bc250fc`, `9db4ae2`, `82b824d`, `4cdad4e`, `a2fd788` and `c89fdf3` are
  regenerations and have none (a commit that regenerates the Notes cannot cover itself,
  Entry #144). Every later commit adds one until the next regeneration. Batched, by the
  15 September rule. Each of v1.44's entries is written from its commit's own message,
  read whole in the session of 15:42 on 22 November; the DECISIONS entries those commits
  file were read by their headings and in part, not each one whole. None is re-checked
  against the code or the running engine, and no live record was re-read, except the
  worktree's removal and the local branch's deletion, which Entry #306 names and that
  session read off his disk. `code_hash` was recomputed under Python 3.12.3 on `4cdad4e`
  and the eighteen trees, and every value matched its commit's message: `816d4951…`
  through `696af24`, then `a3d499df…`, `43d15cbb…`, `b8afef79…`, `322cdf66…`,
  `85c4c826…` (unchanged at `4d2a036a`), `c4e45d7a…` (unchanged at `4eb71aa` and
  `7034af1`) and `10402051…`, seven moves. The golden fixture was re-baselined seven
  times in the range and `golden_trade_decision.json` added at `ebd98e50` and
  re-baselined three times, read from git log of the fixtures. The PDF's extracted text
  differs from v1.43's only by the eighteen entries and the v1.44 row, footers and page
  numbers aside, compared word by word (209 pages to 223); v1.43's script at `e022337`
  rebuilt first gave the committed v1.43 text exactly. Linux sandbox, reportlab 5.1.0.
  One page of the new entries was rendered and looked at; the others were read as
  extracted text only.
- **Portfolio Document and AI-Attribution Statement:** both current with their scripts.
  The Portfolio Document's sentence on the default pair, out of date from `85e7fe3`, is
  current again since `45c8257`: it gives BLESSUSDT. Whether the rest of its text still
  matches the engine after waves 3 and 4 is not checked (24 December). It names Ergo 1.0 as the
  next auditor since `d13f2ba`.
  The Attribution Statement's script and PDF last changed at `923afaf` (this bullet
  said they "change in the commit that writes this line" from `fef9b4a` to `5acbf80`;
  corrected on 26 November); its script rebuilt unchanged first gave the committed PDF's extracted text exactly
  (Linux sandbox, Python 3.12.3, reportlab 5.1.0). The Portfolio Document's script and
  PDF last changed at `9708a35`. Both scripts, rebuilt unchanged at `008f27b` (Linux
  sandbox, Python 3.12.3, reportlab 5.1.2), give the committed PDFs' extracted text
  exactly (the session of 18:36 on 27 November), and again at `7a4007d` (the same,
  the session of 15:50 on 9 December).
  **The Portfolio Document revised by `9708a35`, committed at 19:47 on 24 November**
  (this bullet said "revised on 22 November", the day the gap was found, from
  `9708a35` to `008f27b`; corrected by `c89fdf3`),
  for the redesign and for the project since September: sections 3 to 6 describe the
  redesigned engine (the gate ladder as a table in section 6), sections 11, 12 and 14
  the project from the declaration of 15 September to the merge, and the cover says
  the September text is kept at `portfolio-v1`. Its sections 8 to 10 and 13 stay the
  record of September, with one sentence each in section 10 for what the redesign
  removed. Every claim about the code was read at `a2fd788` for it; the claims about
  the project's history were read from DECISIONS and this file, not re-derived. Its
  script rebuilt unchanged gave the committed PDF's extracted text exactly first; the
  revised PDF is 15 pages (14 before), two of them rendered and looked at. Linux
  sandbox, Python 3.12, reportlab 5.1.0. **Found writing it, and corrected by it:** its
  September text said GPT-6 Astra's three requested runs were still outstanding; they
  ran on 12 September (HISTORY), two days before it was written.
  **Found on 27 November, regenerating the Engineering Notes, not fixed:** its section
  4 says "a guard refuses any timeframe but 4h for now" (its script at `9708a35`,
  read). No such guard existed until `49ca50c`, two days later: `49ca50c`'s message
  reads the code at `fef9b4a` and finds none. So that sentence was not read from the
  code at `a2fd788`, as `9708a35`'s message says every claim about the code was; it
  describes the guard the ruling of 20 October planned as if it were there. True since
  `49ca50c`, so the document is not wrong at the tip and there is nothing to change.
  The document's other claims were not re-checked. The shape is the one corrected on
  22 November (DECISIONS, "Correction, 22 November 2026 — the merge's commit message
  says the run of 14:05 ran `master`'s version …"): a thing stated as done before it
  was.
  **The AI-Attribution Statement corrected on 24 November, by `923afaf`** (this
  bullet said "by the commit that writes this line" from `923afaf` to `008f27b`;
  corrected by `c89fdf3`). Its table of Viktor's rulings said the inline comments it cites exist
  verbatim in the current source. Every row was read at `9708a35`, and four pointers to
  source changed: the degrade ruling's cap went with confidence at `f6fff24`; the sole
  direction source is in `_determine_final_action()`, and `models/signal_router.py`,
  which the row also named, held no such comment at `eee218e`, when the Statement was
  written, nor at the tip (searched for three phrasings, not read whole); the lean's
  constant went at `c012e5b`; and the unsigned-magnitude sentence is in
  `models/decision_model.py` at `f20a084`, removed at `ebd98e5`. The sentence now says
  the pointers were read at `9708a35`, so it no longer goes stale with the code.
  **Its 31 August row said items 3, 11 and 14 were ruled by Viktor personally rather
  than delegated;** DECISIONS ("Three rulings — made, 31 August 2026"), `c4dfcc7`'s
  message and the Engineering Notes' Entry #37 all record a delegation. Wrong since the
  Statement was written (`eee218e`, 14 September), not a change the redesign made.
  Reworded by Viktor's ruling of 19:57 on 24 November, by agreeing to Claude's
  suggestion and not by writing his position first: the delegation and its scope his,
  the three rulings Claude's. The PDF's extracted text differs from the committed one
  only in that sentence and those five cells; still five pages, and page 3, the table,
  was rendered and looked at.
- **README.md:** **`706e858` changed its "Independent audit" and "Engine code"
  rows**, for the ruling of 7 November on F2, in wording Claude wrote and put to
  Viktor before his commit, and nothing else in it. **Its test counts are current (1142,
  930 / 208 and 1073 passed, 0 failed, 0 errors), last changed by the commit that
  writes this line, which changes only the numbers, for its nine new
  tests, in its Tests row and its paragraph "All tests currently pass"; before it by
  `85e7fe3`, the same, for its eleven; before it by
  `f834c65`, the same, for its twenty-seven; before it by
  `5459a91`, the same, for its eight; before it by `96d9abe`, the
  same, for its ten; before it by `b4c5bce`, the
  same, for its five; before it by
  `dbc239d` (this
  bullet said "the commit that writes this line" of it at `7a4007d`, which did not
  bring it current; corrected by `65c3626`), for its five new
  tests, with its Tests row's and its paragraph "All
  tests currently pass"'s sentence on `run_tests.py`, for entry 35, and that
  paragraph's counts, which had been stage 4's (1061, 873 / 177) since `ebd98e5`
  though this bullet called README's counts current; before it by `e0d1870`, which
  changed only the numbers, for its nine new tests; before that by
  `eb0819a`, which changed only the numbers, for its six new tests; before that by `3cbcd36`,
  which changed only the numbers, for its two new tests; before that by `9ae39a1`,
  for its eighteen tests more, with the layout tree's line for
  `decision_log_backups/`; before that by `31e650b`, which changed only the numbers, for
  its one new test; before that by `1e8810a`,
  for its ten, with the `logs/` line of the layout tree, and by `cfa7b88`, which
  changed only the numbers, for its four (this bullet gave the counts as 1017, 844 / 169
  and 948 and named `008f27b` last at `cfa7b88` and `1e8810a`, which did not bring it
  current; corrected by `31e650b`); before those by `008f27b`,
  which changed only the numbers, for its six new tests (`c89fdf3` does not change
  `README.md`); before it by
  `df011da`,
  for its one; before that by `5acbf80`
  and `49ca50c`, each changing only the numbers, for their new tests, and by the BLESS
  commit, `e022337`** (this bullet gave the counts as 1004, 835 / 165 and 935 from
  `49ca50c` to `1d57c00`, and the BLESS commit as "the commit that writes this line"
  from `a2fd788` to `1d57c00`, which did not bring it current; corrected by
  `df011da`); **before the BLESS commit by `4200f3b`, stage 7, with four stale passages** (THE REDESIGN'S BUILD, stage 7; stages 2 to 4 changed the counts too,
  and stage 5 did not); before the build they were last changed by `340ee8d`, which changed only
  the numbers, for its two new tests (`82b824d`, `6bb82cc`, `e4363d5`, `a60d66b` and `4cdad4e` do not change
  `README.md`), and before it by `4ab59d7`, which changed only the numbers, for its 24 new tests (`94b7e96`,
  `a11ffc4`, `542085f`, `b874ec1`, `82ea40e`, `9db4ae2` and `7dac328` do not change
  `README.md`), and
  before it by
  `b990c93`, which changed only the numbers, for its 18 new
  tests, and before it by `5fe8522`, which changed only the
  numbers, for entry 59's two tests more, and before it by `1b82ed0`, which changed
  only the numbers, for its 20 new tests, and before it by `713e084`, which took the error count
  out of its Tests row
  and its paragraph "All tests currently pass", each now pointing to "Test suite"
  above, and reworded that paragraph's sentence on when the count moves (entry 50) —
  new wording, put to Viktor before his commit — and before it by `a1c4218`, which
  changed the numbers there and the layout block's `githooks/` line, for the new hook,
  and by `3d7e6cb`, which changed only the numbers, and not by `78204ff`, `0d86fda`,
  `b8f88d8`, `134f85b`, `fad0588`, `3dbd8dc`, `a2ca918`, `d7d3ae0`, `b233c4a`,
  `6d073f9`, `8c810b1`, `248037d`, `e748b0b`, `f6aa126`, `e69d5bb`, `e8b42b8`,
  `d6fba83`, `7c23886`, `e939734`, `7ff8128`, `7b93769`, `f8805a6`, `0a518fd`,
  `a0ca299` or `bc250fc` (this file at `b990c93` still had "the commit that writes this line" in this
  list, carried from `7b93769`; corrected on 4 November). **Its
  audit
  history and
  layout block are current** since `134f85b`, in wording Claude drafted and Viktor
  approved, on 27 October at 18:52 and, one paragraph corrected, at 19:09: "The
  audit, and what it found" counts
  seven rounds since the original audit, rounds 7 and 8 among them, and "How this was
  built" names their two models in both of its lists, and GLM 5.3 Flash, round 3's
  auditor, which both had left out since `ebb0a46` — fourteen have seen the
  constitution and ten have graded the engine source — each paragraph with a sentence
  saying what it said until then; the layout block's `logs/` line names
  `logs/pinned/`, silent since `9e507b1` (B6), and its `build/` line and the paragraph
  under the layout name `docs/build/`'s tools beside the PDF scripts. **Its
  three status rows are
  current** — "Independent audit", "Release
  gate" and "Backtesting" — since `a235783`, in wording Viktor
  approved, with the two sentences that said otherwise: the paragraph under the table
  now names the gate's closing from 5 to 17 October, and Repository layout no longer
  says nothing on record contradicts backtesting's condition — round 8's ratings of
  Items 2, 3 and 6 do. **`391c338`** changed the "Engine code"
  and "Release gate" rows and the paragraph under the table, in wording Viktor approved,
  for the Critical ruled on 20 October; the "Engine code" row now counts the eighth
  Critical too. **`89d2367`** changed those two rows, the paragraph under the table
  and one sentence of the "Independent audit" row, for the Critical rated on
  25 October, in wording Claude wrote under Viktor's delegation and put to him before
  his commit; he approved it by proceeding past its stop. That sentence, "Every
  finding ruled Critical has a
  landed fix verified by an independent auditor", written on 17 October, had been false
  since 20 October: `391c338` changed the two rows beside it and left it. Its
  paragraph on what is empirically validated was rewritten at `6469a67` (the
  BTC-Adjusted Prediction removed) — Viktor's to reword (Open items); asked again on
  27 October, he gave it no new wording, and it stands as `6469a67` left it.
- **The round-1 audit outputs are in the repository**, in
  `docs/audit_reports/round1_deepseek-v4-pro_kimi-k3_2026-08-27/`, byte-identical to the
  hashes Viktor took on 23 September. The account is in HISTORY, "26 September 2026 —
  correction: the round-1 audit outputs were recovered".

## Carried lesson — the live run comes BEFORE the commit

At F the live run asked for in the command sequence did not happen before the commit:
at the push the log still held 29 records, the newest on the old `code_hash`. Claude
caught it by reading the log, not from a paste. **On every change that moves
`code_hash` — and always on one that touches the decision path (G was one) — the live
run and the panel read happen before `git commit`, and Claude checks the decision-log
record for the new `code_hash` before the commit step, not after the push.** Never
predict live numbers; check the record. Followed at `2c7a7d1`, `4e2b1c8`, `486f1a5`,
`3bfa6b7`, `add8540`, `57f0521`, `b0efe23`, `76c8cde`, `8b9ac1e`, `d76ddfd`, `7d0024e`, `c2b07fb`,
`1b25f36`, `fcb7823`, `9e507b1`, `6469a67`, `ae37795`, `9d00d99`, `27d3ed5`, `9051ffd`, `e5ac20a`, `797bdc9`, `69c92d6`, `22a9a35`, `d77a8c4`, `64ad625` and `9ea1cf3`: the command list stopped at the live run, Claude read the record,
and only then gave the commit steps. **Since finding 16, a
live run in the first 60 seconds after a 4h close (00:00, 04:00, 08:00, 12:00, 16:00,
20:00 UTC) fails by design** ("not yet final"); run again a minute later.

## Sandbox practice

- Since 22 December 2026 Viktor's working tree is LF, on Ubuntu, so a plain clone matches
  his disk byte for byte: no `core.autocrlf`, and no CRLF to restore. Until then the clone
  needed `git config core.autocrlf true` and a new checkout. (The live logs still hold the
  CRLF lines Windows wrote; new records end in LF. Their backup copies are bytes, so both
  are kept as they are.)
- Run negative controls with `PYTHONDONTWRITEBYTECODE=1`.
- The golden updater writes LF with no final-newline handling of its own; restore the
  original ending by hand before diffing.
- A file re-written to the outputs folder under the same name once reached Viktor's
  disk as the OLD version. Use a new file name for each version, and always read
  deliveries back.
- `git status --short` sorts by path; predict the order that way.
- The sandbox's default `python3` has been 3.11; build both virtualenvs from
  `/usr/bin/python3.12` explicitly. The sandbox cannot reach `api.mexc.com` (the proxy
  refuses it), so anything about MEXC's live behaviour is either read from its
  documentation or from Viktor's own runs — say which.
- **Seventh session:** `docs/audit_reports/**` is `-text`, so its files are committed and
  checked out byte for byte, LF or CRLF as they came; compare them by hash, never after a
  line-ending conversion. The session's hashes of the round-1 files are in HISTORY
  (26 September).
- **Sixth session:** `reportlab` 5.0.1 (not pinned; `docs/build/README.md` has the
  install line) rebuilt the committed Notes PDF from `5e55eb8` with identical extracted
  text, so it is a sound baseline for the Notes. The PDF embeds a build timestamp, so
  its bytes differ on every run.
- **Eighth session:** a `git status --short` prediction built from the clone cannot see
  untracked files on Viktor's disk (the push of `75682ee`; its account is in HISTORY).
  Before predicting it, list his repository over the device bridge and compare it with
  the clone's tracked and ignored files.
- **22 December:** the repository is at `/home/msi/phase7_engine` on Viktor's machine, so
  the device bridge needs that folder granted, and every device path in a delivery names it.
  The bridge's shell is a separate Linux environment on his PC: it reads and writes the
  connected folders, and it cannot run his git, his Python or systemd. A command in it ends
  after three minutes, less than either suite takes there.
- **Tenth session:** the session had no shell on Viktor's machine, only file staging, so
  his tip was read from `.git/refs` staged off his disk, not from `git log`.
- **Eleventh session:** the same (file staging only). The scope stated before the diff
  missed two consequences the suite then caught: `core/decision_contract.py` must
  declare every provenance field (`test_decision_contract.py`), and a panel label that
  starts with `DECISION` is found by `test_setup_direction_box.py`'s "starts with
  DECISION" search before the DECISION line itself. Both are in the commit message. A
  new panel label should be checked against every `startswith` search over the panel.
- **27 September:** file staging only again. Before removing a rule, instrument it (a
  line that logs when it fires, run on the golden test and the fixture frames, then
  restore the file and `cmp` it) — that is how the golden prediction for finding 7 was
  made from evidence rather than from reading.
- **27 September, finding 6:** re-derive a ruling's evidence before filing it. The
  figures handed over with the ruling said 29 of 39 pass and 7 are refused, which does
  not add up to 39; recomputed from the staged log, 32 pass (29 of them newly). Also:
  `core/code_fingerprint.py` strips docstrings and the AST has no comments, so a
  docstring- or comment-only change moves no per-file fingerprint — checked per file,
  not assumed. And when a parameter is removed, check every call that passed it for a
  test that would now pass for the wrong reason: the `detailed_bias` test still passed
  `structural_level=None`, which would have raised the TypeError on its own.
- **27 September, finding 5:** a negative control can fail to fail because a second
  guard also holds. Breaking the NEUTRAL check in `decision_model` alone left the grid
  green: a NEUTRAL score is inside ±20, and `MIN_ACTION_BIAS` (30) sends any
  lean under 30 to WAIT, so a NEUTRAL bias misread as BULLISH still never trades. The
  control that fails breaks the path past both. And a `sed` meant to break one line
  matched two (`if plan_withheld:`); controls are now edited by an exact, counted
  replacement.
- **27 September, finding 18:** a name is a claim, not evidence. "State machine",
  `state` and `transition()` read as memory, and the record built a finding on it; the
  method body never read `self.state`. Read what a unit does before reasoning from what
  it is called. Also: Claude's notes between sessions can be behind the repository —
  read `master` and `origin/master` off Viktor's disk before proposing any build
  (the first finding of finding 18's session). And a new UPPER_CASE numeric constant in a
  fingerprinted module is caught by `test_fingerprint_names_every_constant.py` and has
  to enter `FINGERPRINTED_MODULES`, which moves `run_hash` and the golden snapshot —
  weigh that before naming a number.
- **27 September, work order G:** a replay of the decision log is evidence only once it
  reproduces the logged actions. The first replay passed the degradation block in the
  wrong shape and reproduced 40 of 43; that check caught it. And once a parameter lives
  only at the router, a test that supplies it has to go through the router, whose error
  record has no `exit`: index it (`out["exit"]["action"]`), never `.get` it, so a
  negative assertion cannot pass on a failed build.

- **29 September:** `git ls-remote <url> refs/heads/master` reads GitHub's tip without
  a clone — enough to confirm a push.
- **29 September (twenty-third session):** rulings made in a session that landed no
  commit can be filed only from what that session wrote down — here, the roadmap
  document's Phase 4 list. Claude's notes between sessions lagged that list on one
  ruling (what the auditor sees, noted as open, was ruled). File from the written
  record, and say which record.
- **29 September (twenty-fourth session):** the sandbox cannot reach `huggingface.co`
  or `openrouter.ai` either (the proxy refuses both), so the tokenizer files came off
  Viktor's disk, staged from G:, and the live models API query stays with him. The
  token check runs in a third virtualenv — Python 3.12 with `tokenizers==0.23.2`, which
  pulls in `huggingface_hub` — kept apart from the two test virtualenvs, whose counts
  assume the pinned requirements only. Laguna's chat template uses a `{% generation %}`
  tag that plain `jinja2` cannot parse; to render it in the sandbox, register a small
  extension that parses the tag as a pass-through.
- **4 October (the session of `4a4c6ce`):** the sandbox's proxy still refuses `huggingface.co`, but
  the web-fetch tool reached Hugging Face's API (`/api/models/<repo>/tree/<rev>`) and
  OpenRouter's endpoints API. It summarises what it reads, so a hash read through it is
  evidence only once recomputed from bytes staged off Viktor's disk — here every one
  matched. A file kept in LFS (`tokenizer.json`) is listed with the git id of its
  pointer, not of its bytes; its LFS id is its SHA-256. MiMo's chat template needs no
  extension: plain `jinja2` renders it.
- **4 October (the session of `4a4c6ce`):** round 7's built package — `docs/audit_package/round7/`,
  ignored by git — exists only on Viktor's disk; stage it from E: when it is needed.
  Its first-message files hash to what both of round 7's runs recorded, and its
  commit-messages file is regenerated byte for byte from an autocrlf clone on Linux.
- **4 October (the session of `217ede6`):** a counted disclosure is only as good as the
  search behind it. Rev 8's looked for a rule's number beside a verdict word and missed
  six rules the code cites by table position ("T2-1", "T3-5", "Tier 2, item 6") or under
  a dispute with no verdict word. Search for every way the code names a rule — "Item N",
  "Items N/M", "TN-M", "Tier N, item M", and the rule's own name — then read each hit.
- **5 October:** listing Viktor's repository before predicting `git status` (the eighth
  session's lesson) found three untracked PDFs in `Claude outputs\` that a prediction
  from the clone could not see. A ruling's figures are re-derived before they are filed
  (the 27 September lesson); the triage's all held. And a count of the decision log by
  `provenance.source` misses a record that has no provenance: the ruling named nine
  test records, and the log holds ten — record 4 has no provenance at all.
- **5 October, fix 1:** `pytest.raises(Exception)` accepts any exception, a `TypeError`
  from a stale keyword included. `test_calculate_stop_targets_rejects_a_non_finite_atr`
  was already vacuous at `eb86846`: with its NaN guard deleted it still passed, because
  the wrong-side refusal raises on the NaN stop that follows. It now names the guard's
  own error, and fails with the guard deleted. Assert the type and the message. And a
  replay of the live log with today's code reproduces 34 of the 37 logged actions; the
  three it does not are records 19–21 (15–16 September), which F's gate and G changed,
  as their own entries predicted — the G lesson's check, passed.
- **The night of 5 to 6 October, fix 2:** importing a fingerprinted constant by name
  into another fingerprinted module (`from models.entry_model import MIN_TREND_ADX` in
  `decision_model`) makes a second, unlisted copy of it, and
  `test_fingerprint_names_every_constant.py` failed on it in the first full run. Import
  the module and read the attribute. And a replay that recomputes the gate from each
  record's own fields, rather than reading its recorded signals, reproduces 46 of the
  48 logged actions on `c2b07fb`'s code; the two it does not are records 19 and 20
  (15 September, WAIT), which predate F's gate and replay as CONSERVATIVE SHORT on both
  codes, where G's replay, reading their absent signals, refused them.
- **The night of 5 to 6 October, the test steps:** "silence means the steps passed" is
  Viktor's rule, and it holds for steps that ran. pytest leaves a trace that settles
  whether a run happened: `.pytest_cache/v/cache/nodeids` on his disk is rewritten at
  the end of every run and lists every test it has collected, so a time after the apply
  and the new tests' names in it show the step ran; `run_tests.py` leaves none. Read it
  off his disk before giving the commit steps. It showed that `c2b07fb`'s pytest count
  never ran on Windows, and that `1b25f36`'s two test steps had been skipped before its
  live run.
- **6 October, fix 3:** a search for the keyword `adx=` at the risk check's call sites
  found fifteen calls and missed the positional ones. Two tests called
  `validate_risk_parameters(100.0, 80.0)` and leaned on the `"NORMAL"` default the patch
  removed; only the full run caught them. To find every caller of a function whose
  parameters change, walk the parse tree for calls of that name, not a keyword. And the
  engine run on pinned data outside the test suite writes its decision log, archive and
  chart into that tree's `logs/` — the suite redirects them, a script does not. A probe
  run in the pristine copy did, and was removed with `git clean -fdx` before anything
  was built from it. Probe in a throwaway copy.
- **6 October, B6:** the golden updater rewrites the fixture as LF every time it runs.
  It was run a second time, to read a warning, after CRLF had been restored, and the
  line-ending check before the diff caught the second rewrite. Check line endings after
  every run of the updater, not only the first. A negative control passed: with
  `is_live_record` taking a falsy `pinned` for False, the test still passed, because
  each of its not-live shapes also lacked a source and the source check refused them
  first — the 27 September lesson again. The shapes now carry one defect each. When a
  recorded path's spelling changes, read every consumer of the printed output, not only
  of the record: the audit-package builder redacted its temp directory in its native
  spelling only, and a pinned run's "Decision logged to" line would have carried it with
  forward slashes, username included, on Windows. And a live run can be tested
  offline: clear the pinned source and replace the singleton's `fetch_ohlc` with one
  that serves the fixture (`tests/test_pinned_runs_keep_their_own_records.py`,
  `_route`); everything from `get_tf()` on is the production path.
- **12 October, F9:** before changing what a function does on a path the engine never
  takes, read the tests around it for a decision someone already recorded about that
  path. The first build made a too-short frame raise, so the run would be marked
  degraded; `tests/test_swing_structure_is_not_invented.py` records that not-enough-data
  in `structure.py` is an ordinary return, on purpose. It would still have passed —
  its frame is 20 rows, over the 15 the regime needs — so the suite could not have
  caught it. And a stateful function whose state never survives is tested by reusing
  one instance: a fresh one per call, as every existing test built it, can never reach
  the branches that state guards.
- **11 October, F8:** a rule about names is checked on the parse tree, not the text.
  The new test reads every function in the engine's code (the walk `code_hash` takes)
  and asks whether one that names something vwma touches the engine's VWMA — its
  column, its window setting, its points cap or `vwma_pts`. Comments that mention the
  old names are not code and are not counted; a third test runs the function as it stood
  before F8 through the same check, so the check is shown able to fail.
- **11 October, F6:** a function's list of accepted options is part of what it
  promises. `tests/test_no_lookahead.py` pinned the forward-fill branch and nothing
  pinned the list, so a look-ahead method sat one keyword argument away and a name the
  function did not know returned the series unfilled, silently. The new test asks the
  function for its accepted methods (from its own refusal, so the list cannot drift from
  a copy in the test) and checks every one; a second test runs the removed
  interpolation through the same check, so the check is shown able to fail.
- **10 October, F5:** when a label changes, read every assertion that names the old
  wording, the negative ones first. `"0.00% away from the band" not in lines` would
  have passed whatever the panel printed once the line no longer says "away from the
  band"; it now looks for "0.00%", and a control printing "0.00%" for an absent zone
  makes it fail.
- **10 October, F3:** run an auditor's reproduction before building on its account of
  the outcome. Round 8's F3 described a panel and a record the code never made; the
  defect it named was real, the consequence was not. A one-file probe on the tip and
  on the package commit settled it in a minute, and the new engine-path test asserts
  what the run now does rather than what the report said it did.
- **9 October, N5:** when a patch removes what a test tests, the test goes with it,
  named where it stood. Kept, it fails, or worse, passes on nothing: with Item 7's
  status line gone from the panel, its source-text test would have passed had the
  wording been left in a comment. A removal can take a test's subject away half-way:
  the asset-name test asserted that the decision model calls `asset_name()`, which only
  the removed sentence did. For a change that should alter no decision, the run
  archives are the replay set: each archive's candles rebuilt into a pinned directory
  and routed through the code before and after, every field compared (38 archives; the
  only differences were the removed fields and what `run_hash` names). And
  `models/decision_model.py` ended without a final newline, so an edit anchored at the
  end of the method had to include that last, unterminated line: the edit's own check
  that nothing followed the method stopped the first try at the removal before it wrote
  anything.

## Review findings, 21 September 2026

Read at `635a94e` from Viktor's disk and from an autocrlf clone. **Every finding comes
from reading the code; none was reproduced by running the engine** unless it says so.
Line numbers are as read at the commit each entry names. Since finding 6's commit,
`current_price` is at `core/engine_core.py:1063` and the stop-and-targets call at
`:1111–1117` (this line said `:1060` and `:1101–1108`, set at finding 16; finding 4's
comments had already moved them by three).
The full text of each fixed finding, with its evidence, is in HISTORY: 1–13 in the
entry for this file at `aafded0`, 19–24 in the entry at `4e2b1c8`, 25–28 in the entry
at `5e55eb8`. The Engineering Notes, Entries #150–#164, give each one's landing.

**Fixed** — one line each

1. Two panel lines named AERO whatever the symbol — fixed at B (`a530006`).
2. TREND and VALIDATION could print `Score: nan/100` — fixed at B.
3. Absent entry, confidence and trade-quality scores printed `0.00` — fixed at B.
8. `risk_model`'s direction check could never match — fixed at C (`e3f3d51`).
9. An unreachable fallback that would put the stop on the wrong side — fixed at C.
10. Nothing at runtime checked the stop's side — closed at C, at the only producer (D).
11. `long_signal` / `short_signal` decided nothing — ruled and fixed at F (`3f263c2`):
    they now CONFIRM the side the ladder chooses; unconfirmed is `NO-TRADE (SIGNAL
    UNCONFIRMED)`.
12. `live_trading.py`'s simulated order fabricated zeros and "OK" — fixed at E
    (`afd8460`), with its `utcnow()` call.
13. `structure/structure.py`'s `.get(…, default)` on always-present keys — fixed at E.
19. The decision log wrote bare `NaN`, which is not JSON — fixed at `05a12c7`; the
    archive's half at `4e2b1c8`.
20. `decision_log.read()` dropped damaged lines silently — fixed at `05a12c7`.
21. `decision_log`'s docstring named the wrong recorded source — fixed at `05a12c7`.
22. The readable fingerprint missed three constants — fixed at `2c7a7d1`, with a scan
    that fails on the next one.
23. A rerun on changed code overwrites the archive — documented and pinned by a test at
    `4e2b1c8`, not renamed.
24. `verify_archive()` checked an archive only against itself — `verify_against_record()`
    added at `4e2b1c8`. Not built: a command-line wrapper, and a re-fetch comparison.
25. The staleness check accepted a last candle in the future — fixed at `486f1a5`
    (`FUTURE_TOLERANCE_BARS = 1`). Reachability on MEXC: not measured.
26. `validation`'s timeframe table lower-cased what it was given — fixed at `486f1a5`:
    exact match; `60m` and `1W` listed; `1M` deliberately unlisted. An unlisted
    upper-case spelling (`4H`) now skips the checks; nothing in the engine uses one.
27. `data_fetcher.fetch_ohlc` discarded the exchange's own error text — fixed at
    `3bfa6b7`, widened to a 4XX reply's body. What MEXC returns for a bad symbol was
    not observed.
28. An aware `now` was relabelled as UTC, not converted — found while fixing 25, fixed
    at `486f1a5`.

**Viktor's call, before the audit and before backtesting** — he writes his position
first; Claude critiques. Each is done when ruled and any code the ruling calls for has
landed (DECISIONS, 22 September).

4. **The panel gives an entry ZONE but measures everything from the last close.** Stop,
   T1–T3 and all three R:R values come from `current_price` (`engine_core.py:1005`); the
   zone is EMA20–EMA50. LONG is authorised without price in the zone (entry score ≥ 70 is
   reachable at NEAR ZONE), and CONSERVATIVE LONG has no zone condition at all. The
   printed R:R holds only for an entry at the current price. There is no single entry
   price on the panel. A backtest must fill somewhere, so this needs ruling first.
   **Ruled 27 September, option A; done at `b0efe23`**
   (DECISIONS, "Ruling, 27 September 2026 — the plan is measured from the decision close
   (finding 4)"). The panel now names the decision close as the plan's entry and labels
   the band EMA BAND; a backtest fills at the next candle's open. Entering at the band
   is on the list for after the audit (below). **Code landed at `b0efe23`.** Done.
5. **A NEUTRAL bias still prints a full plan.** The plan's direction comes from
   `bias_score >= 0` (`models/risk_model.py`, since C), so a score between −20 and +20
   prints a long- or short-shaped stop and targets under a NEUTRAL bias with no
   direction box; exactly 0 prints a long.
   **Ruled 27 September: panel only; done at `8b9ac1e`**
   (DECISIONS, "Ruling, 27 September 2026 — a NEUTRAL bias prints no plan (finding
   5)"). Under a NEUTRAL bias the panel prints no stop, targets or R:R, and one PLAN
   line; the engine still computes and logs the plan. Tests in
   `tests/test_neutral_bias_prints_no_plan.py`. Done.
6. **The stop is pulled to the 75-day volume point of control, with no distance limit.**
   `structural_level=hvn` (`engine_core.py:1050`); for a long the stop is
   min(HVN, ATR stop). The HVN is the single highest-volume bin of the whole 450-candle
   frame (`indicators/volume_profile.py`, 50 bins) — about 75 days on 4h. A trend that
   has moved away from its point of control therefore gets its stop there, and past 8%
   the risk check fails: NO-TRADE (RISK TOO HIGH). Between 8% and 15% the setup is
   classified EXTREME RISK (`models/risk_model.py:439`, `:524–526`); past 15% the
   distance limit refuses it first and RISK REGIME reads UNKNOWN (`:516–520`). This text
   said "past 15%" until 26 September, when the code was read. (Line numbers as of
   26 September. Since B7, at `d77a8c4`, RISK REGIME past 15%
   reads EXTREME RISK; the refusal and its message are the same.) Seen on Viktor's
   live runs of 21 September at 05:28, 05:51 and 06:18 and on the pinned golden fixture,
   each checked against the record (details in HISTORY); the 19:24 run's action was again
   RISK TOO HIGH on the HVN stop. How often this vetoes a setup across many runs was not
   measured. **Dependency added at F:** the confirmation gate no longer blocks on HVN
   proximity, on the reasoning that this stop already acts on that area. If this finding
   is ruled to stop pulling the stop to the HVN, nothing checks HVN proximity.
   **Ruled 26 September:** the 8% ceiling is part of this finding, and the count under
   "Evidence for findings 4 and 6" below is its measurement.
   **Ruled 27 September: the stop comes from ATR alone; done at `76c8cde`** (DECISIONS, "Ruling, 27 September 2026 — the stop comes from ATR
   alone (finding 6)"). `calculate_stop_targets` no longer takes a structural level,
   `engine_core` passes no HVN, and `lineage.risk_inputs` no longer lists one; the 8%
   and 15% limits are unchanged. Tests in `tests/test_stop_is_atr_only.py`. The
   dependency above is now in force: nothing gates on HVN proximity (list for after the
   audit, below). **Code landed at `76c8cde`.** Done.
7. **Indicator values beyond 5σ are silently replaced by the previous bar's.**
   `indicators/indicators.py:105–110`, inside `clean_series`, which EMA, RSI, ADX,
   SuperTrend and ATR all pass through. Nothing records the replacement — unlike volume
   spikes (`:746`), which are kept and flagged. At the decision bar the replaced value
   becomes a reported indicator *failure*. The mean and standard deviation span the
   whole frame, so a backtest that computes indicators once over its history would leak
   future bars into past decisions. Reachability on live data: not measured.
   **Ruled 27 September: the replacement is removed, the inf step kept** — DECISIONS,
   "Ruling, 27 September 2026 — indicator values are no longer replaced beyond 5 sigma
   (finding 7)". **Code landed at `57f0521`**; tests in
   `tests/test_no_outlier_replacement.py`. Done.
16. **The decision is made on the candle still forming.** Found from the record, then
    confirmed in the code: Viktor's live runs at 05:28 and 05:51 (21 September) carry
    the same last candle, `2026-09-21 00:00` UTC, with a different input hash and price.
    `data/data_fetcher.py` requests MEXC klines, reads and discards `close_time`, and
    keeps every row, the live one included. So on a live run the close, the volume and
    every indicator at the decision bar come from a partial candle, and the panel can
    change within the same candle. A backtest on closed candles would test a different
    engine from the one run live. Which candle counts is a rule, not a defect to patch.
    The staleness check measures from the candle's open time, so a forming candle is
    never stale — confirmed again by the deferred read, and untouched by 25.
    **Ruled 26 September (tenth session): decisions are made on closed candles** —
    DECISIONS, "Ruling, 26 September 2026 — decisions are made on closed candles
    (finding 16)". Re-read on 26 September: `fetch_ohlc` names `close_time` and drops it
    (`data/data_fetcher.py:346–358`); three series are fetched (`core/engine_core.py:422`,
    `:472`, `:755`); `current_price` is the last row's close (`:1005`). **Code landed
    at `add8540`**:
    `fetch_ohlc` drops the forming candle before validation and records it; the
    staleness check measures from the decision candle's close with a 60-second grace;
    `provenance.decision_candles` records each series; the panel prints DECISION CLOSE
    and a LIVE PRICE line. Done.
18. **The bias state machine gates no trade since F.** Viktor dropped the CONFIRMED
    requirement so the signal follows `raw_bias`, as `decision_model` does.
    `detailed_bias` still feeds `exit_model`'s "bias state changed" flag and the
    persisted state; nothing that decides reads it. Recorded, nothing removed. Whether
    its persistence requirement should gate anything is Viktor's call.
    **Corrected 27 September, from the code:** there was no persistence requirement.
    `BiasStateMachine.transition()` never read its previous state, and an instance
    lived one run; CONFIRMED only ever meant |`bias_score`| > 30, and the ladder already
    needs ≥ 30 to act. On Viktor's log all 42 recorded AERO labels are what the current
    score gives. **Ruled 27 September: the same labels from a function with no state;
    done at `d76ddfd`** (DECISIONS, "Ruling, 27 September
    2026 — the bias label is a function of the score (finding 18)"). `bias_label` in
    `models/bias_engine.py`; tests in `tests/test_bias_label.py`. Done.

**Claude's, done**

17. **Macro still counts twice in the CONSERVATIVE branches.** `decision_model`'s
    CONSERVATIVE LONG requires `macro_bias == "BULLISH"`, CONSERVATIVE SHORT
    `"BEARISH"` — a hard requirement on evidence already weighted into `bias_score`,
    the double count Viktor removed from the signal at F. Left out of F so that each
    change to which trades are taken lands in its own commit. → G.
    **Done at `7d0024e`** (DECISIONS, "Work order G,
    27 September 2026 — macro no longer decides the CONSERVATIVE tier (finding 17)"):
    the condition is gone, and `macro_bias` with it from the decision model; tests in
    `tests/test_macro_counts_once.py`. The three other places macro is read are
    unchanged and wait for after the audit.

**Recorded, not changed:** a timeframe the table does not list still skips the spacing
and staleness checks without saying so (`_interval_minutes` returns None). Making it
loud would reject a monthly series outright; nothing in the engine passes one, so it
stays as documented in the module.

**Claude's claims, open to the independent auditor** — claims with their evidence
named, not findings: the Constitution does not let the builder certify its own
compliance.

14. Every engine module is reachable from `main.py` except `core/decision_contract.py`
    (test-side by design) and `utils/decision_log_backup.py` (a standalone tool with its
    own `__main__`). No orphaned module.
15. `_refuse_incoherent_plan` cannot fire today (see 8) — correctly so: it is a tripwire
    against a future change, which is what its docstring says it is.

## Evidence for findings 4 and 6 — the stop-distance count

**Both findings are done** (4 at `b0efe23`, 6 at `76c8cde`), so
this section is now a pointer. The count of 26 September (37 records: 33 NO-TRADE (RISK
TOO HIGH), 29 of them on the distance limit; the ladder replay) is in HISTORY, in this
file's version at `b0efe23`, "Evidence for findings 4 and 6". The ATR-only recount of
27 September that finding 6 was ruled on, with its correction, is in DECISIONS, "Ruling,
27 September 2026 — the stop comes from ATR alone (finding 6)". **Two things from it
still stand:** G cannot change a refusal made by the risk gate (the verdict returns at
`models/decision_model.py:551–553` at `7d0024e`, before the
ladder); and passing the risk check is not
a trade — the ladder and the confirmation gate still decide. **What to watch for now:**
the decision log will show how often runs refused only on the HVN stop become trades
under ATR alone. The two newest records (27 September, 12:31 and 13:08 UTC, on finding
5's and finding 18's code) are LONG at HIGH VOLATILITY RISK — the first trades the log
holds since the SHORT of 16 September. The one before them (04:04 UTC) was refused as
EXTREME RISK, which is refused whatever the stop. Read from the log staged on
27 September (43 records); two runs are not a rate. **5 October:** a third LONG
followed at 14:22 UTC the same day, on G's code. Point 1 of the triage, landed at
`c2b07fb`, changed the stop again — ATR × 1.2 × the volatility factor — and under it the
three LONGs' stop would have been 6.35%, not 7.15%, and all three still LONG (the replay
through the decision model, in `c2b07fb`'s message). Its live run, record 48, was LONG
as well (ADX 27.6).

## Found after 22 September — for after the next audit

The 22 September ruling closed the list above. A finding made from now on is recorded
here, with its evidence, and waits until after the independent audit; it does not move
the audit. **Ruled 29 September:** the auditor sees this list only in Part 7, after it
has saved Parts 1–6, and the list is the test of the auditor (DECISIONS, "what the
auditor sees, and no planted bugs"). Before the send, each item is checked against the
code comments, docstrings and test names that ship, by the rule in "six questions
before the send", point 4 (Open items). **Classified 29 September** (DECISIONS,
"Ruling, 29 September 2026 — the test bugs: four usable, and four is enough"): usable —
the risk gate's order, `lineage.risk_inputs`, the entry score under a NEUTRAL bias and
the weak-validation WAIT; every other entry is a new trading rule, not a defect, or
given away by a shipped line that entry names. **The Part 7 document (30 September)
classifies every entry**, including the two added on 30 September; neither is scored.
**Triaged 5 October** (DECISIONS, "Ruling, 5 October 2026 — round 8 triaged …"): round
8's findings and Claude's review of the same night were placed. The fixes the triage
calls for are made now (Work order), not here; what stays here, or joins, is marked
below. Whether the entries that change no trade join the label and record batch is
Viktor's to answer.

**Sorted 19 October** (DECISIONS, "Ruling, 19 October 2026 — the list for after the
audit, sorted …"): every open entry has a kind, who decides it, a rough size and a
place in the order there, numbered by its place below, 1 to 46. That answers the
question above for the entries that change no trade: under the plan they are all in
the work before the audit, entry 1 apart.

- **The risk gate runs before the bias checks.** The risk verdict returns at
  `models/decision_model.py:551–553`, before the weak-validation and lean checks at
  `:656–668` (at `7d0024e`; written as `:500–502` and `:605–617`
  on 26 September, correct until `d76ddfd` moved them six lines, then G further), so a
  run the ladder would have answered WAIT is reported as NO-TRADE (RISK
  TOO HIGH). In the log counted on 26 September this was 2 of the 33 refused runs. It
  changes what the panel says, not which trades are taken. Found by Claude reading the
  code, 26 September; **ruled for after the audit** (Viktor, 26 September). The Part 7
  document's S1, not found by round 8. **18 October:** proposed on 17 October as one of
  the four held-back defects, and replaced (DECISIONS, "Ruling, 18 October 2026 — the
  four held-back defects …"); it stays on this list. **19 October:** worked after the
  audit, with the four (DECISIONS, "Ruling, 19 October 2026 — the list for after the
  audit, sorted …", point 3).
- **Checking the candles for bad data.** On price, `data/validation.py` rejects NaN,
  inf, non-positive values and impossible candles, nothing else, so an extreme but
  internally consistent print reaches the indicators; since finding 7 nothing erases
  it downstream either. **Ruled for after the audit** (Viktor, 27 September, point 3 of
  the finding 7 ruling). **17 December: ruled and built** (DECISIONS, "Ruling,
  17 December 2026 — entry 2 …"), by the commit after `5459a91`: two exact checks, each
  candle's open against the close before it and the turnover against the prices, refuse a
  series, and a range over 5 times the usual on under 2 times the usual volume degrades
  the run. No bad candle was found in the candles archived since September.
- **Entering at the EMA band (option B of finding 4).** The plan becomes a limit order
  at the band's edge, with stop, targets and R:R measured from there, and an expiry if
  price does not reach it. It changes which trades are taken. Claude noted, unmeasured,
  that an entry at the band on a pullback sits nearer the stop and might meet fewer
  distance refusals — the gate behind most NO-TRADEs; the decision log can measure it.
  **Ruled for after the audit** (Viktor, 27 September, point 4 of the finding 4 ruling).
  **18 December, measured in part, not ruled:** since the redesign the engine already waits
  for the band. Of the 164 WAIT records that have a direction among the 693 since 22
  November, 101 had no resumption candle yet and 63 had an entry quality under the 50 a
  trade needs. Not measured: how many of
  those a limit order at the band would have filled, and at what R:R; the backups hold no
  candles after a record, and whether `logs/archive/*.json.gz` do has not been checked.
  **20 December: decided, not built** (DECISIONS, "Decision, 20 December 2026 — entry 3
  …", Claude's, his to reverse; measured by `docs/build/measure_entry_3.py` on the
  archives, which do hold the candles after each record). Of the 164, 156 had the close
  away from the band; a limit order at its near edge held for six candles filled 79, and
  66 of the 77 it missed reached T1 before the stop from the next open. The 79 reached T1
  first in 32 to 52, against 94 of the 156 entered at the next open. The R:R is the same
  from any entry, by the risk model's construction. Tested as a variant once Goal B's
  harness exists.
- **Nothing gates on HVN proximity.** Work order F removed HVN proximity from the
  confirmation gate because the HVN stop acted on that area; finding 6 removed the HVN
  stop. The HVN still weighs — the entry score's structure points and trend_health's
  reversal reading — but vetoes nothing, so a long can be authorised directly under a
  high-volume node. **Ruled for after the audit** (Viktor, 27 September, point 3 of the
  finding 6 ruling).
  **19 December: decided, built in wave 4's patch** (DECISIONS, "Decision, 19 December
  2026 — entries 4 and 6 …", Claude's, his to reverse): a side is refused when the HVN
  lies between the close and T1 on its side. The redesign's entry quality reads the HVN
  through H, which scores a node near the close on either side, so a node in the way
  raised the score; the redesign removed the structure points and trend_health named
  above. **20 December: built**, by the commit after `2824d5b`: `hvn_before_t1` in
  `models/entry_model.py`, `entry.hvn_before_t1`, and the HVN gate after the floor under
  Target 1, NO-TRADE (HVN IN THE WAY) (DECISIONS, "Decision, 20 December 2026 — what the
  patch of entries 9, 71, 72, 25 and 4 read into their rulings"). Closed.
- **Under a NEUTRAL bias the entry score is measured for a side nothing chose.**
  `core/engine_core.py` scores entry quality for `eq_trade_direction`, which under a
  NEUTRAL bias is the sign of `bias_score` (the line `eq_trade_direction = "LONG" if
  bias_score >= 0 else "SHORT"`) — the same rule finding 5 found in the plan. The panel
  still prints ENTRY QUALITY and TRADE QUALITY for it; finding 5's ruling covers the
  stop, targets and R:R only. It decides nothing: a NEUTRAL bias never reaches a side.
  Found by Claude reading a rendered NEUTRAL panel while building finding 5,
  27 September; on this list by the 22 September ruling, not separately ruled. The
  Part 7 document's S3, not found by round 8.
  **27 November: closed by the redesign**, read from the code at `c89fdf3` (Linux
  sandbox, found choosing entry 20; this file had not said so): since stage 4 entry
  quality has no side — `calculate_entry_quality` takes the frame and the band, and
  its D and H are absolute distances — and `eq_trade_direction` is gone from
  `core/engine_core.py`.
- **A side that must hold for N closed candles before a trade.** What finding 18's
  text assumed the state machine did; it never did. A new trading rule, so not built
  now. If built: compute it from the closed candles in the run's own input, which the
  input hash pins, not from a state file. **Ruled for after the audit** (Viktor,
  27 September, point 3 of the finding 18 ruling).
  **19 December: decided, not built** (the same entry): none of the 8 trades since the
  merge came on a side younger than 4 candles; read again on the paper-trading year's
  records, LONG included.
- **The word CONFIRMED on the panel.** It reads as a lean that has held for a while; it
  means |`bias_score`| > 30. Renaming it moves a panel label and the golden snapshot.
  **Ruled for after the audit** (Viktor, 27 September, point 4 of the finding 18
  ruling). Recorded with it, not ruled: at exactly 30.0 the ladder can take a side
  (`MIN_ACTION_BIAS`, ≥ 30) while the label reads BULLISH or BEARISH (> 30 needed) —
  noted beside `MIN_ACTION_BIAS` in `models/decision_model.py`.
  **17 December: closed by the redesign**, read from the code at `deddb2e` (Linux
  sandbox, found choosing wave 3; this file had not said so): stage 2 made the direction
  a label and not a score, so `bias.detailed` is BULLISH, BEARISH or NEUTRAL, no engine
  file writes CONFIRMED of a direction (the word is left in comments and in NO-TRADE
  (SIGNAL UNCONFIRMED), which is the gate's), and `MIN_ACTION_BIAS` is gone with its
  30.0 boundary.
- **The weak-validation WAIT decides nothing.** The ladder returns WAIT when validation
  is WEAK and trend health is under 40 (`models/decision_model.py:656–660` at
  `7d0024e`), but trend health under 40 already fails both the
  CONSERVATIVE line (50) and the upper tier (75), so the answer would be WAIT anyway;
  the branch only chooses which sentence is printed. Macro reaches it through the
  validation score, so it is one of the three places macro is still read, and it
  changes no trade. Found by Claude reading the code while scoping G, 27 September; on
  this list by the 22 September ruling, not separately ruled. The Part 7 document's
  S4; round 8 found it (F10). **Held back for Amazon's audit as H1** (DECISIONS,
  "Ruling, 18 October 2026 — the four held-back defects …"): left as it is until after
  the audit. **Gone with the redesign:** stage 4 removed the branch with the ladder it
  belonged to. Replaced as a held-back defect on 17 November (H6 to H8, this list's last
  entries).
- **A floor on T1: at least 3% after fees.** Point 2 of "Ruling, 28 September 2026 —
  what "finished" means, and how the engine is judged": the engine should issue no LONG
  whose T1 nets under 3% after fees. Today T1 equals the stop distance, anywhere from
  0.2% to 8% (`models/risk_model.py`, read at `7d0024e`), so this is a filter on the
  stop distance and a new trading rule. How many trades it would remove has not been
  measured; only records since `76c8cde` carry ATR-only stops. **Ruled for after the
  audit** (Viktor, 28 September). **5 October:** point 1 of the triage, landed at
  `c2b07fb`, narrows T1 with the stop — on the live runs the median from 6.65% to 5.25%.
  **Measured and ruled 18 December** (DECISIONS, "Ruling, 18 December 2026 — entry 9 …"):
  of the 596 risk-valid records among the 693 since the redesign (the twelve committed
  copies at `fc2d4d1`, to 18:58:23 UTC), 162 have a T1 under 3% before any fee; of the
  engine's 8 trading actions in them, all SHORT and none LONG, 2 are under 3%. **Ruled:**
  the floor applies to both sides (the ruling of 28 September names no side; this
  paragraph's "no LONG" was the paraphrase, corrected here); its fee is the one on his
  MEXC account, which he has not given; it is built in wave 4, before Amazon's audit,
  with entry 71 in the same patch (Claude's reading, his to reverse), and entry 72 with
  them (ruled 21:47). The ruling's "after the audit" is a slip carried from the wording
  of 28 September (DECISIONS, "Decision, 19 December 2026 — wave 4 comes before Amazon's
  audit …"). **20 December: the fee given and the floor built.** Viktor ruled at 01:11,
  by agreeing to Claude's suggestion, a round trip of 0.10%, MEXC's standard spot taker
  fee on both fills, his own fills not checked (DECISIONS, "Ruling, 20 December 2026 —
  entry 9's fee …"); the commit after `2824d5b` builds the floor after gate 7 and before
  gate 8, NO-TRADE (TARGET TOO CLOSE), on both sides. Closed.
- **A range-trading mode.** Buying at support and selling at resistance, on levels,
  with stops at the levels — Viktor's own style, and a second strategy with its own log
  and its own verdict (point 9 of the same ruling, which describes its first test case,
  his BLESSUSDT chart). **Ruled for after the audit** (Viktor, 28 September, by
  agreeing to Claude's suggestion). The sort of 19 October put it in wave 5, before
  Amazon's audit; **moved after Amazon's audit** by Viktor at 00:36 on 19 December, by
  agreeing to Claude's suggestion (DECISIONS, "Ruling, 19 December 2026 — the tester gets
  a version on 10 January 2027 …"). The question whether Fable 5.1 builds, asked again
  at this entry, moves with it.
- **Confidence is read as a win rate (point 1 of the 15 September PDF).**
  `models/decision_model.py:910` (at `ec4e5fd`), in `_compute_ev`, sets
  `win_rate = confidence / 100` (clipped to 0–1), and the EV figure in R that the
  explanation prints is computed from it. The confidence score is not a measured win
  rate. Its docstring and a 20 September comment already say the figure is a
  restatement of confidence and not a backtested number; it decides nothing. Scrapped
  with the rest of the 20 September list, found still live on 29 September (read from
  the code), and **moved back onto this list by the ruling of 29 September** on what
  the auditor sees. Not usable as a test bug: its docstring names the problem (point 4
  of "six questions before the send"). Point 4 of the PDF is the next entry; point 3,
  the BTC adjustment, came off this list when N5 landed, at `6469a67`; point 5 is not live (DECISIONS, "the test bugs", item 7).
  **25 October:** dropped with the EV line until backtesting measures how often T1 is
  reached before the stop (DECISIONS, "Ruling, 25 October 2026 — the engine's
  indicators …", ruling 6), in the redesign, entry 53.
  **27 November: closed by the redesign**, read from the code at `c89fdf3` (Linux
  sandbox, found choosing entry 20; this file had not said so): stage 5 removed
  `_compute_ev` from `models/decision_model.py` and `ev_r` and `assumed_win_rate`
  from the record; comments name them only as removed.
- **Is ×0.90 enough against the macro trend? (point 4 of the 15 September PDF).**
  `models/entry_model.py:384–385` multiplies the entry score by
  `CONFLUENCE_PENALTY_MULT` (0.90) when macro opposes the trade. Since work order G it
  is one of three things left that act against a trade opposing macro, with the
  validation score's −20 and macro's 10% in `bias_score`, which G read, unconfirmed
  with Viktor, as the 22 September ruling's "three penalties" item. Traced on
  29 September and **moved onto this list by the same ruling**. Not a test bug: it
  asks how large a weight should be, and `models/decision_model.py:692` names it
  anyway. **5 October:** round 8's F4, third path, is the same question — macro moving
  a setup between LONG and CONSERVATIVE LONG — and stays here (point 9 of the
  triage). **20 October:** ruled Critical, a break of Tier 1 Item 11 (DECISIONS,
  "Ruling, 20 October 2026 — F4's third path is Critical …"); the release gate is
  closed until its fix has landed and been re-audited. The fix lands after the reading
  of 14 November and before the send. **25 October:** its shape ruled — removed, not
  reweighted, in the redesign (entry 53), and re-audited by Amazon within its audit
  (DECISIONS, "Ruling, 25 October 2026 — the engine's indicators …", ruling 8).
- **"ROUND 6" in seven test comments means round 5's requested-run 6.** Six comments
  read `ROUND 6 MUTANT ESCAPE (GPT-6 Astra), 12 September 2026` (`run_tests.py:150`,
  `tests/test_frame_ownership.py:219` and `:300`, `tests/test_smoke.py:130`,
  `tests/test_timeframe_disagreement.py:353`, `tests/test_trend_direction_source.py:223`)
  and one docstring says "round 6 (GPT-6 Astra)"
  (`tests/test_run_tests_filter_matching.py:2`). GPT-6 Astra graded round 5; these came
  from its requested-run 6, a day before round 6 (Muse Spark 1.3) was sent. The project's
  own records used the same name ("the five round-6 mutant-escape findings"). Found by
  Claude on 30 September while counting the parties rev 8 names; not changed, so that
  the code the auditor reads is not edited for it. Not usable as a test bug: the shipped
  line is itself the defect. **19 October:** an eighth, a docstring this entry leaves
  out: `tests/test_trend_direction_source.py:159`, "ROUND 6 FOLLOW-ON, 12 September
  2026" (read at `d2dddf7`, where `run_tests.py`'s comment is at line 155).
  **20 October: changed**, all eight, by `8360923`, comments and
  docstrings only: the six comments read "REQUESTED-RUN 6 MUTANT ESCAPE (GPT-6 Astra,
  round 5)", the docstring at `:159` "REQUESTED-RUN 6 FOLLOW-ON", and the one at
  `tests/test_run_tests_filter_matching.py:2` "round 5's requested-run 6 (GPT-6
  Astra)". Dated records — the Part 7 file, round 8's reports — keep the old wording.
- **A comparison between two vocabularies in `calculate_entry_quality`.**
  `models/entry_model.py:384` (at `01f2892`) tests `macro_bias != trade_direction`.
  `macro_bias` is BULLISH, BEARISH or NEUTRAL and `trade_direction` is LONG or SHORT, so
  the test is always true. The two branches above it catch agreement, and
  `core/engine_core.py` passes only BULLISH, BEARISH or NEUTRAL, so the result is right
  for every value any caller passes; any other macro value would be penalised as
  opposing. Found by Claude on 30 September while checking point 4 of the 15 September
  PDF for the Part 7 document; on this list by the 22 September ruling, not separately
  ruled. Not scored: it changes nothing observable. **5 October:** round 8's Part 7
  reply would class it a defect (its §3) and corrects one clause: a macro value equal
  to the trade direction ("LONG" for a long) leaves the multiplier at 1.0, not 0.90
  (its §2(3)).
  **27 November: closed by the redesign**, read from the code at `c89fdf3` (Linux
  sandbox, found choosing entry 20; this file had not said so): stage 4 removed the
  macro confluence multiplier and the comparison with it, `calculate_entry_quality`
  no longer takes `macro_bias` or `trade_direction`, and macro is gate 6, which
  reads only BULLISH, BEARISH or NEUTRAL.
- **The trend score barely varies (the review's B1).**
  `indicators/trend_health.py:122–123` scores the slope as `tanh(|slope| × 100) × 45`,
  which is already at 0.96 of its range at 0.02% per bar. Over 494 real 4h bars the
  review counted trend health at 50 or more on 99.4% and at 75 or more on 82%, and every
  live run printed 82.1 to 100. So the tiers' trend requirements gate almost nothing
  beyond ADX. **Ruled 5 October** (point 5 of the triage): after the audit, decided
  before paper trading starts; Claude may first count how often candidate scales would
  fire. **Seen on ten pairs, 17 October** (Claude, from the records on Viktor's disk;
  Viktor read 84 to 100 on every pair's hand-run panel): trend health 83.72
  (AEROUSDT) to 100.00 (SOLUSDT) on the hand runs before `0491b84`, and 83.71 to 97.00
  on the first scheduled run, at 14:05. On all 21 records the slope term was 44.95 to
  45.00 of its 45 points, for average EMA slopes of 0.037% to 0.237% per bar, so the
  scores differed only through ADX (23.7 to 40 of its 40) and RSI's band (12 or 15 of
  15); on 9 of the 21 the ADX term was at its cap too, and the score read 97.00 or
  100.00. Each
  score was recomputed from its record's own EMA slopes, ADX and RSI with the formula at
  lines 136–160 of `0491b84` (122–123 above are the review's, at `9e42d30`), and every
  one matched. All ten pairs were falling with Bitcoin that day: one market state, not
  21 samples. **25 October:** trend health is removed, and its tiers with it (DECISIONS,
  "Ruling, 25 October 2026 — the engine's indicators …", ruling 4), in the redesign,
  entry 53; its scale is no longer the question. **17 December: closed by the
  redesign**, read from the code at `deddb2e` (this file had not said so): stage 4 took
  the tiers from it and stage 5 removed the score; `tanh` is left in a comment.
- **Spike detection watches 20 bars while the volume profile reads 450 (round 8's F7).**
  `indicators/indicators.py:767–771`. Widening the window degrades more runs, so it
  changes trades. Viktor's, not ruled (the triage of 5 October). **19 December:
  decided, no change** (DECISIONS, "Decision, 19 December 2026 — entries 16 and 25 …",
  Claude's under the delegation of 23:01, his to reverse): the guard keeps its 20
  candles, gate 8's window. The frame's 449 would degrade 58.1% of 3,864 runs against
  1.7% today, and a volume the exchange did not record is refused anywhere in the frame
  by entry 2's turnover check. Closed.
- **The divergence veto (the review's B4).** Momentum divergence compares the close and
  RSI now with the same four bars earlier, not highs with highs
  (`indicators/trend_health.py`, section 5), and it vetoes the side it points against;
  the review counted it on 11.9% of real bars. Its labels landed at `22a9a35`: the
  sentences say "price/RSI disagreement over four candles"
  (DECISIONS, "Ruling, 14 October 2026 — B4's labels: their shape"). Whether it should
  veto is a trading rule — Viktor's, not ruled.
- **The keys `momentum_divergence` and `divergence_direction` keep their names** (B4's
  labels, 14 October). Renaming them changes the decision contract, the golden snapshot
  and more than 15 test files for a word, so the sentences that print them were
  corrected and the rename waits for after the audit, as `REGIME_HYSTERESIS_THRESHOLD`'s
  does (DECISIONS, "Ruling, 14 October 2026 — B4's labels: their shape", point 3).
  **19 October:** at `d2dddf7` the two keys are named in thirteen test files and the
  golden fixture (a text search), not in more than 15.
  **17 December: renamed**, by the commit after `deddb2e`, to names Viktor ruled at
  00:18 that day by agreeing to Claude's suggestion (DECISIONS, "Ruling, 17 December
  2026 — wave 3 …"): `price_rsi_disagreement` and `disagreement_direction`, the words of
  the sentences that print them. With them the one sentence B4 had missed, the RSI
  failure's, which said "the momentum divergence cannot be read". Guarded, with entry
  32's and the window's, by `tests/test_names_say_what_they_measure.py`, which reads
  from the parse tree that no file `code_hash` reads uses an old name.
- **`models/bias_engine.py` scores a volume label it does not know as neutral** (found
  filing B4's labels, 14 October). `_VOLUME_SENTIMENT_SCORES.get(…, 0.0)`: UNKNOWN
  VOLUME is not one of its keys, so a failed volume read counts towards the bias exactly
  as NEUTRAL VOLUME does. Whether a failed read should count is a weighting question —
  Viktor's. On this list by the 22 September ruling, not separately ruled.
  **17 December: closed by the redesign**, read from the code at `deddb2e` (this file
  had not said so): stage 5 removed the weighted sum and `_VOLUME_SENTIMENT_SCORES` with
  it, and no gate reads the volume label.
- **Two words for a regime that was not read** (found filing B7, 15 October).
  `validate_risk_parameters` returns "UNKNOWN" where no regime can be computed (a price
  or stop that is not finite or not positive, and its except branch);
  `classify_risk_regime` returns "UNKNOWN RISK" for a volatility state it does not know,
  and the router, `decision_model` and the panel default an absent regime to "UNKNOWN
  RISK". Each branch that says "UNKNOWN" already fails `risk_valid`, so neither word
  decides anything. One word for one meaning is F8's class; B7's ruling did not reach
  it, so it is not changed. Viktor's whether it joins the batch or waits; not ruled.
  **27 November: changed**, by `cfa7b88`, in the shape Viktor
  ruled at 20:00 that day by agreeing to Claude's suggestion (DECISIONS, "Ruling,
  27 November 2026 — entry 20 …"): (a) the three branches say "UNKNOWN RISK"; (b) a
  stop at or below zero under a positive price, a distance of 100% or more, is refused
  after the regime is classified and records EXTREME RISK, its message and place
  unchanged — found reading the code for the shape, B7's docstring having listed it
  as a case with no regime. No verdict, reason or action moves. Guarded by
  `tests/test_no_regime_has_one_word.py`, which reads the one word from the source as
  well as from the inputs, the router's, `decision_model`'s and the panel's defaults
  among it.
- **The BTC section's `degraded_inputs` holds only what BTC's trend health reports**
  (found filing B9, 15 October). The comment above it in `core/engine_core.py`'s BTC
  block says a BTC indicator failure "is recorded below, inside btc_context itself";
  the code records `btc_trend`'s own `degraded_inputs`, so a failed BTC indicator that
  trend health does not read reaches only the log line ("BTC context indicator
  failure"). Since B9 a failed BTC SuperTrend makes the section unavailable, so it is
  not one of them. Reference only; changes no trade. On this list by the 22 September
  ruling, not separately ruled. **20 October: changed** by `8360923`, comment only
  (`ed005a0` left this sentence saying "the commit that writes this line"; corrected
  the same day): it says what is recorded — trend health's own `degraded_inputs`
  and no other BTC failure — with a dated note on what it said. Found doing it: entry
  47, at the end of this list, whose landing on 16 December replaced that list and the
  note.
- **Thresholds fixed for 4h (the review's B5).** The volatility bands (ATR/price over 1%,
  2% and 4%), the stop limits (0.2%, 8% and 15%), the structure threshold (0.15%) and the
  VWMA and HVN bands are percentages of price whatever the timeframe. On AERO 1d, ATR/price
  was above 4% on every one of 90 daily bars (the review's count), so every bar would be
  EXTREME VOLATILITY and every trade refused. Viktor's, before any timeframe but 4h is
  used. **20 October:** ruled 4h only for now, with a guard that refuses any other
  timeframe, in wave 2 (DECISIONS, "Ruling, 20 October 2026 — B5: 4h only for now …").
  **26 November: the guard landed**, by `49ca50c`: the run
  returns an error object, "Refused: timeframe …", for anything but `"4h"` compared
  exactly, before it reads or writes anything (`core/engine_core.py`,
  `DECISION_TIMEFRAME`; `tests/test_engine_refuses_other_timeframes.py`). Its shape is
  Claude's, set when it was built, as the ruling says, his to reverse: a constant in
  `core/engine_core.py` rather than a setting beside `config.TIMEFRAME`, so that
  changing the setting cannot change what is allowed, and the check in
  `Phase7Engine.run`, the one place every route to a decision passes, rather than in
  `main.py`. The thresholds for each timeframe wait without a date.
- **The Constitution, read with hostile intent (the review's C1–C7).** It checks how the
  engine reports, not whether it works (C1); Item 7 is satisfied by a label (C2); three of
  the four test bugs break no rule as written (C3); the severity rubric against round 8's
  severities (C4); the builder writes what the auditor checks against (C5); stale or
  self-contradicting text (C6). C7 lists candidate amendments, not proposals. Viktor's; an
  amendment to Tier 1 or Tier 2 needs a reviewer who is not Claude. **Stays before
  Amazon's audit**, on its own track (the ruling of 19 December on entry 10).
  **20 December: C1 and C2 ruled, as drafts** (DECISIONS, "Ruling, 20 December 2026 —
  entry 23, C1 …" and "… C2 …", Viktor's, by agreeing to Claude's suggestions). C1:
  whether the engine makes money stays with Goal B; one amendment, Item 16 rewritten so
  every part, new or already in the engine, is shown able to change a decision; Items 9
  and 15 unchanged. C2: Item 7 gains one sentence, a LONG or SHORT is a prediction and
  is shown as untested until Goal B's verdict supports it; the panel's line is entry 78.
  Both stand only after one review by a reviewer who is neither Claude nor Amazon's
  model, Claude to propose the reviewer, and his approval; they land before Amazon's
  audit. **20 December, 19:45 to 19:48: C3 to C7 ruled** (DECISIONS, "Ruling,
  20 December 2026 — entry 23, C3 and C4 …", "… C5 …", "… C6 and C7 …", Viktor's, by
  agreeing to Claude's suggestions). No further amendment: C3 and C4 go into rev 10 of
  Amazon's instruction (a defect no rule covers counts as a finding when Part 6 names it
  with file and line; every Tier 1 finding says whether it can reach a live decision and
  by which path); C5 is a standing ruling on every audit's instruction (outside review
  before the send, rulings and code cited not paraphrased, "Found means" fixed before
  the send); C6 repairs four stale passages in v1.1 with the drafts, the failed-run
  point closed by entry 24; C7 closes. **Fully ruled.** **20 December, 23:15: the
  reviewer ruled** (DECISIONS, "Ruling, 20 December 2026 — entry 23's outside reviewer is
  GPT-6 Astra …", Viktor's, by agreeing to Claude's suggestion): GPT-6 Astra, pinned
  `openai/gpt-6-astra-20260903` on OpenRouter; the review right before Amazon's send, the
  score check after Amazon's report, each in a fresh conversation (Open items).
- **Two points of round 8's Part 7 reply.** §1(3): `models/entry_model.py`'s and
  `indicators/trend_health.py`'s default responses return finite zeros, which the panel
  prints as `0.00/100` where "not computed" is available. §1(5): a failed run returns
  before `decision_log.write` (`models/signal_router.py:162–169`), so a day the engine
  could not run leaves no line in the log, and twelve months of paper trading will need
  those days (the review's C6, item 4). Both confirmed from the code by the review.
  Whether they join the batch is Viktor's to answer.
  **20 October, checking entry 37:** round 8's Part 4 says the same of §1(3) through
  `test_absent_scores_print_as_absent_not_as_zero`, and it holds. Each default response
  forced through the router on the pinned set (Linux sandbox): trend health's printed
  TREND "(Score: 0.00/100)"; entry_model's printed "0.00/100" on ENTRY QUALITY and
  Proposed Entry, and the run was recorded as not degraded, trading authorized, the
  action CONSERVATIVE LONG: that response names no degraded input. On the engine's path
  trend health reaches its own when both slope columns are
  missing, or on any exception; entry_model reaches its only on an empty frame or a
  close that is not a positive number, which the validation refuses first (read from
  the code, not run). The test Part 4 asked for — the engine's own default responses,
  rendered through the router — would fail today, so it comes with this entry's fix,
  which also brings that test's docstring of 20 October current.
  **2 December: §1(3) found gone, §1(5) changed**, by `1e8810a`. §1(3), read at `cfa7b88` and forced through the router on both pinned
  series in the Linux sandbox: the trend readings' default response leaves no score
  line to print (the TREND line went at stage 5) and the run is degraded; entry
  quality's prints "not computed", its score None since stage 4, and the run is
  degraded. Part 4's test lands as a guard,
  `test_the_engines_own_default_responses_print_no_zero`, and the docstring of
  20 October gains a paragraph saying so. §1(5), in the shape Viktor ruled at 10:02
  that day by agreeing to Claude's suggestion (DECISIONS, "Ruling, 2 December 2026 —
  entry 24 …"): each of the router's six returns of an error appends one record to
  `phase7_failed_runs_<pair>.jsonl` beside the decision log, never into it, carrying
  the error in full, so a failed fetch's record quotes the exchange (§1(5)(a)).
  Guarded by `tests/test_a_failed_run_is_recorded.py`, which reads from the parse
  tree that every return is the decision or the recorded failure.
- **A longer daily window for macro** (the Freqtrade comparison, 5 October). The engine
  decides macro on 99 closed daily candles. On 99-candle windows the comparison found
  EMA-50 off by a median of 0.2% against a long history, and the close-above-EMA-50 side —
  which is `macro_bias` — flipped on 5 of 294 AERO windows and 7 of 294 BTC windows, with
  4h candles standing in for daily ones. About 200 daily candles would settle it. It
  changes macro readings, so it is Viktor's. **19 December: decided** (DECISIONS,
  "Decision, 19 December 2026 — entries 16 and 25 …", Claude's under the delegation of
  23:01, his to reverse): 200 closed daily candles, `macro_limit` 201, built in the
  patch that carries entries 9, 71 and 72. On 99 candles about 14% of EMA_50 is still
  its starting mean, on 200 about 0.25%; measured on the archives, 0.30% to 0.90% apart,
  and no side changed in 157 comparisons. **20 December: built**, `macro_limit` 201, by
  the commit after `2824d5b`. Closed.
- **Goal B's precondition 2 would let the day's candle leak in** — an observation on the
  ratified text, made on 5 October from two documents, not from code: nothing of the
  harness exists. The precondition truncates every series by candle open time strictly
  before `t`. A daily candle opened at 00:00 is before a decision at 12:00 the same day,
  so it is kept, and a pinned file treats every row as closed (DECISIONS, finding 16,
  "Pinned data") — so the engine would read the whole day's candle, the leak the
  precondition's own text warns against. Keeping a candle only once its open time plus one
  bar is at or before `t` gives the same rows on 4h and keeps the forming daily candle
  out; Freqtrade does it by shifting a higher-timeframe candle one interval forward (the
  comparison's item 4). Changing a ratified specification is Viktor's.
  **26 October: decided**, by Claude under Viktor's delegation of 19:02 ("I don't
  understand. Just fix it as you see fit."), filed by `78204ff`
  (DECISIONS, "Decision, 26 October 2026 — Goal B keeps a candle only once it has
  closed at `t` (entry 26)"): at `t` a candle is kept only when its open time plus
  one bar of its own timeframe is at or before `t`, the live engine's own rule
  (`_split_forming`, read at `3d7e6cb`); `t` is the moment the decision is made; and
  the negative control's noise covers every candle the rule drops, which the ratified
  control — noise on the bars after `t` — did not reach for the daily candle.
  Precondition 2 is amended in place. Docs only; nothing of the harness exists.
  Viktor's to reverse.
- **`calculate_dynamic_bias` takes `trend_exhaustion` and never reads it**
  (`models/bias_engine.py:184` and `:264`, read at `c2b07fb`): the flag is coerced to a
  bool and then unused, so the bias score does not see it, and a caller would think it
  does. Found by Claude scoping fix 2 on the night of 5 to 6 October. It changes no
  trade; on this list by the 22 September ruling, not separately ruled. **Held back for
  Amazon's audit as H2** (the same ruling): left as it is until after the audit. **Gone
  with the redesign:** stage 5 removed `calculate_dynamic_bias` with the weighted sum.
  Replaced as a held-back defect on 17 November (H6 to H8, this list's last entries).
- **Two counts in `models/risk_model.py`'s docstrings are wrong** (read at `1b25f36`,
  from the parse tree): `read_risk_verdict` says `validate_risk_parameters` has six
  return paths, and it has seven; `validate_risk_parameters` says "the three
  early-return branches", and four return before the regime is classified. Both were
  wrong before fix 3, which leaves them as they were. Found by Claude scoping fix 3 on
  6 October. Labels only; on this list by the 22 September ruling, not separately
  ruled — they fit the label and record batch if Viktor adds them to it. **20 October:**
  the first changed by `8360923`, six to seven, in place, with
  no note in the docstring (a note's four lines broke entry 48's test, below): counted
  from the parse tree at `26a05dc`, where the sentence was written, at
  `fcb7823` and at `391c338`, the function has always had seven returns, each a bool
  literal. The second had already been corrected at `d77a8c4` (B7), by a paragraph
  under the wrong one, which the docstring keeps; this entry was not updated then.
- **`calculate_stop_targets` still defaults `volatility_state` to `"NORMAL"`**, a state
  `calculate_dynamic_regime` never produces, and gives every state it does not name the
  factor 1.0 — so an unknown volatility gets the medium stop. Unreachable on the engine's
  path: the engine's UNKNOWN means the decision bar's ATR or close is not a finite
  positive number, and the same function raises on that first. Fix 3 removed the same
  default from `validate_risk_parameters`, where it fed the regime; the stop was not
  fix 3's to change. Found by Claude on 6 October. It changes no trade.
  **4 December: changed**, by `eb0819a`, in the shape Viktor
  ruled at 10:11 on 3 December by agreeing to Claude's suggestion (DECISIONS, "Ruling,
  3 December 2026 — entry 29 …"; shape B of the two put to him): `volatility_state`
  has no default, MEDIUM VOLATILITY's 1.0 is named, and any other state is refused,
  after the checks on the price, the ATR and the side, as "No risk plan can be
  produced". Read against the code at `7a78db5` first: the entry held as written. No
  decision moves on the engine's path; an unknown state gets no plan where it got the
  medium stop. Guarded by `tests/test_stop_volatility_state_is_named.py`, which also
  reads from the parse tree that the states the stop names are the ones
  `calculate_dynamic_regime` produces, less UNKNOWN.
- **STATUS reads ACTIVE ENTRY ZONE up to half a band-width outside the band**
  (`models/entry_model.py`, `dist_to_mid <= zone_width`, read at `ae37795`). The
  test is the close's distance from the band's midpoint against the band's full width,
  so ACTIVE covers the band and half its width again above and below it. ACTIVE
  scores the zone's full 30 points and is what `decision_model` reads as
  `entry_active`, so it can change which tier a setup reaches. Found in Claude's review
  of 5 October, in F5's row ("Also not in round 8"); not ruled in the triage, which
  made F5 a label fix. Seen again building F5 on 10 October. On this list by the
  22 September ruling, not separately ruled.
  **17 December: closed by the redesign**, read from the code at `deddb2e` (this file
  had not said so): since stage 4 STATUS says whether the close is inside, above or
  below the band, and AGGRESSIVE reads that, by his ruling of 7 November; the words
  ACTIVE ENTRY ZONE are left in comments.
- **Whether a gap at the decision bar is refused depends on whether a later bar
  exists** (`clean_series`'s forward-fill branch, read at `9d00d99`; seen building F6,
  11 October). An indicator with no value at the last row stays NaN and the run is
  refused (finding 3's trailing edge); the same gap at an earlier row is filled from the
  row before it. `[1, 2, NaN]` cleans to `[1, 2, NaN]`, `[1, 2, NaN, 4]` to
  `[1, 2, 2, 4]` (run in the sandbox). No value is taken from a later row — F6's test
  holds for it — but a backtest that computes indicators once over its whole history
  would decide on a carried-forward value at a bar where the live engine, deciding at
  that bar, would have reported a failure. Goal B's harness is where it matters; nothing
  on the engine's path today. On this list by the 22 September ruling, not separately
  ruled.
  **27 October: ruled**, by Viktor, agreeing to Claude's suggestion at 10:07, filed by
  `0d86fda` (DECISIONS, "Ruling, 27 October 2026 — a backtest
  decides through the live path (entry 31)"): the harness reaches the engine only
  through the single-decision path a live run takes, on the files truncated at `t`, and
  never computes an indicator once over the whole history; its record at `t` is what
  that path returns, and a test planting missing values at sampled decision bars
  checks it. `clean_series` is not changed. Read again at `78204ff`: the two examples
  above hold (Linux sandbox). Docs only; nothing of the harness exists.
- **`REGIME_HYSTERESIS_THRESHOLD` is a dead band, not hysteresis** (`structure/
  structure.py`; F9, 12 October). Renaming it moves `run_hash` and the golden snapshot,
  so the name was kept and its comment corrected; the rename waits for after the audit,
  with CONFIRMED's (DECISIONS, "Ruling, 12 October 2026 — F9's shape and scope").
  **17 December: renamed `REGIME_DEAD_BAND`**, by the commit after `deddb2e`, with entry
  18's keys and `VWMA_LENGTH`, by the same ruling (DECISIONS, "Ruling, 17 December 2026
  — wave 3 …"). Its value, 0.0015, does not move.
- **Found by the fallback sweep, not changed by it** (13 October; line numbers at
  `ef65f46`; DECISIONS, "Ruling, 13 October 2026 — the fallback sweep …", last
  section). `_build_decision_object`'s own parameter coercions: `degradation`,
  `provenance` and `lineage_record` read as `[]` or `{}` when not passed, and an
  `exit_watch` that is not a list recorded as `[]` — they serve direct callers, since
  on the engine's path every value now arrives by subscript. `core/engine_core.py`'s
  three other `degraded_inputs` defaults of `[]` (`:711`, `:770`, `:901`), "nothing
  degraded" when absent — not checked for reachability. The supertrend direction of
  0.0 when the `ST_Direction` column is missing (`:777`, `:905`) — reachable on an
  indicator failure, so a degraded value feeding the bias rather than an unreachable
  fallback; whether its absence is recorded as a degradation was not checked. On
  this list by the 22 September ruling, not separately ruled. **Since B9 (15 October):**
  Bitcoin's (`:905`) was B9's, which the triage of 5 October had put in the batch, so
  filing it here was Claude's error (DECISIONS, "Ruling, 15 October 2026 — B9:
  Bitcoin's SuperTrend is read directly"); it is read directly since `64ad625`. The
  asset's own (`:777`; `:797` at `d77a8c4`) stays here by that
  ruling, now checked: a failed SuperTrend is named in the run's `degradation`, which
  authorizes no trade and caps confidence at 50, and the 0.0 makes the factor score
  zero, as trend health scores its own missing inputs. Two residues, neither changing a
  trade: `lineage.bias_components` records the factor's input as 0.0 where nothing was
  measured, and the 0.0 is saved as the next run's prior state, so that run cannot flag
  a SuperTrend flip either, and does not say so (both run in the sandbox on the pinned
  set).
  **5 December: changed**, by `e0d1870`, in the shape Viktor
  ruled at 04:35 on 5 December by agreeing to Claude's suggestion (DECISIONS, "Ruling,
  5 December 2026 — entry 33 …"; shape B of the two put to him). Read against the code
  at `eb0819a` first: the router's coercions held as written, and so did the three
  `degraded_inputs` defaults (structure, trend readings, BTC's trend readings), each
  unreachable, every return of `calculate_structure` and `compute_trend_readings`
  carrying the key. Of the SuperTrend part, the `lineage.bias_components` residue
  left with stage 5, and the 0.0 saved as the next run's prior state stood (run in the
  Linux sandbox on the pinned set). The router's four inputs have no defaults and a
  value of the wrong type is refused; the three reads are direct, and a return without
  the key ends the run (structure, trend) or BTC's section (BTC), named; a failed
  SuperTrend's direction is `None`, saved as null, and Exit Watch compares neither side
  when either is absent; the failure's consequence no longer says "bias loses its
  SuperTrend factor". No decision moves on the engine's path. Guarded by
  `tests/test_fallback_leftovers_are_not_readings.py`. The sort's note that the
  SuperTrend part is near H2 no longer applies: H2 is not held back since 17 November
  (the set is H3, H6, H7 and H8), and none of those is in a file `e0d1870` changes.
- **The simulator writes an order on every run, a WAIT or a NO-TRADE included** (found
  filing B10, 15 October; `live_trading.py`, `run_once`, at `64ad625`). Every run that
  does not end in an error builds and writes a `sim_trade_<time>.json`, whatever the
  action, with that run's stop and targets — on a run with no trade, a plan the engine
  did not suggest. Its `decision` field says which, so a reader can tell, and nothing
  reads the files back (Open items, "what B6 left shared"); none has been written on
  Viktor's machine (no `logs\LiveSim` there, 15 October). It matters once paper trading
  reads these files. Changes no trade. On this list by the 22 September ruling, not
  separately ruled. **Held back for Amazon's audit as H3** (the same ruling): left as it
  is until after the audit.
- **`run_tests.py` counts a test that takes a fixture as an error, as it counts a real
  one** (round 8's Part 4, its structural point; ruled for this list on 15 October,
  DECISIONS, "Ruling, 15 October 2026 — Part 4's three test shapes", point 5). A real
  error that arrives in the same change as a fixture-taking test is removed leaves the
  count where it was. Counting the two apart would change the runner's output and move
  `code_hash`, since `run_tests.py` is one of its files. Changes no trade.
  **9 December: changed**, by `dbc239d` (this paragraph said "the commit that writes
  this line" at `7a4007d`; corrected by `65c3626`), in the shape Viktor
  ruled at 08:05 on 9 December by agreeing to Claude's suggestion (DECISIONS, "Ruling,
  9 December 2026 — entry 35 …"; shape A of the two put to him). Read against the code
  at `e0d1870` first: all 31 of `run_tests.py`'s errors were `TypeError`s for missing
  arguments, from tests taking a fixture or a parametrize mark's values; the entry held
  as written. A test with a parameter that has no default, read from its signature, is
  not called and is counted as not run, in the summary line and as `not_run` in the
  last-run record; the errors count is the real errors alone, and a green run exits 0.
  Shape B, A with pytest's skip counted apart too, was not chosen: it reaches only a run
  without `pandas_ta`, which none of the three is, and a skip stays an error there (the
  ruling, point 3). Guarded by `tests/test_run_tests_counts_argument_tests_apart.py`.
- **The non-finite panel test cannot reach LIVE PRICE** (found landing Part 4's three
  test shapes, 15 October). It sweeps the floats the golden decision holds, and the
  golden run is on pinned data, whose live price is null: with that line's finiteness
  guard removed for a present value, the test stays green (Linux sandbox). The line is
  guarded in the code. Changes no trade. On this list by the 22 September ruling.
  **20 October: changed**, by `e88e0dd`: the test puts a finite
  live price into the struct candle before anything renders — after asserting the
  fixture's is null — and its precondition asserts the panel prints one LIVE PRICE line
  with a price, so the sweep sets that price to +inf, -inf and NaN like every other
  float. Of the golden decision's nine null leaves, it is the only one the panel reads
  (`core/panel_render.py` reads `live_price` from the struct candle alone). With the
  line's check made `is not None`, the old test passes and the new one fails on the
  three renders of the live price ("$nan"); with the line not printed, the new one fails
  its precondition (Linux sandbox).
- **Part 4's other named tests are not checked against its description** (round 8,
  run 2, Part 4: the absence scans of its shape 1, and its shape 4,
  `tests/test_panel_prints_only_what_was_computed.py::test_absent_scores_print_as_absent_not_as_zero`).
  The three shapes the triage put in the batch, and the second shape's sibling, landed
  on 15 October; the rest were on no list by name. Changes no trade. On this list by
  the 22 September ruling.
  **20 October: checked and changed**, by `d508b29`. Part 4
  names, beside the four of 15 October: in shape 1, `test_no_order_execution_calls` "and
  its three siblings" — the file has four, all checked — and the scans in
  `tests/test_risk_verdict_is_read_not_assumed.py`,
  `tests/test_swing_structure_is_not_invented.py` and
  `tests/test_no_fabricated_defaults_remain.py`; in shape 3 the same, and
  `test_no_dead_columns.py::test_deleted_columns_stay_deleted` as honestly labelled and
  paired; in shape 4, `test_absent_scores_print_as_absent_not_as_zero` and a milder one
  this entry left out,
  `test_no_circular_reasoning.py::test_the_reasoning_no_longer_claims_trend_health_as_a_confidence_input`;
  in shape 5, `test_decision_contract.py`'s two early returns, as not that shape. Part 4
  is right on each defect, and on the two it calls sound beside them (read from the
  tests). Each scan's matcher is now a function the scan calls and a control feeds. Ten
  tests added: nine fail with the matcher or file list they check made to find nothing,
  the tenth, the manifests' control, with a manifest removed. Writing them found what
  the scans could not see, now read: `import json, ccxt`, and an import by name; in the
  manifests, the names pip installs binance and alpaca_trade_api under, and `~=`, `<`,
  `!=`, `>`, `<=`, extras and a marker; `.get("risk_valid",True)` without the space, a
  default of 1, and every engine module but the three sites — that guard also took the
  file as an argument, so `run_tests.py` never ran it; the current price returned
  through a local; and the analysis's defaults under any name but `result`, in a file
  whose scan had found no `.get` to read since 21 September. The "95" had had nothing to
  catch since `c4dfcc7` (1 September) removed the call's trend input; the test now holds
  that every figure the explanation states is the confidence or its scale. The
  absent-score test's setup cannot come from the router, as Part 4 says, and what the
  engine does send prints 0.00/100: entry 24's to fix, with its test (the entry above);
  this test gains a docstring saying so. Twenty negative controls on the engine, the
  manifests and the suite's own file walk: fourteen leave the old tests green and fail
  the new; six fail both (Linux sandbox). Not checked: the tests Part 4 names as sound
  in shapes 1 and 6 (three controls, four preconditions), and the three its judgement
  names for F1 and F5, both fixed and verified on 17 October.
- **Fable 5.1 works on this list after the audit** (DECISIONS, "Ruling, 29 September
  2026 — Fable 5.1 works on the list for after the audit, not before it"). Not a
  finding; recorded here so the list says who works on it after the audit.
  **20 October:** Claude builds the list, now worked before the audit; Fable 5.1 waits
  until after Amazon's audit, asked again at entry 10 (DECISIONS, "Ruling, 20 October
  2026 — Claude builds the list …").
- **The panel prints prices to four decimals** (found choosing the pairs, 17 October,
  reading `core/panel_render.py`): SWING STRUCT, EMA BAND, DECISION CLOSE, LIVE PRICE,
  STOP LOSS and the TARGET lines use `:.4f`, so on a pair priced under about $0.01 the
  panel cannot show the stop or the targets; the decision record keeps full precision.
  Panel only; nothing decides on it. On this list by the 22 September ruling.
  **9 December: found landed**, read by the session of 07:39 on 9 December, not run:
  `e022337`, the BLESS commit of 22 November, gives every price line at least four
  significant figures and never fewer than four decimals (`_price_decimals` in
  `core/panel_render.py`; THE REDESIGN'S BUILD, above), guarded by
  `tests/test_panel_price_decimals_follow_the_price.py`, and this entry was not marked
  then. **9 December, 16:30: closed** by `e022337`, by Viktor's ruling of that time,
  by agreeing to Claude's suggestion (DECISIONS, "Ruling, 9 December 2026 — entry 39
  …"), filed by `2fed6cd`; nothing more is built (this paragraph said "the commit that
  writes this line" and "this session" of it from `2fed6cd` to `96d9abe`; named by the
  commit after `96d9abe`). Read by the session that opened at 16:27 on 9 December
  against the code and the test at `65c3626`, not run: every price line the
  entry names prints with `_price_decimals`; his pytest run of 16:18 on 9 December
  recorded no failure. The rule stays Claude's, his to reverse.
- **"AERO" in names and one log line, whatever the pair** (found the same way):
  `core/engine_core.py`'s warning when the BTC context fails says "AERO analysis above
  is unaffected", and `models/btc_context.py`'s `compute_correlation_beta` takes
  `aero_closes`, its docstrings saying AERO. `a530006` fixed two panel lines of this
  kind (Review findings, 1). The process log and names only. **26 November: landed**,
  by `5acbf80`: `compute_correlation_beta`'s first parameter is
  `asset_closes`, its locals and the join's column `asset_*`, and its docstring and the
  module's header name the traded asset; the log line reads "BTC context analysis
  failed (<asset> analysis above is unaffected)", the asset from `asset_name()`, the
  function the panel's sentence for the same failure uses, so the process log and the
  panel name it alike (`tests/test_the_engine_names_the_asset_it_runs.py`). The shape is
  Claude's under the sort of 19 October, his to reverse. Left, and why: `test_live.py`,
  a hand-run script, names AEROUSDT as the pair it runs, which is a choice of pair;
  and the comments dated to runs on AERO, which describe those runs.
- **On a degraded run, TRADE QUALITY's Proposed Entry is capped and no sentence says so**
  (found reading DOGEUSDT's first live panel, 17 October; read from the code):
  `models/decision_model.py`'s `_apply_degradation` caps `proposed_entry` at
  `DEGRADED_CONFIDENCE_CEILING` (50) as well as the confidence, as the degrade ruling of
  29 August says, but adds a reason sentence for the confidence cap only. The panel then
  printed ENTRY QUALITY 89.17/100 and, under TRADE QUALITY, Proposed Entry 50.00/100, with
  nothing to say why the two differ. Panel and reasoning only; a degraded run authorizes
  no trade. On this list by the 22 September ruling.
  **17 December: closed by the redesign**, read from the code at `deddb2e` and run in the
  Linux sandbox (this file had not said so): stage 5 (`f6fff24a`) removed Proposed Entry
  from the record and the panel, and the cap with it. With SuperTrend made to fail on the
  pinned trade series, the panel printed ENTRY QUALITY 79.83, the record's own score,
  uncapped, and the reasoning said that the run is degraded and that LONG became NO-TRADE
  because of it. Nothing is left to word.
- **A run on another pair that does not go through `main.py` records `config.SYMBOL` as
  AEROUSDT** (found writing the ruling of 17 October): `decision_log.config_snapshot`
  records `config.SYMBOL`, which only `main.py` sets to the run's pair, since
  `0491b84`. `live_trading.py`'s `run_once(symbol)` and the tests pass a
  symbol without setting it, so their records say AEROUSDT. It distinguishes `run_hash`
  more, not less; it misleads a reader. Changes no trade. **11 December: landed**, by
  the commit after `4160d27`, its shape Viktor's ruling of 19:19 that day, by agreeing
  to Claude's suggestion, shape A (DECISIONS, "Ruling, 11 December 2026 — entry 42 …"):
  `config_snapshot` takes the run's pair, with no default value, and records it as
  SYMBOL, so a record and the settings its `run_hash` is computed from name the pair
  the run was for, whatever started it; a run `main.py` starts records and hashes as
  before (`tests/test_a_record_names_its_own_pair.py`). From `e022337` to this landing
  the default these records named was BLESSUSDT. None of the 1480 live records in the
  backup copies at `4160d27` named another pair than its decision's (read in the Linux
  sandbox): every real record was made through `main.py`.
- **A flat candle can be credited to the wrong volume bin** (found 18 October, read at
  `fbd7877`, by a search of the files a scoped package on Items 2, 3, 6 and 18 would
  carry, made to find a held-back defect). `indicators/volume_profile.py`,
  `compute_volume_profile`, the branch for a candle whose range is at most one
  millionth of its price, gives the candle to the bin whose nearest edge is closest.
  Neighbouring bins share an edge, so for a candle in the lower half of a bin the two
  distances tie, and the strict `<` gives it to the bin below. In the Linux sandbox,
  with ten bins of width 1: a flat candle at 4.2 landed in (3, 4] and HVN read 3.5; at
  4.7 it landed in (4, 5]. The repository's real candle files — AERO 4h and 1d, BTC 4h
  and the clean fixture — hold no flat candle. HVN can move by one bin when a flat
  candle carries a bin's volume. **Held back for Amazon's audit as H5** (DECISIONS,
  "Ruling, 18 October 2026 — the four held-back defects …"): left as it is until
  after the audit. **Since the reading of 14 November, not minor** (computation 5), so
  by the decision of 25 October it is fixed in the redesign, with its code (the
  draft's §8, version 9, has the fix and its tests), and replaced as a held-back
  defect. **Fixed by stage 1 of the redesign's build, 14 November:** a flat candle
  goes to the bin that holds its price (`tests/test_flat_candle_goes_to_its_bin.py`,
  whose 4.2 test fails on the code before it). Replaced as a held-back defect on 17
  November, with H1 and H2, by H6 to H8 (this list's last entries); what H5 tested, a
  calculation at its edge, none of them does, and a defect that does is still owed (Open
  items).
- **`_compute_trade_quality` takes `trend` and `final_action` and reads neither**
  (`models/decision_model.py:872`, found by the same search). Its only use of `trend`
  went at sequence item 11, as the comment inside it says; `final_action` is never
  read. Changes no number. On this list by the 22 September ruling. **Gone with
  stage 5** (`f6fff24a`), which removed trade quality and the function with it: at
  `fef9b4a` the name appears only in comments (`models/signal_router.py`, two tests),
  read on 26 November; nothing is left to fix. This entry did not say so from stage 5
  to `fef9b4a`.
- **`data/validation.py` imports `math` and never uses it** (line 121, found by the
  same search). Cleanup only. On this list by the 22 September ruling. **26 November:
  landed**, by `1d57c00`, with 46 and 65: the import and the
  blank line under it are gone, and the module's parse tree is the old one less that
  import (read in the Linux sandbox).
- **`plot_engine_chart` binds a loop variable it never reads** (`utils/plotting.py`,
  line 231, read at `d2dddf7`; found 18 October by the same search):
  `for i, (target, label, color) in enumerate(…)` never reads `i`. Cleanup only;
  `code_hash` moves, since the file is fingerprinted. The ruling of 18 October named it
  among the search's results and did not put it on the list; added on 19 October by the
  22 September ruling, with 45 (DECISIONS, "Ruling, 19 October 2026 — the list for
  after the audit, sorted …"). **26 November: landed**, by `1d57c00`, with 45 and 65: `for target, label, color in [(t1, …), (t2, …), (t3, …)]`, the
  list no longer passed through `enumerate`; the loop's body and the rest of the
  module's parse tree are unchanged (read in the Linux sandbox).
- **BTC structure's degradations are neither recorded nor logged** (found 20 October,
  landing entry 21; read at `391c338`). The BTC block in `core/engine_core.py` calls
  `calculate_structure` on BTC's frame and passes its regime, sequence and volume
  sentiment to BTC's bias, but never reads its `degraded_inputs`, and
  `structure/structure.py` has no logger. So a BTC structure sub-routine that fails
  hands BTC's bias its UNKNOWN reading with nothing recorded and nothing logged. The
  asset's own structure failures are recorded (`degradation.extend` on
  `structure_obj`'s list). Reference only: BTC changes no trade (N5). Not changed.
  Entry 47; not in the sort of 19 October. Claude's suggestion, his to change: record,
  Viktor (shape), S, wave 2, with 33.
  **16 December: landed**, by the commit after `b4c5bce`, its shape Viktor's ruling of
  22:30 that day, by agreeing to Claude's suggestion, shape B (DECISIONS, "Ruling, 16
  December 2026 — entry 47 …"). Read again at `b4c5bce` first: the redesign had removed
  the BTC bias this entry names as the reader, and what was left of it was the regime,
  the one structure reading a line of BTC's section prints. Found with it: a failed BTC
  ATR printed BROAD MARKET STRESS: No beside Vol: UNKNOWN, and the list named ADX and
  RSI, which no BTC line reads. `btc_context.degraded_inputs` now names the readings the
  section's own lines went without (`models/btc_context.py`, `name_missing_readings`),
  the stress is null and prints UNKNOWN when the volatility was not measured, BTC's
  structure failures are logged, and BTC's trend readings are no longer taken
  (`tests/test_btc_section_names_what_it_lacked.py`). None of the 1478 BTC sections in
  the backup copies at `4160d27` had a reading missing (read in the Linux sandbox).
- **`test_the_location_check_can_fail` reads `models/risk_model.py` from the working
  tree** (`tests/test_send_round8_fix_verification.py`; found 20 October, landing entry
  28). It needs `stop_mult = ATR_STOP_MULT * vol_multiplier` at line 400, so any change
  that adds or removes a line above it fails the suite — the first build of entry 28's
  change added four docstring lines and failed it (1 failed on all three runs, in the
  sandbox). Its neighbour, the citation check, reads the file from the commit that last
  changed the instruction, and holds. Changes no engine code. Entry 48; not in the sort.
  Claude's suggestion, his to change: test gap, Claude, XS, wave 1 — and before any
  wave 2 change to `models/risk_model.py`. **20 October: changed**, by `ed005a0`: the
  test reads the file through `_instruction_tree()`, the reader its
  neighbour uses, so the two read the same tree — the commit that last changed the
  instruction once it is committed and unchanged, the working tree before. A line added
  above line 400 in the working tree fails the old test and not the new one; with the
  instruction also changed in the working tree, both tests read the working tree and
  both fail (Linux sandbox).
- **`conftest.ENGINE_MODULES` is not every module in the engine** (found 20 October,
  writing entry 37's controls; read at `e88e0dd`). Its comment says "Every module in the
  engine"; its 21 leave out `core.code_fingerprint`, `core.lineage` and
  `utils.decision_log_backup`, added on 6, 2 and 12 September. `test_every_module_imports`
  imports only the list, so an error at module level in those three is caught only where
  something else imports them: `core/engine_core.py` the first two, and each has a test
  file that imports it (a text search). The execution scans read all three, as they
  walk the tree; their new coverage control, anchored on the list, does not require
  them. Changes no engine code. Entry 49; not in the sort. Claude's suggestion, his to
  change: test gap, Claude, XS, wave 1.
  **24 October: changed**, by `ad34c02`, at Viktor's go:
  `ENGINE_MODULES` names the three, so `test_every_module_imports` imports 24 modules
  where it imported 21, and `test_engine_modules_is_every_module_in_the_tree`, new,
  holds the list to the tree: every `.py` file `core/code_fingerprint.py` reads for
  `code_hash` must be a module the list names, a package marker with no statement in it
  but a docstring, or one of the two scripts `conftest.NOT_ENGINE_MODULES` names with its
  reason, `run_tests.py` and `test_live.py`; and every name in either list must be a
  file. Against the list as it was, the new test fails naming exactly the three. With
  an error raised at module level in `utils/decision_log_backup.py`, the import check
  passed at `34d8e3b` and fails now, naming it; with one in `core/code_fingerprint.py`,
  without `pandas_ta`, the same. The two modules the import check excuses without
  `pandas_ta` are still `core.engine_core` and `indicators.indicators` (Linux sandbox).
- **`README.md` writes the watched error count** (found 20 October, landing entry 37).
  Its Tests row and its "All tests currently pass" paragraph give `run_tests.py`'s
  errors as a number, where the ruling of 15 October has them written only in this file
  (point 5, which named `run_tests.py`'s docstring and three test files, not README);
  and the paragraph says the count stays flat "except when a new fixture-using test is
  added on purpose", which a test made fixture-free, as entry 37's was, also moves.
  Entry 37's commit set both numbers to 31 with the other counts. Docs only. Entry 50;
  not in the sort. Claude's suggestion, his to change: docs, Viktor (shape) — point 5
  was his — XS, wave 1.
  **27 October: changed**, by `713e084`, Claude's decision under
  Viktor's delegation at 17:52 (DECISIONS, "Decision, 27 October 2026 — README does not
  write the watched error count (entry 50)"), his to reverse: README writes no number
  for the errors in either place, each pointing to "Test suite" in this file, and the
  paragraph names every way the count moves. Point 5 is not amended.
- **The suite's file walk and `code_hash`'s exclude different directories** (found
  24 October, landing entry 49; read at `34d8e3b`). `conftest.all_python_files` skips
  `.git`, `__pycache__`, `tests`, `Logs`, `logs`, `aider-env`, `.venv` and `venv`, and
  `docs` when asked to; `core/code_fingerprint.py`'s `EXCLUDED_DIR_NAMES` also skips
  `.pytest_cache`, `env`, `Backup` and `Claude outputs`. So a `.py` file under `env/`,
  `Backup/` or `Claude outputs/` is read by every test that walks the tree through the
  first — in `tests/test_imports.py`, `tests/test_execution_surface.py`,
  `tests/test_no_lookahead.py`, `tests/test_explicit_configuration.py` and
  `tests/test_risk_verdict_is_read_not_assumed.py` — and is not the engine by the
  second, the one entry 49's test uses: two lists of the same directories, drifted apart
  (rule 11). In the repository no directory of those four names holds a `.py` file, and
  on Viktor's disk none does outside `docs/` (his folders listed on 24 October); the
  two walks give the same files at `34d8e3b` (Linux sandbox), so nothing is read
  differently today. A virtualenv made as `env/` inside the repository would be walked
  by the suite. Changes no engine code. Entry 51; not in the sort. Claude's suggestion,
  his to change: test gap, Claude, XS, wave 1 — the suite's walk taking `code_hash`'s
  exclusions, with `docs/` added back for the compile check.
  **25 October: changed**, by `b387c03`, at Viktor's go:
  `all_python_files` takes `core.code_fingerprint.EXCLUDED_DIR_NAMES` when it is
  called, and gives `docs/` back to the compile check alone, so without the flag it
  reads exactly the files `code_hash` reads. Building it found a second walk of the
  engine with a list of its own, `test_no_engine_module_calls_utcnow` in
  `tests/test_no_fabricated_defaults_remain.py`, which skipped five fewer directories
  than `code_hash` — `.pytest_cache`, `env`, `aider-env`, `Backup` and
  `Claude outputs` — and it walks the tree through `all_python_files` now: the same
  defect, fixed with it (Claude's call, said before building). The new
  `test_the_suite_walks_the_files_code_hash_reads` builds a tree with a `.py` file in a
  directory of every name `code_hash` excludes, at the top, under `core/` and under
  `docs/`, and holds both of the suite's walks to `code_hash`'s on it and on the
  repository. Against the list as it was, it fails naming exactly the files under
  `.pytest_cache/`, `env/`, `Backup/` and `Claude outputs/`; with a name added to
  `code_hash`'s list it passes, and with that and a copy of today's list in
  `conftest.py` it fails naming the new name. A `.py` file with a syntax error under
  `Claude outputs/`, `Backup/` or `docs/Claude outputs/` failed the compile check and
  does not now; one under `docs/build/` fails it as before (Linux sandbox). Read and
  left: `tests/test_clean_checkout.py`'s copy list, which decides what a fresh clone's
  copy holds, not what the engine is, and `tests/test_main_takes_pairs.py`'s list of
  the engine's packages to copy, whose miss would fail its import. In the repository
  and on Viktor's disk, listed on 25 October, no `.py` file sits in a directory a walk
  now skips that it read before, so every walk reads the files it read: 33 for the
  engine, 55 with `docs/`.
- **The entry score's trend multiplier rewards agreement with itself** (found
  25 October, filing that day's rulings; read at `ad34c02`). `calculate_entry_quality`
  multiplies the score by 1.05 when the trade's direction agrees with trend health's
  EMA-slope direction label and by 0.90 when it opposes it
  (`models/entry_model.py:395–407`); the direction comes from that slope on 99.6% of
  the bars with a side (version 2, measured), and an entry score of 70 is the line
  between LONG and CONSERVATIVE LONG (`models/decision_model.py:485`, `718`, `746`).
  Removing it changed the tier on 61 of 2,970 bars in version 2's decision-impact test,
  never whether the engine traded. Rated Critical, a break of Tier 1 Item 11, by Claude
  under Viktor's delegation (DECISIONS, "Decision, 25 October 2026 — the trend
  multiplier is Critical, by F4's precedent"). Entry 52; fixed within entry 53 (ruling
  5): weighting, ruled, M, wave 4.
- **The redesign of 25 October** (DECISIONS, "Ruling, 25 October 2026 — the engine's
  indicators …"). One change: the EMA slope as the one direction source, with ADX, the
  structure regime and divergence as gates; continuation removed and volume sentiment
  out of the decision; SuperTrend as Exit Watch only; macro a gate on LONG only, out of
  the bias, the entry score and the validation score; trend health and its tiers
  removed, the tier from entry quality; entry quality as distance from the EMA band's
  middle in ATRs and HVN nearness, RSI in the divergence gate only, the trend and macro
  multipliers removed; confidence and the EV line dropped; `bias_score`'s weighting,
  and the HVN uses the confirmation of 27 September put with it, in the same change. It
  settles entries 11, 12 and 15, takes 14 and 19 into its scope (Claude's reading, his
  to change) and fixes entry 52. Its design — the ladder, the gates, the weights, and
  the strength floor the ruling of 5 September ("a lean is not a case") needs once the
  weighted sum is gone — is put to Viktor before it is built, with the tests and golden
  fields each part would move. The held-back defects it reaches: DECISIONS, "Decision,
  25 October 2026 — the held-back defects …". Entry 53: trading rules, Viktor (ruled;
  its design his to rule), L, wave 4, after the reading of 14 November and before the
  send.
- **The audit package's list of what is not the engine is its own** (found
  25 October, landing entry 51; read at `89d2367`). `docs/build/build_audit_package.py`
  walks the tree for the engine and test bundles an auditor reads, skipping its own
  `EXCLUDED_DIRS` — `docs`, `logs`, `.git`, `__pycache__`, `.pytest_cache`, `.venv`,
  `venv` and `node_modules` — where `code_hash` skips `core/code_fingerprint.py`'s
  `EXCLUDED_DIR_NAMES`. So a `.py` file under `Logs/`, `env/`, `aider-env/`, `Backup/`
  or `Claude outputs/` would go into the package as the engine, and is not the engine
  in any decision record; one under `node_modules/` is the engine to `code_hash` and
  would be left out. The same shape as entry 51, outside the suite (rule 11);
  `docs/build/send_round8_fix_verification.py` already reads `EXCLUDED_DIR_NAMES` from
  the module. No such file is in the repository or, listed on 25 October, on Viktor's
  disk, so the package is the same today. Changes no engine code. Entry 54; not in the
  sort. Claude's suggestion, his to change: audit tooling, Claude's under the
  delegation of 4 October, XS, wave 1 — before the package for Amazon is built.
  **26 October: changed**, by `9862568`, at Viktor's go: the
  engine bundle is `code_hash`'s own walk, `iter_source_files`, less `run_tests.py`
  and `test_live.py`, which `code_hash` reads and the package puts with the tests on
  purpose; the test bundle is those two and every `.py` under `tests/` in no directory
  `code_hash` skips, `tests` apart; both are read from the packaged tree's
  `core/code_fingerprint.py`, loaded by its path, when the bundles are made, and
  `EXCLUDED_DIRS` is gone. The new
  `tests/test_send_audit_round.py::test_the_package_reads_the_engine_code_hash_reads`
  builds a tree with a `.py` file in a directory of every name `code_hash` skips, at
  the top, under `core/` and under `tests/`, and holds both bundles to `code_hash`'s
  walk on it and on the repository. Against the script as it was, it fails naming
  exactly the files under `Logs/`, `env/`, `aider-env/`, `Backup/` and
  `Claude outputs/` at the top and under `core/`, and the one under `core/tests/`, in
  the engine bundle; `node_modules/` missing from it; the five under `tests/` in the
  test bundle; and the order. Called directly, the old script put a `.py` file under
  `Claude outputs/`, `env/` or `Backup/` in the engine bundle and one under
  `tests/Backup/` in the test bundle, and left one under `node_modules/` out; the new
  one puts the first four in neither bundle and the last in the engine bundle (Linux
  sandbox). The engine bundle's files are now sorted by path: `live_trading.py` and
  `main.py` move from after `__init__.py` to after `indicators/`. In the repository
  and on Viktor's disk, listed on 26 October, the bundles read the same 31 and 94 files
  they read.
- **The engine bundle's header says its files follow in path order, and its project
  files do not** (found 26 October, landing entry 54; read at `b387c03`).
  `build_audit_package.py`'s `_bundle` writes "N files follow, in path order" above
  each bundle. The engine bundle holds the engine's modules, sorted, and after them the
  five project files — `pytest.ini`, `requirements.txt`, `requirements-dev.txt`,
  `.gitattributes` and `.gitignore`, in that order — so the bundle as a whole is not in
  path order. A small untrue sentence in what an auditor reads about its own material,
  of the kind `_bundle`'s own comment calls "a small dishonesty" when it keeps the
  delimiter out of the header. Changes no engine code. Entry 55; not in the sort.
  Claude's suggestion, his to change: audit tooling, Claude's under the delegation of
  4 October, XS, wave 1 — before the package for Amazon is built.
  **26 October: changed**, by `3d7e6cb`, at Viktor's go:
  `_bundle` takes the files that go first, which it refuses unless they are sorted by
  path, and `then`, files that follow them in the order given, and makes the header's
  sentence about the order from the two: the engine bundle's now reads "N files follow:
  the first K in path order, then `pytest.ini`, `requirements.txt`,
  `requirements-dev.txt`, `.gitattributes` and `.gitignore`, in that order", and the
  test bundle's is unchanged. The files, their order and their hashes in the manifest
  are unchanged; `main()` passes the project files as `then`. The new
  `tests/test_send_audit_round.py::test_each_bundle_says_the_order_its_files_follow_in`
  builds both bundles as `main()` does, from the repository, and reads each header
  against the files that follow it; and the call that wrote the untrue header, the
  modules and the project files as one list, is refused. Against the script as it was,
  it fails on that call, which the old `_bundle` took. Kept, not changed: the order
  itself — the engine's modules first, then the files that build and pin them — and
  the bundles already sent, which are records (Linux sandbox).
- **A later session cannot compare a landed tree with the tree verified before
  delivery** (found 27 October, landing entry 31; read at `0d86fda`). The tree verified
  before delivery lives in the delivering session's sandbox, which does not outlast that
  session, and the patch that would rebuild it is deleted by its own step before the
  push. A landing check made by the next session can read that the files on Viktor's
  disk, his index and GitHub agree with one another, but not that they are the tree
  that was verified. Changes no engine code. Entry 56; not in the sort.
  **27 October: ruled**, by Viktor, agreeing to Claude's suggestions at 11:43
  (DECISIONS, "Ruling, 27 October 2026 — a commit names the tree verified before
  delivery"): every delivered commit message carries a `Verified-Tree:` line, the git
  hash of the tree verified before delivery, from `b8f88d8` on; and a commit-msg hook
  refuses a commit whose staged tree is not the one that line names. The hook is its
  own patch, next: tooling, Claude's to build, XS, wave 1 — if it adds no `.py` file
  outside `tests/` and `docs/`, it moves no `code_hash`. What it does with a message
  that carries no such line is settled with that patch.
  **27 October: landed**, by `a1c4218`, with Viktor's ruling at
  13:08, by agreeing to Claude's suggestion, that a message with no such line is
  stopped too (DECISIONS, "Ruling, 27 October 2026 — the commit-msg hook stops a
  message with no `Verified-Tree:` line"): `githooks/commit-msg`, and
  `tests/test_commit_msg_hook.py`, 11 tests, nine of them committing for real in
  throwaway repos (Linux sandbox). It adds no `.py` file outside `tests/`, and
  `code_hash` holds.
- **`run_tests.py` leaves no trace that it ran** (found 27 October, landing entry 31;
  read at `0d86fda`). pytest rewrites `.pytest_cache/v/cache/nodeids` at the end of
  every run, so a landing check can read that it ran after the apply; `run_tests.py`
  writes no file (a search of its code at `0d86fda` finds none), so its count rests on
  Viktor's silence. Changes no engine code. Entry 57; not in the sort.
  **27 October: ruled**, by Viktor, agreeing to Claude's suggestion at 11:43
  (DECISIONS, "Ruling, 27 October 2026 — a commit names the tree verified before
  delivery"): at the end of each run `run_tests.py` writes its finish time and its
  passed, failed and errors counts to an ignored file, which a landing check reads as
  it reads pytest's cache. `run_tests.py` is inside `code_hash`'s walk
  (`core/code_fingerprint.py` names it), so the change moves `code_hash` and waits for
  after the reading of 14 November: tooling, Claude's to build, XS, wave 2.
  **27 October: until it lands**, whether `run_tests.py` ran is one of a landing
  check's standing gaps, named once in DECISIONS and not reported at each landing
  ("Ruling, 27 October 2026 — a landing check does not report its standing gaps").
  **27 November: landed**, by `008f27b`: at the end of each run that tests
  anything, `.run_tests_cache/last_run.json` holds `finished` (local time with its UTC
  offset), `passed`, `failed`, `errors` and `filters`; a filter matching no file writes
  none, and a record that cannot be written prints one line and leaves the exit code
  alone (`tests/test_run_tests_leaves_a_record.py`). Found building it: the pre-push
  hook's handover check stops on any ignored file it does not know, so the folder is
  named in its routine list in the same commit. With it, whether `run_tests.py` ran
  leaves the standing gaps: a landing check reads the record as it reads pytest's cache.
  **First read at `008f27b`'s landing**, off his disk: 948 / 0 / 31, `filters` `[]`,
  finished 18:05:52 on 27 November, the file written at 18:05:52; read again, unchanged,
  by the session of 18:36. **9 December: found** that pytest's step wrote over the
  record with a filtered one from `008f27b` on (entry 74), which the commit that
  writes this line ends.
- **A reasoning sentence rounds a compared value across its threshold** (found
  1 November, by Viktor on his hand run of 16:09 on AEROUSDT; read at `248037d`).
  Decision Reasoning printed "Bias is bearish, trend strength 75/100 (down), below the
  75 the SHORT tier needs, with entry quality 92/100 — CONSERVATIVE SHORT." on a trend
  health of 74.52: the ladder compares the unrounded value with
  `AGGRESSIVE_TREND_HEALTH_MIN` (75.0), and the sentence prints it with `:.0f`
  (`models/decision_model.py:634`), so a value half a point or less below the line can
  print as the line itself beside "below the 75". The same rounding is in the
  CONSERVATIVE sentence's entry quality, compared with `AGGRESSIVE_ENTRY_SCORE_MIN`
  (70.0) (`:512`, `:519`), and, found by Claude reading the file the same day, in the
  lean sentence's bias strength, compared with `MIN_ACTION_BIAS` (30.0) ("only at
  30/100, below the 30 needed", `:687–688`). `:680` and `:774` print a rounded value
  beside a comparison they do not name — trend health under 40, and under the
  CONSERVATIVE line of 50 — and read the same way to anyone who knows the line. A
  sentence on the passing side cannot show it: each line is a whole number, and a value
  at or above one rounds to it or above. Item 8's class, as `_conservative_reason`'s
  docstring names it — the engine asserting what is not so in the line the operator
  reads first: work order G's fix of 27 September made the sentence quote the
  threshold the ladder compares against, and left the value rounded. It changes no
  action and no recorded number; the record's reasons carry the sentence as printed.
  All three of the day's AEROUSDT hand runs, at 15:54, 15:55 and 16:09, read the same
  candle and printed the same sentence. Not fixed now: the fix moves `code_hash`, which
  no commit may move before the reading of 14 November, and entry 53 removes trend
  health. **Since stage 1 of the redesign's build, 14 November, the rule's helper
  exists** (`core/threshold_text.py`, `compared_value_text`) **and no sentence prints
  through it yet**: the sentences above still round as described, until stages 3 to 5
  rewrite or remove them. Entry 58; not in the sort. Claude's suggestion, his to change: a label fix,
  Claude's, XS, within entry 53, whose design carries the rule that no reasoning
  sentence rounds a compared value across its threshold.
  **27 November: closed by the redesign**, read from the code at `008f27b` (Linux
  sandbox): trend health's sentence went with trend health (stage 5), the lean
  sentence's bias strength with `MIN_ACTION_BIAS` (stage 2), and gate 9's sentences
  print entry quality against 70 and 50 through `compared_value_text`, as the
  turnover's and the trigger volume's sentences print theirs; ADX's blocker rounds
  down (`_adx_text`). This entry still said the sentences round as described after the
  stages had removed or rewritten them; corrected by `c89fdf3`.
  The helper's edge stays as THE REDESIGN'S BUILD records it.
- **The suite's guard on the real log directory cannot tell the scheduled task's write
  from a test's** (found 2 November, landing `1b82ed0`; read at `1b82ed0`).
  `tests/conftest.py` records every file under each `logs`-named directory in the
  repository's root, with its size, when the suite starts (`REAL_LOG_DIR_AT_START`);
  `tests/test_real_log_directory_untouched.py::test_the_real_log_directory_was_not_written_to_or_deleted`
  compares the directory with that record when it runs, and fails on any file created,
  removed or changed in size, saying a test reached the engine's real record. Since
  17 October the scheduled task runs the engine into that same directory every four
  hours, at minute 05. A suite run that spans one of its runs fails the guard on the
  task's own records: `1b82ed0`'s `run_tests.py` step, run while the 18:05 run of
  2 November wrote, failed it on five decision logs (862 / 1 / 31), and the re-run
  passed. Nothing was damaged — each of the ten logs gained one record, the task's —
  but the guard said a test had reached the record, and a guard that fails on a normal
  event teaches its reader to dismiss it, which is the one thing an alarm must not do
  (its docstring: "the alarm for when something finds a way around" conftest's
  redirection). pytest runs the same guard, so either suite can hit it. Changes no
  engine code. Entry 59; not in the sort. Claude's suggestion, his to change: a test
  fix, Claude's, XS, tests only, so it moves no `code_hash` and can land before the
  reading of 14 November; its shape — how the guard tells the task's records from a
  test's without letting a test's through — is settled with that patch, with a
  negative control for each side.
  **3 November: landed**, by `5fe8522`, in the shape Claude
  settled with the patch: the guard watches the suite's processes, not the folder.
  `tests/suite_guard/sitecustomize.py` (new) installs a Python audit hook that records
  every open for writing, delete, rename, mkdir, rmtree, truncate, utime, link and
  symlink a process makes inside a `logs`-named directory of the root, in any casing;
  conftest installs it in the suite's process before any test, and puts its folder on
  PYTHONPATH, with the watched root and a report file in two variables, so every
  Python child the suite starts carries it from its own startup. The scheduled task is
  not started by the suite, so nothing it writes is recorded. The size snapshot is
  gone, and with it the two blind spots its guard named: a file rewritten to the same
  size, and a directory deleted and rebuilt. Four controls replace its two, each
  failing when the part it guards is broken (the commit message has them). What the
  hook cannot see is in its docstring: a child that is not Python, a Python child
  started with -I, -E or -S or without PYTHONPATH, and an operation relative to a
  `dir_fd`. Tests only; `code_hash` holds (Linux sandbox; the Windows half is his run
  of the suite). **His pytest step on Windows, 3 November, after the apply at 16:21:06, found one defect
  in a control, not the hook:** 932 passed / 1 failed, the failure
  `test_a_capitalised_logs_directory_is_watched_too`, which expected `Logs/...` while
  the hook, having caught the capitalised folder, reported `logs/...` —
  `os.path.normcase` lowercases on Windows, and the sandbox, on Linux, could not show
  it: the shape of 6 September. A second patch, built on his applied files and staged
  off his disk first, makes the control expect the path as `normcase` reports it and
  says so in the hook's docstring; the other seven guard tests passed on Windows,
  among them the child's and the foreign process's controls. His pytest run after
  the second patch recorded no failure, and the push went as predicted (Where things
  stand, the push of `5fe8522`).
- **Every commit appended the whole of this file to HISTORY** (found by Viktor and
  verified at `7b93769`, in the session of 4 November to 00:21; measured in the next
  session). The patch-delivery skill's section 9 says to move "the session account";
  since 19 September every rewrite has moved the whole previous version, about 440 KB a
  commit by 3 November, and HISTORY went from 12.2 MB at `8c810b1` to 16.7 MB at
  `7b93769` over eleven commits (blob sizes, from GitHub). GitHub warns on a file over
  50 MiB and refuses a push holding one over 100 MiB; at the pace of 1 to 3 November —
  an estimate, not a measurement — the warning in about 55–60 commits, the refusal in
  about 110. Git already holds every version of this file byte for byte. Changes no
  engine code. Entry 60; not in the sort. Who decides its fix was not worked out when it
  was found; in the next session Claude read it as Viktor's to rule — what the dated
  record keeps — with the mechanism Claude's, and he ruled by agreeing to Claude's
  suggestion (DECISIONS, "Ruling, 4 November 2026 — HISTORY keeps what each rewrite of
  PHASE7_NEXT.md removes, not the whole file").
  **4 November: landed**, by `b990c93`: each rewrite appends the
  lines it removes or changes, word for word, in blocks labelled with their line
  numbers, under an entry that points to the whole previous version in git;
  `docs/build/check_history_move.py` proves it between a base commit and the working
  tree, and runs in Viktor's command list after the apply;
  `tests/test_check_history_move.py`, 18 tests, holds a negative control for each part.
  The 16.7 MB already in HISTORY stays.
- **An EMA on a frame shorter than its length goes unrecorded** (found 7 November,
  writing the redesign draft's version 5; read at `542085f`, and run in the Linux
  sandbox, Python 3.12.3 with `pandas_ta`, on the pinned series cut to 234 candles).
  `add_technical_indicators` (`indicators/indicators.py`, the EMA loop) asks `ta.ema`
  for EMA_20 and EMA_50; on a frame shorter than the length `ta.ema` returns None, and
  the `ewm(span, adjust=False)` fallback computes an average over the candles there
  are. Only a failed fallback records a failure, so this records none: at 234 candles
  the derived daily frame has 39 rows, the run's degradation list is empty, and the
  macro read compares the close with a 39-day average named EMA_50. The function's
  docstring keeps the fallback because it "produces the same number"; on a short
  frame pandas_ta gives no number. `_validate_dataframe` accepts 20 rows or more
  (`core/engine_core.py`, read), so frames of 20 to 49 rows take this path. A live run
  asks for 100 daily candles (`macro_limit`, read), so AERO does not reach it; a pair
  listed less than 50 days ago would (reasoned, not run). The 4h and BTC frames go through the same
  function: read, not run. It is the shape the project has met before, a value on a
  path a healthy run seldom takes that nothing marks. Found writing the second pinned
  decision (the draft's §10.1, §11), where it is why no cut of the pinned series is
  proposed. Changes no engine code. Entry 61; not in the sort. Claude's reading, his to
  change: a code fix, so it moves `code_hash` and waits until after the reading of
  14 November; its shape (degrade the run, or leave the column out as a failed
  indicator) is settled with that patch. Its severity is not ruled. **Fixed after the
  audit together with entry 67** (DECISIONS, "Ruling, 25 November 2026 — the
  daily-frame find does not join the held-back list …"): both reach the decision
  through the macro block's indicator pass, and one patch settles both. **17 December:
  brought forward**, to right after entry 2 (DECISIONS, "Ruling, 17 December 2026 —
  entries 61 and 67 …"): `EMA_50` is recorded as missing on a daily frame of fewer than
  50 candles, and the run takes no trade. **18 December: landed**, by the commit that
  follows `85e7fe3`, in `add_technical_indicators` and so for every frame: a frame
  shorter than an average's length has no such column and the failure names the candle
  count; the 4h frame degrades, BTC's section is unavailable, the daily frame takes no
  trade (`tests/test_the_daily_frame_is_read_for_its_close_and_ema50.py`).
- **`_safe_float` is defined and nothing calls it** (found 16 November by a search of
  the engine's parse tree at `f6fff24a`, made for the held-back defects' replacements).
  `models/decision_model.py`, line 20: six call sites at `e69d5bb`, the last of them
  removed by stage 5 with confidence, EV, trade quality and the weighted sum. No other
  line of the engine and no test names it. Cleanup only; `code_hash` moves when it goes.
  Entry 62; not in the sort. **Held back for Amazon's audit as H6** (DECISIONS, "Ruling,
  17 November 2026 — the held-back defects' replacements are H6, H7 and H8 …"): left as
  it is until after the audit.
- **`render_panel` binds the decision's `trend` block and never reads it** (found by the
  same search). `core/panel_render.py`, line 141, among the lines that take each section
  of the decision object with a safe default; stage 5 removed the TREND line, the only
  reader. The shape sequence item 13 fixed in this function once. Cleanup only; changes
  nothing printed. Entry 63; not in the sort. **Held back for Amazon's audit as H7**
  (the same ruling): left as it is until after the audit. Its line is 167 since
  `e022337`, which added `_price_decimals` above it (read at `5acbf80`), and 168 since the
  commit after `f834c65`, which added one line above it.
- **`DecisionModel`'s docstring gives `evaluate()` a `trend` input it does not take**
  (found by the same search, reading the docstrings that name something stage 5
  removed). `models/decision_model.py`, line 82: "{bias, trend, entry, risk}", where
  `evaluate()` takes `bias`, `entry` and `risk`; the sentence's own parenthesis records
  the same change for `structure` and `macro_bias`. A wrong sentence; changes no code.
  Entry 64; not in the sort. **Held back for Amazon's audit as H8** (the same ruling):
  left as it is until after the audit.
- **`models/entry_model.py` imports numpy and never uses it** (line 5, found by the same
  search): nothing in the module reads `np` since stage 4 made entry quality D + H.
  Cleanup only; `code_hash` moves. Proposed as a held-back defect and not chosen, its
  kind being on this list already (`data/validation.py`'s `math`). Entry 65; not in the
  sort. **26 November: landed**, by `1d57c00`, with 45 and 46,
  placed with them as Claude's under the delegation of the order of work (his to
  reverse): the import is gone and the module's parse tree is the old one less it.
- **`StructureAnalysisResult` is declared and nothing refers to it** (found 17 November,
  running the same search again for names nothing refers to anywhere — the engine, the
  tests and `docs/build`). `structure/structure.py`, line 8: a `TypedDict` its comment
  calls the formal return contract; `analyze()` is annotated `Dict[str, Any]`, and no
  function, test or tool names the class. There since before `e69d5bb`, and not found on
  18 October, whose search did not look for unreferenced classes. So the contract it
  states is checked against nothing. Cleanup, or annotate `analyze()` with it; either
  moves `code_hash`. Found after the ruling of 17 November and not held back; Viktor's
  to put in H6's or H7's place if he prefers it. Entry 66; not in the sort.
- **The daily frame's indicator failures degrade the run, though only its close and
  `EMA_50` are read** (found 21 November by stage 7's search for a held-back defect
  that can move a reading; DECISIONS, stage 7's entry, its last paragraph).
  `core/engine_core.py`'s macro block runs `add_technical_indicators` on the daily
  candles and appends every failure to the degradation list as "macro …", then reads
  the last close and `EMA_50` alone (read at `923afaf`). So a daily volume spike, or a
  daily RSI, ADX, SuperTrend, ST_Direction or ATR that cannot be read at its last row,
  refuses a 4h trade on an input no gate reads, and the spike's note says the volume is
  used in the trigger, the turnover and volume sentiment, none of which reads the daily
  frame. It moves `degradation.degraded`, `degradation.missing_inputs` and
  `degradation.trading_authorized`, and on a run that would trade the action, always
  toward refusal. Reproduced in the Linux sandbox on stage 7's tree; never fired in
  `master`'s 948 forward records staged on 21 November. A code fix, so it moves
  `code_hash`. Entry 67; not in the sort. **Not held back** (DECISIONS, "Ruling,
  25 November 2026 — the daily-frame find does not join the held-back list …"): its
  main trigger is Item 3's spike guard, so it fails the held-back condition on Items 2,
  3, 6 and 18. **Fixed after the audit together with entry 61** (above), in one patch,
  its shape settled with that patch. **17 December: it has fired since, and refused a
  trade.** A daily volume spike degraded 69 scheduled runs from 24 November to 2 December,
  23 each on AVAXUSDT, LINKUSDT and SUIUSDT, and on LINKUSDT at 10:05 on 25 November it
  made a CONSERVATIVE SHORT a NO-TRADE (DEGRADED INPUT) (read from the logs staged off
  Viktor's disk). **Brought forward**, to right after entry 2 (DECISIONS, "Ruling,
  17 December 2026 — entries 61 and 67 …"): a daily problem refuses a trade only when it
  is in the last close or `EMA_50`. **18 December: landed**, by the commit that follows
  `85e7fe3`: a daily failure of anything but `EMA_50` is recorded in `lineage.macro_unread`
  and refuses nothing; the same spike in the 4h frame still refuses.
- **A test leaves logging switched off for every test after it** (found 26 November,
  landing entry 40: its log-line test passed alone and failed in the full suite, in
  pytest and in `run_tests.py`). `docs/build/measure_draft_gaps.py`'s `main()` calls
  `logging.disable(logging.CRITICAL)` and never lifts it, and
  `tests/test_measure_draft_gaps.py` calls `main()` in-process
  (`test_the_whole_reading_on_four_synthetic_candles` and
  `test_the_script_refuses_an_empty_folder_and_an_ambiguous_hash`), so from that file
  on no log record reaches a handler. There since `1b82ed0` (2 November). A test after
  it that asserted a warning's absence would pass vacuously: a search of the 50 test
  files that sort after it for `caplog`, `addHandler`, `assertLogs` and `getLogger`,
  on 26 November at `49ca50c` with entry 40's patch applied, finds only entry 40's
  new test, which lifts the switch for its own run and puts it back. Tooling and
  tests only, so `code_hash` does not move. Claude's; entry 68, not in the sort.
  **27 November: landed**, by `df011da`, with 70, taken by the
  sort's waves as wave 1's kind (Claude's reading, as `49ca50c` placed it): `main()`
  saves the level it finds and puts it back in a `finally`, so its refusals put it back
  too. The new `test_main_puts_logging_back_as_it_found_it_when_it_refuses`, and one
  assertion more in `test_the_whole_reading_on_four_synthetic_candles`, fail against
  the old script (two behavioural assertions, `50 == 0`); the new test fails against a
  restore on the return path alone, and against one that puts back NOTSET whatever it
  found (Linux sandbox). Entry 40's test keeps its own lift, its comment brought to the
  fix; with the fix and that lift taken out on a copy it passes after this file, and
  without the fix it fails, as on 26 November.
- **An f-string with nothing to fill in** (found 26 November, landing entries 45, 46
  and 65, by pyflakes run in the Linux sandbox over the files `code_hash` reads;
  pyflakes is not one of the project's requirements). `core/panel_render.py`, line 538
  at `5acbf80`, in `render_panel`: `title_line = f"    PHASE-7 STRUCTURAL DYNAMIC
  ENTRY QUALITY ENGINE\n"` has no placeholder, so the `f` does nothing and the line
  prints as it would without it. Changes nothing printed; a fix moves `code_hash`. The
  same run's other results were entries 45 and 65 and H7. Claude's; entry 69, not in
  the sort. Claude's suggestion, his to change: fixed after the audit, with H7, since it
  sits in H7's function and a change there before the audit would name `render_panel`
  in the list of changes the auditor is given.
- **A comment cites the NaN check at a line it left long ago** (found 26 November,
  landing entries 45, 46 and 65, reading what cites the lines of the files they
  change). `indicators/indicators.py`, line 347 at `5acbf80`: "data/validation.py
  rejects any NaN in an OHLCV column (validation.py:147)". At `5acbf80` line 147 of
  `data/validation.py` is a comment on the grace for a candle not yet final; the NaN
  check is in `validate_ohlcv`'s loop over the columns, line 289 there, two lines
  higher once entry 45's import is gone. The sentence itself holds. A comment, so a
  fix leaves `code_hash` where it is (`core/code_fingerprint.py` hashes the parse tree,
  which holds no comments; checked in the Linux sandbox by changing the citation on a
  copy). Claude's; entry 70, not in the sort. **27 November: landed**, by
  `df011da`, with 68: the comment reads "(validate_ohlcv)" where it read
  "(validation.py:147)", naming the function, which does not drift as a line number
  does; the file's fingerprint is `203414b4…` before and after (Linux sandbox, Python
  3.12.3).
- **A failed 4h SuperTrend refuses a trade, though only Exit Watch reads it** (found
  5 December, reading entry 33 against the code at `eb0819a`). Since the redesign's
  stage 5, SuperTrend's direction is read by Exit Watch's flip check and the state
  saved for the next run, and its level by no gate or flag: it is recorded in
  `lineage.indicators_at_decision_bar`, and `utils/plotting.py` does not name it,
  though a comment in `indicators/indicators.py` said the chart drew it (corrected by
  `e0d1870`). Yet `core/engine_core.py` adds every 4h indicator
  failure to the run's degradation list, and `models/decision_model.py` turns an action
  naming a side into NO-TRADE on any degradation. Run in the Linux sandbox on the
  pinned set with the 4h frame's SuperTrend failing alone: degraded, trading not
  authorized. Entry 67's shape on the 4h frame. It moves `degradation.degraded`,
  `degradation.missing_inputs` and `degradation.trading_authorized`, and, on a run that
  would trade but for this failure, toward trading, never toward refusal (this file said
  "always toward refusal" until 18 December, an error found by reading `_apply_degradation`,
  which turns any action naming a side into NO-TRADE on a degradation; read, not run);
  never fired in the 1,327 records of the eleven live logs staged on 5 December (to
  18:05:36 on 4 December; 85 degraded, none by a SuperTrend on either frame), nor in the
  1,672 of the twelve committed backup copies at `fc2d4d1` (to 18:58:23 UTC on
  18 December; 85 degraded, none by one). A code fix, so it moves `code_hash`. Entry 71;
  not in the sort. **Not held back, and fixed after the audit with entries 67 and 61,
  in one patch** (DECISIONS, "Ruling, 5 December 2026 — entry 33 …", point 5).
  **18 December: not in the patch of 61 and 67**, whose ruling of 17 December names those
  two (DECISIONS, "Decision, 18 December 2026 — entries 61 and 67 …"); Claude read
  Viktor's agreement to leave it out as a ruling, his to reverse. **Ruled 18 December**
  (DECISIONS, "Ruling, 18 December 2026 — entry 71 …"): no patch of its own; it is fixed in
  the next patch that moves `code_hash` for its own reason. **18 December, later:** that
  patch is the one that carries entry 9 (Claude's reading of his "i agree" to Claude's
  suggestion, his to reverse), and entry 72 too (ruled 21:47). **20 December: fixed** by
  the commit after `2824d5b`: the failure is recorded in `lineage.struct_unread`, with its
  sentence, and refuses nothing. Closed.
- **Exit Watch reports a bias change into and out of a direction that was not
  measured** (found 5 December, reading entry 33 against the code at `eb0819a`; read,
  not run). When the direction cannot be read, `core/engine_core.py` sets `raw_bias` to
  NEUTRAL, there being no side, and saves it as the next run's prior state;
  `models/exit_model.py` compares `bias.raw` with the prior one, so that run reports
  "Bias state changed from BULLISH to NEUTRAL" and the next "from NEUTRAL to …", a
  change to and from a state nobody measured. Entry 33's SuperTrend 0.0, on the bias.
  Changes nothing the engine decides; a fix changes what Exit Watch prints on such runs
  and moves `code_hash`. Entry 72; not in the sort; on its own, its shape and when it
  lands decided once it has been run (the same ruling, point 6). **18 December: run
  and ruled** (DECISIONS, "Ruling, 18 December 2026 — entry 72 …"): `build_exit_watch`
  prints the false change when called with a NEUTRAL bias and a BULLISH prior (Linux
  sandbox, Python 3.12.3); it never fired in the 693 records of the redesign's form at
  `fc2d4d1`. Ruled: an unmeasured direction keeps the last measured bias as the next
  run's prior and prints no change, and a later change says "since the last measured
  run"; fixed in the patch that carries entries 9 and 71, in wave 4. **20 December:
  fixed** by the commit after `2824d5b`; the state counts the unmeasured runs under
  `direction_unmeasured_runs`. Closed.
- **`DecisionModel.evaluate` reads a missing `degradation` as `[]`** (found 5 December,
  landing entry 33; `models/decision_model.py`, the parameter's default of `None` and
  `list(degradation) if degradation else []`, read at `eb0819a`). The router passes the
  run's list on the engine's path, so it cannot fire there; it serves direct callers,
  which are tests, where an absent list reads as a complete run: the shape entry 33
  removed from `_build_decision_object`, one call further in. Changes nothing the
  engine decides; a fix moves `code_hash`. Claude's; entry 73, not in the sort.
  Claude's suggestion, his to change: fixed after the audit, with H6 and H8, since
  `models/decision_model.py` holds both and a change there before the audit would name
  it in the list of changes the auditor is given.
- **pytest's step writes over `run_tests.py`'s last-run record** (found 9 December, by
  the session that delivered `dbc239d`, reading `.run_tests_cache/last_run.json` off
  Viktor's disk after pytest's step: a filtered record, one passed, written at 14:36:11;
  read at `dbc239d`). `tests/test_run_tests_filter_matching.py`'s control ran the real
  `run_tests.py` in the repository's own folder with a filter matching one file, so
  from entry 57 (`008f27b`) on it wrote the record a landing check reads as the
  suite's. Under `run_tests.py` the outer run writes its own record last and covers it;
  under pytest nothing does. Run in the Linux sandbox at `dbc239d`: pytest's run left
  `filters` `["test_zzz_run_tests_control_…"]` and `passed` 1. Changes no engine code;
  tests only, so `code_hash` does not move. Claude's; entry 74, not in the sort.
  **Landed by `7a4007d`:** each run in that file is of a copy
  of `run_tests.py` in a temporary folder with a tests folder of its own, which holds
  the control's file (no longer written into the real `tests/`), and fails if the real
  record changed while it ran; the control reads its own record in the copy's folder.
- **BTC's indicator warnings state the asset's consequences** (found 16 December,
  landing entry 47; run in the Linux sandbox at `b4c5bce`). `add_technical_indicators`
  ends each failure with what the asset's run loses by it, and `core/engine_core.py`'s
  BTC block logs the same text for BTC's frame: with BTC's ADX failing alone the process
  log said "BTC context indicator failure: ADX: … — the confirmation gate refuses both
  sides, since no trade is taken without an ADX reading", on a run whose gate had read
  the asset's ADX and refused nothing for it. Log only: it reaches neither the record
  nor the panel. No such line is in the live process log from 6 September to 14:05 on 16
  December. A fix moves `code_hash`. Entry 75; not in the sort. **21 December: fixed**
  in entry 78's patch, the commit after `9eb9c65` (DECISIONS, "Ruling, 21 December
  2026 — entry 78 goes as a patch of its own …"): the line names the indicator and the
  reason only; the two tests that faked a BTC failure with a string fake it with an
  `IndicatorFailure` carrying an asset's consequence, which the line must leave out
  (`tests/test_btc_section_names_what_it_lacked.py`). Closed.
- **`bias.detailed` is `bias.raw` under a second name, and BTC's likewise** (found
  17 December, reading wave 3's names at `deddb2e`). Until the redesign's stage 2 the
  detailed label added CONFIRMED past a score of 30; since it, `core/engine_core.py` sets
  `detailed_bias = raw_bias` and `btc_detailed_bias = btc_raw_bias`, as the design he
  approved on 12 November has it, so the record and the contract hold one word under two
  names, the shape stage 5 removed `risk.trade_quality_proposed` for. The panel's BIAS
  and BTC BIAS lines read `detailed`, which is why stage 2 kept it. The two agree in all
  501 records since the merge in the backup copies at `4160d27`, the asset's and BTC's
  (read in the Linux sandbox). Changes nothing the engine decides or prints; a fix
  removes two fields from the record and moves `code_hash` and both golden snapshots.
  Entry 76; not in the sort. Claude's suggestion, his to change: record, Viktor (shape),
  S, fixed after the audit with H7 and entry 69, since both lines are in `render_panel`,
  H7's function, and a change there before the audit would name it in the list of changes
  the auditor is given. **Found 21 December, not acted on:** that reason no longer
  holds. `render_panel`'s body was changed by `e022337`, `85e7fe3` and `7c8c799` (read
  from their diffs), all three on `docs/audit_change_list.md`, and by entry 78's patch;
  the list already names it. The entry stays as ruled; whether it moves before the audit
  is Viktor's, as its shape is.
- **The chart's candle bodies cannot be told from the wicks** (found 17 December, drawing
  the current price on the chart his run of 21:13:13 made). `utils/plotting.py` draws each
  body with a bar of width 0.0008, and on a date axis the unit is a day: 69 seconds, on
  candles four hours wide, a few hundredths of a pixel in his chart and narrower than the
  high-to-low line it lies on. So each candle shows its range and its colour, and not its
  open or its close (drawn in the Linux sandbox from that run's candles, with the bodies
  as they are, left out, and 0.14 day wide: the first two look alike and the third shows
  them). Picture only: no decision reads the chart. A fix sets the width from the candles'
  spacing and moves `code_hash`. Entry 77; not in the sort. **21 December: fixed** in
  entry 78's patch, the commit after `9eb9c65` (the same ruling): a body is
  `BODY_WIDTH_SHARE`, 0.6, of the median spacing of the frame's index
  (`tests/test_candle_bodies_are_as_wide_as_their_spacing.py`). Closed.
- **The panel prints nothing saying an action is untested** (found 20 December, in the
  session from 17:30 that ruled entry 23's C2). "Expected value (illustrative, not
  backtested): …" was the panel's only such line, and it went with the EV line at the
  redesign's stage 5, `f6fff24`, committed 16 November (read by `git show` in the session
  that opened at 17:56; the chat of 17:52 said 15 November, the date of stage 4,
  `ebd98e5`, which did not touch the line). Read on 20 December in
  `core/panel_render.py`, `models/signal_router.py`, `models/decision_model.py`,
  `core/engine_core.py` and `models/risk_model.py`; then, in the session that opened at
  17:56, a text search of every `.py` file outside `tests/` and `docs/` at `d952d85`,
  `main.py`, `utils/plotting.py` and every model included, for "backtest", "untested",
  "unproven", "not proven", "hypothes", "no evidence" and "untried" found comments only,
  which print nothing. The chart does not name the action (a search of
  `utils/plotting.py` for "action"). The README says plainly that backtesting is not yet
  rebuilt and is closed. Not inventoried: every other place an action is shown; the
  fix's patch does that. A fix moves `code_hash`. Entry 78; not in the sort. Claude's:
  one panel line, its wording Claude's, his to reverse (DECISIONS, "Ruling, 20 December
  2026 — entry 23, C2 …"). **21 December: fixed** by the commit after `9eb9c65`, as a
  patch of its own with entries 75 and 77, by Viktor's ruling of 01:11 (DECISIONS,
  "Ruling, 21 December 2026 — entry 78 goes as a patch of its own …"): `UNTESTED      :`
  and `core.panel_render.UNTESTED_TEXT`, under the DECISION line and the SETUP
  DIRECTION box on every panel (`tests/test_the_panel_says_an_action_is_untested.py`).
  The inventory: the router's process log line and the simulated order log also show an
  action and are not labelled, the order log being H3's; that ruling says why. Closed.
  **24 December: labelled**, and the chart, by the commit after `dbce477` (DECISIONS, "Decision,
  24 December 2026 — K6 is fixed …").
- **A failed assembly is recorded as a decision** (found 21 December by GPT-6 Astra's review,
  its Part 5, point 1; forced and seen in the Linux sandbox the same day).
  `models/signal_router.py`: `_build_decision_object` returns an error object from its own
  `except`, and `route_and_execute` writes it to the decision log and not, by `_failed`, to
  the failure log. None of 1,744 live records holds one. Entry 79; not in the sort. Claude's:
  fixed before Amazon's audit and the tester's version, with a test that makes
  `DecisionModel.evaluate` raise. Moves `code_hash`. **22 December: fixed** by the commit
  after `928fb67` (DECISIONS, "Decision, 22 December 2026 — entries 79 and 80 in one patch …";
  `tests/test_a_failed_run_is_recorded.py`). Closed.
- **The EMA fallback is not the same number** (the same review, point 3; measured in the
  sandbox the same day). `indicators/indicators.py`, `ewm(span=length, adjust=False)` starts
  from the first close, `ta.ema` from the mean of the first `length`; the docstring says they
  agree. At 50 rows the median difference was 1.4% to 3.1%, at 200 under 0.01%. A fallback
  that succeeds is not recorded. Entry 80; not in the sort. Claude's: in 79's patch, seeded as
  `ta.ema` is, and the docstring corrected. **22 December: fixed** in that patch, and the ATR
  and RSI fallbacks with it, which had the same fault, smaller
  (`tests/test_a_fallback_gives_pandas_tas_number.py`). Closed.
- **AGGRESSIVE cannot be reached** (the same review, on R16 and R20; read from the code the
  same day). Since `7c8c799` only HIGH volatility trades, and AGGRESSIVE needs the regime
  NORMAL or LOW. The last one in his logs is of 19 November. Entry 81; not in the sort.
  **Viktor's.** Claude's view: leave the tier and the floor until the paper-trading year, and
  have rev 10 say it. **22 December:** rev 10 says it, in R16 and R20.
- **The chart draws a plan that the panel withholds** (found 22 December, checking the review
  on R7; seen in the Linux sandbox the same day). Under a NEUTRAL direction the panel prints
  "PLAN : none" and `utils/plotting.py`'s `plot_engine_chart` draws the stop and three targets
  of the stand-in LONG, handed to it by `core/engine_core.py`'s section 10. The ruling of
  27 September on finding 5 did not look at the chart. Entry 82; not in the sort. Claude's:
  the chart draws none of the four under NEUTRAL, in one patch with 83 and 84, before Amazon's
  audit and the tester's version. Moves `code_hash`. **23 December: fixed** by the commit after
  `a7bd2aa` (DECISIONS, "Ruling, 23 December 2026 — entry 83 …", which files the three;
  `tests/test_a_neutral_chart_draws_no_plan.py`). Closed.
- **A reading no gate uses still refuses a trade when it fails** (found the same day, on R26;
  seen in the sandbox on the second pinned decision). `structure/structure.py` adds a failed
  swing sequence, swing level or volume sentiment to `degraded_inputs`, and the run is NO-TRADE
  (DEGRADED INPUT), though no gate reads any of the three. The shape entries 67 and 71 removed
  for the daily frame and the 4h SuperTrend. Whether it has happened live was not checked.
  Entry 83; not in the sort. **Viktor's yes or no**, since it lets a run trade that is refused
  today; Claude's suggestion: yes, recorded in the lineage as entry 71's is, in 82's patch, with
  R26 of rev 10 changed to match. **23 December: Viktor's yes, 17:39, and fixed** in that patch
  (the same ruling; `tests/test_a_reading_no_gate_uses_refuses_nothing.py`). It had never
  happened live: none of 1,767 records from 6 September to 22 December. Exit Watch says when it
  could not check the swing sequence, or the SuperTrend, which entry 71 had left unsaid. Closed.
- **An infinite EMA50 slope is written as 0.0** (found the same day, on R5; seen in the sandbox
  by forcing an EMA of zero). `indicators/indicators.py`, the slope block: 0.0 reads as FLAT, so
  the direction is NEUTRAL and nothing is recorded. It cannot be reached while
  `validate_ohlcv` refuses prices at or under zero. Entry 84; not in the sort. Claude's: a
  missing value in its place, in 82's patch. **23 December: fixed** in that patch, and the
  forward fill after it removed, which would have put an earlier slope there
  (`tests/test_an_infinite_slope_is_not_flat.py`). Closed.

- **No gate asks whether the plan's stop and targets are numbers** (GPT-6 Astra's review, its
  Part 5, point 2; settled 23 December, run in the Linux sandbox). `DecisionModel.evaluate`
  answers LONG on a stop or targets that are NaN: `_refuse_incoherent_plan` lets the action
  stand when it cannot read the targets. A direct caller only; on the engine's path a price or
  ATR that is not finite ends the run. K8 of the Part 7 document. Entry 85; not in the sort.
  Claude's; after the audit, with H6, H8 and entry 73, in the same file.
- **The turnover check passes a small candle with one figure at zero** (the same review, point 4;
  measured again 23 December). `data/validation.py` allows each figure 0.01, so up to about a
  hundredth of a coin passes, 1,000 USDT for a coin at 100,000, and the comment at line 385 says
  that neither figure passes without the other. None of 10,543 archived candles has such a
  zero. K9. Entry 86; not in the sort. Claude's; after the audit: a fix moves `code_hash` and
  restarts the count, for a candle he has never had.
- **A fallback that succeeds leaves no trace in the record** (the decision of 22 December on
  entries 79 and 80). The number is `pandas_ta`'s; on which runs it was used is not known. K10.
  Entry 87; not in the sort. Claude's; after the audit.
- **Three rules cannot change an outcome** (found 24 December, writing Item 16's list; a test goes
  through the volatilities): the stop limits of 8% and 15%, and the fee of 0.10%. Outside EXTREME
  volatility, refused in any case, no stop is over 6.48%; and no Target 1 lies between 2.4% and
  3.24%, where the fee would tell. By Item 16 each is a finding, and the list says so. K12. Entry 88;
  not in the sort. **Viktor's, with entry 81:** all came from his rulings. Claude's view: leave them
  until the paper-trading year. They cost nothing, other volatility limits or stop factors would
  bring them back into play, and removing one moves `code_hash`.

## Work order — Claude's, under Viktor's delegation

Each code commit is its own commit and updates this file for its own landing.

- **A–F landed:** A `ebb4e5c`, B `a530006`, C `e3f3d51` (D folded in), E `afd8460`,
  F `3f263c2`. Each one's Windows confirmation, negative controls and wrong predictions
  are recorded in HISTORY's entry for this file at `aafded0`, and in the Notes.
- **The six commits for findings 19–28 and the direction-box tests** — `9c4917c`,
  `05a12c7`, `2c7a7d1`, `4e2b1c8`, `486f1a5`, `3bfa6b7`. Done.
- **G — macro in the CONSERVATIVE branches (17). Done at `7d0024e`.** Scoped in full before any diff; the live log replayed through the router
  before and after (2 of 43 runs change, both 15 September, both then refused by the
  gate because the records predate F); the live run before the commit. The work order
  list is finished.
- **The fixes of 5 October**, in Claude's order (DECISIONS, "Ruling, 5 October 2026 —
  round 8 triaged …", "The order of the work"). Each is its own commit, bringing this
  file and `docs/audit_change_list.md` current in it:
  1. **The stop — done at `c2b07fb`.** ATR × 1.2 × the volatility factor (point 1);
     `trend_health` no longer a parameter; the comment beside `lineage.risk_inputs`
     true, and its contract's docstring corrected (F1). The live run and its record
     came before the commit. It moved `code_hash`, `run_hash` and the golden snapshot,
     as predicted.
  2. **No trend, no trade — done at `1b25f36`.** ADX under 20
     blocks both sides in the confirmation gate, with the reason printed, replacing the
     exhaustion flag (point 4); `MIN_TREND_ADX` (20.0) is fingerprinted. An ADX with no
     valid reading — `None`, NaN, an infinity, not a number, or outside 0–100 — blocks
     both sides too, failing safe: the patch's proposal, which the ruling left to it,
     Viktor's to reverse. On a degraded run whose ladder chose a side, that makes the
     label NO-TRADE (SIGNAL UNCONFIRMED), where it was NO-TRADE (DEGRADED INPUT). The
     flag itself still feeds the reversal reading, the trend-regime label and Exit
     Watch. The live run and its record came before the commit. It moved `code_hash`,
     `run_hash` and the golden snapshot, as predicted.
  3. **The regime from volatility alone — done at `fcb7823`.**
     `classify_risk_regime` reads the volatility state and the stop distance, nothing
     else (point 3; round 8's F2, the review's B8): EXTREME VOLATILITY or a stop over 8%
     is EXTREME RISK, HIGH VOLATILITY is HIGH VOLATILITY RISK, MEDIUM VOLATILITY is
     NORMAL RISK, and LOW VOLATILITY is LOW RISK — the mapping the ruling left to the
     patch, as the ruling named Claude's reading. Any other state is UNKNOWN RISK, where
     it fell through to NORMAL RISK: the patch's proposal, Viktor's to reverse. UNKNOWN
     RISK keeps AGGRESSIVE out, decides nothing else, and is unreachable on the engine's
     path today. `REGIME_CHOP_ADX` and `REGIME_STRONG_ADX` are gone;
     `validate_risk_parameters` takes no `adx`, no `**kwargs` and no default state, so a
     stale or misspelt keyword is refused by Python; `lineage.risk_inputs` no longer
     records ADX. Every risk verdict in the live log replays the same on both codes. The
     live run and its record came before the commit. It moved `code_hash`, `run_hash`
     and the golden snapshot, as predicted. Labels only: since fix 2 no run under ADX 20
     trades.
  4. **The label and record batch** (points 6, 7 and 8), one small patch at a time:
     test runs in a log, archive and state of their own (B6) — **done at `9e507b1`**;
     the BTC-adjusted confidence line (N5) — **done at `6469a67`**; a frame with no
     readable time axis (F3) — **done at `ae37795`**; the band distance (F5) — **done
     at `9d00d99`**; `clean_series`'s look-ahead method (F6) — **done at `27d3ed5`**;
     one name for one meaning (F8) — **done at `9051ffd`**; four claims the code did
     not support (F9) — **done at `e5ac20a`**; the 12 October additions, in the order
     ruled on 13 October: patch 1, the fallback sweep — **done at `797bdc9`** — and
     patch 2, the two repeated readings (the REGIME line and the STRUCTURE line's Vol
     field go) — **done at `69c92d6`**; B4's labels — **done at `22a9a35`**; B7 —
     **done at `d77a8c4`**; B9 — **done at `64ad625`**, all but its Bitcoin SuperTrend
     already at `797bdc9`; B10 — **done at `9ea1cf3`**; and the three test shapes of
     round 8's Part 4, as one patch (ruled 15 October) — **done at `f00bef6`**, with the second shape's sibling, which Part 4 named in the same
     sentence. **The batch is done.**
     **B6:** the run's source is read once per run (`_is_live_run`: live only when no
     pinned source is set), and a live run's state, archive and log stay exactly where
     they were, in `config.LOG_DIR`; any other run's go to its `pinned/` subdirectory
     (`decision_log.records_dir`). The decision log is chosen from the record itself:
     only a record whose provenance says live in both places — `fetch.pinned` False and
     `source` the endpoint — goes in the live log, so a record that does not say, a
     hand-built one included, is kept out (failing safe), and a directory passed to
     `write()` does not override it. A `PHASE7_PINNED_DATA` that names no directory is
     not a live run; the run fails at its fetch as before and writes nothing. Each
     source prunes its own archives. The patch's proposals, Viktor's to reverse. The
     audit-package builder now redacts its temp directory in both spellings, which the
     forward-slash pinned path needs on Windows. Not changed, and not named by the
     ruling: the chart, `phase7_engine.log` and `logs/LiveSim/` (Open items). The ten
     test records stay in the live log, as ruled. The live run and its record came
     before the commit. It moved `code_hash` and the golden snapshot's three paths, as
     predicted; `run_hash` did not move.
     **N5:** the panel's BTC-ADJUSTED CONFIDENCE line goes, and with it, as the patch
     proposes — the reading the ruling named as Claude's — everything that existed only
     for it: `DecisionModel._compute_btc_adjusted` and its constants
     `BTC_ADJUSTMENT_CAP` and `BTC_STRESS_PENALTY`; `evaluate()`'s `btc_context` and
     `symbol` parameters, which only it read (a caller still passing either gets a
     TypeError; the `*` before `degradation` stays); the BTC block's
     `btc_adjusted_confidence` and `reasons`, in the router's merge and the contract;
     the panel's validation-status line under the number and the adjustment's sentence;
     and the BTC bias `score` engine_core put in the block for it alone. The BTC section
     keeps BTC BIAS, BTC REGIME, CORRELATION, BTC SENSITIVITY and BROAD MARKET STRESS.
     The block is now available whenever engine_core measured BTC; it also needed the
     adjustment to have been computed, and an adjustment that raised made the whole
     section unavailable (no such failure in the engine log's lines from 6 September to
     6 October). The patch's proposals, Viktor's to reverse. It changes no decision:
     the number was computed after every decision and nothing that decides read it, and
     the 38 run archives on Viktor's disk, replayed through the code before and after,
     differ only in the removed fields and what `run_hash` names. The live run and its
     record came before the commit. It moved `code_hash`, `run_hash` and the golden
     snapshot, as predicted.
     **F3:** `validate_ohlcv` rejects a frame with neither a DatetimeIndex nor a
     `timestamp` column ("no time axis"), where it returned None and skipped every check
     on time: missing candles, duplicates, order, spacing, future-dated, forming and
     stale data. As the patch proposes — Viktor's to reverse — two neighbours of the
     same defect go with it: a `timestamp` column that cannot be read as epoch
     milliseconds ("unreadable time axis"), also accepted until now, and a missing
     timestamp (NaT), already rejected but named as "not in increasing order" at the
     wrong index. `_load_pinned`'s own column check is left as it is: the validator
     runs before it. **The auditor's reproduction was run, and its account of the
     outcome was wrong.** It said an untimed copy of `AEROUSDT_4h.csv` gives a full
     panel and a decision record whose decision candle is the row number 419. Run on
     `6469a67` and on `e186423` (Linux, Python 3.12.3), the run passes validation and
     the indicators, then crashes in `Phase7Engine._decision_candle` (`int +
     Timedelta`): the pipeline's generic "Critical error", no record written. The gap
     was real; the refusal was an accident one frame further on, with an error naming
     neither the file nor the defect. Now the run stops at the fetch with the
     validator's reason. Not changed: on the pinned path staleness is not checked at
     all, by the ruling of 30 August (a file is historical, not stale), so F3's "data
     five years stale analysed as current" describes that ruling, not this gap; and a
     timeframe the bar-length table does not list still skips spacing and staleness
     (finding 26, deliberate; the engine's 4h and 1d are listed). Changes no decision:
     every frame on the engine's path has a time axis. The live run and its record
     came before the commit. It moved `code_hash`; `run_hash` and the golden snapshot
     did not move, as predicted.
     **F5:** the BAND DISTANCE line reads "x% from the band's midpoint", where it read
     "x% away from the band". `distance_from_zone` is the distance from the band's
     midpoint as a percentage of the close; with the close inside the band the old line
     printed a positive distance "away from the band" under STATUS : ACTIVE ENTRY ZONE
     — 1.40% on the real run of 30 September (the review's reproduction; run again in
     the sandbox on the same numbers). The repair is Claude's, as the review's Part D
     lists it, and Viktor's to reverse: the label is changed, not the number. An edge
     distance (zero inside the band) would change what the record's key means between
     one record and the next, and nothing decides on the printed figure. The definition
     is now written beside the number in `models/entry_model.py` and the field in
     `core/decision_contract.py` (comments). Not changed, and not F5: STATUS reads
     ACTIVE ENTRY ZONE whenever the close is within one band-width of the midpoint,
     which reaches half a band-width outside the band on each side — a decision-path
     question, on the list for after the audit (Found after 22 September). Changes no
     decision. The live run and its record came before the commit. It moved
     `code_hash`; `run_hash` and the golden snapshot did not move, as predicted.
     **F6:** `clean_series` accepts two methods, `forward_fill` and `fill_value`; any
     other name raises ValueError, and so does `fill_value` without a number. Removed:
     `interpolate`, a linear interpolation that filled an interior gap from the next
     valid row — a bar in its future (Item 2) — and carried the last value across the
     trailing edge that the forward-fill branch refuses to fill (finding 3); and `drop`,
     unused (Item 16), which returned a series shorter than the frame. No caller outside
     `tests/` used either. Until now an unknown name, or `fill_value` without a number,
     fell through every branch and returned the series with only inf turned to NaN. The
     raises and the removal of `drop` are the patch's proposals, Viktor's to reverse;
     `fill_value` stays, the substitution item 15 kept on purpose (its test in
     `tests/test_no_lookahead.py`). **The auditor's claim that
     `tests/test_no_lookahead.py` cannot see the branch was checked and is right:** it
     calls only `forward_fill` and `fill_value`. Not changed: whether a gap at the last
     row is refused depends on whether a later row exists — not a value from the future,
     but a difference between a backtest and the live engine (Found after 22 September).
     Changes no decision: every call on the engine's path is `forward_fill`, unchanged.
     The live run and its record came before the commit. It moved `code_hash`;
     `run_hash` and the golden snapshot did not move, as predicted.
     **F8:** "VWMA" means one calculation. `_volume_sentiment_simple`
     (`structure/structure.py`) called its two 5-candle volume-weighted means of the
     close, and their difference, `vwma_recent`, `vwma_prev` and `vwma_slope`; the
     engine's VWMA is `indicators/indicators.py`'s 20-candle rolling ratio, scored by
     `entry_model` as "VWMA Distance". Renamed `vw_mean_recent`, `vw_mean_prev` and
     `vw_mean_slope`, and the docstring says what the slope is and that it is not the
     VWMA. Every value is the same: the parse tree, the names mapped back, equals the old
     one, and on every window of the four fixture CSVs (1,434) the old and new function
     return the same label. No name containing "vwma" was printed or recorded, so no
     record, label or note changes. The panel printed `momentum_mode` twice — after the
     slash on the TREND line and as the whole MOMENTUM line (item 11 had taken the
     line's number off and kept the line for its label, which TREND already printed).
     The MOMENTUM line is removed; TREND keeps both readings. Which line goes is the
     patch's proposal, Viktor's to reverse. Not changed: the word after TREND's slash
     carries no name of its own on the panel. Changes no decision. The live run and its
     record came before the commit. It moved `code_hash`; `run_hash` and the golden
     snapshot did not move, as predicted.
     **F9:** four statements the code beside them did not support (Item 8), and the
     labels of the same kind ruled in with them on 12 October. (1) `StructureEngine`
     kept `_last_regime` "for regime persistence to reduce whipsaws" and persisted
     nothing: `calculate_structure` builds a fresh engine per call, so the regime always
     started from NEUTRAL STRUCTURE and the two hysteresis branches ran only for a reused
     instance, which nothing builds. `_detect_regime` is now a plain function of the
     frame — option C, as for finding 18 — and returns what the engine's path got
     before: 20,436 frames, old against new, no difference.
     `REGIME_HYSTERESIS_THRESHOLD` keeps its name, and its comment says it is a dead
     band (`REGIME_DEAD_BAND` since 17 December). A frame under 15 rows reads UNKNOWN STRUCTURE, where it read the stored
     NEUTRAL STRUCTURE; still an ordinary return, not a degradation. (2)
     `compute_trend_health`'s failure labels `momentum_mode`, `trend_regime` and
     `trend_direction` were NEUTRAL; they are UNAVAILABLE. Reachable when both EMA slope
     columns are missing, which an indicator failure causes. The entry score is
     unchanged: the multiplier is 1.0 for every label but BULLISH and BEARISH, tested.
     (3) `volume_agreement` reported UNKNOWN VOLUME — a failed read — as "Volume
     sentiment is neutral."; it now says the reading could not be taken, with the same
     score, 0.0. (4) The ADX failure note claimed "25 of its 100 points" and "bias cannot
     test trend strength": the component is worth up to 40 (measured by the test, not
     written into it), bias has read no ADX of its own since 19 September, and the note
     left out that no trade is taken without an ADX reading (fix 2). Round 5 reported
     the "25" on 12 September, and it was not fixed then. The panel's TREND line fell
     back to NEUTRAL / HEALTHY for a missing label; it cannot fire on the engine's path
     (the router writes both keys on every decision it builds), and it now falls back to
     UNKNOWN, the router's own word. Two comments in `models/bias_engine.py` that
     described the regime as "with hysteresis" now say dead band. The wording of every
     new label and note is the patch's proposal, Viktor's to reverse. Changes no
     decision. The live run and its record came before the commit. It moved
     `code_hash`; `run_hash` and the golden snapshot did not move, as predicted.
     **The fallback sweep** (patch 1 of the 12 October additions): every default in
     `core/panel_render.py` and in the router's decision-building code is listed in
     `tests/test_an_absent_value_is_not_a_reading.py` with the reason it is allowed, and
     a default added or removed in either file fails it. Those that were readings are
     changed under the ruling of 13 October. The panel: BIAS, REGIME, STRUCTURE, Vol,
     SEQUENCE, VOLUME, VALIDATION, VOLATILITY, RISK REGIME, MACRO TREND, STATUS,
     DECISION, the timeframe and the three BTC lines fall back to UNKNOWN, UNKNOWN
     STRUCTURE, UNKNOWN VOLUME or UNKNOWN RISK, the router's own words; BROAD MARKET
     STRESS prints UNKNOWN for an absent flag, where it printed "No"; an absent exit
     watch says it was not computed, where it said no flags were active. The router:
     every section of the engine's output is read by subscript, macro_bias apart (it
     falls back to UNKNOWN); the two trend booleans, the two signals and
     `score_clipped` are read directly; the entry score, its sub-scores and
     reconciliation, and the three EV fields go through `_finite_or_nan`; STATUS's twin
     falls back to UNKNOWN and the correlation label to NOT MEASURED; a Bitcoin block
     missing a boolean or list is unavailable, not an error for the asset.
     `engine_core`: `trend_direction` into the entry score, `reversal_strength` into
     both bias calls, and the BTC call's sequence, regime and volume sentiment are read
     directly. None of these could fire on the engine's path. The 30 tests in six files
     whose hand-built inputs left a now-direct key out are given exactly the value the
     router used to invent. What the patch read into the rule is Claude's, Viktor's to
     reverse (the ruling's entry). Changes no decision: on the golden fixture the
     decision object and the 86-line panel are identical before and after. The live run
     and its record came before the commit. It moved `code_hash`; `run_hash` and the
     golden snapshot did not move, as predicted.
     **B9:** the self-review's B9 named a router default and four BTC defaults. The
     fallback sweep made the router's (STATUS's twin falls back to UNKNOWN) and three of
     the BTC call's (sequence, regime and volume sentiment, read directly) at `797bdc9`,
     without naming B9 (DECISIONS, "Ruling, 15 October 2026 — B9: Bitcoin's SuperTrend
     is read directly", Claude's errors). The fourth, Bitcoin's SuperTrend direction, is
     read by subscript at `64ad625`: a failed BTC SuperTrend
     leaves no column, and the KeyError ends in the BTC block's own handler, which
     reports BTC unavailable for the run, as for any BTC failure — where 0.0 made BTC's
     bias count a neutral SuperTrend and the panel printed BTC BIAS one factor short. The
     asset's own read keeps its 0.0 (Found after 22 September). Changes no decision:
     Bitcoin is reference only, and the new tests hold the asset's own sections equal to
     a healthy run's. The live run and its record came before the commit. It moved
     `code_hash`; `run_hash` and the golden snapshot did not move, as predicted.
     **B10:** the self-review's B10 named two outputs. The simulated order recorded the
     band between the two EMAs as `entry_zone`, which finding 4 made a reference, not
     the entry: since `9ea1cf3` it is `ema_band`, the panel's label,
     with the same values, and the order's entry stays `current_price`, the decision
     close under the decision log's own name. Exit Watch's note naming Target 1 printed
     on a WAIT or a NO-TRADE under a leaning bias, naming the target of a plan the
     engine did not suggest: the panel now prints it only when the action names a side,
     the test `models/decision_model.py` makes of its own action, so WAIT, every
     NO-TRADE and an absent action withhold it. Panel only, as for finding 5: the
     decision object and the log keep the note, and the plan's stop and targets still
     print under a leaning bias. Rendered from the live log's 62 records on both codes,
     44 panels lose the note line and nothing else (35 live runs, 9 pinned), 33 of them
     then saying no flag is active; the other 18 are identical. Changes no decision.
     The live run and its record came before the commit. It moved `code_hash`;
     `run_hash` and the golden snapshot did not move, as predicted.
     **Part 4's three test shapes:** the golden coverage test printed SKIP and
     returned when its baseline was missing, a pass; it now fails then, as the snapshot
     comparison does, and runs without `pandas_ta`, since it reads only the stored
     file. The non-finite test checked only that `math.isfinite` appeared in the
     panel's source; it now renders the golden decision — a CONSERVATIVE LONG, so the
     plan prints — with each of its 120 float fields set to +inf, -inf and NaN in turn,
     360 renders, and fails if a line prints nan, inf or infinity or a render returns no
     panel. Seven of the panel's guards, each removed alone, fail it; the test it
     replaces passed under all seven. Its sibling checked that "SuperTrend's level"
     appeared in the source; it now runs the guard with the level blanked at the
     decision bar. The final sweep drops the level even without its guard, so what the
     test asserts is that SuperTrend fails whole and its direction is not written. The
     watched error count is no longer written as a number in `run_tests.py`'s docstring
     or the three test files that gave one; each points to "Where things stand, right
     now". Tests and a docstring only: `code_hash`, `run_hash` and the golden snapshot
     did not move, as predicted, so there was no live run.
  5. **The fix verification** by round 8's auditor — Claude's, under the delegation of
     4 October. **Decided at `36de35d`** (DECISIONS, "Decision,
     16 October 2026 — round 8's fix verification: what is checked, what is sent, and
     to whom"): the 14 September precedent's form, with the package close to full size
     because the fixes touched 17 of the 33 engine files. Next, its second patch: the
     send script pinned to MiMo, its tests and the instruction, with the package
     measured by MiMo's own tokenizer. Then the tag and the send, Viktor's commands.
     The release gate reopens only on its report (point 2), once Viktor accepts it.
     **Its tooling landed at `78ea37d`** (DECISIONS, "Decision, 17 October 2026 — the
     fix verification's tooling"): the send script, pinned to MiMo on Xiaomi's
     endpoint, its instruction and 25 tests. Measured with MiMo's tokenizer: 341,082
     prompt tokens, 576,422 to spare. **Sent and answered on 17 October; its report
     filed at `d3188f2`** (DECISIONS, "Fix verification, 17 October 2026 — …"): the
     stop's fix holds, no new Critical, every fix fixed, no new defect. No second run.
     **Accepted by Viktor the same day, by agreeing to Claude's suggestion** (DECISIONS,
     "Ruling, 17 October 2026 — …"): on A.1 alone, B–F triaged, noted, no action. The
     release gate is open again. Done.

## Resolved this session

- **Done in the session that opened at 16:21 on 24 December:** K6 fixed (`69409f6`). Then Item 16's
  list, its test on 13 recorded runs, the count over 805 (`docs/build/measure_parts.py`), and the
  manifest's shorter hashes. Nothing was sent.
- **`69409f6`'s landing:** checked on 24 December at 17:53 and holding. The commit's tree is the one
  its `Verified-Tree:` line names, its message the one delivered; `origin/master` the same, by his
  push; `git status --short` empty and no delivery file left; the file list equal to a clone's of
  GitHub's tip; both suites run after the apply, `run_tests.py` 1183 / 0 / 0 with 31 not run and no
  failure in pytest's record; the live run of 17:50 on `e8a764c0…` with Python 3.12.10.
- **By which model:** the session's work and its commits were Claude Opus 5.6's.

## Open items

Items marked **Viktor's call** are his to decide; he wrote his position first and
Claude critiqued it, until 23:01 on 18 December 2026, when he wrote "Stop asking me for
my position and simply do what is best for the project" (DECISIONS, "Ruling,
18 December 2026 — entry 17 …", its last section). Wave 4's entries 4, 6, 16 and 25,
decided on 19 December, and entry 3, on 20 December, Claude ruled and marked each
ruling its reading, his to reverse; a fact about his account (entry 9's fee) is his to
give, not a decision.

- **Owed to the next commit:** nothing, unless this commit's push deviates from its
  prediction (ruling on proposal (b), 27 September).
- **Claude's, entry 17, two things.** Read `entry17_gate5_measurement_v1.md` when it is
  on his disk (it did not reach the session of 18 December that filed the ruling;
  Viktor listed both `E:\phase7_engine` and `G:\Phase_7_Engine_Random_Files` over the
  bridge at 01:07 on 20 December, read only, and it is in neither) and
  check the 15 and the 3 of 14 against it before anyone cites them as measured. After
  the paper-trading year, judge gate 5 on that year's records, LONG included (never
  tested: 0 of 8 LONG sides had the disagreement as their only blocker). The message
  that opened the session of 19 December reports entry 17 re-read on Opus 5.5 and
  holding; whether that read the measurement file it does not say, so this item stands.
- **Viktor's, when the tester is back, in about two weeks: what the tester will test** —
  the code, the trading logic or the outputs — and with it how the version of 10 January
  is handed over (DECISIONS, "Ruling, 20 December 2026 — what the tester will test is
  deferred …"; his words at 17:37: "no rush"). Nothing waits on it meanwhile.
- **Claude's: entry 23's two requests to GPT-6 Astra** (DECISIONS, "Ruling,
  20 December 2026 — entry 23's outside reviewer is GPT-6 Astra …"), pinned
  `openai/gpt-6-astra-20260903` on OpenRouter, model and provider pinned, each in a fresh
  conversation. The review, right before Amazon's send: the Item 16 and Item 7 drafts
  (C1, C2), v1.1's four repairs (C6) (all six in `docs/Phase7_Constitution_v1.1_draft.md`,
  written 21 December; ratified on 24 December with the rest of v1.1), rev 10 of Amazon's instruction checked sentence by
  sentence against the code (C3, C4, C5), written after entry 78's patch (Viktor's
  agreement of 00:07 on 21 December), which landed as `8f28921`: rev 10's piece 1, the
  frame, is `a4260e6`; piece 2, the citations, is `37330fa`; piece 3 is `9ac9475`, with the
  marks that wait for the send left in. The request is `d28ca18`
  (`docs/build/send_outside_review.py`). **The review was sent and is in, 21 December**
  (DECISIONS, "Decision, 21 December 2026 — GPT-6 Astra's review is in …"); its Part 2
  is checked and rev 10 corrected, and its Part 3 and the Part 7 document since 23 December
  (DECISIONS, "Decision, 23 December 2026 — the outside review's Part 3 …").
  **Added 21 December:** the Part 7
  document for Amazon, `docs/audit_package/part7_material_round9_PART7_ONLY.md`, written by
  the same commit, with H3, H6, H7 and H8 and their "Found means" sentences at the tip's
  lines, goes to the same review (Claude's reading of C5 (a): the auditor
  receives it, so it is part of the instruction; Viktor's to reverse). After Amazon's report: the score check against the
  "Found means" sentences (C5 (c)). For that check, GPT-6.2 and GPT-6.3 Astra
  exist too, and which model does it is brought to Viktor first; how a borderline sentence is
  read is in the decision of 23 December. The review's ledger entry is in the roster's reissue
  of 23 December, section 3d (below).
- **For the next amendment of the Constitution, not urgent:** pages 14 and 22 of v1.1 call
  backtesting "the next major build". No ruling says whether it or the range-trading mode is first.
  Page 14 is the reason of a Tier 1 item, so a change needs an outside look.
- **Viktor's, only if he wants it: Item 20's gap** (page 40 of v1.1: a crash reporter
  could carry a credential out through the process environment, which the rule does not name).
  It has waited since 27 August for an amendment read by a party that is not Claude. v1.1 leaves it
  open. The engine holds no credentials, so nothing is exposed today.
- **Viktor's, only if he wants it: the log line `models/decision_model.py:898`**, which names WAIT
  and does not say that it is untested (found 24 December, fixing K6). No run of the engine gets
  there; K6 of the Part 7 document says so.
- **Viktor's, only if he prefers it: the two comments that say "held-back defect"**
  (found 21 December; `models/decision_model.py:954` and `indicators/trend_readings.py:47`).
  An auditor who reads them learns that known defects are left in for it to find, though not
  which. Claude left them: rev 10 tells the auditor that no comment was removed for it, and
  the Part 7 document discloses both. Rewording them would move no `code_hash` (the hash
  reads no comments) and would be an edit of the audited code for the auditor's sake.
- **Claude's, before Amazon's send** (DECISIONS, "Decision, 21 December 2026 — round 9's
  package …", its list). Done on 24 December: the send script, the cut, v1.1's PDF and audit
  copy, in the two scripts' lists as well, K6, and Item 16's list. Left, at the send: the endpoint
  read again, the 6 marks left filled, both documents and the held-back defects checked at the build
  commit, and the package counted again, which has about 6,200 tokens to
  grow by (a draft built with this commit's patch applied, Linux sandbox). If that is too few, the cut
  left of the two in "Decision, 24 December 2026 — round 9's send …" is about 9,000 tokens.
- **Viktor's, later:** whether Tencent's Hy4 takes the scoped round's place if Amazon fails the
  check twice (DECISIONS, "Ruling, 17 October 2026 — if Amazon fails the check twice …"), now that
  other labs can take a full round (the ruling of 24 December).
- **Viktor's call: whether to delete `origin/redesign`** on GitHub. The local branch
  and the worktree are gone (Resolved this session); nothing reads the remote branch.
- **Viktor's, when he reads it: stage 2's three readings, stage 3's four, stage
  4's five and stage 5's five that change something he ruled or would see** (THE
  REDESIGN'S BUILD, above). None waits for him; each is his to reverse. A reversal
  was cheapest before the merge, and none was asked for before it. **Stage 5's first is the one to read
  first:** the cap on a degraded run's confidence and trade quality is gone,
  because both quantities left the record, and that is the second sentence of
  point 2 of his ruling of 29 August. The ruling's last sentence — a degraded
  result does not by itself authorize trading — is unchanged.
- **Viktor's, only if he prefers it:** `StructureAnalysisResult` (entry 66), found after
  his ruling on the held-back defects, in H6's or H7's place.
- **The worktree's setup: done.** Viktor ran it after `696af24`'s push; his message of
  14 November has it checked on 13 November at 02:53 and holding (THE REDESIGN'S
  BUILD, above, with what this session did and did not read).
- **Claude's, found 13 November, not fixed:** three lists in "Where things stand" stop
  at `9cc48d7` (Resolved this session). To bring current with a commit made for
  another reason. The branch's last commit brought the first lines of the Tip, push,
  "Before this commit" and code_hash bullets current; which three lists this item meant
  was not re-read, so it is not closed. **Read on 25 November:** the Tip bullet is
  brought current by the commit that files the daily-frame ruling; three other bullets
  of "Where things stand" stop at earlier commits — "The pushes on `master` since the
  merge" at `e022337`'s push, "Before this commit" at `e022337`, and "Engineering
  Notes", which says no commit needing an entry is behind while the head block names
  four. Not brought current; whether these are the item's three was not checked.
  **Read on 26 November:** they are not. The item's three, in "Resolved this session"
  of the version at `696af24` (git), are the passages on which commits changed no test,
  the `code_hash` computations and the golden snapshot, which list commits up to
  `9cc48d7` and then "the commit that writes this line"; still not brought current, a
  read of every commit since `9cc48d7` that changed no code. The three bullets read on
  25 November are brought current by `49ca50c`. **11 December:** the "changed no test"
  passage and the `code_hash` computations' "the commit that writes this line" name
  `a9b83a9`, which wrote them, from the commit after `4160d27`, which changes a test and
  was not applied on 11 November; the changed-no-test passage now says it stops at
  `a9b83a9`. Neither lists the commits since: the item stays open.
- **Viktor's call, when the paper account's size is set — F against his slice**
  (its time ruled at 10:08 on 11 November:
  (DECISIONS, "Ruling, 11 November 2026 — the redesign's trigger is the candle that closes beyond its open and the previous close …")).
  Claude's view, not ruled: about 1% of a candle for one order, which at a
  1,000 USDT slice would put F at 100,000 USDT; what that would block was not
  counted. Claude's check,
  which his ruling of 09:41 on 11 November did not answer
  (DECISIONS, "Ruling, 11 November 2026 — the redesign's tier lines are 70 and 50 …"):
  a 1,000 USDT slice is a tenth of a candle's turnover at F, 13.5% of AVAXUSDT's
  thinnest candle in the reading's window (under F, so blocked) and 7.6% of
  LINKUSDT's. The slice's size in USDT is not on record; the 1,000 is from his
  message. Not ruled: whether F is tied to the slice, and at what share of a candle.
  F stands at 10,000 USDT meanwhile.
- **Wave 1 — what is left.** Its test gaps have landed: entry 48 at `ed005a0`, 36 at
  `e88e0dd`, 37 at `d508b29`, 49, found landing 37, at `ad34c02`, and 51, found
  landing 49, at `b387c03`; entry 54, found landing 51, audit tooling, at `9862568`;
  and entry 55, found landing 54, audit tooling, at `3d7e6cb`. Landing 55 found no
  entry more; landing 31 found entries 56 and 57 ("Found after 22 September"), and
  `b8f88d8`'s landing none. Entry 56, the commit-msg hook, landed at `a1c4218`, and
  with it all of wave 1 that this file names as Claude's; `a1c4218`'s landing found no
  entry more. Entry 50, README's watched error count, landed at `713e084`, by Claude's
  decision under Viktor's delegation of 27 October, his to reverse, and with it nothing
  of wave 1 is left open; `713e084`'s, `134f85b`'s, `fad0588`'s, `3dbd8dc`'s and
  `a2ca918`'s, `d7d3ae0`'s, `b233c4a`'s, `6d073f9`'s, `8c810b1`'s, `248037d`'s,
  `e748b0b`'s, `f6aa126`'s, `e69d5bb`'s, `e8b42b8`'s, `d6fba83`'s, `7c23886`'s, `e939734`'s, `7ff8128`'s, `5fe8522`'s, `f8805a6`'s, `0a518fd`'s, `a0ca299`'s, `bc250fc`'s, `706e858`'s, `4ab59d7`'s, `94b7e96`'s, `a11ffc4`'s, `542085f`'s, `b874ec1`'s, `82ea40e`'s, `9db4ae2`'s, `7dac328`'s, `340ee8d`'s, `82b824d`'s, `6bb82cc`'s, `e4363d5`'s and `a60d66b`'s landings found no entry more (this list stopped at `a0ca299`'s from `bc250fc` to `82ea40e`; brought current on 7 November); entry 58 was found on a hand run, not a landing, entry 61 writing the redesign draft's version 5, not at a landing, entry 59 on `1b82ed0`'s landing, in its `run_tests.py` step, and landed by `5fe8522`, and entry 60 in the session that checked `7b93769`'s landing, and landed by `b990c93`, whose landing found no entry more. Entry 26, one of
  Goal B's two rulings, was decided by Claude under Viktor's delegation of 26 October
  (DECISIONS, "Decision, 26 October 2026 — Goal B keeps a candle only once it has
  closed at `t` (entry 26)"), his to reverse. Entry 31, the other, was ruled by Viktor
  on 27 October, by agreeing to Claude's suggestion (DECISIONS, "Ruling, 27 October
  2026 — a backtest decides through the live path (entry 31)").
  Entry 47's place in the sort, his if he wanted it, is settled by its landing on
  16 December, as Claude had suggested it.
- **Claude's, found at `df011da`'s landing, cause not established — every reflog in
  `.git\logs` rewritten in the commit's second.** Found by Viktor on 27 November;
  measured by Claude the same day, off his disk over the bridge. At 16:32:11.587–.592,
  the second of `df011da`'s commit, all five reflogs were rewritten: HEAD's, `master`'s,
  `origin/master`'s, `origin/redesign`'s and `origin/HEAD`'s, the last two although
  their refs did not move; `origin/HEAD`'s is 0 bytes. `master`'s went from 36,345 to
  13,251 bytes (his figures). What is left starts at `3dbd8dc`'s commit, 14:23:52 on
  29 October, and is whole: 56 entries in `master`'s, one for each first-parent commit
  from `fad0588` to `df011da`, each line's old value the line before's new one, and the
  same unbroken chain in HEAD's and `origin/master`'s. The last entry gone is
  `fad0588`'s, 15:22:59 on 28 October; 30 days before the commit's second, 16:32:11 on
  28 October, falls between the two: consistent with an expiry of entries older than
  30 days, not shown to be one, and git's default for entries the branch still reaches
  is 90 days. No new pack, objects and refs still loose (his reads); no gc,
  maintenance or reflog setting in any of git's config files (`git config
  --show-origin --get-regexp "gc|maintenance|reflog"` printed nothing); Git
  2.55.0.windows.5; nothing in `githooks/`, `session_handover_check.py` or the engine's
  code names reflog, gc or maintenance. Git's manual up to 2.54 says only the gc task of
  `git maintenance run --auto`, which a commit starts, is on by default; gc expires
  reflogs and then repacks, and no pack was written. Not read: 2.55's manual and git's
  code. No object was lost: the commits and trees are GitHub's. What it costs: a reflog
  entry before 29 October can no longer be read off his disk. Not fixed; nothing waits
  on it. **Read at `008f27b`'s landing** by the session that delivered it (Viktor's
  message), and again off his disk by the session of 18:36: `008f27b`'s commit, at
  18:34:18, did not rewrite them. `master`'s and HEAD's each gained one line and
  `origin/master`'s one, by the push at 18:34:35, and all three still start at
  `3dbd8dc`'s entry, unbroken (57, 58 and 57 lines); `origin/HEAD`'s and
  `origin/redesign`'s are as written at 16:32:11.590 and .592. No `gc.log` or
  `gc.pid` in `.git`. So whatever rewrote them at `df011da`'s commit did not run at
  `008f27b`'s; with no entry older than 30 days left, an expiry of such entries would
  have had nothing to remove (reasoned, not run).
  **Read at `c89fdf3`'s landing** by the session that delivered it (Viktor's message
  of 19:54 on 27 November): each reflog gained one line, all still start at
  `3dbd8dc`'s entry, and `origin/HEAD`'s and `origin/redesign`'s are unchanged since
  16:32:11.
- **The engine's indicators — the document of 24 October** (outside the repository,
  "Where the project is"). Version 2's section 6 questions were ruled on 25 October
  (Ruled — in force); the redesign is entry 53, the next item. **The tooling landed**
  with `d410bfa`:
  `docs/build/indicator_overlap.py`, run as `python
  docs/build/indicator_overlap.py logs/archive --logs logs`, and
  `tests/test_indicator_overlap_tool.py`, which checks its statistics, that its baseline
  reproduces the golden decision, that it reads no candle after the bar it judges, and
  that it restores the bias weights it changes. Building it found one error in the
  scripts behind version 2: macro read the daily candles closed by the bar's open, not
  its close, so it left out the daily candle that closes with a 20:00 bar. With the
  engine's rule every figure moves a little and no conclusion changes: 2,980 bars where
  version 2 has 2,970, trade actions 1,333 to 860 with the four disputed factors removed
  and today's cutoffs (−35.5%) where it has 1,324 to 841 (−37%), and the baseline
  matching the logged action on 197 of 197 records where it has 196 of 196 (Linux
  sandbox, 24 October). Version 2 is not corrected; the tool's docstring records it.
  What the test found, in short: removing any of the four
  disputed bias factors never flipped the side on any bar; removing all four with
  today's cutoffs cut the trade actions by 35.5% (the tool's figure); its baseline
  matched the engine's own logged action on all 197 non-degraded live records it could
  be compared with.
- **The redesign, entry 53 — owed before it is built**, after the reading of
  14 November (DECISIONS, "Ruling, 25 October 2026 — the engine's indicators …"): its
  design put to Viktor — the decision ladder, the gates, entry quality's weights, and
  the strength floor the ruling of 5 September ("a lean is not a case", as the
  AI-Attribution Statement records it) needs once the weighted sum is gone — with the
  tests and golden fields each part would move; the HVN uses the confirmation of
  27 September put with the weighting, not read on 25 October; and, once the design is
  fixed, H1's replacement, and H2 and H5 judged against it, replacements proposed by
  Claude for Viktor to accept (DECISIONS, "Decision, 25 October 2026 — the held-back
  defects …"). Not covered by the eight: the entry score's structure multiplier
  (BOS ×1.05, CHOCH ×0.90), ruled removed on 7 November (DECISIONS, "Ruling,
  7 November 2026 — the redesign's entry quality has no structure multiplier"); with
  it nothing in the design's decision reads a CHOCH (the exit watch's advisory CHOCH
  flag stays: corrected on 9 November), and Viktor ruled on 11 November that a CHOCH
  against the side is not a gate (Ruled — in force). Added to its
  scope on 31 October: the two volume gates, a liquidity floor and volume confirming
  the trigger, their design put to Viktor with the rest (DECISIONS, "Ruling,
  31 October 2026 — volume enters the redesign as two gates …"); the floor needs
  `quote_volume`, which the fetcher dropped until stage 1 of the build, 14 November,
  and keeps since. Added on 1 November: entry 58's rule,
  that no reasoning sentence rounds a compared value across its threshold (Found after
  22 September, entry 58). **Design draft, version 14**, Claude's, started 1 November:
  `docs/redesign_entry53_draft.md` (version 0 filed at `e69d5bb`, version 1 at
  `e8b42b8`, version 2 at `94b7e96`, version 3 at `a11ffc4`, version 4 at `542085f`,
  version 5 at `b874ec1`, version 6 at `82ea40e`, version 7 at `7dac328`, version 8 at `6bb82cc`, version 9 at `a9b83a9`, version 10 at `66b5c50`, version 11 at `b26e5c7`, version 12 at `6df23f4`, version 13 at `dac70c1`, version 14 at `a3c863e`).
  Not ruled, but for its direction, its reading of AGGRESSIVE and the structure
  multiplier (all three 7 November), its exit watch's exhaustion and reversal flags
  (9 November, removed) and its tier lines, F, trigger and that a CHOCH against the
  side is no gate (11 November).
  Version 1
  lists every golden field — 227 leaves: 125 unchanged, 81 removed, 15 that move, 2
  renamed and 4 that go only if Viktor removes the structure multiplier, which he did
  on 7 November (version 7: 85 removed) — and every
  test it moves — 467 of the suite's 874 test functions: 95 go, 124 are rewritten, 2
  are rewritten with their expectation reversed, 118 name something that moves and
  should hold, and 128 move only through a helper — classified from names, docstrings
  and the names they use, not read line by line. It reads entries 14 and 19 against
  its section 3.2: both are settled by the design, and each leaves a lesson for a new
  gate. Before it is put to Viktor: its gaps marked "to measure" from the reading of
  14 November, each computed as fixed on 2 November with the result that counts against
  the draft (DECISIONS, "Decision, 2 November 2026 — how the reading of 14 November
  measures the redesign draft's gaps …"), by `docs/build/measure_draft_gaps.py` —
  direction's agreement with today's bias,
  the tiers' distribution, the
  liquidity floor's value, how often the trigger and its volume would block, and H5's
  bin width against ATR — how often the whole ladder would trade, which of two
  distances STATUS reads, the second pinned decision's candle, and its case against.
  It proposes a trigger candle, which no ruling defines and the code does not have;
  the pinned golden run would move from CONSERVATIVE LONG to WAIT at the trigger; and
  the exit watch's exhaustion and reversal flags would go with trend health unless
  Viktor keeps them. **Version 2** adds §16, what the design weakens and the case
  against, and found that §2's direction and the band of §3.1 and §4 cannot meet
  (§16.1): a candle with a side never closed inside the band. **Version 3** states
  §2's direction as Viktor ruled it on 7 November, EMA50's slope and the EMAs' order,
  which reconciles §2, §3.1 and §4 with §3.1's and §4's rules unchanged (§16.4, §12's
  point 7 done); the decision of 2 November's computation 1 is amended to it. Left of
  point 7, Viktor's with the tier lines: which reading of AGGRESSIVE §4 means, the close
  inside the band or today's ACTIVE ENTRY ZONE — ruled on 7 November, the close inside
  the band (version 6, below). **Version 4** answers half of §12's
  point 6, which distance STATUS reads (§3.1): version 1 said `distance_from_zone` sets
  STATUS, and it does not — STATUS counts the distance from the band's midpoint in
  band widths, and AGGRESSIVE reads the STATUS word. Proposed: the tier reads a
  true-or-false field and STATUS is printed from it, `close_inside_band` with
  position words, or `in_active_entry_zone` with today's words, as Viktor reads
  AGGRESSIVE; STATUS does not read `d`; the distance line prints the percent and `d`.
  **Version 5** answers the rest of point 6, the second pinned decision's candle, as
  far as it can be before the reading (§10.1): scanned in the sandbox, three cuts of
  the pinned series pass every gate, and each rests on a macro EMA_50 computed over
  fewer than 50 daily candles and not recorded (entry 61), so none is proposed.
  Proposed: a second seeded series with at least 300 4h candles before its decision
  candle, its seed chosen once F, the tier lines and the reading of AGGRESSIVE are
  set. **Version 6** states §4's AGGRESSIVE as Viktor ruled it on 7 November, the close
  inside the band (DECISIONS, "Ruling, 7 November 2026 — the redesign's AGGRESSIVE
  reads the close inside the band"): §3.1's branch (a) is the design's, the tier reads
  `entry.close_inside_band`, and STATUS reads INSIDE, ABOVE or BELOW THE BAND; branch
  (b) is recorded as not taken. The second pinned decision's seed now waits on F and
  the tier lines. **Version 7** states §3.3 as Viktor ruled it on 7 November: no
  structure multiplier, entry quality D + H with no clip. §2 records, read at
  `9db4ae2`, that the structure gate compares the regime only and never the swing
  sequence, so nothing in the design's decision reads a CHOCH; §12 gains point 8, the
  count below; §13.2's four leaves that were Viktor's are removed. **Version 8** states
  §2's exit watch as Viktor ruled it on 9 November, its exhaustion and reversal flags
  removed, lists every flag it keeps, and corrects version 7: the exit watch's CHOCH
  flag reads the swing sequence, so it is the decision, not the whole design, that
  reads no CHOCH. **The reading is in** (the forward measurement, below, "The seven
  computations"), taken on 11 November. **Two results count against the draft, 1(a)
  and 5**, and what each set, by the decision of 2 November before the data was read,
  is done in **version 9**, which also writes every measured figure in (its §17) and
  leaves no gap marked "to measure". **§2 is rewritten:** the draft's direction is not
  today's minus its leans (opposite sides on 7.7% of the records where both have one,
  against a line of 2%); it is the slow trend's side, held through a pullback. Counted
  for it on 11 November, after the data was read, not one of the seven computations
  and counting for or against nothing: all 38 opposite records close inside the band
  with EMA20's slope against the draft's side; today's action on them is a LONG on 29
  (AGGRESSIVE LONG 16), WAIT on 6 and NO-TRADE on 3; the draft trades none, today's
  confirmation gate failing for its side on all 38; and they are 38 of the 95 records
  with a side that close inside the band. The ruled direction is not changed and no
  change is proposed; whether the reading changes his ruling of 7 November is Viktor's.
  **H5 is fixed in the design** (its §8): a flat candle's volume goes to the bin that
  holds its price; no golden leaf moves by it, no fixture holding a flat candle; it
  lands with the redesign's code, and H5 is replaced as a held-back defect, the
  replacement proposed with H1's and H2's when that code exists (agreed on
  11 November). What the fix does not remove is the profile's resolution: the HVN is a
  bin's midpoint, so entry quality is known to about ±2 to ±4 points. **Found writing
  it in** (its §16.3, point 5): of the 55 records that pass every other gate none
  reaches 70, so with the lines as proposed the window's 8 trades are all
  CONSERVATIVE; the reason given, the trigger candle closing away from the band, is
  argued and not measured. **Brought to Viktor on 11 November, and ruled at 09:41 that
  day:** the tier lines stay 70 and 50 with all three labels kept, and F is
  10,000 USDT, a starting value on the tunable list (its §17.2; Ruled — in force).
  **Version 10** states both as ruled, records his slice check as open, proposes the
  pinned fixture's `quote_volume` as `volume × close` (every candle of the fixture
  then at or over F, the smallest at 10,650.02; computed in the Linux sandbox at
  `a9b83a9`), and finds that the second pinned decision's seed, no longer waiting on
  the lines or F, waited on the trigger, which its search applies as gate 8. **The
  trigger, brought to him on 11 November and ruled at 10:08 that day:** as drafted,
  the candle that closes beyond its open and the previous close (Ruled — in force).
  **Version 11** states it as ruled. **Whether a CHOCH against the side becomes a
  gate, brought to him on 11 November and ruled at 10:34 that day:** no gate (Ruled —
  in force). **Version 12** states it as ruled. **The second pinned decision's seed,
  searched on 11 November: 32** (draft §10.1, version 13, which has the method, the
  control and the tally). The first seed from 1 whose last candle passes every gate,
  with the trigger as ruled and F = 10,000 on `volume × close`: a LONG at entry
  quality 79.8, ADX 21.59, 75 daily candles behind it, every candle of the series
  over F. Linux sandbox evidence; the fixture file is written with the code. Thin:
  its ADX is 1.59 over the floor. **The ADX floor and the stop's 1.2 as tunable,
  brought to him on 11 November and ruled at 11:00 that day:** yes to both (Ruled —
  in force). **Version 13** states it. **The design as a whole, brought to him on
  12 November and ruled at 07:33 that day:** approved, as drafted in version 13
  (Ruled — in force). **Version 14** states it. **Claude's next: the redesign's
  code**, on the decision path: full scope, a live run before its commit, and the
  draft's §14 as the guard, where a test that moves and is not on its list stops the
  work. **Where it is built, ruled at 01:15 on 13 November:** on the branch
  `redesign` in the worktree `E:\phase7_redesign`, over five to six sessions, pushed
  after each, and merged into `master` once (Ruled — in force); how the build is cut
  into those sessions is the first code session's to say. **His, when the paper account's size is set:** F against his slice.
- **The CHOCH count — filed, and read on 11 November** (draft §12, point 8; DECISIONS,
  "Ruling, 7 November 2026 — the redesign's entry quality has no structure
  multiplier", "What follows"): computation 7 of the reading, added to the decision of
  2 November in place and to `docs/build/measure_draft_gaps.py` with two tests by
  `340ee8d`, before any of the reading's data was read (DECISIONS,
  "Amendment, 7 November 2026 — the reading of 14 November counts the CHOCHs against the
  side (computation 7)"). Of the records with a side, those whose `structure.sequence`
  is a CHOCH against it, and how many of them pass every other gate; nothing counts
  against the draft. **Read:** 4 of the 539 records with a side have a CHOCH against
  it, 0.7%, all four on LINKUSDT; none passes every other gate — all four are apart,
  the plan's side not the draft's — and none of the 8 records that pass every gate has
  one. Then **Viktor's, and ruled at 10:34 on 11 November:** a CHOCH against
  the side is not a gate (Ruled — in force).
- **The forward measurement — Claude's to count, under the ruling of 17 October.** Ten
  pairs — AEROUSDT, ETHUSDT, SOLUSDT, XRPUSDT, BNBUSDT, DOGEUSDT, ADAUSDT, LINKUSDT,
  AVAXUSDT, SUIUSDT — every four hours, by one scheduled task on Viktor's machine: since
  22 December a systemd user timer, until then a Windows task. **Readings
  on 31 October and, for the one due on 14 November, on 11 November (both made;
  below)**, set at two and four weeks from the task's first run, the second moved by
  Viktor's ruling of 11 November, from
  the decision logs and `logs/phase7_engine.log` staged off his disk: per pair and per
  `code_hash`, the closed 4h candles read, the LONG actions among them (AGGRESSIVE LONG,
  LONG, CONSERVATIVE LONG), the SHORT actions, WAIT and NO-TRADE, degraded runs, failed
  runs, and how many LONGs fell on the same candle across pairs. **The task keeps running, and
  there is no third reading of this version; it measures the redesign's version from
  that version's first run** (Viktor's ruling of 08:55 on 11 November; Ruled — in
  force). It answers question 5
  of 28 September as far as running forward can, and bears on 12, 13 and 14. It is
  evidence about the version whose `code_hash` is `816d4951…` until a commit moves it;
  the count of each version starts from zero. Not the paper-trading year (the ruling,
  point 6). The hand runs before `0491b84` — one per pair, and AEROUSDT once more with
  `pythonw.exe` from `C:\` — are in that commit's message.
  - **The task**, since 22 December 2026: `phase7-forward.timer` and
    `phase7-forward.service`, systemd user units, in the repository under `systemd/` and
    copied by Viktor to `/home/msi/.config/systemd/user/`. It runs `main.py` with the ten
    pairs in the ruling's order at 02:05, 06:05, 10:05, 14:05, 18:05 and 22:05 Swedish time,
    the only starts the count accepts. As the Windows task did, it runs while he is logged
    in and the PC is awake and on its charger; a run missed is not made up.
    `systemctl --user list-timers phase7-forward.timer` shows the next run;
    `systemctl --user disable --now phase7-forward.timer` stops it. A change to the files
    in `systemd/` does nothing until they are copied again and `systemctl --user
    daemon-reload` is run. **First run, 06:05 on 22 December:** ten records, 06:05:04 to
    06:05:26, one a pair, none degraded, on the candle that closed at 04:00 UTC; the last
    Windows run, at 02:05, read the candle before it, so the move cost no candle.
  - **Paused, 22 to 23 December.** Viktor stopped the timer at 10:01 on 22 December because of
    a poor internet connection, and started it again on 23 December before 18:05 (his word).
    The eight runs from 10:05 on 22 December to 14:05 on 23 December are missing for that
    reason. Any other missed run means that the PC was off, asleep or on battery (his word, the
    same day). **The first run after the pause, 18:05 on 23 December**, read off his disk at
    18:08: ten records, 18:05:04 to 18:05:29, one a pair, none degraded, on the candle that
    closed at 16:00 UTC, all under `baafc1a0…`.
  - **The first scheduled run on `13a10e43…`, 22:05 on 23 December**, read off his disk at
    22:08: ten records, 22:05:04 to 22:05:27, one a pair, none degraded, on the candle that
    closed at 20:00 UTC. That version's count starts there.
  - **Missing, 24 December:** the runs of 02:05 and 06:05. Read off his disk at 07:41 that day:
    the newest scheduled record and the process log's last line are those of 22:05 on
    23 December. By his word above, the PC was off, asleep or on battery.
  - **10:05 on 24 December**, read off his disk at 10:09: ten records, 10:05:04 to 10:05:24, one a
    pair, none degraded, on the candle that closed at 08:00 UTC, all under `13a10e43…`. **14:05 that
    day is missing**, read off his disk about 15:28: the ten pairs' newest records are those of 10:05. The
    BLESSUSDT records of 10:39, 10:53 and 12:42 that day are runs by hand, not the task's.
  - **`13a10e43…`'s count ends with the apply of K6's patch**, the commit after `dbce477`. Read off
    his disk at 16:28 on 24 December: two runs, ten records each, those of 22:05 and 10:05 above. No
    run was due between 14:05 and then.
  - **`e8a764c0…`'s count starts at 18:05 on 24 December**, read off his disk at 18:11: all ten pairs,
    none degraded, on the candle that closed at 17:00, eight NO-TRADE (MACRO AGAINST) and two WAIT.
    BLESSUSDT's record of 17:50 that day is a run by hand.
  - **The task until then**, created by Viktor after `0491b84`'s push: `Phase7\forward
    measurement` in Windows Task Scheduler, `pythonw.exe` with the same pairs at the same
    minutes, from 14:05 on 17 October to 02:05 on 22 December.
  - **The first runs, checked 17 October** — Claude's, from `logs/phase7_engine.log`
    and the ten decision logs, staged off his disk at 14:20. A run that began at
    14:00:00.9 — as the candle that opened at 08:00 UTC closed — refused all ten pairs:
    "not yet final", the candle having closed 2.3 to 7.2 seconds before each fetch,
    inside the 60-second grace, by design (finding 16, `add8540`). It wrote no decision
    record, as no failed run does; the process log names each pair twice —
    `engine_core`'s "empty or None DataFrame in base market data", then `main.py`'s
    "Engine returned error for" the pair, with the reason — and ends "10 of 10 pairs
    failed". What started it is not in the logs, and Viktor does not know; it was not
    the task's schedule, which starts at 14:05, but it ran the ten pairs in the task's
    order, which `main.py` runs only when given them — with no arguments it runs
    `config.SYMBOL` alone (`parse_pairs`, read at `a48d9e5`). **It did not come back at
    the next close:** the process log goes from the 14:05 run's last line, at
    14:05:30.215, to the 18:05 run's first, at 18:05:01.300, with nothing between
    (staged off his disk at 18:46). Viktor reads the run at 14:00 as a one-off
    (17 October, 18:43). That rules out a trigger at every close; one that fires only
    at 14:00 would have shown at the 14:00 close of 18 October, but nothing ran then:
    Viktor's PC was not running (19 October, 09:08), and the process log goes from the
    10:05 run's last line, at 10:06:01.102 on 18 October, to the 02:05 run's first, at
    02:05:06.530 on 19 October, with nothing between (staged off his disk at 09:18 on
    19 October; neither run's records are read here). So the question needs a later
    14:00 close, one at which the PC is running. Viktor's PC runs day and night from
    19 October (his word, in the session from 09:08). **Read for the 14:00 close of
    19 October: nothing ran.** The process log goes from the 10:05 run's last line, at
    10:05:54.974, to the 14:05 run's first, at 14:05:02.124, with nothing between; all
    five scheduled runs of that day are in it, 02:05 to 18:05, 60 lines each, all INFO,
    every pair completed (staged off his disk after the 18:05 run, its last line at
    18:05:41; no decision record read). The log cannot show that the PC was on at
    14:00:00 itself; that rests on his word and on the 14:05 run. So a trigger that
    fires every day at 14:00 is ruled out, which fits Viktor's reading of the run of
    17 October as a one-off. One that fires weekly is not: 17 October was a Saturday,
    so it would show at 14:00 on 24 October, inside what the reading of 31 October
    reads.
    The first scheduled run, 14:05:00 to 14:05:30, read the candle that run refused and
    wrote ten records, one per pair, each its pair's own (`config.SYMBOL` and the
    decision's symbol): live from MEXC, not pinned, 449 rows, the decision candle opened
    08:00 UTC and closed 12:00 UTC, MEXC's close time 12:00 UTC (open plus one bar), one
    forming candle dropped, `code_hash` `816d4951…`. No LONG; SHORT on ADAUSDT;
    CONSERVATIVE SHORT on XRPUSDT, LINKUSDT and SUIUSDT; WAIT on AEROUSDT and AVAXUSDT;
    NO-TRADE (SIGNAL UNCONFIRMED) on ETHUSDT, SOLUSDT and BNBUSDT, and NO-TRADE
    (DEGRADED INPUT) on DOGEUSDT — the candle of 11.8 times the median volume its hand
    run met, still in the last 20. One degraded run, no failed run. The logs are
    otherwise intact: AEROUSDT's is 66 whole lines, the 63 from before 17 October (the
    last from 15 October at 11:14:51 UTC), the two hand runs and the 14:05 record; each
    other pair's is two, its hand run and its 14:05 record.
  - **The second scheduled run, checked 17 October** — Claude's, from the process log
    and the ten decision logs, staged off his disk at 18:46 and 19:12. 18:05:01.300 to
    18:05:39.445, 60 lines, all INFO: each pair started and completed, in the same
    order. Ten records, one per pair, each its pair's own: live, 449 rows, the decision
    candle opened 12:00 UTC and closed 16:00 UTC, MEXC's close time 16:00 UTC, one
    forming candle dropped, `code_hash` `816d4951…`. No LONG; SHORT on SOLUSDT and
    BNBUSDT; CONSERVATIVE SHORT on XRPUSDT, ADAUSDT, LINKUSDT, AVAXUSDT and SUIUSDT;
    WAIT on AEROUSDT; NO-TRADE (SIGNAL UNCONFIRMED) on ETHUSDT, and NO-TRADE (DEGRADED
    INPUT) on DOGEUSDT — the same 11.8-times-median volume candle, still in the last
    20. One degraded run, no failed run. AEROUSDT's log is now 67 whole lines and each
    other pair's three, the last of each from 16:05 UTC and the one before it from
    12:05 UTC.
  - **20 and 21 October** — Claude's, from `logs/phase7_engine.log`, staged off his
    disk; no decision record read. Viktor's laptop stays on with its lid closed: it
    answered over the bridge at 19:39 on 20 October, lid closed, and the 18:05 run of
    that day had written its files for all ten pairs between 18:05:03 and 18:05:29. The
    process log has a complete run, all ten pairs "successfully processed", at 22:05 on
    20 October and at 02:05, 06:05 and 10:05 on 21 October, the last ending at 10:06:10,
    and no error line on 21 October. Then nothing: the log's last write was at 10:06:10
    when it was staged at 22:54 on 21 October. **The closes of 14:00, 18:00 and 22:00 on
    21 October were missed** — his PC was off (his word, 22:54 on 21 October). The
    readings count them as missed candles, under the decision of 17 October. Whether a
    trigger fires weekly at 14:00 (above) is for the reading of 31 October.
  - **The reading of 31 October** — Claude's, by the decision of 17 October (below),
    from `logs/phase7_engine.log` and the ten decision logs, staged off his disk between
    12:17 and 12:22 on 31 October, when the process log's last line was the 02:05 run's,
    at 02:05:39; counted by a script from the files' bytes in the Linux sandbox. The
    window is the 84 candles that opened from 08:00 UTC on 17 October to 04:00 UTC on
    31 October, the last to close (at 08:00 UTC) before the logs were staged.
    **Read: 39 candles per pair, 390 records.** Each is the task's under rule 2: it
    was logged 5 min 4 s to 6 min 10 s after its candle closed before the clocks went
    back on 25 October (220 records), 65 min 5 s to 66 min 1 s after it since (170),
    by runs that start at minute 05 in the process log; one record per pair
    per candle, all ten pairs on each of the 39 candles; every one live, not pinned,
    449 rows, one forming candle dropped, MEXC's close time the open plus one bar,
    `code_hash` `816d4951…`, and its pair's own. No record of a candle in the window
    falls outside rule 2, and none repeats one. The process log has the 39 runs, ten
    pairs each, every pair "successfully processed", and no ERROR line after the
    refusals of 17 October. **Missed: 45 per pair, 450 in all, 54% of the window.**
    **Refused: 10**, the run at 14:00 on 17 October, not yet final, its candle read by
    the 14:05 run, so not missed. **Failed: none.**
    Actions, of 390: LONG 56 (AGGRESSIVE LONG 27, LONG 16, CONSERVATIVE LONG 13); SHORT
    143 (AGGRESSIVE SHORT 19, SHORT 50, CONSERVATIVE SHORT 74); WAIT 60; NO-TRADE 131
    (SIGNAL UNCONFIRMED 122, RISK TOO HIGH 7, DEGRADED INPUT 2). Per pair, of 39 —
    LONG / SHORT / WAIT / NO-TRADE: AEROUSDT 4 / 5 / 8 / 22, ETHUSDT 7 / 17 / 4 / 11,
    SOLUSDT 7 / 10 / 6 / 16, XRPUSDT 6 / 11 / 5 / 17, BNBUSDT 9 / 6 / 9 / 15, DOGEUSDT
    7 / 16 / 3 / 13, ADAUSDT 3 / 22 / 3 / 11, LINKUSDT 6 / 18 / 7 / 8, AVAXUSDT
    2 / 22 / 5 / 10, SUIUSDT 5 / 16 / 10 / 8. **Degraded: 3**, all DOGEUSDT, on the
    candles that opened at 08:00 and 12:00 UTC on 17 October and 04:00 UTC on
    18 October, each from the one volume candle 11.8 times the median of the last 20
    (16.4 times on the third); two NO-TRADE (DEGRADED INPUT) and one NO-TRADE (SIGNAL
    UNCONFIRMED), by the precedence work order F set, under which degradation overrides
    only an action naming a side (`models/decision_model.py`, read at `b233c4a`). None
    degraded on any other pair.
    **LONGs on the same candle across pairs:** the 56 fall on 14 of the 39 candles. 45
    of them are on eight candles in a row, from the one that opened at 00:00 UTC on
    20 October to the one that opened at 04:00 UTC on 21 October — 2, 1, 1, 7, 7, 9, 8
    and 10 pairs — and the last of those is the one candle on which all ten went LONG.
    The other 11 are on six candles: 2 pairs at 04:00 UTC on 22 October, 1 at 12:00 on
    27 October, 3 at 08:00, 1 at 12:00 and 3 at 16:00 on 28 October, and 1 at 12:00 on
    29 October. They are actions, not trades: one pair's LONG on consecutive candles is
    one setup read again.
    **When the missed candles fall** — the closes by Stockholm time, before and after
    25 October together, read of 14: 01:00–02:00, 3; 05:00–06:00, 3; 09:00–10:00, 8;
    13:00–14:00, 11; 17:00–18:00, 9; 21:00–22:00, 5. The 05:00 close of the winter
    clock was read on none of its 7 days. The log does not say why a candle was missed.
    So the count of each action is a count for the hours the machine ran, mostly
    daytime, not an even sample of the day; the reading of 14 November reads with that
    stated.
    **The weekly trigger at 14:00** (above): at 14:00 on Saturday 24 October nothing
    ran, and neither did that day's 14:05 run, so the log does not show the PC running
    then, and that day does not settle it. Every run in the process log from 17 October
    on starts at minute 05, but for the one at 14:00 on 17 October. **Read for 14:00
    on Saturday 31 October: nothing ran.** The process log goes from the
    02:05 run's last line, at 02:05:39, to the 14:05 run's first, at 14:05:07, with
    nothing between: no run at 13:00, the close by the winter clock, nor at 14:00. The
    14:05 run is complete, 60 lines, all INFO, every pair processed (staged off his disk
    at 14:11; its records are of the candle that opened at 08:00 UTC, after the window,
    and are not read here). The log cannot show that the PC was on at 14:00:00 itself;
    that rests on the 14:05 run and on the bridge answering from 12:17 to 12:26 and at
    14:11.
    So a trigger that fires every Saturday at 14:00 is ruled out, as one that fires
    every day was on 19 October, which fits Viktor's reading of the run of 17 October as
    a one-off.
  - **How the count is made** — Claude's under the ruling, set before any reading,
    Viktor's to change (DECISIONS, "Decision, 17 October 2026 — how the forward
    measurement is counted"): from the task's first run, the candle that opened at
    08:00 UTC on 17 October; the task's record is the one decision per pair per candle
    per version; refusals, failures and missed candles are counted apart, failures from
    `main.py`'s line for each pair.
  - **The night of 1 to 2 November** — read off his disk at 11:22 and again at 11:23 on
    2 November: `logs/phase7_engine.log`'s last line is from 22:05:32 on 1 November, and
    the ten decision logs were last written by that run; no run at 02:05, 06:05 or 10:05
    on 2 November. Viktor's answer, at 11:30 on 2 November: "When something doesn't
    run, the computer is off." So those three candles are missed (rule 3), the machine
    off, and his answer stands for any candle no run read.
  - **The afternoon of 2 November** — read off his disk from 18:37 to 18:41: no run at
    14:05 (the landing record of `1b82ed0` names it), the computer off, by his answer
    of 11:30, so that candle is missed too; `logs/phase7_engine.log` has nothing
    between 22:05 on 1 November and 18:05 on 2 November. The 18:05 run wrote 60
    lines and one record to each of the ten decision logs, of the candle that opened
    at 12:00 UTC, `code_hash` `816d4951…`. It ran while `1b82ed0`'s `run_tests.py`
    step did, and failed the suite's guard on the real log directory (entry 59); its
    records are the task's own and count as any other.
  - **The reading of 14 November, taken on 11 November** — by Viktor's ruling of 01:12
    on 11 November, "read today" (DECISIONS,
    "Ruling, 11 November 2026 — the reading of 14 November is taken on 11 November …").
    **Run by the session of 11 November from 00:30, not by the one that files it:**
    every figure in this point and the next is read from that run's outputs on his
    disk, `logs\reading_2026-11-11\` — `count.txt`, `count.json`, `gaps.txt`,
    `gaps.json`, `RUN.txt` and `staged_sha256.txt`, written at 01:18:57 and 01:18:58,
    git-ignored, their SHA-256 in the DECISIONS entry — and no script was run again, at
    his instruction. By `RUN.txt`: `docs/build/count_forward_measurement.py` and
    `docs/build/measure_draft_gaps.py` from an autocrlf clone of `4cdad4e`, each with
    `--last-open "2026-11-10 16:00"`, on the ten decision logs and
    `logs/phase7_engine.log` staged off his disk at about 01:13 on 11 November, their
    last write the 22:05 run of 10 November, and on the 641 archives the records name;
    Linux sandbox, Python 3.13.18, numpy 2.5.3, pandas 3.0.5 — not the pinned 3.12 and
    numpy 2.2.6, under which the count script was checked on 7 November (below). The
    window is the 147 candles that opened from 08:00 UTC on 17 October to 16:00 UTC on
    10 November, the last a scheduled run had read; the candle that opened at 20:00
    UTC on 10 November had closed, its 02:05 run still to come, and is left out
    (Claude's choice, in the same entry).
    **Read: 63 candles per pair, 630 records**, all ten pairs on each of the 63 and no
    candle read by only some: logged 5 min 4 s to 6 min 10 s after the close before the
    clocks went back (220 records), 65 min 5 s to 66 min 9 s after it since (410); 449
    rows, one forming candle dropped and MEXC's close the open plus one bar on all 630;
    `code_hash` `816d4951…`. Not counted: 10 records not live, 53 of another
    `code_hash`, 11 of candles before the window and 3 not the task's run. **Missed: 84
    per pair, 840 in all, 57% of the window**; one of AEROUSDT's 84, the candle that
    opened at 08:00 UTC on 1 November, was read by a run that is not the task's.
    **Refused: 10**, the run at 14:00 on 17 October, its candle read by the 14:05 run.
    **Failed: none.** The process log: 643 attempts on candles in the window, in 67
    runs, 63 of them at the task's minute, 64 of ten pairs and 3 of one; 633 successes
    and the 10 refusals.
    Actions, of 630: LONG 75 (AGGRESSIVE LONG 30, LONG 22, CONSERVATIVE LONG 23); SHORT
    251 (AGGRESSIVE SHORT 28, SHORT 79, CONSERVATIVE SHORT 144); WAIT 82; NO-TRADE 222
    (SIGNAL UNCONFIRMED 205, RISK TOO HIGH 11, DEGRADED INPUT 6). Per pair, of 63 —
    LONG / SHORT / WAIT / NO-TRADE: AEROUSDT 7 / 7 / 10 / 39, ETHUSDT 10 / 27 / 9 / 17,
    SOLUSDT 9 / 29 / 7 / 18, XRPUSDT 8 / 20 / 5 / 30, BNBUSDT 12 / 19 / 14 / 18,
    DOGEUSDT 9 / 31 / 3 / 20, ADAUSDT 6 / 38 / 3 / 16, LINKUSDT 6 / 27 / 9 / 21,
    AVAXUSDT 3 / 26 / 8 / 26, SUIUSDT 5 / 27 / 14 / 17. **Degraded: 12**, each from one
    candle among the last 20 of 10.3 to 16.4 times their median volume: the three of
    DOGEUSDT the reading of 31 October names; BNBUSDT's candles that opened at 00:00,
    12:00 and 16:00 UTC on 1 November; ADAUSDT's and XRPUSDT's at 12:00 and 16:00 UTC
    on 1 November; and AVAXUSDT's at 16:00 and 20:00 UTC on 9 November. Six are NO-TRADE
    (DEGRADED INPUT), four NO-TRADE (SIGNAL UNCONFIRMED) and two WAIT.
    **LONGs on the same candle across pairs:** the 75 fall on 18 of the 63 candles.
    The 56 on 14 candles are the reading of 31 October's. The 19 since are on four
    candles: 1 pair at 12:00 UTC on 1 November, 5 and 7 at 16:00 and 20:00 UTC on
    4 November, and 6 at 08:00 UTC on 5 November. Actions, not trades.
    **When the candles were read** — by the hour of the close, the candles all ten
    pairs read, of the slot's: 00:00 UTC, 8 of 24; 04:00, 7 of 24; 08:00, 9 of 24;
    12:00, 15 of 25; 16:00, 12 of 25; 20:00, 12 of 25. So the count is still one for
    the hours the machine ran. The log does not say why a candle was missed; by
    Viktor's answer of 2 November, the computer was off.
    **Checked by the session that files it, from the outputs alone:** the totals agree
    with each other — 63 and 84 make the window's 147; the four actions, and their
    labels, make 630; each pair's row makes 63; the LONGs' runs make 75 on 18 candles;
    the six slots make 63; 630 less the 12 degraded is the computations' N — and the
    figures of the reading of 31 October that this one contains are in it unchanged
    (the first eight candles in a row of LONGs, 2, 1, 1, 7, 7, 9, 8 and 10; the ten
    refusals; DOGEUSDT's three degraded records). **Not checked:** that the scripts
    give these outputs on those logs, which would be running them again; and the logs
    behind `staged_sha256.txt`, which this session did not stage. `RUN.txt` says the
    archives were staged at "about 01:25", which cannot be as written: the file itself
    was written at 01:18:57 by his disk's clock, and the session that filed the
    reading opened at 01:21. Resolved at 08:55 on 11 November: the note's error, the
    device's and the sandbox's clocks having agreed within seconds at 01:45 that day
    (Viktor's statement; DECISIONS, "Ruling, 11 November 2026 — the bar on `code_hash` is passed …",
    "Also agreed"). When the archives were staged is not known; it was before 01:18:57.
  - **The seven computations, read on 11 November** — the same run, from `gaps.txt`
    and `gaps.json` (DECISIONS, "Decision, 2 November 2026 — how the reading of
    14 November measures the redesign draft's gaps …", with its amendments of
    7 November). N = 618 counted records, the 12 degraded apart. No record is "not
    measured" in any computation, and no archive failed its checks. **Two results
    count against the draft: 1(a) and 5.**
    **1, direction.** The draft's against today's `bias.raw`: BULLISH / BULLISH 16,
    BULLISH / BEARISH 1, BULLISH / NEUTRAL 1; BEARISH / BULLISH 37, BEARISH / BEARISH
    441, BEARISH / NEUTRAL 43; NEUTRAL / BULLISH 63, NEUTRAL / BEARISH 8, NEUTRAL /
    NEUTRAL 8. (a) Opposite sides on 38 of the 495 records where both have one, 7.7%,
    against a line of 2%: **it counts against §2.** Over the line on every pair, from
    4.3% (DOGEUSDT, 2 of 47, and XRPUSDT, 2 of 46) to 14.0% (LINKUSDT, 7 of 50). 37 of
    the 38 are the draft BEARISH where today reads BULLISH. By the decision, the
    draft's direction is not today's direction minus its leans, and §2 is rewritten
    before the draft goes to Viktor. (b) NEUTRAL on 42 of the 326 records where
    today's action names a side, 12.9%, against a line of half: it does not count
    against. `EMA50_Slope` is exactly zero on none.
    **2, tiers.** Of the 539 records with a side: 92 at 70 and over (42 of them
    AGGRESSIVE by the close inside the band; 49 as today reads it), 163 at 50 to under
    70, and 284 under 50. No class is empty or holds more than 90%: it does not count
    against §4's lines. Of the 55 that pass every other gate: none, 8 and 47 — reported,
    not judged.
    **3, the liquidity floor.** F by the decision's rule: 10,000 USDT. Under it:
    AVAXUSDT on 3.3% of its 61 records (its smallest turnover 7,431 USDT); no other
    pair on any. The three shares are the same on every pair, so (a) does not count
    against; F is under 1% of the median turnover on 4 pairs (ETHUSDT, SOLUSDT,
    XRPUSDT, BNBUSDT), not nine, so (b) does not either. The value stays Viktor's.
    **4, the trigger and its volume.** The trigger passes on 277 of the 539 records
    with a side, 51.4%; its volume on 265, 49.2%. Of the 76 records that pass every
    other gate, the trigger blocks 52 (68.4%), its volume 16 more once the trigger
    passed (21.1%), and either 68 (89.5%), against a line of 90%: it does not count
    against §5, by one record — 69 of 76 would have.
    **5, H5's reach.** The bin's width against ATR: the pairs' medians run from 0.42
    (BNBUSDT) to 0.67 (XRPUSDT), the largest 0.80 (SUIUSDT), so one bin moves Q by up
    to 8 points. 179 of the 539 records with a side have 50 or 70 within that reach of
    their Q — 107 at 50 and 72 at 70; on every pair, from 7 (BNBUSDT) to 24 (LINKUSDT,
    XRPUSDT) — against a line of one record: **it counts against H5 being minor.** By
    the decisions of 25 October and 2 November, H5 is fixed in the redesign and
    replaced as a held-back defect.
    **6, the whole ladder.** 563 records have a draft action; 55 are apart, the plan's
    side not the draft's. The draft's actions: CONSERVATIVE SHORT 8, WAIT 331, NO-TRADE
    (SIGNAL UNCONFIRMED) 210, NO-TRADE (RISK TOO HIGH) 11, NO-TRADE (MACRO AGAINST) 2,
    NO-TRADE (THIN MARKET) 1. Its 8 trade actions are 8 entries — ADAUSDT and ETHUSDT 2
    each, AVAXUSDT, BNBUSDT, LINKUSDT and SUIUSDT 1 each, none on the other four —
    against today's 326 trade actions and 108 entries on the same records. Projected:
    311 entries a year on the ten pairs, against a line of 100: it does not count
    against. The projection rests on 8 entries, every one a CONSERVATIVE SHORT: no
    LONG and no tier above CONSERVATIVE came out of the window. Blocking alone, of the
    484 records fully measured: gate 2, §2's direction, 79, the most; gates 3 to 5,
    today's confirmation gate, 28; gate 8, §5's, 68; gate 9, §3.1's, 47; gates 6 and
    7, none.
    **7, the CHOCH count.** In the item above; nothing counts against.
  - **What the reading of 14 November also computes** — for the redesign's draft, from
    the same records (DECISIONS, "Decision, 2 November 2026 — how the reading of
    14 November measures the redesign draft's gaps …"): six computations, each with the
    result that counts against the draft, fixed before the data is read, and since
    7 November a seventh, the CHOCH count, with nothing counting against. Computed by
    `docs/build/measure_draft_gaps.py`, added by `1b82ed0` and
    tested on synthetic records only, from the repository:
    `python docs/build/measure_draft_gaps.py logs --json <file>`, on the logs as staged
    for the reading. Run on them on 11 November (the next two points). Computation 1's
    direction amended on
    7 November, before the data was read, and the script with it (Ruled — in force);
    computation 7 added the same day, also before (DECISIONS, "Amendment, 7 November
    2026 — the reading of 14 November counts the CHOCHs against the side
    (computation 7)").
  - **The count itself, filed** — `docs/build/count_forward_measurement.py`, added on
    7 November by `4ab59d7`, makes the count the decision of
    17 October sets: the records are `measure_draft_gaps.py`'s population, imported
    from it, degraded ones counted with the rest and listed apart; refusals and
    failures from `main.py`'s "Engine returned error for" lines; missed candles per
    pair; actions per pair; LONGs on the same candle; and when in the day the candles
    were read. Ten choices the decision left open are in its docstring, among them
    that the window's last candle is given, never guessed, and that a second
    `code_hash` in the window stops it. The reading of 31 October was counted by a
    script that was never filed. **Checked against that reading:** on Viktor's logs
    staged on 7 November, `--last-open "2026-10-31 04:00"` gives every figure it
    filed — 84 candles; 390 records, 39 per pair, logged 5 min 4 s to 6 min 10 s after
    the close (220) and 65 min 5 s to 66 min 1 s (170); 449 rows, one forming candle
    dropped and MEXC's close the open plus one bar on all 390; 45 missed per pair,
    450, 54%; 10 refused, each candle read by the 14:05 run; 0 failed; 40 runs, 39 at
    the task's minute; LONG 56, SHORT 143, WAIT 60, NO-TRADE 131, with their labels
    and every pair's row; the three degraded DOGEUSDT records; 56 LONGs on 14 candles,
    45 of them on eight in a row; and 3, 3, 8, 11, 9 and 5 of 14 read by the close's
    hour, the winter 05:00 close on none of its 7 days. Linux sandbox, Python 3.12.3.
    No candle after that window was counted. Tested on synthetic records only
    (`tests/test_count_forward_measurement.py`, 24 tests). For the reading:
    `python docs/build/count_forward_measurement.py logs --last-open "<the last candle
    closed before the logs are staged>"`.
- **Viktor's, not ruled — what is left of the positions of 6 and 7 October** (DECISIONS,
  "Position, 6 October 2026 — all the work and the list for after the audit first, then
  one full audit by Amazon; not ruled"). Its questions 2 and 3 were ruled on 17 October
  (DECISIONS, "Ruling, 17 October 2026 — Amazon's audit …"), and question 4 was moot
  from then; what follows if Amazon fails the check twice was ruled the same day
  (DECISIONS, "Ruling, 17 October 2026 — if Amazon fails the check twice …"). Question 7,
  the Bedrock billing, after which the check of reach and fit is Claude's, is off the
  audit's path since Claude's decision of 9 November sent the audit through OpenRouter
  (DECISIONS, "Decision, 9 November 2026 — Amazon's audit goes through OpenRouter to
  Amazon Bedrock …"), and off it entirely since Viktor's ruling of the same day that the
  audit sends Nova 2 Lite (DECISIONS, "Ruling, 9 November 2026 — Amazon's audit sends
  Nova 2 Lite, through OpenRouter's API"). How a candle that touches both the stop
  and T1 is counted was ruled on 29 October (DECISIONS, "Ruling, 29 October 2026 — a
  candle that touches both the stop and T1 counts as the stop"). Which few settings may
  be tuned after the paper-trading year was decided by Claude on 30 October, under
  Viktor's delegation of 29 October, his to reverse, with his ruling in its point 3
  (DECISIONS, "Decision, 30 October 2026 — what may be tuned after the paper-trading
  year …").
- **The independent audit — round 8 is done, triaged, and its fix verification accepted
  (17 October).** Claude's, under the delegation of 4 October; Viktor runs the commands.
  Round 8's preparation list — items 1 to 8, all done — is in HISTORY, in this file as
  it stood at `9e42d30`. **For the next full audit** (DECISIONS, the ruling of 17
  October, point 6): its instruction names the stop's fix as a question of its own, and
  the seven fixes the verification checked only as fixes — `fcb7823`, `ae37795`,
  `9d00d99`, `27d3ed5`, `9051ffd`, `e5ac20a` and `f00bef6` — are checked for new
  defects. **Ruled 17 October** (DECISIONS, "Ruling, 17 October 2026 — Amazon's audit
  …"): Amazon's audit is scored on four known defects held back from the list for after
  the audit, and its ratings are the ones that count toward opening backtesting, on four
  conditions fixed before the send; round 8's verified fixes do not count toward
  condition 1 through its second path. If Amazon fails the check twice: a scoped round
  on Items 2, 3, 6 and 18 by a lab clean for scoped rounds, scored on the same four,
  then a wait for a clean lab (DECISIONS, "Ruling, 17 October 2026 — if Amazon fails
  the check twice …"). **Ruled 18 October** (DECISIONS, "Ruling, 18 October 2026 —
  the four held-back defects: H1, H2, H3 and H5"): the weak-validation WAIT (H1),
  `calculate_dynamic_bias`'s unread `trend_exhaustion` (H2), the simulator's order on
  every run (H3) and the flat candle credited to the wrong volume bin (H5), each with
  its "found means" sentence in that entry. Work on the list leaves them as they are;
  Claude re-checks each at the tag before the send. **Next, under the plan:** the list
  for after the audit, less the four, in the order ruled on 19 October (DECISIONS,
  "Ruling, 19 October 2026 — the list for after the audit, sorted …"), each piece
  marked Claude's Claude's to start and each of his put to him (DECISIONS, the ruling
  of 1 November, point 3). **Decided 9 November** (DECISIONS, "Decision, 9 November
  2026 — Amazon's audit goes through OpenRouter to Amazon Bedrock …"): OpenRouter,
  pinned to Amazon Bedrock, with Vercel's gateway the fallback route. **Ruled
  9 November** (DECISIONS, "Ruling, 9 November 2026 — Amazon's audit sends Nova 2 Lite,
  through OpenRouter's API"): the model is Nova 2 Lite, Viktor's, replacing the
  decision's rule of Nova 2 Pro if it could be reached at the send; Vercel a backup
  only. **Ruled 24 December:** Ergo 1.0 in Nova 2 Lite's place (above). Reasoning counts against
  the cap. Before the send, Claude's: the endpoint's data policy, which the probe shows.
- **Viktor's, not ruled — what the triage left open** (DECISIONS, "Ruling, 5 October
  2026 — round 8 triaged …", "Not ruled"): F7; B4's divergence veto; C1–C7; the ten
  questions of 1 October. B5 and the severity of F4's third path
  were ruled on 20 October (DECISIONS, "Ruling, 20 October 2026 — B5 …" and "… — F4's
  third path is Critical …"), and the severity of F2 on 7 November, Critical
  (DECISIONS, "Ruling, 7 November 2026 — round 8's F2 is Critical …"). F7, the veto and C1–C7 are on the list for after the
  audit, above; the ten
  questions are an item of their own, below. Whether S1, S3, N1–N4, O1–O3 and the Part 7 reply's §1(3) and §1(5)
  join the label and record batch is settled by that sort: all are in the work before
  the audit, S1 after it with the four (S4 is held back as H1 since 18 October).
- **Viktor's, from the Freqtrade comparison (5 October), its first item ruled.** The
  comparison is outside the repository
  (`Docs\02_Reviews_and_Feedback\Phase7_Freqtrade_Comparison_2026-10-05` in
  `G:\Phase_7_Engine_Random_Files`).
  1. **How a candle that touches both the stop and T1 is counted** — ruled on
     29 October, by agreeing to Claude's suggestions (DECISIONS, "Ruling, 29 October
     2026 — a candle that touches both the stop and T1 counts as the stop"): as the
     stop, with the stop moved to the entry at the close of T1's candle, both reported
     beside the result; the same for paper trading and the benchmark; Goal B's data
     stays 4h. If Freqtrade's dry-run becomes the paper-trading ledger (point 3), it
     must move the stop the same way.
  2. **A longer daily window for macro** — on the list for after the audit, above.
  3. **Protections, and Freqtrade's dry-run as the paper-trading ledger** — later; the
     comparison's view is not now.

  **Not added to Goal B.** The comparison named four things for Goal B's harness:
  Freqtrade's look-ahead check (Goal B's precondition 2 already asks for one), a
  warm-up check with each backtest decision given exactly the live windows (449 × 4h and
  99 × 1d), the higher-timeframe rule (above, "Goal B's precondition 2 would let the day's
  candle leak in" — decided on 26 October by Claude under Viktor's delegation, entry
  26), and report figures printed beside the verdict, never instead of it.
  It called adding them Claude's. Goal B is a ratified specification, and its harness is
  a condition of the ruling of 29 September on what lets backtests run, so adding to
  either is Viktor's; they are listed here until he decides. **The licence is GPL-3**,
  confirmed by Viktor's `findstr` on `F:\LICENSE`. Claude's general reading, not legal
  advice: no Freqtrade code goes into this repository, which is public and MIT-licensed —
  ideas only, written our own way.
- **The ledger's entries for rounds 7 and 8 and the fix verification**, owed since
  5 October, are in the reissue of 17 October (below), section 3c, from the provider's
  generation records in `docs/audit_reports/`: round 7's runs 1 and 2 (Poolside,
  `poolside/laguna-s-2.1-20260720`, 30 September), round 8's runs 1 and 2 and Part 7
  (Xiaomi, `xiaomi/mimo-v2.6-pro-20260921`, 4 October) and the fix verification (the
  same, 17 October), with the four probes. **Viktor's statement, 17 October, 13:30**, asked for
  the reissue: "No Amazon model have been sent anything from the project." The reissue
  records it (section 3b), beside the Bedrock check of 1 October.
- **Viktor, outside the repository:** delete `D:\phase7_engine_MOVED_TO_E` and
  `D:\Phase_7_Engine_Random_Files_MOVED_TO_G` once satisfied with the copies on E: and
  G: (HISTORY, 26 September, ninth session). Not urgent.
- **Round 7's preparation list (items 1–13)** is closed: every item done, or ended
  with the round. Its full text, with item 10's checks at the send, is in HISTORY, in
  this file as it stood at `1523e0c`; round 8's list (above) points to it.
- **The model roster and the independence ledger are one document. Its latest issue is of
  24 December**, `Docs/Phase7_Model_Roster_and_Ledger_2026-12-24.md` in
  `/home/msi/Phase_7_Engine_Random_Files` (SHA-256
  `29e53f33b42c46f961bd95bd1b2f269a8db6f8593b17c140aca4cc140477cca4`; no PDF): the clean
  reserve rewritten from OpenRouter's live list, eight labs with the context for a full round where it had
  Amazon alone. Before it, the issue of 23 December (`…_2026-12-23.md`, SHA-256
  `23b34064411ac1807c83d1f1c3148a5f2b6f4b7cae3ab5969d4934dec6d5ff69`): the issue of
  17 October with the outside review of 21 December added (section 3d), and nothing else
  checked again. Before it, reissued on
  17 October as `Docs\Phase7_Model_Roster_and_Ledger_2026-10-17.pdf` (6 pages) and
  `.md` in `G:\Phase_7_Engine_Random_Files`; their SHA-256 are in `0491b84`'s
  message. It carries the 30 September document forward — kept as
  it was, `Docs\Phase7_Model_Roster_and_Ledger_2026-09-30.pdf` (5 pages, SHA-256
  `edb506c258c1bd711dc7b36263500b62c6f7e96ffcb1a29f469ce798eb39a656`), itself made from
  five earlier records — and where they disagree the later wins; its section 9 lists
  what changed. **Spent:** thirteen labs, Poolside (round 7) and Xiaomi (round 8 and the
  fix verification) added. **Clean for a full round, and scoped rounds only:** the issue of 24 December, section 5; the
  audit's model is Amazon Ergo 1.0. Mistral is spent (HISTORY, 2 September; reaffirmed 29 September). Viktor stated
  on 29 September that he has never used an NVIDIA or Poolside model anywhere, and on
  4 October a Xiaomi or MiMo model; on 17 October, that no Amazon model has been sent
  anything from the project. Model facts: Xiaomi's from the endpoints file saved
  on 4 October; Laguna S 2.1's and Nemotron 3 Super's served context and output cap of
  30 September; the rest of 22 September, none re-checked for the reissue.
- **The independence ledger is outside the repository, reconciled 29 September**
  against OpenRouter's activity export — 727 requests, 22 August to 14 September 2026,
  kept as `Docs\04_Data\OpenRouter_Activity_Export_2026-09-29.csv` in
  `G:\Phase_7_Engine_Random_Files` (SHA256 `d0edf17e0c42b35e3879a206e8a2c1d0`
  `6c9c8cfdb8bb6945615ea25baef336b8`) — and reissued as
  `Docs\Phase7_Spent_Models_Ledger_2026-09-29.pdf`; the 22 September version is kept as
  it was. **Since 30 September it is section 3 of the roster-and-ledger document above**,
  where the export was re-read: its hash matches, and every count agrees with the
  29 September ledger. The reissue of 17 October carries it as section 3a; the export's
  hash, and that of Grok's account below, were computed again that day, and match. Newly noted in the 30 September document:
  one of the 727 rows records no model, provider
  or tokens — the only request ID starting `gen-tool-`, which the document reads, without
  OpenRouter's confirmation, as a Chatroom tool step rather than a model request.
  Every lab in the export was already spent except Mistral (above). The export
  covers OpenRouter only: Gemini, ChatGPT, Copilot, Grok and the second Claude instance
  were used elsewhere and stand on the repository's record. **Grok's entry**, owed since
  26 September, is in the reissued ledger from Grok's own account of what it read: the
  Constitution and the Assistant Instruction in full; README and this file at about
  `c5dc4cd`; production code in `main.py`, `live_trading.py`, `data/`, `core/`,
  `models/`, `indicators/` and `structure/`; the full `tests/` tree and fixtures; one
  live panel Viktor pasted. It is Grok's account, not a provider export, saved as
  `Docs\02_Reviews_and_Feedback\Grok_Inventory_of_What_It_Read_2026-09-26.txt` in
  `G:\Phase_7_Engine_Random_Files` (SHA256 `0d923a095bc112bda5ad11e6be39a98f0d5a48ad`
  `139938ed119d18ebd96a71ed`).
  Grok is ineligible to audit the engine (DECISIONS, 26 September). Its review
  (`ASSISTING_MODEL_REVIEW_2026-09-23.md`, outside the repository) is received, not
  triaged; by its own text it is not an audit, and anything accepted from it goes on the
  list for after the audit. **5 October:** the review of the night of 4 to 5
  October ran on Claude; Fable 5.1 was not used, so it has seen nothing of this
  project.
- **Viktor has stopped using Grok.** Its test run reported 458 passed, 126 skipped and
  2 failed — together the recorded 460 without `pandas_ta` — and it put the two failures
  down to repository checks without resolving them. Claude's reading, not reproduced:
  one is likely `tests/test_session_handover_check_ignored_filter.py`, which needs a
  `git` executable; the other was not in the five test files read. No model other than
  Claude is in use.
- **Viktor's call — repointing `docs/build/build_findings_bundle.py`** at the round-1
  folder, so `Phase7_Audit_Findings_Complete.pdf` could be rebuilt. A tooling change;
  not done.
- **Viktor's, only if he wants it — the paragraph `6469a67` rewrote** in README.md:
  the BTC-Adjusted Prediction gone, no part of the engine empirically validated. His to
  reword or reverse; asked again on 27 October, he gave it no new wording, and it stands
  as `6469a67` left it. The rest of the item it was part of, README's other stale
  passages, landed at `134f85b`.
- **Claude's — the running change list for the audit:** `docs/audit_change_list.md`,
  from the baseline `e65a0f7` (the tree round 6's fix-verification was sent). **Every
  later commit that changes engine code, tests or tooling adds its line there in the
  same commit.** `22cb39b` added the ruling of 28 September to its rulings section
  and named `7d0024e` where G's commit wrote "the commit that adds this line". The
  rulings of 29 September are not added: none changes what the engine must do, or any
  code. The triage of 5 October was added to its rulings section by `eb86846`, which
  also named `d27743f` where that commit's own line said "the commit that adds this
  line". `c2b07fb` added fix 1's line under the same wording, `1b25f36` named it there
  and added fix 2's line, and `fcb7823` named that and added fix 3's line (this
  sentence, as `fcb7823` left it, still described `1b25f36`'s step); `9e507b1` named
  `fcb7823` there and added B6's line; `6469a67` named `9e507b1` there and added
  N5's line; `ae37795` named `6469a67` there and added F3's line; `9d00d99` named
  `ae37795` there and added F5's line; `27d3ed5` named `9d00d99` there and added F6's
  line; `9051ffd` named `27d3ed5` there and added F8's line; `e5ac20a` named `9051ffd`
  there and added F9's line; `797bdc9` named `e5ac20a` there and added the fallback
  sweep's line; `69c92d6` named `797bdc9` there and added the repeated readings'
  line; `22a9a35` named `69c92d6` there and added B4's labels' line; `d77a8c4` named
  `22a9a35` there and added B7's line; `64ad625` named `d77a8c4` there and added B9's
  line; `9ea1cf3` named `64ad625` there and added B10's line; `f00bef6` named
  `9ea1cf3` there and added its own line to the tests-and-tooling table, under the
  same wording, for a later commit to name; `78ea37d` named `f00bef6` there and added
  its own line, and `d3188f2` named `78ea37d` there. `67f6ec1` named `f00bef6` in the
  rulings section's sentence that still said "the commit that adds its line above",
  brought the last paragraph current, and added the note for the next full audit
  (DECISIONS, the ruling of 17 October on round 8's fix verification, point 6).
  `0491b84` added its own line and a paragraph to the rulings section, each naming it
  "the commit that adds" its line; this file at `0491b84` still credited `67f6ec1`'s
  three changes to "the commit that writes this line", as `67f6ec1` had written it.
  `a235783` named `0491b84` in both places. (`ef65f46` and
  `36de35d`, docs only, changed no line there.) `8360923` added its own line under the
  same wording; `ed005a0` named it there and added its own, and so did `e88e0dd`,
  `d508b29` and `d410bfa`, each naming the one before; `ad34c02` named `d410bfa` there
  and added its own, `b387c03` named `ad34c02` there and added its own, `9862568` named
  `b387c03` there and added its own, and `3d7e6cb` named `9862568` there and added its
  own, and `a1c4218` named `3d7e6cb` there and added its own. The docs-only commits
  between them, `78204ff`, `0d86fda` and `b8f88d8` among them, changed no line there,
  nor did `713e084` and `134f85b`, which changed docs and `README.md` only, or
  `fad0588`, `3dbd8dc`, `a2ca918`, `d7d3ae0`, `b233c4a`, `6d073f9`, `8c810b1`,
  `248037d`, `e748b0b`, `f6aa126`, `e69d5bb`, `e8b42b8`, `d6fba83`, `7c23886` and
  `e939734`, which changed docs only. `1b82ed0` named `a1c4218` there and added its
  own; `7ff8128`, docs only, changed no line there; `5fe8522` named `1b82ed0` there
  and added its own; `b990c93` named `5fe8522` there and added its own (this file at
  `b990c93` said it was docs only and named `5fe8522`, leaving out its own line;
  corrected on 4 November); `f8805a6` named `b990c93` there and added no line, as
  `0a518fd`, `a0ca299` and `bc250fc` added none: all four changed the Notes' build
  script and documents only, as `ec4e5fd` did; `706e858`, docs only, changed no line
  there (this file at `706e858` still said "the commit that writes this line adds
  none" there, as `bc250fc` wrote it, and so named `706e858` for `bc250fc`'s change of
  the Notes' script; corrected on 7 November); `4ab59d7` added its own; `94b7e96`,
  docs only, changed no line there; `a11ffc4` named `4ab59d7` there and added its own;
  `542085f`, `b874ec1` and `82ea40e`, docs only, changed no line there; `9db4ae2` added
  none: it changed the Notes' build script and documents only, as `bc250fc` did;
  `7dac328`, docs only, changed no line there; `340ee8d` named `a11ffc4` there and
  added its own; `82b824d` added none: it changed the Notes' build script and documents
  only, as `9db4ae2` did; `6bb82cc`, `e4363d5` and `a60d66b`, docs only, changed no line there; and the commit
  that writes this line adds none: it changes the Notes' build script and documents
  only, as `82b824d` did. (This
  paragraph stopped at
  `a235783` until `ad34c02`
  brought it current, and
  at `ad34c02` until `9862568` did.)
- **The pre-push and commit-msg hooks are installed per clone, not per repository.**
  After any re-clone (including after a machine wipe), run
  `git config core.hooksPath githooks`, which switches both on;
  `session_handover_check.py` section 6 flags a clone without it.
- **Unrelated, not urgent:** confirm which YH programme permits AI-assisted
  examensarbete work.
- **Viktor's call — the paper-trading setup.** Specified by the ruling of 28 September
  (points 3, 5 and 7–11). Unattended runs every 4h start with the forward measurement
  (above; ruling of 17 October), as a measurement and not the paper-trading year; the
  paper account in ten slices and the scoring are not built. It is not an engine change.
  When the year starts, and on which pairs, is Viktor's. Point 6 of the triage — test runs in a log of
  their own — landed before it, at `9e507b1` (B6).
- **Viktor's, not decided (23 December): whether the four-hourly run moves to a small rented
  server** before the paper-trading year starts, so that it does not depend on his PC being on,
  awake and connected. Development would stay on his PC. To be tested first: whether MEXC's API
  answers from a server. Renting one is a paid step and waits for his yes.
- **Viktor's, only if he wants it — what B6 left shared between live and pinned runs.**
  The ruling named the decision log, the archive and the Exit Watch state, and those
  are separated. Three things are not, and B6 did not change them: the chart
  (`logs/charts/chart_<symbol>_<timeframe>.png`, overwritten by every run, a picture
  rather than a record), `logs/phase7_engine.log` (the process log `main.py` opens, so
  a pinned run started through `main.py` writes its lines there), and `logs/LiveSim/`
  (`live_trading.py`'s simulated orders, written whatever the run's source). No code
  reads any of them back (read from the code). Whether any should follow the run's
  source is his call; nothing is owed.
- **Viktor, outside the repository:** the BLESSUSDT screenshot of 28 September is not
  in the repository — it shows his browser, and the repository is public. DECISIONS
  describes its marks in text. Keeping the image, for example in
  `G:\Phase_7_Engine_Random_Files`, is his choice.
- **The questions of 28 September.** Claude's sixteen, asked before the ruling. Viktor
  answered 1, 2, 15 and 16 (what the engine claims, what ends development, whether a
  year of paper trading is enough, what weight the portfolio carries) — that is the
  ruling. The rest are open; Claude can answer 3–13 from the code and the log, and 14
  is shared.
  3. Where did each number come from — the six bias weights, the 30/70/±20 thresholds,
     the 8% and 15% limits? Which were derived, and which chosen?
  4. How many independent pieces of evidence does a decision rest on? Found so far:
     macro counted twice (fixed at G), RSI reaching `bias_score` twice, the four-factor
     overlap.
  5. How often does the engine say "trade" now, and is the rate plausible? The live log
     holds only hand-started runs, so this needs runs over past candles — close to the
     backtest pause, and Viktor's call. **Being measured forward from 17 October**
     (above, the forward measurement).
  6. Does the panel always show exactly what the engine decided?
  7. Can every logged decision be rebuilt from its record, and for how long?
  8. Would the tests catch a change that is wrong but consistent?
  9. Who has checked the work since 14 September? So far Claude alone.
  10. Are there still paths a healthy run never takes?
  11. Do the documents describe the code, or each other?
  12. Does the engine work live on a pair other than AEROUSDT? (First runs on nine
      others by hand before `0491b84`, whose message says what they showed; the
      forward measurement's runs continue it.)
  13. How often does it run degraded on live data, and would anyone notice?
  14. Can it run unattended for a year and keep a clean log?
- **Viktor's, not chosen — ten questions to ask of the engine (1 October).** He asked
  for them to be kept: What does it take in? What does it produce? What assumptions does
  it make? What mathematical or technical principle is it based on? What can make it
  fail? How do we know it is working correctly? What tests would expose a false result?
  Which parts are deterministic and which stochastic? Which parts are empirically
  validated and which theoretically justified? What would convince us that the entire
  thing is wrong? What to do with them — Claude answers from the code, his answers
  first, given to the auditor, or made standing questions — is not chosen. With them,
  from the same ChatGPT conversation, hostile reviews of the Constitution (for example,
  "construct a compliant implementation that is nevertheless obviously wrong"); he
  agreed to take that up when the questions are, starting with whether each of round 7's
  four test bugs breaks a specific Constitution rule. Neither is part of the delegated
  audit, and neither goes to round 8's auditor unless he says so. The review of 5
  October answered one part of the hostile-review request — whether each of the four
  test bugs breaks a specific rule (its C3: three of the four break none as written) —
  and left the ten questions unanswered, so that Viktor's answers can come first.
