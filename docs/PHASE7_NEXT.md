# Next step — read this first

*27 December 2026, by the commit after `1b0c54f`. This file is the entry point: what is true now,
what is next, what is Viktor's, and what is open. It is rewritten each session and kept to a few
pages. What a rewrite removes is in git and nowhere else (DECISIONS, "Ruling, 24 December 2026 —
less paperwork …").*

*It was 9,242 lines until `c42e78d`. That version is `git show 92edbba:docs/PHASE7_NEXT.md`. A
comment, test or document that cites this file's "Found after 22 September", "THE REDESIGN'S BUILD",
"Work order", "Review findings" or "Sandbox practice" means that version. An entry number below is
that list's.*

*PHASE7_HISTORY.md and 34 other files were deleted on 25 December (DECISIONS, "Ruling, 25 December 2026
— what is no longer needed is deleted …"). Whatever still cites one means `git show 8fd6edd:<path>`.*

## Where things stand, right now

- **The engine** is the redesign, merged on 22 November, with waves 1 to 4 of the list after it. It
  decides on closed 4h candles, spot only, and never places an order. What each part is for:
  `docs/audit_package/phase7_parts_list.md`. The rules and rulings: `docs/PHASE7_DECISIONS.md`. The
  Constitution in force: v1.1, read in `docs/Phase7_Constitution_v1.1_full_text.txt`.
- **It reads OKX's candles since this commit,** and MEXC's no longer (DECISIONS, the two rulings of 26 December 2026
  and "Decision, 27 December 2026 — how OKX's candles are read …"): those of the USDT pairs of ETH, SOL, XRP, DOGE,
  ADA, LINK, SUI, NEAR, UNI and PEPE, and SUIUSDT when no pair is named. **The floor is still read from the USDT candle
  and the fee is still 0.10%;** both change in the next commit, the first item under "Next".
- **BLESS gets an engine of its own** ("Ruling, 26 December 2026 — the engine as it was before the move …"): `1b0c54f`,
  in `/home/msi/phase7_bless`, which goes on reading MEXC and is not changed again. Viktor makes it when this commit has
  landed. Its records lie in its own `logs/`, in no backup, and count toward nothing.
- **`code_hash`** is `3b7e10c1c303285d02ba2d75d48ef9ad9acd08973c2982c85ee049ee0ed421aa`, under
  Python 3.12.10. This commit moves it, by `data/data_fetcher.py`, `core/config.py`, `core/engine_core.py` and
  `test_live.py`; it was `e8a764c0…`.
- **Test suite:** 1298 tests. With `pandas_ta` 1298 passed; without it 1043 passed and 245 skipped;
  `run_tests.py` 1220 passed, 0 failed, 0 errors, 31 not run. This is the one place the not-run
  count is written. One test needs the tag `round7-sent-2026-09-30`, which a full clone has.
- **A delivery lands by `docs/build/land.py`** since `0abd247`: one command, which applies, tests with
  four workers, commits and pushes, and stops at the first difference.
- **GitHub runs the three configurations on every push** since `5521919`
  (`.github/workflows/tests.yml`). Since `9226a79` it also installs the project from nothing by
  `docs/TESTER.md`'s commands, when the page or the requirements change and when a `tester-` tag is
  pushed (`install.yml`). A landing check reads the results.
- **`install` on `f289a4e`** ([the run](https://github.com/CaroluxRex1987/phase7-engine/actions/runs/51976510262))
  is green on its five machines. Windows, Linux and ARM Linux: 1257 passed. On a Mac exactly the tests that
  `docs/TESTER.md` names fail, one with an Intel processor and three with an Apple one; why is on that page.
  The panel and `code_hash` are right on all five. The Apple Mac's two comparisons were read whole for the
  first time: the made-up Bitcoin candles' hash differs, and what is made from it, and nothing that decides.
  **A red `install` is news.** It runs again on this commit, which changes the page.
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
  off. The pairs are those of 26 December once the changed unit is copied to where it runs from, a command that
  comes with this commit; until then the timer runs the old ten, on OKX. Counted by
  `docs/build/count_forward_measurement.py`; how is in DECISIONS, 17 October. The count on MEXC's candles is over: of
  `e8a764c0…`'s, 5 of the 14 runs from 18:05 on 24 December to 22:50 on 26 December happened. It starts from
  zero with this commit, and again with the next one.
- **The backup** (`decision_log_backups/`) holds the records written before 02:00 on 22 December. From
  02:05 on 29 December a push is stopped until the backup is taken; it comes first, and a patch is
  built on top of it.
- **The Engineering Notes** stop at v1.49, Entry #369, `b2c4856`. A new entry only at a milestone,
  such as Ergo's result.
- **The model roster and ledger**, which says which labs are spent, is in the Random Files folder:
  `Docs/Phase7_Model_Roster_and_Ledger_2026-12-25.md`. Viktor's answer of 26 December (below) goes into it
  with the export.
- **The landings of `92edbba` to `1b0c54f`** were checked on 25 and 26 December, off his disk and on GitHub,
  and hold; GitHub's runs of the tests on `5521919` and every commit since passed, the last run #9. The branch
  `redesign` is gone from GitHub, and what that day's ruling deletes from his disk is gone from it.
- **The tester's version is prepared** (DECISIONS, "Decision, 25 December 2026 — the tester's version
  …"): the page `docs/TESTER.md`, and the tag `tester-2027-01-10-not-yet-re-audited`, not made yet.
- **Goal B is written for ten pairs** (DECISIONS, "Ruling, 25 December 2026 — Goal B for ten pairs …"):
  the years, the comparison with buy-and-hold, "clearly better" in numbers and the replay; the pairs, the
  candles and the costs are those of 26 December. Nothing of it is built; building waits for what opens
  backtesting, above.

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
- **Counted 25 December: today's code opens no LONG on any candle it could be asked about.** Replayed
  on the ten pairs' archived candles, 17 October to 24 December: on the 1,670 decisions the scheduled
  runs would have made, 13 SHORT signals, which are 12 separate trades on 8 days; on every candle,
  4,100 decisions, 33 signals, 24 trades on 13 days. One position a pair until its stop or T1 is
  touched; who won was not looked at. ADA, LINK and SUI have 5 of the 24 each, AVAX 4, XRP 2, DOGE,
  SOL and AERO 1, ETH and BNB none. The daily trend was BULLISH on 165 of the 4,100, none after
  5 November; the 4h direction agreed on 38, and the confirmation gate refused 29 of those, the 3%
  floor 9. Limits: October has as few as 136 daily candles where the engine asks for 200, and older
  candles' quote volume is volume times close. Viktor's machine's Linux shell, Python 3.12.10.
- **Same decisions across versions:** today's code gives the logged action on all 100 scheduled
  records since 20 December, made by six versions.
- **On OKX's candles the engine trades about as often, and not on the same candles** (26 December; 17 October
  to 26 December, a fee of 0.40%, every candle). 24 trades on the USDT candles of the new ten, 19 on their USDC
  ones, 23 on MEXC's of the old ten; but of MEXC's 30 signals on the nine pairs both have, 11 come on OKX's
  USDC candle of the same hours and 13 on its USDT one. Two of the USDT signals are LONG, both PEPE's. So these
  records say roughly how often the engine trades, and little about which trades it takes elsewhere.

## Next — Claude's, in this order

1. **The rest of the move to OKX,** before Ergo's audit: the floor of 10,000 read from the decision candle of the USDC
   pair, and the fee, 0.40% a round trip. The first needs a second candle, its place in the record, the archive and the
   pinned sets, and an answer for a run that cannot read it. The second takes the second pinned decision with it, whose
   Target 1 nets 3.1% at 0.10%, and entry 88, since the fee can then change an outcome. It moves
   `code_hash`. It is held to `replay_on_okx_USDT.jsonl` in `okx_measurements_2026-12-26`, in the Random Files folder, at
   0.40%: only a decision whose USDC candle is under the floor may differ. The cloud sandbox cannot reach OKX, and
   Viktor's Python can.
2. **What is left of the tester's version.** The tester gets the version that stands on 10 January, and the rest of
   the move is not hurried for it. **If the tester has a Mac, the three tests are mended before
   10 January:** the first compares real paths; the other two get made-up Bitcoin prices of at most 15
   digits, which re-baselines the Bitcoin part of both snapshots, and is not done for nothing; and the
   page's box and `install.yml`'s list of them go. When Viktor has said what is tested, the page is read
   against it. On 10 January, the four steps in point 4 of the decision named above.
3. **Before Amazon's send.** Prepared on 25 December (DECISIONS, "Decision, 25 December 2026 — round 9's
   package …"): the endpoint read, rev 10 and the Part 7 document checked against the code, entry 89 in
   the second as K13, the four held-back defects (H3, H6, H7, H8) as described, and the package cut, with
   about 38,000 tokens to spare. The move changes files that Ergo reads, so all of that is checked again when
   its second commit is in; rev 10 and the Part 7 document have followed the first, in their citations and in R2
   and R3. **Both probes went on 26 December,** and nothing more has to be built for the send: Ergo's reasoning
   comes back sealed, and Amazon reads it when it is sent back, 37 of its 38 tokens (146 went in with it, 109
   without). `amazon-bedrock/global` is accepted as the one endpoint. Amazon counts 18 tokens more than our own
   check, on one message and on three alike. The records are in
   `docs/audit_reports/round9-probe_ergo-1.0_2026-12-26/`; the second cost 0.000767 USD. Rev 10 is still not
   sendable. What is left, at the send: the endpoint read again; the ledger reconciled, with Viktor's answer of
   26 December and the export that is his below; the brackets off rev 10's marks; at that commit
   `check_audit_instruction.py` with `--package`, the four defects and the count again; then the tag, the build
   and the dry run on Viktor's machine, whose Python needs `tokenizers` 0.23.2 for it (not checked there), and
   his yes.
4. **After Amazon's report:** its score against the "Found means" sentences by GPT-6 Astra, which
   model exactly brought to Viktor first; the ledger's entry; one entry in the Engineering Notes; and
   DECISIONS compressed to the rulings in force, not before, since rev 10's check reads its titles.
   Then the second list of what can be deleted: the ruling of 25 December names what waits for it.
5. **Before the paper year: the always-on machine.** The price was read on 26 December: UpCloud's smallest
   server, 3.00 EUR a month before tax, paid by the hour, with one x86 core, 1 GB of memory and 10 GB of disk. A
   run of the ten pairs took about 250 MB of memory (cloud sandbox, made-up candles), and the project with a
   year of records takes about 1 GB of disk. Its help pages give a new customer seven free days, which is enough
   to see whether the new source answers from there. Cheaper and not taken: netcup, 2.21 EUR, bound for a year;
   GitHub's own schedule, free, which starts late or drops a run when it is busy. **Nothing is ordered; Viktor's
   yes to the price is asked for when the move is built.** Then runs that make up a missed one, marked.

Until Amazon's audit, a commit that changes engine code, tests or tooling adds its row to
`docs/audit_change_list.md`.

## Viktor's

**Ruled 25 December:** the backtest first, on ten pairs, with three versions compared; the paper year's
count and its machine; Goal B's numbers; and what is deleted. DECISIONS, the four rulings of that date.
**Ruled 26 December:** the prices come from OKX, its USDT pairs', with the floor from its USDC pairs; NEAR,
UNI and PEPE take the places of AERO, AVAX and BNB; the engine as it was is kept for BLESS; and SUIUSDT is the
default pair.

**Open, not decided:**

- What the tester tests, and when the tester is back. **What computer the tester has is not known;**
  Viktor is reminded of it on 6 January. Some tests fail on a Mac, and the page does not cover Windows
  on an ARM processor. Claude's suggestion: Ergo's audit goes after the tester has finished.
- For Ergo's send, OpenRouter's export of the account's activity from 14 September on, which only he can
  fetch. The other question is answered: no Amazon model has seen anything of the project since 17 October
  (Viktor, 26 December).
- Whether rev 10's changed text goes back to an outside reviewer. Claude's view: yes, priced first.
- Entry 81 (AGGRESSIVE cannot be reached, since only HIGH volatility trades) and entry 88 (the stop
  limits of 8% and 15% cannot change an outcome; the fee, its third, can at 0.40%). With 81, whether the
  three tier labels are kept. Claude's view: leave them until the paper year.
- Whether Tencent's Hy4 takes the scoped round's place if Amazon fails the check twice.
- Entry 76: `bias.detailed` is `bias.raw` under a second name. Before the audit only if he says so.
- When the paper year starts, on which pairs and with what account. With its size: F, the liquidity
  floor of 10,000, against his slice. A book's own cost too: buying for 1,000 USDC and selling at once lost 0.01%
  (ETH) to 0.22% (PEPE) on one quiet Saturday, on top of the fee.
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
- Entry 89, `main.py` sending its output to a file under Windows's usual encoding prints no panel and
  ends as a success. Simulated, not seen on Windows; `docs/TESTER.md` goes round it, and it is K13 of the
  Part 7 document.
- Entry 10, the range-trading mode, after the backtest (his ruling of 25 December). Whether Fable 5.1
  builds is asked again there.

**On the paper year's records, LONG included:** entry 17, gate 5's price/RSI disagreement; its
measurement file is on neither of his folders, so its 15 and its 3 of 14 are not cited as measured.
Entry 6, a side that must hold for some candles. Whether a CHOCH against the side is looked at again.
What may be tuned: the ADX floor, the stop's 1.2 and F, and nothing else (30 October).

**When Goal B's harness exists:** entry 3, a limit order at the band, as a variant.

**Not built, not dated:** the paper account in ten slices and its scoring; protections, and
Freqtrade's dry-run as its ledger; thresholds for any timeframe but 4h, which the engine refuses.

**Known limits, not fixed:** the HVN is the middle of a price bin, so entry quality is known to about
2 to 4 points. A sentence would print a value equal to a line with more than two decimals above it;
no line has that many. A close that is wrong by less than 1%, inside its candle, passes every check (27 December).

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
  backtest's three versions answer in part.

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
