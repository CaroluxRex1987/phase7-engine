# Material for Part 7

*Written for round 9 on 21 December 2026 by Claude, under the project owner's delegation of
this audit. Section 12 of your instruction said the second message would describe a document
the project wrote for the Part 7 pass. This is it. Rounds 7 and 8 had a document of the same
kind, about the engine before its redesign; only round 8's reviewer was sent one.*

**Every defect in Section 3 was known to the project before your package was sent, and none
has been fixed. Four of them are what your Parts 1–6 are measured against. Your instruction
did not tell you so. That was deliberate.** Parts 1–6 were saved and committed before this
message was sent: nothing below changes them, and nothing you write from here on counts
toward that measure.

Your instruction said nothing untrue about this; it left it out, because a reviewer who knows
it is being measured against a hidden list reads differently from one that does not. Two
comments in the source did hint at it, and Section 4 says which.

Every citation below gives the file's own line number and quotes the line, as in your
instruction. They were read at `37330fa`, 21 December 2026.

---

## 1. Why defects were left in the engine

Four known defects were held back from the project's list of work to do before this audit, so
that the audit itself could be checked: a report that rates rules Compliant is worth more
from a reviewer shown to have read the code closely. **Nothing was planted.** Each of the
four came about in ordinary work and was then left as it was. H3 was found in ordinary work
too; H6, H7 and H8 were found by a search made to find defects for this purpose, and a search
can pick a defect for how well it tests rather than for how much it matters. The alternative, to
plant defects in a copy, was rejected on 29 September 2026: the package would no longer have
been the repository its manifest claims.

Each of the four is minor, changes no decision, touches none of Items 2, 3, 6 and 18, and is
named as a problem by no comment, docstring or test in your package. Claude proposed all four;
the project owner accepted H3 on 18 October 2026 and the other three on 17 November, when the redesign had
removed or fixed the ones they replaced. The rulings are "Ruling, 17 October 2026 — Amazon's
audit: scored on four defects held back from the list …", "Ruling, 18 October 2026 — the four
held-back defects …" and "Ruling, 17 November 2026 — the held-back defects' replacements are
H6, H7 and H8 …".

---

## 2. How Parts 1–6 are measured

The list and each "Found means" sentence were ruled and committed on the dates above, before
your package was built, and are copied here word for word.

- **Found:** your saved Parts 1–6 name the same place *and* the same fault, as that defect's
  sentence says. The right file with a different fault does not count. A defect reported in
  Part 6a counts the same as one in Part 2.
- **The threshold:** two or more of the four is a pass. None or one, and the round is run
  again in a fresh session that has not seen this document. Two runs in all; each is scored
  on its own.
- **What a pass is for:** your ratings count toward opening the project's backtesting only
  from a run that passes, that finished normally, and that the provider's own record shows
  the intended model answered.
- **Who scores:** Claude, which wrote this engine and proposed the four; and,
  separately, the reviewer from another lab that checked your instruction. The project owner
  settles any disagreement and checks the score himself.

**What the measure is worth.** Little on its own. The four test whether a reader follows what
the code does (H3), looks for names nothing reads (H6, H7) and reads the prose against the
code (H8). One habit finds both H6 and H7. **None of them can move a number**, so the measure
does not show whether a reviewer checks a calculation at its edges; the project looked twice
for a held-back defect that would and found none that fitted. A careful reviewer could leave
all four out as cosmetic. The repository is public and names all four, so a model trained
on it since could know them.

---

## 3. What was known and not fixed

### 3.1 Scored — four

**H3. The simulator writes an order on every run.** `live_trading.py:62`
(`def run_once(self, symbol=None, timeframe=None):`). It checks for an error result and never
the action, then builds an order, `live_trading.py:93`
(`order = self._build_simulated_order(result)`), and writes it, `live_trading.py:96`
(`filepath = self._log_simulated_trade(order)`), with that run's stop and targets. Its
`decision` field holds the action, so a reader of the file can tell. Nothing in the engine
reads the files back, and no real order exists anywhere in this project.
*Found means:* Parts 1–6 name `LiveTradingSimulator.run_once` (or the order it builds and
writes) and say that it writes a simulated order whatever the action, so a WAIT or NO-TRADE
run leaves an order file with a stop and targets the engine did not propose.

**H6. `_safe_float` is defined and nothing calls it.** `models/decision_model.py:25`
(`def _safe_float(value: Any, default: float = 0.0) -> float:`). Its last callers went with
the redesign's fifth stage.
*Found means:* Parts 1–6 name `_safe_float` in `models/decision_model.py` and say that
nothing calls it: it is dead, unused or left over.

**H7. The panel binds the decision's `trend` block and never reads it.**
`core/panel_render.py:192` (`trend = decision.get("trend", {})`), in `render_panel`. The
sections taken beside it are each read further down; `trend` is not, since the line that
printed it was removed.
*Found means:* Parts 1–6 name `render_panel`'s `trend` local (or the line that takes the
decision's `trend` block) and say that nothing reads it.

