# Next step — read this first

*25 December 2026, by the commit after `92edbba`. This file is the entry point: what is true now,
what is next, what is Viktor's, and what is open. It is rewritten each session and kept to a few
pages. What a rewrite removes is in git and nowhere else (DECISIONS, "Ruling, 24 December 2026 —
less paperwork …").*

*It was 9,242 lines until this commit. That version is `git show 92edbba:docs/PHASE7_NEXT.md`. A
comment, test or document that cites this file's "Found after 22 September", "THE REDESIGN'S BUILD",
"Work order", "Review findings" or "Sandbox practice" means that version. An entry number below is
that list's.*

## Where things stand, right now

- **The engine** is the redesign, merged on 22 November, with waves 1 to 4 of the list after it. It
  decides on closed 4h candles, spot only, and never places an order. What each part is for:
  `docs/audit_package/phase7_parts_list.md`. The rules and rulings: `docs/PHASE7_DECISIONS.md`. The
  Constitution in force: v1.1, read in `docs/Phase7_Constitution_v1.1_full_text.txt`.
- **`code_hash`** is `e8a764c0eca754de263ef57e5d6369472afe60643e247f6710d5f9fde54e5db2`, under
  Python 3.12.10. This commit changes documents only and does not move it.
- **Test suite:** 1258 tests. With `pandas_ta` 1258 passed; without it 1010 passed and 239 skipped;
  `run_tests.py` 1189 passed, 0 failed, 0 errors, 31 not run. This is the one place the not-run
  count is written. One test needs the tag `round7-sent-2026-09-30`, which a full clone has.
- **The release gate is closed** since 20 October. Both open Criticals (F4's third path, the trend
  multiplier) were fixed by the redesign on 22 November; the gate opens when Amazon's audit has
  checked them. **Backtesting is closed.** What opens it: DECISIONS, "Ruling, 29 September 2026 —
  what opens backtesting". What "finished" means: "Ruling, 28 September 2026 — …": 100 closed trades
  of one version, at least 60% at T1 before the stop, profit after fees, better than random entries.
- **Where it lives:** `/home/msi/phase7_engine`, and `/home/msi/Phase_7_Engine_Random_Files` for what
  is kept outside the repository. Python: `/home/msi/phase7_venv/bin/python`. A dated record that
  names E:, G: or D: means these folders before a move.
- **The forward measurement:** ten pairs, by `phase7-forward.timer`, at 02:05, 06:05, 10:05, 14:05,
  18:05 and 22:05 Swedish time, logging only. A missed run is not made up and means that the PC was
  off. `e8a764c0…`'s count starts at 18:05 on 24 December. Read at 12:27 on 25 December: that is
  its only run, and the four from 22:05 to 10:05 are missing. Counted by
  `docs/build/count_forward_measurement.py`; how is in DECISIONS, 17 October.
- **The backup** (`decision_log_backups/`) holds the records written before 02:00 on 22 December. A
  push after about 29 December is stopped until the backup is taken.
- **The Engineering Notes** stop at v1.49, Entry #369, `b2c4856`. A new entry only at a milestone,
  such as Ergo's result. **HISTORY** stops at the entry that `92edbba` added.
- **The model roster and ledger**, which says which labs are spent, is in the Random Files folder:
  `Docs/Phase7_Model_Roster_and_Ledger_2026-12-24.md`.
- **`92edbba`'s landing** was checked on 25 December, off his disk and on GitHub, and holds.

## What the records show (found 24 December, checked again 25 December)

From the ten pairs' records in `decision_log_backups/`, to 22:05 on 21 December.

- **Since the merge: 711 records, 8 with a side, all SHORT, none LONG.** The daily trend was BEARISH
  in all 711, so gate 6 refused every LONG. A SHORT opens nothing on spot, so these 8 do not count
  toward the 100 closed trades. The reading of 11 November projected 311 entries a year against the
  100 needed. It rested on 8 SHORTs and said nothing about LONGs: Claude's error.
- **161 of 393 scheduled runs happened** (41%), from 14:05 on 17 October.
- **`code_hash` changed 24 times after the BLESS commit of 22 November**, and each change restarts
  the count. Five of the 24 touched nothing that decides: `008f27b`, `31e650b`, `9ae39a1`,
  `3cbcd36`, `dbc239d`.
- **The structure gate works against the pullback entry.** Of the 1,610 scheduled records since
  17 October, 1,420 have a side by today's rule (1,311 SHORT). The structure regime agrees with the
  side on 282 of the 623 with entry quality 50 or more, and on 701 of the 797 under 50. ADX is at 20
  or more on 412 and 723 of them. Since the merge, quality 50 or more with the trigger and its volume
  came 62 times; the structure gate refused 42 of them, 20 as the only signal blocker. Kept on
  25 October at Claude's suggestion. This does not say whether those trades would have won.
- **EMA_20, EMA_50, RSI, ATR and ADX are computed right:** plain Python that shares no code with the
  engine or `pandas_ta` gives the same values on the 13 recorded runs in `tests/fixtures/`, the pair
  and Bitcoin, to one part in 10¹¹.
- **pytest with two workers** (`pytest-xdist`): the same 1258 in 3 min 11 s (Linux sandbox).

## Next — Claude's, in this order

1. **Count the separate trades** that today's code would have opened on Viktor's archived runs, LONG
   and SHORT apart. No engine change.
2. **One landing script** that stops at the first difference; pytest in parallel; `run_tests.py` out
   of Viktor's list; GitHub running the suite on every push. With it, the handover check stops asking
   whether the Engineering Notes are current.
3. **Before 10 January: the list of what can be deleted**, each with its reason and what refers to it,
   for one yes from Viktor. HISTORY first, with its check and tests; then among others
   `origin/redesign`, `build_findings_bundle.py` and old audit packages. The packages built for rounds 7
   and 8 are only on his disk. Never deleted: the ratified Constitution, the audit reports, the live
   decision logs and their backups. Git history is never rewritten.
4. **The version for the tester, 10 January**, labelled not yet re-audited.
5. **Before Amazon's send** (rev 10 is not sendable): the endpoint read again, rev 10's marks filled,
   rev 10, the Part 7 document and the four held-back defects (H3, H6, H7, H8) checked at the build
   commit, and the package counted again; it had about 6,200 tokens to grow by. If that is too few,
   what goes next is in DECISIONS, "Decision, 24 December 2026 — round 9's send …". Then the probe.
6. **After Amazon's report:** its score against the "Found means" sentences by GPT-6 Astra, which
   model exactly brought to Viktor first; the ledger's entry; one entry in the Engineering Notes; and
   DECISIONS compressed to the rulings in force, not before, since rev 10's check reads its titles.

Until Amazon's audit, a commit that changes engine code, tests or tooling adds its row to
`docs/audit_change_list.md`.

## Viktor's

**To rule, one at a time, with Claude's suggestion, which is yes to each:**

1. After Ergo the backtest comes first, on all ten pairs and on years with rising markets, and that
   change is made before any result exists.
2. The backtest compares three versions, named before any result and compared on the older data only:
   as it is; without the structure gate; without the structure gate, RSI and HVN. The verdict data is
   used once, by one version.
3. The paper year's count continues across a commit when a replay gives the same decisions.
4. An always-on machine before the paper year starts. Whether MEXC answers from a server is tested
   first; renting one is a paid step.

**Open, not decided:**

- What the tester tests, when the tester is back. Claude's suggestion: Ergo's audit goes after the
  tester has finished.
- Whether rev 10's changed text goes back to an outside reviewer. Claude's view: yes, priced first.
- Entry 81 (AGGRESSIVE cannot be reached, since only HIGH volatility trades) and entry 88 (the stop
  limits of 8% and 15% and the fee of 0.10% cannot change an outcome). With 81, whether the three
  tier labels are kept. Claude's view: leave them until the paper year.
- Whether Tencent's Hy4 takes the scoped round's place if Amazon fails the check twice.
- Entry 76: `bias.detailed` is `bias.raw` under a second name. Before the audit only if he says so.
- When the paper year starts, on which pairs and with what account. With its size: F, the liquidity
  floor of 10,000 USDT, against his slice.
- What joins Goal B's harness from the Freqtrade comparison of 5 October: a warm-up check with
  exactly the live windows, and report figures beside the verdict, never instead of it. Ideas only:
  Freqtrade is GPL-3 and this repository is MIT.
- The ten questions of 1 October, his answers first, and what is left of those of 28 September, which
  Claude can answer (where each number came from; whether the panel, the log and the documents say
  what the code does; paths a healthy run never takes). Both lists are in the old version.

**Only if he wants it:** Item 20's gap in the Constitution (a crash reporter could carry a
credential; the engine holds none). The log line at `models/decision_model.py:898`, which names WAIT
and not that it is untested. The two comments that say "held-back defect"
(`models/decision_model.py:954`, `indicators/trend_readings.py:47`). Pinned and live runs sharing
the chart, `phase7_engine.log` and `logs/LiveSim/`. `StructureAnalysisResult` (entry 66) in H6's or
H7's place. Whether his YH programme permits AI-assisted examensarbete work.

