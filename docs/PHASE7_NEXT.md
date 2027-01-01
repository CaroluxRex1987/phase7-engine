# Next step — read this first

*1 January 2027, by the commit after `77ac007`. This file is the entry point: what is true now,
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

- **The engine** is the redesign, merged on 22 November, with waves 1 to 4 of the list after it, and since `31603fc`
  without the structure gate (DECISIONS, "Ruling, 28 December 2026 — the structure gate is taken out …"). It
  decides on closed 4h candles, spot only, and never places an order. What each part is for:
  `docs/audit_package/phase7_parts_list.md`. The rules and rulings: `docs/PHASE7_DECISIONS.md`. The
  Constitution in force: v1.1, read in `docs/Phase7_Constitution_v1.1_full_text.txt`.
- **It reads OKX's candles,** and MEXC's no longer: those of the USDT pairs of ETH, SOL, XRP, DOGE, ADA, LINK, SUI,
  NEAR, UNI and PEPE, and SUIUSDT when no pair is named (`cff6214`). The liquidity floor is read from the coin's USDC
  pair in the same four hours, and the fee is 0.40% a round trip, so a trade needs a Target 1 at least 3.4% away
  (`c59958e`). That is the whole move (DECISIONS, the two rulings of 26 December 2026 and the two decisions of 27 December).
- **OKX marks a candle as closed soon enough for summer time,** by one night's look. A run takes no trade on a candle that
  has ended and has no mark yet. In winter the scheduled runs come 65 minutes after a close, from 28 March 2027 five minutes
  after it. After the close at 01:00 on 30 December the 4h candle of SUI-USDT had its mark in under two minutes, its daily one
  within two and a half, and the 4h one of UNI-USDC, one of the thin pairs that the floor is read from, within four. Each was
  looked at once, in the cloud browser, at the address that the engine reads, so OKX may be faster. Bitcoin's was not looked at.
- **BLESS has an engine of its own** ("Ruling, 26 December 2026 — the engine as it was before the move …"): `1b0c54f`,
  a git worktree in `/home/msi/phase7_bless` since 27 December, which goes on reading MEXC, keeps the structure gate and is
  not changed again. Its records lie in its own `logs/`, in no backup, and count toward nothing. It uses the same Python, so
  a changed requirement reaches it too. Run by hand: `/home/msi/phase7_venv/bin/python /home/msi/phase7_bless/main.py BLESSUSDT`.