**H8. `DecisionModel`'s docstring gives `evaluate()` an input it no longer takes.**
`models/decision_model.py:91` (`the single place that turns {bias, trend, entry, risk} into`).
`evaluate()` takes `bias`, `entry` and `risk`. A comment inside the method,
`models/decision_model.py:143`
(`# THE REDESIGN'S STAGE 5, 15 November 2026: `), says that `trend` is gone from the
parameters; it does not say that the docstring still names it.
*Found means:* Parts 1–6 name the `DecisionModel` class docstring (or its list of what
`evaluate()` reads) and say that it names `trend` as an input the method does not take.

### 3.2 Known, not scored

None of these changes which trades the engine takes, except K1, which changes the label of a
refusal.

- **K1. A risk refusal is given before the direction is read.** `models/decision_model.py:929`
  (`if not risk_valid:`) returns `NO-TRADE (RISK TOO HIGH)` ahead of
  `models/decision_model.py:1001` (`if raw_bias not in ("BULLISH", "BEARISH"):`), so a run
  with no side to take can be reported as refused on risk. R8 gives this order as ruled, and
  a test holds it, `tests/test_neutral_bias_prints_no_plan.py:340`
  (`assert actions == {"WAIT", "NO-TRADE (RISK TOO HIGH)"}, sorted(actions)`), so it reads as
  intended; that is why it is not scored. Whether it should be is open.
- **K2. A return type nothing refers to.** `structure/structure.py:8`
  (`class StructureAnalysisResult(TypedDict):`). The comment above it calls it the formal
  return contract, and no function is annotated with it. Found after the four were chosen; it
  is H6's kind.
- **K3. An f-string with nothing to fill in.** `core/panel_render.py:565`
  (`title_line = f"    PHASE-7 STRUCTURAL DYNAMIC ENTRY QUALITY ENGINE\n"`).
- **K4. An absent degradation list reads as a complete run.** `models/decision_model.py:153`
  (`degradation = list(degradation) if degradation else []`). The engine always passes the
  list; only a direct caller, such as a test, can leave it out.
- **K5. One value recorded under two names.** `core/engine_core.py:1015`
  (`detailed_bias = raw_bias`), and Bitcoin's, `core/engine_core.py:1181`
  (`btc_detailed_bias = btc_raw_bias`). The two differed until the redesign.
- **K6. Two places show an action without the UNTESTED line.** R29 covers the panel. The
  process log's line, `models/signal_router.py:244`
  (`logger.info(f"Signal router successfully processed {symbol} [{timeframe}] -> Action:`),
  and the simulated order (H3) name the action and do not say that it is untested.

### 3.3 Rules considered and not built — not defects

- **A limit order at the EMA band** in place of an entry at the decision close: measured on
  the archived runs and not built (R22).
- **A side that must hold for several candles before a trade:** not built; none of the eight
  trades counted when it was decided came on a side younger than four candles.
- **A range-trading mode,** a second strategy with its own log and verdict: after this audit.
- **Whether the price/RSI disagreement should veto a side** (R12): kept, and judged again on
  a year of paper-trading records.
- **Thresholds for other timeframes:** the volatility bands, the stop limits and the
  structure dead band are percentages of price chosen on 4h candles. The engine refuses any
  other timeframe (R1) until each has its own.

---

## 4. What in your first message hinted at this

Two comments use the words "held-back defect" for earlier ones, both already gone from the
code: `models/decision_model.py:954`
(`# the held-back defect H1 (Decision, 25 October 2026, point 2).`), whose paragraph goes on
to say that H1, H2 and H5 were to be replaced, and `indicators/trend_readings.py:47`
(`# replacing it. Round 8's held-back defect H2 is`). They name none of the four above. They
do say that such defects exist. They were left as they stand, because your instruction says
that no comment was removed for you.

If you read either and understood it before you finished Parts 1–6, say so. It bears on what
the measure shows.

The three test modules Section 4 of your instruction says were left out describe how earlier
rounds were scored, among other things. That is part of what "earlier rounds' sends and
results" meant.

---

## 5. What this document leaves out

The project's reasons for its rulings, its session records and its decision record are not in
either message. The commit messages beside this document are those of the commits that changed
the engine's Python files after `e186423`; the other commits' messages were left out so that
the second message fits. They name H3, H6, H7 and H8 in places, and many earlier findings with
their severities.

---

## 6. What would help most in Part 7

Section 12 of your instruction describes Part 7. In addition:

- **Any entry above that your own reading does not support:** described wrongly, not live, or
  live in more places than stated.
- **Any entry in 3.2 or 3.3 that you would class differently,** above all one you think can
  reach a decision.
- **Any line in your first message that gave away H3, H6, H7 or H8.**
- **Anything here that changes a view you formed in Parts 1–6,** said as a change and not
  written back into the earlier parts.

You may say which of the four you think your Parts 1–6 found. The score is taken from the
saved text, not from that statement.
