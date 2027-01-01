# What each part of the engine is for, and what shows that it does it

*Written by Claude, 24 December 2026, for Item 16 of the Constitution, version 1.1. It is a claim by
the party that built the engine: check it. It lists parts, not single functions. R1 to R32 are the
requirements in Section 4a of the instruction.*

## 1. Parts that decide

The whole engine decided twice on the same candles, with the part and without it, and nothing else
changed. The comparison is `tests/test_each_deciding_part_changes_an_outcome.py`, which also holds
these rows to its own. "AVAX 23 Dec 12:00" is a run of the project's scheduled task on AVAXUSDT, by
the opening time of the candle it decided on (UTC, 2026). Each run archived its candles. The archives
used are in the repository, `tests/fixtures/recorded_runs/`, and not in your package. They hold MEXC's
candles, which the engine read until 27 December 2026; it reads OKX's now. "Altered" is that AVAX run
with some of its candles changed, a test, where no recorded run showed the part. These runs have no
candles of a USDC pair, so the liquidity floor is read from their own.

First the engine's action with the part, then without it. Where the two are the same, the stop or
the targets differ. The structure gate and its dead band stood in this table until 28 December 2026,
when that gate was taken out of the engine (R10); its reading is in Section 3.

| Part | What it is for | With it → without it |
|---|---|---|
| Closed candles only | A candle still forming changes after the decision (R2) | AVAX 23 Dec 12:00: CONSERVATIVE SHORT → NO-TRADE (THIN MARKET) |
| Series checks | No decision on missing, repeated, stale or impossible candles (R2, R3) | altered: no decision → CONSERVATIVE SHORT |
| The exchange's mark | No decision on a candle that the exchange has not marked as closed (R2) | altered, the last candle's mark taken off: no decision → CONSERVATIVE SHORT |
| Chain of candles | No decision when a candle opens more than 1% from where the last one closed (R3) | altered: no decision → CONSERVATIVE SHORT |
| 4h only | The engine's numbers have been used on 4h candles only (R1) | altered, daily candles asked for: no decision → a decision |
| Unbacked candle | A wide move on ordinary volume may be a wrong price (R3) | altered: NO-TRADE (DEGRADED INPUT) → SHORT |
| Volume-spike guard | One candle's volume can outweigh the rest of the volume profile (R4) | altered: NO-TRADE (DEGRADED INPUT) → CONSERVATIVE SHORT |
| Degraded run takes no trade | A reading that failed is not a reading that passed (R26) | altered: NO-TRADE (DEGRADED INPUT) → CONSERVATIVE SHORT |
| EMA_50's slope | Direction: the slow average must move the trade's way (R6) | SOL 21 Dec 16:00: WAIT → NO-TRADE (MACRO AGAINST) |
| EMA_20 against EMA_50 | Direction: the fast average must be on that side too (R6) | SOL 21 Dec 16:00: WAIT → NO-TRADE (TARGET TOO CLOSE) |
| Risk check | No trade in EXTREME volatility (R25) | AERO 11 Dec 04:00: NO-TRADE (RISK TOO HIGH) → NO-TRADE (HVN IN THE WAY) |
| Stop under 0.2% | Ordinary movement would hit a stop this near | altered: NO-TRADE (RISK TOO HIGH) → NO-TRADE (TARGET TOO CLOSE) |
| ADX floor | No trade without a trend (R11) | AVAX 16 Dec 08:00: NO-TRADE (SIGNAL UNCONFIRMED) → SHORT |
| Price/RSI disagreement | No trade when momentum points the other way (R12) | DOGE 23 Dec 16:00: NO-TRADE (SIGNAL UNCONFIRMED) → NO-TRADE (MACRO AGAINST) |
| Daily trend | No LONG against the daily trend (R13, R14) | DOGE 24 Dec 04:00: NO-TRADE (MACRO AGAINST) → CONSERVATIVE LONG |
| Liquidity floor | No trade where little is traded in the USDC pair (R15) | altered: NO-TRADE (THIN MARKET) → CONSERVATIVE SHORT |
| Floor under Target 1 | No trade whose first target is not worth its cost (R16) | XRP 21 Dec 20:00: NO-TRADE (TARGET TOO CLOSE) → WAIT |
| Round-trip fee | What Target 1 is worth is what the fees leave of it (R16) | AVAX 23 Dec 16:00: NO-TRADE (TARGET TOO CLOSE) → NO-TRADE (HVN IN THE WAY) |
| HVN in the way | Price may stall where most was traded (R17) | altered: NO-TRADE (HVN IN THE WAY) → CONSERVATIVE SHORT |
| Trigger candle | The trend has resumed, not only paused (R18) | SUI 03 Dec 20:00: WAIT → SHORT |
| Trigger volume | The resumption has volume behind it (R18) | SUI 12 Dec 08:00: WAIT → CONSERVATIVE SHORT |
| Entry quality, distance | Entry near the averages, not after a run (R19) | AVAX 23 Dec 12:00: CONSERVATIVE SHORT → WAIT |
| Entry quality, HVN | Entry near the price most traded (R19) | AVAX 23 Dec 12:00: CONSERVATIVE SHORT → WAIT |
| Tier line at 50 | The least quality a trade needs (R20) | SUI 16 Dec 08:00: WAIT → CONSERVATIVE SHORT |
| Tier line at 70 | Tells a plain trade from a CONSERVATIVE one (R20) | AVAX 23 Dec 12:00: CONSERVATIVE SHORT → SHORT |
| Stop, 1.2 ATR | A stop outside ordinary movement (R23) | AVAX 23 Dec 12:00: CONSERVATIVE SHORT → NO-TRADE (TARGET TOO CLOSE) |
| Stop factor, LOW | The stop follows the volatility (R23) | altered: NO-TRADE (TARGET TOO CLOSE) → NO-TRADE (TARGET TOO CLOSE) |
| Stop factor, HIGH | The same | AVAX 23 Dec 12:00: CONSERVATIVE SHORT → NO-TRADE (TARGET TOO CLOSE) |
| Stop factor, EXTREME | The same; the trade is refused, the levels are recorded | AERO 11 Dec 04:00: NO-TRADE (RISK TOO HIGH) → NO-TRADE (RISK TOO HIGH) |
| Targets 2 and 3 | Where to take profit, at two and three stop distances (R24) | AVAX 23 Dec 12:00: CONSERVATIVE SHORT → CONSERVATIVE SHORT |