A paid step waits for his yes to that step. Everything DECISIONS marks his to reverse stays so, and
nothing waits on it; the one to read first is that a degraded run no longer caps a score (stage 5,
15 November), since that replaced a sentence of his ruling of 29 August.

## The open list — Claude's

**After Amazon's audit**, as their files are the ones it reads:

- The four held-back defects, H3, H6, H7 and H8, with entry 69 (an f-string with nothing to fill in)
  in H7's function, and entries 73 (`evaluate` reads a missing `degradation` as `[]`) and 85 (no gate
  asks whether the plan's stop and targets are numbers) in the file of H6 and H8.
- Entry 1: the risk gate answers before the NEUTRAL direction does, so such a run says NO-TRADE (RISK
  TOO HIGH) where the ladder would say WAIT. No trade changes.
- Entry 66, `StructureAnalysisResult`, which nothing refers to. Entry 86, a turnover check that passes
  a very small candle with one figure at zero. Entry 87, a fallback that succeeds leaves no trace.
- Entry 10, the range-trading mode. Whether Fable 5.1 builds is asked again there. No ruling says
  whether it or backtesting is the next major build; pages 14 and 22 of the Constitution say
  backtesting, so the next amendment settles it, with an outside look.

**On the paper year's records, LONG included:** entry 17, gate 5's price/RSI disagreement; its
measurement file is on neither of his folders, so its 15 and its 3 of 14 are not cited as measured.
Entry 6, a side that must hold for some candles. Whether a CHOCH against the side is looked at again.
What may be tuned: the ADX floor, the stop's 1.2 and F, and nothing else (30 October).