- **The panel shows ACTIVITY** since the commit after `77ac007`: how much the decision candle traded, from 1 to 10, against
  the same hours of the 30 days before (`indicators/activity.py`; DECISIONS, "Ruling, 31 December 2026 — the panel shows how
  much …"). Shown only. It is the last new feature before Ergo's audit; new ones go into Epsilon-7.
- **`code_hash`** is `de375e92a5922a02386914e3f2c31c239bf8012a219693c9fbe888a3716963e2`, under
  Python 3.12.10, since the commit after `77ac007`. Before it, since `3ec9cab`, `019eba75…`.
- **Test suite:** 1333 tests. With `pandas_ta` 1333 passed; without it 1063 passed and 258 skipped;
  `run_tests.py` 1255 passed, 0 failed, 0 errors, 31 not run. This is the one place the not-run
  count is written. One test needs the tag `round7-sent-2026-09-30`, which a full clone has.
- **A delivery lands by `docs/build/land.py`** since `0abd247`: one command, which applies, tests with
  four workers, commits and pushes, and stops at the first difference.
- **GitHub runs the three configurations on every push** since `5521919`
  (`.github/workflows/tests.yml`). It also installs the project from nothing by `docs/TESTER.md`'s commands on five machines,
  Windows, Linux, ARM Linux and two Macs (`install.yml`): when a Python file, a test, a git hook, the page or the requirements
  change (DECISIONS, "Decision, 30 December 2026 …"), and when a `tester-` tag is pushed. A landing check reads the results.
- **A red `install` is news,** unless GitHub had no Apple Mac free ("The job was not acquired by Runner", runs #4 and #7). A
  Mac is green when exactly the tests that `docs/TESTER.md` names fail there.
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
  off. Counted by `docs/build/count_forward_measurement.py`; how is in DECISIONS, 17 October. **The count
  started from zero with `3ec9cab`,** landed at 05:47 on 29 December, and goes on over the new `code_hash`: by the ruling of
  25 December on the paper year's count, since a replay decided the same. The script reads one `code_hash` at a time, so the
  two parts are counted apart and added. The last run on the old one is that of 22:05 on 1 January 2027. The first on the new
  one is written here when it has been read.
- **The scheduled runs are read to 22:05 on 1 January 2027.** The count holds eleven, the first at 18:05 on 29 December, by
  the counting script: ten of ten pairs in each, none degraded, no trade, and each decided the same when its rules are read
  again. Nine of the twenty starts since then were not made. **A session reads on from there with
  `docs/build/read_forward_runs.py`,** in the bridge's shell as it is, from the repository's folder:
  `python3 -B docs/build/read_forward_runs.py logs --after "2027-01-01 22:05"`. It names what is to be looked at, and ends
  with the start that the next reading goes on from, which is written here.
- **Of the 436 runs scheduled** from 14:05 on 17 October to 02:05 on 29 December, 174 happened. The "161 of 393" in the ruling
  of 25 December on the paper year's count are those to 21 December, and not since the merge.
- **The backup** (`decision_log_backups/`) holds every record written before 03:17 on 27 December (`e3d118a`). The first one
  it lacks is from the run of 22:05 on 28 December, so a push is stopped from 22:05 on 4 January 2027 until the next backup.
  The backup comes first then, and a patch is built on top of it.
- **The Engineering Notes** stop at v1.49, Entry #369, `b2c4856`. A new entry only at a milestone,
  such as Ergo's result.
- **The model roster and ledger**, which says which labs are spent, is in the Random Files folder:
  `Docs/Phase7_Model_Roster_and_Ledger_2026-12-25.md`. Viktor's answer of 26 December (below) goes into it
  with the export, and two corrections: it does not say that Grok wrote engine code (DECISIONS, "Correction,
  27 December 2026 …"), and it says that Fable has not been used, where twelve commits of 10 to 15 November name
  Fable 5.2, three stages of the redesign among them. No lab moves.
- **The landings of `92edbba` to `77ac007`** were checked on 25 December to 1 January, off his disk and on GitHub, and hold.
  GitHub's tests passed on `5521919` and every commit since, the last run #22. `install` on `77ac007`: #7 was red only because
  GitHub had no Apple Mac free; #8 and #9 are green on all five machines, so the test that failed on ARM is mended.
- **The documentation pass is done.** README and the AI-Attribution Statement were read against the code and the record at
  `e3d118a`, and the Portfolio Document at `31603fc`: written anew, twelve pages where it had fifteen.
- **The questions of 28 September are answered** (DECISIONS, the two decisions of 29 December 2026): where each number came
  from, whether the panel and the log say what the code decides, what the paths do that a healthy run never takes, and whether
  the tests would catch a change that is wrong but consistent. What that found is fixed. Any record with an archive can be
  decided again by the code of its `code_hash`; the 1,889 there were on 29 December came out the same. **A rule that changes is
  changed in `tests/second_reading.py` too,** from its ruling and not from the code.
- **The tester's version is prepared** (DECISIONS, "Decision, 25 December 2026 — the tester's version
  …"): the page `docs/TESTER.md`, and the tag `tester-2027-01-10-not-yet-re-audited`, not made yet.
- **Goal B is written for ten pairs** (DECISIONS, "Ruling, 25 December 2026 — Goal B for ten pairs …"):
  the years, the comparison with buy-and-hold, "clearly better" in numbers and the replay; the pairs, the
  candles and the costs are those of 26 December. The three versions compared are the engine as it is, the engine with the
  structure gate, and one without the price/RSI gate and all of the HVN (28 December). Nothing of it is built; building
  waits for what opens backtesting, above.

## What the records show

- **LONG was too rare, and is still rarer than the paper year needs on ten pairs** (DECISIONS, "Decision, 27 December 2026 —
  LONG is too rare …" and the ruling of 28 December). LONG trades on OKX's candles, every 4h close; who won was not looked at:

  | | needed | with the structure gate | today's engine | the backtest's third version |
  |---|---|---|---|---|
  | 2020 to 2023, a pair a year | 10 | 3.3 | 7.7 | 10.6 |
  | 14 August to 26 December 2026, on 100 rising days of a pair | 5.5 | 1.6 | 4.6 | 6.0 |

  The 5.5 holds if half of a year's days rise. At 7.7 a pair, ten pairs give 77 a year and 13 give 100.
- **The live records hold no LONG, in a falling market.** Since the merge, to `e3d118a`: 861 records of the scheduled pairs,
  9 with a side, all SHORT, and the daily trend BEARISH in 857. A SHORT opens nothing on spot, so none of them counts toward
  the 100 closed trades. The reading of 11 November projected 311 entries a year; it rested on 8 SHORTs: Claude's error.
- **On OKX's candles the engine traded about as often as on MEXC's, and not on the same candles** (26 December): of MEXC's
  30 signals on nine pairs, 13 come on OKX's USDT candle of the same hours. So these records say little about which trades it
  takes elsewhere.
- **Without the structure gate it says LONG or SHORT over three times as often:** 164 times where it said it 50, from
  14 August to 26 December, 131 of them SHORT. The two points above are of the engine with the gate.
- **The rows that the next change to a rule is compared with** are in the Random Files folder,
  `okx_measurements_2026-12-27`: every decision of 14 August to 26 December by today's engine, and a part of 2020 to 2023. Its
  `results_2026-12-29.md` says how they were made.
- **EMA_20, EMA_50, RSI, ATR and ADX are computed right:** plain Python that shares no code with the
  engine or `pandas_ta` gives the same values on the 13 recorded runs in `tests/fixtures/`, the pair
  and Bitcoin, to one part in 10¹¹.

## Next — Claude's, in this order

*The order is Viktor's (DECISIONS, "Ruling, 29 December 2026 — the order of what comes next …"). What each waits for,
1 January: 1, 10 January; 2, that the tester has finished, then his export and his yes; 3, Amazon's report; 4, what opens
backtesting; 5, the paper year's date and his yes to the price. Until 10 January Claude can read `install`'s run on the
commit after `77ac007`, and the scheduled runs.*

1. **The tester's version,** a tag that is made on 10 January on the newest commit on GitHub, when that commit's tests and
   install runs are finished and show nothing beyond what `docs/TESTER.md` names. It is never moved: a serious fault found
   later gets a new tag with a new name. Everything the tester is to have is pushed before it. **Before the tag:** the backup,
   if none has been made since 4 January, since the hook stops the push of a tag too; a check that the install page
   downloads the tag and not master; and the four steps in point 4 of "Decision, 25 December 2026 — the tester's version …".
   **When the tester has answered,** the page gets what the tester needs from his instruction, and its link to this file goes
   to the end. With a Mac, the three tests are mended before 10 January: the first compares real paths; the other two
   get made-up Bitcoin prices of at most 15 digits, which re-baselines the Bitcoin part of both snapshots; and the page's box
   and `install.yml`'s list of them go. Findings are filed against the tag, and never by the tester's name. No more faults are
   planted: the four held-back ones serve.
2. **Before Amazon's send,** which waits until the tester has finished. Prepared on 25 December (DECISIONS, "Decision,
   25 December 2026 — round 9's package …") and checked again at `31603fc` and at each commit from `3ec9cab` to `1c54294`:
   rev 10 and the Part 7 document cite the code as it is and have followed the move to OKX (R2, R3, R15, R16, K12), the
   structure gate (R8, R10, R26) and the four named numbers (R12, R23), entry 89 is in the second as K13, the four held-back
   defects (H3, H6, H7, H8) are as described, and the package fits with about 16,600 tokens to spare, counted by `1c54294`
   (DECISIONS, "Decision, 29 December 2026 — round 9's package …"), and about 10,400 by the commit after `77ac007`. On 25 December it
   was 38,000. A commit that changes the engine or adds a test takes up to 6,000, so the count is made again with each. The
   next cut, about 12,000, is named there.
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
3. **After Amazon's report:** its score against the "Found means" sentences by GPT-6 Astra, which
   model exactly brought to Viktor first; the ledger's entry; one entry in the Engineering Notes; and
   DECISIONS compressed to the rulings in force, not before, since rev 10's check reads its titles.
   Then the second list of what can be deleted: the ruling of 25 December names what waits for it. Then the
   fixes: of what the audit found, each confirmed by the same auditor, and of the list below, "After Amazon's audit".
4. **The backtest:** Goal B, written for ten pairs ("Where things stand"). What Viktor rules before it runs is below.
5. **Before the paper year: the always-on machine.** The price was read on 26 December: UpCloud's smallest
   server, 3.00 EUR a month before tax, paid by the hour, with one x86 core, 1 GB of memory and 10 GB of disk. A
   run of the ten pairs took about 250 MB of memory (cloud sandbox, made-up candles), and the project with a
   year of records takes about 1 GB of disk. Its help pages give a new customer seven free days, which is enough
   to see whether the new source answers from there. Cheaper and not taken: netcup, 2.21 EUR, bound for a year;
   GitHub's own schedule, free, which starts late or drops a run when it is busy. **Nothing is ordered.** Viktor's yes to
   the price is asked for when the paper year gets a date. Then runs that make up a missed one, marked.

Until Amazon's audit, a commit that changes engine code, tests or tooling adds its row to
`docs/audit_change_list.md`.

## Viktor's

**Ruled 25 December:** the backtest first, on ten pairs, with three versions compared; the paper year's
count and its machine; Goal B's numbers; and what is deleted. DECISIONS, the four rulings of that date.
**Ruled 26 December:** the prices come from OKX, its USDT pairs', with the floor from its USDC pairs; NEAR,
UNI and PEPE take the places of AERO, AVAX and BNB; the engine as it was is kept for BLESS; and SUIUSDT is the
default pair.
**Ruled 28 December:** the structure gate goes, before Ergo's audit; the price/RSI gate and the HVN stay; the engine with
the gate stays in the backtest as one of the three versions.
**Ruled 29 December:** the order of what comes next: the tester, Ergo's audit, the fixes, the backtest.
**Ruled 31 December:** the ACTIVITY line; and Phase-7 stays 4h and is finished as it is, while a copy made after the fixes,
before the backtest is built, becomes Epsilon-7, for 30 minutes, 1 hour and 4 hours. DECISIONS, the two rulings of that date.

**Open, not decided:**

- **Before 10 January:** the tester's answers, which Viktor brings, among them what computer it is: the page does not cover
  Windows on an ARM processor. Without them by 9 January Viktor is asked whether the tag waits.
- **For Epsilon-7:** whether its panel shows all three timeframes together, with 4 hours at the top. Claude's suggestion.
- **If the tester finds a fault in the engine:** whether it is mended before Ergo's send, or after it with the other fixes.
  Asked when there is one. Claude's view: before it, if the fault can change a decision and is none of the four held back.
- **Just before Ergo's send,** and not now, so that it covers everything up to it: OpenRouter's export of the account's
  activity from 14 September on, which only he can fetch. It goes in the Random Files folder, `Docs/04_Data`. By OpenRouter's
  documentation its Activity page gives totals now, by model, where the export of 29 September had a row for each request.
  Totals by model are enough. Not seen on his account. The other question is answered: no Amazon model has seen anything of
  the project since 17 October (Viktor, 26 December).
- **Before the backtest runs:** how many times it may say no before the idea itself, a pullback in a trend, is dropped, and
  which of Goal B's four verdicts is a no. And whether its report shows the trades with a sharp fall of Bitcoin in them apart
  from the rest, beside the verdict and not in it; if so, how big and how fast a fall that is.
- **When the paper year gets a date,** which is his too:
  - How many pairs it starts with. At 7.7 LONG trades a pair a year 13 give 100, and ten give 77, so ten need about 16 months
    for 100. The three more would come from ZEC, HYPE, PUMP, TAO, ENA, LIT, ONDO, CT and ZRO, whose USDC pairs were liquid
    enough for the floor on 26 December (`okx_measurements_2026-12-26/results_2026-12-26.md`, in the Random Files folder).
    None of them has OKX candles for all of January 2024 to May 2026, so the backtest does not test them. The floor is
    measured again then.
  - The server, 3.00 EUR a month before tax ("Next", 5): yes or no.
  - Whether the candles of its runs are kept the whole year and not 90 days (his ruling of 2 September). About 0.7 GB for ten
    pairs. Claude's view: yes, since every trade can then be decided again without asking the exchange. It is one number in
    `core/lineage.py`, changed before the year starts.
  - With what account. With its size: F, the liquidity floor of 10,000, against his slice. A book's own cost too: buying for
    1,000 USDC and selling at once lost 0.01% (ETH) to 0.22% (PEPE) on one quiet Saturday, on top of the fee.
- Whether rev 10's changed text goes back to an outside reviewer. Claude's view: yes, priced first.
- Entry 81 (AGGRESSIVE cannot be reached, since only HIGH volatility trades) and entry 88 (the stop
  limits of 8% and 15% cannot change an outcome; the fee, its third, can since `c59958e`). With 81, whether the
  three tier labels are kept. Claude's view: leave them until the paper year.
- Whether Tencent's Hy4 takes the scoped round's place if Amazon fails the check twice.
- Entry 76: `bias.detailed` is `bias.raw` under a second name. Before the audit only if he says so.
- What joins Goal B's harness from the Freqtrade comparison of 5 October: a warm-up check with
  exactly the live windows, and report figures beside the verdict, never instead of it. Ideas only:
  Freqtrade is GPL-3 and this repository is MIT.
- The ten questions of 1 October, his answers first. The list is in the old version.

**Only if he wants it:** whether his ChatGPT let chats train OpenAI's models on 25 August ("Correction, 27 December
2026 …", point 3). Item 20's gap in the Constitution (a crash reporter could carry a
credential; the engine holds none). The log line at `models/decision_model.py:899`, which names WAIT
and not that it is untested. The two comments that say "held-back defect"
(`models/decision_model.py:955`, `indicators/trend_readings.py:47`). Pinned and live runs sharing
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
