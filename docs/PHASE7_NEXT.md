# Next step — read this first

*27 December 2026, by the commit after `e5fd934`. This file is the entry point: what is true now,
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
- **It reads OKX's candles,** and MEXC's no longer: those of the USDT pairs of ETH, SOL, XRP, DOGE, ADA, LINK, SUI,
  NEAR, UNI and PEPE, and SUIUSDT when no pair is named (`cff6214`). The liquidity floor is read from the coin's USDC
  pair in the same four hours, and the fee is 0.40% a round trip, so a trade needs a Target 1 at least 3.4% away
  (`c59958e`). That is the whole move (DECISIONS, the two rulings of 26 December 2026 and the two decisions of 27 December).
  Not measured: how soon after its end OKX marks a candle as closed. The scheduled runs show it only in summer time; in
  winter they come 65 minutes after a close. It has to be known by 28 March 2027, when they come five minutes after again
  and are refused if OKX needs longer: one run by hand a few minutes after a close, which in winter is at 01, 05, 09, 13,
  17 and 21 o'clock Swedish time.
- **BLESS has an engine of its own** ("Ruling, 26 December 2026 — the engine as it was before the move …"): `1b0c54f`,
  a git worktree in `/home/msi/phase7_bless` since 27 December, which goes on reading MEXC and is not changed again. Its
  records lie in its own `logs/`, in no backup, and count toward nothing. It uses the same Python, so a changed
  requirement reaches it too. Run by hand: `/home/msi/phase7_venv/bin/python /home/msi/phase7_bless/main.py BLESSUSDT`.
- **`code_hash`** is `972d8d9e03b2e35b001b6e9e910ec1fe18c53fe470e74dd812c716cd43566ead`, under
  Python 3.12.10, since `c59958e`.
- **Test suite:** 1309 tests. With `pandas_ta` 1309 passed; without it 1047 passed and 252 skipped;
  `run_tests.py` 1231 passed, 0 failed, 0 errors, 31 not run. This is the one place the not-run
  count is written. One test needs the tag `round7-sent-2026-09-30`, which a full clone has.
- **A delivery lands by `docs/build/land.py`** since `0abd247`: one command, which applies, tests with
  four workers, commits and pushes, and stops at the first difference.
- **GitHub runs the three configurations on every push** since `5521919`
  (`.github/workflows/tests.yml`). Since `9226a79` it also installs the project from nothing by
  `docs/TESTER.md`'s commands, when the page or the requirements change and when a `tester-` tag is
  pushed (`install.yml`). A landing check reads the results.
- **`install` is green on `c59958e`,** run #5, on its five machines: Windows, Linux, ARM Linux and two Macs. On a Mac
  exactly the tests that `docs/TESTER.md` names fail, one with an Intel processor and three with an Apple one; why is on
  that page. **A red `install` is news,** but for one kind: run #4, on `cff6214`, is red because GitHub had no Apple Mac
  free ("The job was not acquired by Runner"), and its other four machines passed. A run that has waited in the queue
  installs `master` as it is when it starts, not the commit it is named for; the `code_hash` among its notices says which.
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
  off. Counted by `docs/build/count_forward_measurement.py`; how is in DECISIONS, 17 October. The count starts from zero
  with `c59958e`. **No scheduled run on OKX's candles has been read yet.** The unit that runs is a copy, made with `cff6214`.
  The first run shows whether it was, by the ten pairs of 26 December, and whether OKX had marked its candles:
  `exchange_marked_closed` true for all four series under `decision.provenance.decision_candles`, and
  `decision.degradation.degraded` false.
- **The backup** (`decision_log_backups/`) holds every record written before 03:17 on 27 December (`e3d118a`). A push is
  stopped until the next backup from seven days after the first run that it lacks, which is not before 22:05 on
  3 January 2027. The backup comes first then, and a patch is built on top of it.
- **The Engineering Notes** stop at v1.49, Entry #369, `b2c4856`. A new entry only at a milestone,
  such as Ergo's result.