**What this does not show.** That a part makes the trades better: no backtest has been run (Item 7).
It shows that a part can change an outcome, not how often. The purposes are the project's reasons;
none has been measured.

## 2. Parts that decide and are not shown to change an outcome

- **The AGGRESSIVE tier (R20).** Only HIGH volatility clears the floor under Target 1, and the tier
  asks for a regime that only LOW and MEDIUM give.
- **The stop limits of 8% (R25) and 15%.** Outside EXTREME volatility, which is refused in any case,
  no stop is over 6.5%.
- **Guards no run gets to:** `RISK NOT ASSESSED`, `PLAN CONTRADICTS ACTION`, inputs that are not
  dictionaries (R8), and the second way of computing EMA, RSI and ATR, for when pandas_ta fails.
  Tests force each: `test_risk_verdict_is_read_not_assumed.py`, `test_direction_source.py`, the file
  above, `test_a_fallback_gives_pandas_tas_number.py`.

The file above goes through the volatilities for the first two. By Item 16's words all of these are
findings. Whether each stays is the project owner's, and open.

## 3. Parts that inform, record or protect

None of these changes the action, the entry, the stop or the targets. The tests are under `tests/`.

| Part | What it is for | Shown by |
|---|---|---|
| Panel | Shows the decision, the plan and what they rest on | `test_panel_prints_only_what_was_computed.py`, `test_each_reading_is_printed_once.py` |
| UNTESTED line | Says that no backtest has tested the prediction (R29) | `test_the_panel_says_an_action_is_untested.py` |
| Reasons and summary | Say which gate gave the action | `test_summary_names_the_action_reason.py` |
| Chart and current price | The same plan, drawn; the price now (R30) | `test_the_current_price_is_shown.py`, `test_a_neutral_chart_draws_no_plan.py` |
| Exit Watch, with the 4h SuperTrend and the LVN | Warnings for a trade already open | `test_golden_path.py`, `test_a_reading_no_gate_uses_refuses_nothing.py`, the file above |
| Structure regime, with its dead band | Says whether the last 5 closes lie above or below the last 15; a gate read it until 28 December 2026 (R10) | `test_a_reading_no_gate_uses_refuses_nothing.py`, `test_round8_f9_claims_match_the_code.py` |
| Swing sequence and level, volume sentiment | Describe the 4h market (R21) | `test_golden_path.py`, `test_swing_structure_is_not_invented.py`, `test_b4_labels_say_what_is_measured.py` |
| Activity, 1 to 10 | Says how much the decision candle traded beside the same hours of the 30 days before (R21) | `test_activity_is_shown_and_read_by_nothing.py` |
| Daily-trend note | Says whether the daily trend agrees | `test_macro_agreement.py` |
| Bitcoin section | Reference beside the asset (R27) | `test_btc_is_reference_only.py`, `test_btc_correlation_alignment.py` |
| Decision log, failure log | Every run leaves a record (R32) | `test_traceability.py`, `test_a_failed_run_is_recorded.py` |
| Archive, `run_hash`, `code_hash` | A decision can be made again and traced (R31) | `test_lineage.py`, `test_code_fingerprint.py` |
| Saved state | What the last run read, for the Exit Watch (R28) | `test_golden_path.py`, `test_engine_state_atomic_write.py` |
| Pinned source | A run on filed candles, without the network | `test_pinned_source.py` |
| Decision contract | Declares the decision's fields; only tests read it | `test_decision_contract.py` |
| Log backup | Copies the live logs into the repository | `test_decision_log_backup.py` |
| Simulated order | Writes a run's decision to a file in an order's form; sends none | `test_execution_surface.py`, `test_the_panel_says_an_action_is_untested.py` |

One function computes every indicator for a series, so the daily candles also get an RSI, an ADX, an
ATR and a SuperTrend, and Bitcoin's an RSI, an ADX and a SuperTrend. Nothing uses those.