**When Goal B's harness exists:** entry 3, a limit order at the band, as a variant.

**Not built, not dated:** the paper account in ten slices and its scoring; protections, and
Freqtrade's dry-run as its ledger; thresholds for any timeframe but 4h, which the engine refuses.

**Known limits, not fixed:** the HVN is the middle of a price bin, so entry quality is known to about
2 to 4 points. A sentence would print a value equal to a line with more than two decimals above it;
no line has that many.

**In the documentation pass:** the AI-Attribution Statement and README's counts of models and rounds
have not been read against the record since November and October.

## Closed by this rewrite

Open in the old version, and named here because they are not carried:

- **Done:** wave 1; the redesign (entry 53), its draft and its readings; the CHOCH count; the
  indicator document; the worktree; rounds 7 and 8 with their preparation lists and ledger entries;
  the triage's unruled points (F7 and B4's veto as entries 16 and 17, C1 to C7 as entry 23); the
  positions of 6 and 7 October; the outside review and the second look; the seven fixes and the stop
  that the next audit is asked about, which rev 10 has; a held-back defect that can move a reading,
  looked for twice and not found, the gap recorded; how often the engine trades, degrades and runs
  unattended, which the forward measurement answers.
- **Overtaken:** the lists of "Where things stand" that had stopped at old commits; HISTORY's entry
  for each rewrite; the Notes' regeneration in batches; the moved folders on D:, gone with Windows.
- **Dropped, nothing waits on them:** the reflog rewritten on 27 November, cause not found, no
  object lost; Grok's review of 23 September, never triaged, not an audit, and not in the Random
  Files folder today, and the two test failures it reported and did not explain; README's paragraph
  rewritten at `6469a67`, which stands; the BLESSUSDT screenshot; a command-line wrapper for
  `verify_against_record()`; whether the overlap between indicators is measured again, which the
  backtest's three versions (his 2, above) would answer in part.

## Rules a session needs from the start

- **One piece at a time, done properly.** The lists above are not a queue to clear. A session does not
  ask Viktor what to do next: it starts what comes first and says why in one line. What is his stays
  his (15 September, 1 November). What is technical Claude decides and marks his to reverse (29 October,
  18 December), and the audit is Claude's to run (4 October).
- **On a change that moves `code_hash`, the live run comes before the commit**, and Claude reads its
  record. A run in the first 60 seconds after a 4h close fails by design.
- **Nothing is sent and nothing is paid without his yes to that step.** The four held-back defects stay
  as they are until after the audit, and no comment, test or docstring points at them.
- The delivery, the checks and the landing are the patch-delivery skill's; what governs it is DECISIONS,
  "Working practice".
- After a new clone: `git config core.hooksPath githooks`.