- **The model roster and ledger**, which says which labs are spent, is in the Random Files folder:
  `Docs/Phase7_Model_Roster_and_Ledger_2026-12-25.md`. Viktor's answer of 26 December (below) goes into it
  with the export, and two corrections: it does not say that Grok wrote engine code (DECISIONS, "Correction,
  27 December 2026 …"), and it says that Fable has not been used, where twelve commits of 10 to 15 November name
  Fable 5.2, three stages of the redesign among them. No lab moves.
- **The landings of `92edbba` to `e5fd934`** were checked on 25 to 27 December, off his disk and on GitHub,
  and hold; GitHub's runs of the tests on `5521919` and every commit since passed, the last run #13.
- **The tester's version is prepared** (DECISIONS, "Decision, 25 December 2026 — the tester's version
  …"): the page `docs/TESTER.md`, and the tag `tester-2027-01-10-not-yet-re-audited`, not made yet.
- **Goal B is written for ten pairs** (DECISIONS, "Ruling, 25 December 2026 — Goal B for ten pairs …"):
  the years, the comparison with buy-and-hold, "clearly better" in numbers and the replay; the pairs, the
  candles and the costs are those of 26 December. Nothing of it is built; building waits for what opens
  backtesting, above.

## What the records show

- **LONG is too rare** (DECISIONS, "Decision, 27 December 2026 — LONG is too rare …"). Today's engine on OKX's candles, every
  4h close from 14 August to 26 December: 10 LONG trades on 615 rising days of a pair, 1.6 per 100. The paper year needs
  5.5, if half of its days rise. The structure gate asks for the opposite of a pullback, and entry quality, which asks for
  one, is the gate that most often refuses alone. Without structure 28 trades; without structure, the price/RSI gate and the
  HVN, the backtest's third version, 37. Who won was not looked at. At this rate Goal B's verdict would be INCONCLUSIVE.
- **The live records hold no LONG, in a falling market.** Since the merge, to `e3d118a`: 861 records of the scheduled pairs,
  9 with a side, all SHORT, and the daily trend BEARISH in 857. A SHORT opens nothing on spot, so none of them counts toward
  the 100 closed trades. The reading of 11 November projected 311 entries a year; it rested on 8 SHORTs: Claude's error.
- **On OKX's candles the engine trades about as often as on MEXC's, and not on the same candles** (26 December): of MEXC's
  30 signals on nine pairs, 13 come on OKX's USDT candle of the same hours. So these records say roughly how often the engine
  trades, and little about which trades it takes elsewhere.
- **EMA_20, EMA_50, RSI, ATR and ADX are computed right:** plain Python that shares no code with the
  engine or `pandas_ta` gives the same values on the 13 recorded runs in `tests/fixtures/`, the pair
  and Bitcoin, to one part in 10¹¹.

## Next — Claude's, in this order

*What each waits for, 27 December: 1, one command of Viktor's, then his ruling; 2, nothing; 3, 1 first, then his export and
his yes; 4, what the tester has and tests, and 10 January; 5, Amazon's report; 6, his yes to the price.*

1. **The rules, before Ergo's audit is paid for** (his order of 27 December, since LONG is too rare). First the same count on
   2020 to 2023, for today's engine and without the structure gate: what is above rests on one rise. He has said yes to
   those years for this count. He fetches the candles, about five minutes:
   `/home/msi/phase7_venv/bin/python /home/msi/phase7_engine/docs/build/measure_okx_candles.py older /home/msi/Phase_7_Engine_Random_Files/okx_measurements_2026-12-27`.
   Then `measure_replay.py run` with `--from 2019-12-31T20:00 --days 200 --fees 0.40 --longs`, half an hour on two cores in the
   cloud sandbox, and `report`. **The line for it, set before any count:** under 10 LONG trades a pair a year over the four
   years together, or 10 or more in fewer than two of the four, is too rare. Then what to do about the structure gate goes to
   Viktor. Claude's view: it goes, because it contradicts the hypothesis he ruled on 25 October, and not to get more
   trades (his rule of 28 September). A gate that goes moves `code_hash`, the parts list, rev 10's citations and Goal B's
   three versions. Now is the cheapest time: the forward count has not begun and nothing is sent.
2. **The Portfolio Document, before 10 January:** "The documentation pass", at the end of the open list.
3. **Before Amazon's send.** Prepared on 25 December (DECISIONS, "Decision, 25 December 2026 — round 9's
   package …") and checked again on `c59958e`, with the move in: rev 10 and the Part 7 document cite the code as it is
   and have followed the move (R2, R3, R15, R16, K12), entry 89 is in the second as K13, the four held-back defects (H3,
   H6, H7, H8) are as described, and the package fits with about 23,000 tokens to spare; on 25 December it was 38,000.
   **Both probes went on 26 December,** and nothing more has to be built for the send: Ergo's reasoning
   comes back sealed, and Amazon reads it when it is sent back, 37 of its 38 tokens (146 went in with it, 109
   without). `amazon-bedrock/global` is accepted as the one endpoint. Amazon counts 18 tokens more than our own
   check, on one message and on three alike. The records are in
   `docs/audit_reports/round9-probe_ergo-1.0_2026-12-26/`; the second cost 0.000767 USD. Rev 10 is still not
   sendable. What is left, at the send: the endpoint read again; the ledger reconciled, with Viktor's answer of
   26 December and the export that is his below; the brackets off rev 10's marks; at that commit
   `check_audit_instruction.py` with `--package`, the four defects and the count again; then the tag, the build
   and the dry run on Viktor's machine, whose Python needs `tokenizers` 0.23.2 for it (not checked there), and
   his yes.
4. **What is left of the tester's version.** The tester gets the version that stands on 10 January. **If the tester has
   a Mac, the three tests are mended before 10 January:** the first compares real paths; the other two get made-up
   Bitcoin prices of at most 15 digits, which re-baselines the Bitcoin part of both snapshots, and is not done for
   nothing; and the page's box and `install.yml`'s list of them go. When Viktor has said what is tested, the page is read
   against it. On 10 January, the four steps in point 4 of "Decision, 25 December 2026 — the tester's version …".
5. **After Amazon's report:** its score against the "Found means" sentences by GPT-6 Astra, which
   model exactly brought to Viktor first; the ledger's entry; one entry in the Engineering Notes; and
   DECISIONS compressed to the rulings in force, not before, since rev 10's check reads its titles.
   Then the second list of what can be deleted: the ruling of 25 December names what waits for it.
6. **Before the paper year: the always-on machine.** The price was read on 26 December: UpCloud's smallest
   server, 3.00 EUR a month before tax, paid by the hour, with one x86 core, 1 GB of memory and 10 GB of disk. A
   run of the ten pairs took about 250 MB of memory (cloud sandbox, made-up candles), and the project with a
   year of records takes about 1 GB of disk. Its help pages give a new customer seven free days, which is enough
   to see whether the new source answers from there. Cheaper and not taken: netcup, 2.21 EUR, bound for a year;
   GitHub's own schedule, free, which starts late or drops a run when it is busy. **Nothing is ordered. The move is
   built, so Viktor's yes to the price is asked for now.** Then runs that make up a missed one, marked.

Until Amazon's audit, a commit that changes engine code, tests or tooling adds its row to
`docs/audit_change_list.md`.

## Viktor's

**Ruled 25 December:** the backtest first, on ten pairs, with three versions compared; the paper year's
count and its machine; Goal B's numbers; and what is deleted. DECISIONS, the four rulings of that date.
**Ruled 26 December:** the prices come from OKX, its USDT pairs', with the floor from its USDC pairs; NEAR,
UNI and PEPE take the places of AERO, AVAX and BNB; the engine as it was is kept for BLESS; and SUIUSDT is the
default pair.

**Open, not decided:**

- What becomes of the structure gate, once 2020 to 2023 are counted ("Next", 1).
- The server for the paper year, 3.00 EUR a month before tax ("Next", 6): yes or no.
- What the tester tests, and when the tester is back. **What computer the tester has is not known;**
  Viktor is reminded of it on 6 January. Some tests fail on a Mac, and the page does not cover Windows
  on an ARM processor. Claude's suggestion: Ergo's audit goes after the tester has finished.
- For Ergo's send, OpenRouter's export of the account's activity from 14 September on, which only he can
  fetch. The other question is answered: no Amazon model has seen anything of the project since 17 October
  (Viktor, 26 December).
- Whether rev 10's changed text goes back to an outside reviewer. Claude's view: yes, priced first.
- Entry 81 (AGGRESSIVE cannot be reached, since only HIGH volatility trades) and entry 88 (the stop
  limits of 8% and 15% cannot change an outcome; the fee, its third, can since `c59958e`). With 81, whether the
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

**Only if he wants it:** whether his ChatGPT let chats train OpenAI's models on 25 August ("Correction, 27 December
2026 …", point 3). Item 20's gap in the Constitution (a crash reporter could carry a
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
- Entry 10, the range-trading mode, after the backtest (his ruling of 25 December). Whether Fable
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

**The documentation pass.** README and the AI-Attribution Statement are done (`e5fd934`). Left, before 10 January: the
Portfolio Document (`docs/build/build_portfolio_document.py`). It names MEXC, BLESSUSDT and a fee of 0.10%, gives the audit of
30 August one Critical where it had five, and says nothing of Grok's code. Its section 11 never names round 6's auditor,
Meta's Muse Spark 1.3: it leaves out that audit of 13 September, and tells only of the check on 14 September by "the same
auditor", which reads as GPT-6 Astra.

**When `install.yml` next changes:** it is to check out the commit it is named for ("Where things stand").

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
