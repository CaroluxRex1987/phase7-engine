I am ChatGPT, an OpenAI GPT-family model; the exact model version is not exposed to me.

I did not recognize these files from prior exposure. This review is based on the supplied text.

**Summary:** Most of the implementation descriptions hold. The important corrections concern forming-candle validation, the difference between the rulings and the implemented turnover check, the claimed daily-frame length, the incomplete ACTIVITY specification, silent recovery in volume sentiment, and guarantees about recording failures. All four scored defects remain. Their descriptions are substantially accurate, and none feeds back into the engine’s calculated decision.

I give evidence and concise explanations below, not private internal reasoning. I give no Constitution verdict.

# Part 1 — The requirements

“Cannot tell” distinguishes an unavailable source of authority from an implementation I could not understand. In particular, the approved redesign draft is not supplied merely because the entry approving it is supplied.

| Requirement | Result |
|---|---|
| **R1** | **Does not hold — Must change.** The timeframe guard holds, before state access or fetching; the additional promise that its refusal *is recorded* does not hold when `write_failure()` fails. See Part 2.1. |
| **R2** | **Does not hold — Must change.** Closed-candle selection, finality, exchange marks and provenance hold, but forming-candle high, low and volume fields are parsed before removal and can fail the fetch. “Only its open and latest are read” is too strong. See Part 2.2. |
| **R3** | **Does not hold — Must change.** A NaN forming open passes `_broken_chain`; the turnover description also leaves out the ruling’s explicit prohibition on one-sided zero volume/turnover, which the implementation does not enforce. The unbacked-range test and its zero-median qualification hold. See Part 2.3–4. |
| **R4** | **Holds.** Compared `add_technical_indicators()`’s last-twenty median/spike calculation with the 31 August ruling and 19 December decision, and followed daily/BTC failures through `Phase7Engine.run()`. |
| **R5** | **Holds.** Compared every named indicator’s cleaning path and the separate slope calculation with the 27 September ruling and entry 84 of 23 December. Add the latter citation; see Part 2.5. |
| **R6** | **Holds.** `direction_from_emas()` implements the three comparisons; `Phase7Engine.run()` records an unread direction and carries NEUTRAL. This agrees with the 7 November direction ruling. |
| **R7** | **Holds.** Compared risk-before-direction handling, `plan_side()`, panel withholding and the chart’s `risk_data=None` path with the 27 September and 23 December entries. The LONG stand-in is accurately marked as an implementation choice. |
| **R8** | **Does not hold as an account of both code and rulings — Must change.** Its implementation description is accurate, but the cited 20 December decision explicitly claims a finite-target check at gate 1 that does not exist. The approval entry also incorporates an unavailable draft. See Part 2.6. |
| **R9** | **Holds.** Compared `generate_entry_signals()`, both blocker lists and `_apply_signal_gate()`’s preservation of a risk refusal. Its decision entry was intentionally omitted; this is an implementation confirmation. |
| **R10** | **Does not hold — Should change.** Removal from deciding consumers holds, as do recording, display and simultaneous confirmation. The regime description omits its ±0.15% dead band. See Part 2.7. |
| **R11** | **Holds.** `_measured_adx()` and `_confirmation_blockers()` refuse invalid ADX and values below 20; the 5 October ruling supports this. The separate tunability entry was not supplied. |
| **R12** | **Holds.** Compared the current close/RSI with the values four intervals earlier, then the opposing/unknown-direction veto, against the 18 December ruling. |
| **R13** | **Holds.** `_signal_refusals()` applies the bearish-daily veto only to LONG, matching point 3 of 25 October. R14 separately describes failure-induced degradation of either side. |
| **R14** | **Does not hold — Must change.** The daily comparison and failure routing hold, but requesting 201 does not ensure 200 closed rows: a reply without a forming candle leaves 201. This differs from the 19 December decision’s stated 200. See Part 2.8. |
| **R15** | **Does not hold as a complete statement of its cited decision — Should change.** Pair selection, timestamp matching, the 10,000-USDC floor and missing-turnover refusal hold. The 27 December decision additionally specifies the thirty-closed-candle series and its checking/recording; the requirement omits that, and the implementation requests 31 without enforcing a thirty-row closed result. See Part 2.9. |
| **R16** | **Holds.** Compared `t1_net_percent()`, the 0.40 fee, `_apply_target_floor_gate()` and the stop/volatility formulas with the 18, 20 and 26 December entries. Only HIGH can authorize a trade under the supplied settings. |
| **R17** | **Holds.** `hvn_before_t1()` implements the stated strict-close/inclusive-target inequalities, and `_apply_hvn_gate()` refuses True. Its decision entry was intentionally omitted. |
| **R18** | **Cannot tell fully — Should change the review evidence, not necessarily A.** The implementation matches every stated detail. The trigger ruling and volume ruling support their respective portions, but the final approved draft’s §5 is unavailable for the requested exact authority check. |
| **R19** | **Cannot tell fully — Should change the review evidence, not necessarily A.** The code implements the stated D+H formula, absence handling and WAIT. The supplied decisions approve or describe the two components and removal of multipliers, but do not reproduce the incorporated §3.1 formula. |
| **R20** | **Holds.** Compared `_apply_quality_gate()` and the inclusive band calculation with the 7 and 11 November rulings and the 31 August risk-label ruling. Its current unreachability explanation also holds. |
| **R21** | **Does not hold as a complete requirement — Must change.** Swing-sequence independence holds. ACTIVITY’s description omits the ruled ranking formula, tie treatment, all-thirty-history condition and number-to-word mapping. See Part 2.10. |
| **R22** | **Holds.** Traced the decision close into entry, stop, targets, R:R and simulated-order entry. No band-entry order is constructed. Both cited decisions were intentionally omitted. |
| **R23** | **Holds.** Compared stop inputs, factors, required volatility argument and strict volatility boundaries with the supplied stop rulings. The supplied entries do not independently prescribe the three volatility cutoffs; “Not ruled” is justified. |
| **R24** | **Holds.** `calculate_stop_targets()` uses the actual stop distance at multiples 1, 2 and 3. Its cited decision was intentionally omitted. |
| **R25** | **Holds.** `classify_risk_regime()` reads only volatility and stop distance, with the stated precedence. The 3 December ruling acknowledges the UNKNOWN label but does not separately rule a change to that classifier’s mapping. |
| **R26** | **Does not hold — Must change.** Most failure routing matches the supplied entries, but `_volume_sentiment_simple()` silently substitutes unweighted means when a weighted mean fails. That failure is neither recorded nor reported as unread. See Part 2.11. |
| **R27** | **Does not hold — Should change.** Reference-only behavior and missing-reading reporting hold. BTCUSDT does not get a separately calculated BTC context, but its panel still prints a BTC-context “unavailable” section. See Part 2.12. |
| **R28** | **Does not hold without a persistence qualification — Should change.** The state-transition policy holds, including the wording after skipped measurements, but failed state writes are swallowed; the next run is not guaranteed to receive the last measured direction. See Part 2.13. |
| **R29** | **Does not hold as a complete statement of the cited labeling obligation — Must change.** All four named output paths use the same text. The 20 December ruling’s obligation is broader than those paths; the direct-call warning documented as K6 remains outside them. See Part 2.14. |
| **R30** | **Does not hold for every unavailable live price — Must change.** Normal placement, highlighting and charting hold. A forming close parsed as NaN or infinity gives no usable displayed price, but the panel wrongly says no forming candle was sent. See Part 2.15. |
| **R31** | **Holds.** Compared input hashing, archive writing, nonfatal archive/log failure, panel acknowledgment and mtime-based source-separated pruning. The original pre-record 2 September ruling itself was not supplied. |
| **R32** | **Does not hold — Must change.** Every returned router error is routed to a failure-log attempt, including failed assembly, but recording can fail without preventing the error return. Its summary also omits the record contents specified by its cited entries. See Part 2.1. |

# Part 2 — Rev 10

## Sentences to change

### 1. R1 and R32: a recording attempt is not a recording guarantee

**Must change.**

> “The refusal itself is recorded in the failure log (R32)…”

> “Every error the router returns, whether a refusal, a failed fetch or a decision that could not be assembled, is recorded in a failure log of its own, beside the decision log and never in it; and every record names the pair its run was for.”

**What is wrong**

The routing guarantee is real. The persistence guarantee is not. The code explicitly permits failure-log writes to fail.

The cited 2 December ruling also specifies the record’s contents and live/pinned placement. The 22 December decision adds provenance and lineage to an error returned by the internal assembly handler. Those are material parts of the recording requirement, not merely reasons for it.

**Evidence**

- `models/signal_router.py`, `SignalRouter._failed()`:

  ```python
  written = decision_log.write_failure(
  ```

  followed by:

  ```python
  if not written:
      logger.warning("the record of this failed run could not be written")
  return error_obj
  ```

- `core/decision_log.py`, `write_failure()`:

  ```python
  except Exception as exc:
      logger.warning(f"failure log not written: {type(exc).__name__}: {exc}")
      return None
  ```

- The 2 December ruling, point 2, specifies UTC time, engine version, code hash, requested pair/timeframe, live status and the full error.
- The 22 December decision explicitly adds `provenance` and `lineage` for the internal failed-assembly result.

**Proposed wording**

For R1:

> The router sends the refusal to the failure-log writer (R32); failure to write that record does not prevent the refusal from being returned.

For R32:

> Every error returned by the router is sent to a failure-log write attempt, never to the decision log. The record names the requested pair and timeframe, its UTC recording time, engine version, code hash, live/pinned status and the full error. An error returned by the internal decision-assembly handler also retains its provenance and lineage. Live and pinned failures are filed separately. A failed write is warned of and does not prevent the error from being returned; a failure record is therefore not guaranteed.

This is a documentation correction, not a recommendation to change the chosen nonfatal-write policy.

---

### 2. R2: the forming row is parsed before it is discarded

**Must change.**

> “On a live run the candle still forming is taken out before validation and before any indicator is computed; of its prices only its open (R3) and its latest (R30) are read, the second to be shown and not to decide.”

**What is wrong**

It is removed before `validate_ohlcv()` and indicator calculation, but not before all response validation and numeric parsing. A nonnumeric forming high or low can fail the fetch even though neither enters an indicator.

**Evidence**

`data/data_fetcher.py`, `DataFetcher.fetch_ohlc()`:

```python
df[numbers] = df[numbers].astype(float)
```

occurs before:

```python
closed, dropped = self._split_forming(df, timeframe, now_ts)
```

Here `numbers` includes all OHLCV columns and `quote_volume`. `_page()` also checks every returned row’s shape, and `fetch_ohlc()` checks every `confirm` value before splitting.

**Proposed wording**

> Every live response row is shape-checked and its numeric fields parsed first, including any forming row. Forming rows are then removed before OHLCV validation and indicator calculation. Their high, low and volume do not enter the analysis, although malformed fields can fail parsing. The earliest dropped row’s open is used by R3’s chain check; the latest dropped row’s close supplies R30’s informational price.

The finality and exchange-mark portions of R2 otherwise match the implementation.

---

### 3. R3: the forming open is not actually required to be finite

**Must change.**

> “On a live fetch, every candle must open within 1% of the close of the one before it, the forming candle’s open included when there is one…”

**What is wrong**

For closed rows, preceding validation supplies finite positive prices. It does not do so for the dropped forming row. A forming open represented by `"NaN"` converts successfully to a float, and the chain comparison does not reject it.

**Evidence**

`data/data_fetcher.py`, `DataFetcher._broken_chain()`:

```python
chain = pd.concat([closed, dropped.iloc[:1]])
```

```python
off = abs(opens[1:] - closes[:-1]) / closes[:-1] * 100.0
apart = off > CHAIN_TOLERANCE_PCT
```

For NaN, the last comparison is False. `validate_ohlcv()` was called on `closed`, not this concatenated frame.

**Proposed wording if the engine is unchanged**

> On live USDT series, the chain check rejects computed open-to-previous-close differences over 1%, including the first forming open when present. Closed prices have already been validated. The forming open has not: the current comparison does not reject a NaN forming open, so it does not enforce the stated requirement for that input.

Preferably fix the implementation and retain the original normative sentence. The present sentence should not certify a check the code does not enforce.

---

### 4. R3: distinguish the implemented tolerance from the ruling’s zero rule

**Must change.**

> “Wherever a series carries a turnover, live or pinned, each candle’s turnover divided by its volume must lie between its low and its high, each of the two figures allowed 0.01 of rounding.”

**What is wrong**

The division description is not sufficient at zero volume. More importantly, the cited decision explicitly says that volume without turnover, or turnover without volume, is refused. The implemented tolerance admits some such candles. B’s K9 acknowledges precisely this.

**Evidence**

`data/validation.py`, `validate_ohlcv()`:

```python
least = prices["low"] * (volume - ROUNDING_STEP) - ROUNDING_STEP
most = prices["high"] * (volume + ROUNDING_STEP) + ROUNDING_STEP
apart = (quote_volume < least) | (quote_volume > most)
```

The 17 December ruling’s implementation reading says:

> “A candle with volume and no turnover, or turnover and no volume, is refused; with neither, it passes.”

There is no separate per-candle zero-pair check in the supplied implementation. Whole-series all-zero checks do not enforce that condition for an individual candle.

**Proposed wording**

> Where turnover is present, the implemented check requires  
> `low × (volume − 0.01) − 0.01 ≤ turnover ≤ high × (volume + 0.01) + 0.01`.  
> The 17 December entry additionally requires refusal when exactly one of volume and turnover is zero. The current implementation does not separately enforce that condition and can admit small one-sided values within the tolerance.

This makes the disagreement visible without rewriting the historical ruling.

---

### 5. R5: cite the decision that actually covers the slope change

**Should change.**

> “All of them pass through `clean_series`; EMA50’s slope is computed from EMA_50 afterwards and does not, and an infinite slope is a missing one there too…”

**What is wrong**

The behavior holds, but its existing citation to the September outlier ruling does not cover the December slope repair. The relevant supplied decision is available.

**Evidence**

`indicators/indicators.py`, `add_technical_indicators()`:

```python
df[slope_name] = ((series - prev_values) / prev_values * 100).replace(
    [np.inf, -np.inf], np.nan)
```

The 23 December entry, **Entry 84**, explicitly rules the missing-value treatment and removal of the following forward fill.

**Proposed wording**

Keep the behavior sentence and add:

> For EMA50’s slope: “Ruling, 23 December 2026 — entry 83 …”, its Entry 84.

---

### 6. R8: the requirement correctly describes code that contradicts its cited decision

**Must change the account of authority; do not change the accurate code description into the decision’s false description.**

> “The check of the inputs’ form asks only that each block handed to the decision model is a dictionary; it reads no value in one.”

**What is wrong**

This sentence is correct about the implementation. But the requirement is presented as behavior carried from its rulings, and the cited 20 December decision says something materially different about gate 1.

**Evidence**

`models/decision_model.py`, `DecisionModel._determine_final_action()`:

```python
if not all(isinstance(d, dict) for d in [bias, entry, risk]):
```

Its next relevant check is:

```python
risk_verdict = read_risk_verdict(risk)
```

Neither validates the targets.

The 20 December decision, point 3, states:

> “On the engine’s path gate 1 refuses a plan whose targets are not finite before the floor is reached…”

That is not what the code does. The same false statement survives in `_apply_target_floor_gate()`’s docstring.

**Proposed wording**

Retain the current sentence, followed by:

> The 20 December entry’s statement that gate 1 checks target finiteness is not implemented. The risk verdict is checked, and later gates check the particular readings they consume; there is no general finite-target check in this decision-model input gate.

A subsequent correction entry would be cleaner than leaving this disagreement implicit. I did not have the incorporated version-13 draft, so I cannot determine whether the false claim originated there or in the later implementation record.

---

### 7. R10: include the regime’s dead band

**Should change.**

> “No gate, tier or score reads the structure regime, which says whether the mean of the last five closes lies above or below that of the last fifteen.”

**What is wrong**

The non-use claim holds. The description of the reading is incomplete: a positive or negative difference inside the dead band is reported as NEUTRAL STRUCTURE.

**Evidence**

`structure/structure.py`, `StructureEngine._detect_regime()`:

```python
gap_pct = (ma_short - ma_long) / ma_long
threshold = self.REGIME_DEAD_BAND
```

```python
if gap_pct > threshold:
    return "BULLISH TREND"
if gap_pct < -threshold:
    return "BEARISH TREND"
return "NEUTRAL STRUCTURE"
```

The constant is:

```python
REGIME_DEAD_BAND = 0.0015
```

The supplied parts list also explicitly calls this a reading “with its dead band.”

**Proposed wording**

> No gate, tier or score reads the structure regime. It compares the mean of the last five closes with the mean of the last fifteen: BULLISH TREND above +0.15% of the latter, BEARISH TREND below −0.15%, and NEUTRAL STRUCTURE within those bounds.

---

### 8. R14: 201 requested is not invariably 200 closed

**Must change.**

> “The engine asks for 201 daily candles, so it reads 200 closed ones where the pair has them and the ones there are where it has fewer…”

**What is wrong**

The “so” assumes exactly one forming candle is returned. The fetcher explicitly supports no forming candle, and does not trim a resulting 201-row closed frame to 200.

**Evidence**

`core/engine_core.py`, `Phase7Engine.run()`:

```python
macro_limit = 201
df_macro = data_fetcher.get_tf(symbol, macro_tf, limit=macro_limit)
```

`data/data_fetcher.py`, `DataFetcher.fetch_ohlc()`:

```python
closed, dropped = self._split_forming(df, timeframe, now_ts)
```

There is no subsequent 200-row limit.

The 19 December decision is more definite:

> “macro reads 200 closed daily candles”

Its 20 December implementation entry separately permits a shorter pinned file.

**Proposed wording if unchanged**

> The engine requests 201 daily rows and uses all closed rows remaining after forming rows are removed: normally 200, but 201 when no forming row is returned, and fewer when less history is supplied. Pinned input is also limited by the request rather than by a separate 200-closed-row limit. This is not an exact enforcement of the 19 December decision’s stated 200 closed candles.

The EMA_50 minimum and the distinction between deciding and nondeciding daily failures hold.

---

### 9. R15: state the fourth series’ size and recording treatment

**Should change.**

> “That pair is a series of its own…”

> “It is read where its last closed candle is the decision candle and nowhere else…”

**What is wrong**

These statements hold, but omit material details of the cited 27 December decision: the thirty-closed-candle series, its checks, and its independent hash/archive/provenance. They also do not expose the same request-versus-closed-count distinction as R14.

**Evidence**

`core/engine_core.py`, `Phase7Engine.run()`:

```python
floor_limit = 31
df_floor = data_fetcher.get_tf(floor_pair, timeframe, limit=floor_limit)
```

```python
if raw_floor.index[-1] == raw_struct.index[-1]:
    floor_turnover = self._decision_bar_value(raw_floor, "quote_volume")
```

The same function includes:

```python
"floor": lineage.frame_hash(raw_floor),
```

and passes `raw_floor` to `write_archive()`.

The 27 December decision specifies thirty closed candles and says the series is checked, hashed, archived and recorded like the other three.

**Proposed wording**

> The engine requests 31 rows of this separate 4h series, normally leaving thirty closed candles after the forming row is removed; it does not separately enforce a thirty-row closed limit. The usable series is validated, hashed, archived and included in provenance. Its open-to-previous-close chain is exempt from the 1% check. Only its last candle’s turnover is read for the floor, and only when that candle’s opening timestamp equals the asset’s decision candle.

R2, R3 and R31 may be cross-referenced instead of repeating their full rules.

---

### 10. R21: ACTIVITY needs its actual specification

**Must change.**

> “Nor does any read the panel’s ACTIVITY number: the decision candle’s volume, from 1 to 10, against the candles of the same time of day on the 30 days before.”

**What is wrong**

This says what the input and comparison population are, but not how the number is computed. It leaves out conditions and mappings explicitly adopted in the cited entry.

**Evidence**

`indicators/activity.py`, `read_activity()`:

```python
if found < ACTIVITY_DAYS:
    return _no_number(...)
```

```python
above = sum(v < now for v in before)
halves = 2 * above + sum(v == now for v in before)
number = max(1, -(-10 * halves // (2 * ACTIVITY_DAYS)))
```

`activity_word()`:

```python
return "LOW" if number <= 3 else "MEDIUM" if number <= 7 else "HIGH"
```

These implement points 1 and 3–6 of the 31 December ruling.

**Proposed wording**

> No gate, tier or score reads ACTIVITY. It ranks the decision candle’s base-asset volume against the readable volumes at the same UTC opening time on each of the preceding thirty days. All thirty must be available. A lower volume counts as one and an equal volume as one half; ten times that total divided by thirty is rounded upward, with a minimum of one. Values 1–3 print LOW, 4–7 MEDIUM and 8–10 HIGH. An unavailable reading records and displays its problem and neither degrades nor refuses the run.

**A correction needed in the decision record, not a formula change**

The decision’s accompanying statement—

> “So 10 is over at least 28 of the 30.”

—is false when ties occur. Twenty-five lower values and five equal values give:

`ceil(10 × (25 + 5/2) / 30) = 10`

although only twenty-five are strictly lower. The same false implication appears in `indicators/activity.py`’s module docstring. Do not carry it into R21.

---

### 11. R26: volume sentiment has an unrecorded alternative calculation

**Must change.**

> “And a failure among what only informs refuses nothing: … the volume sentiment. Such a failure is recorded…”

**What is wrong**

The outer structure handler records an exception that escapes the sentiment function. But a weighted-mean failure inside that function is caught and replaced by unweighted means, without entering `unread`.

**Evidence**

`structure/structure.py`, `StructureEngine._volume_sentiment_simple()`:

```python
try:
    vw_mean_recent = np.average(c_recent, weights=v_recent)
    vw_mean_prev = np.average(c_prev, weights=v_prev)
except ZeroDivisionError:
    vw_mean_recent = c_recent.mean()
    vw_mean_prev = c_prev.mean()
```

`StructureEngine.analyze()` records a failure only if `_volume_sentiment_simple()` raises out to it:

```python
unread.append(f"volume sentiment detection failed: {exc}")
```

The 23 December ruling says failed volume sentiment is recorded in `lineage.struct_unread`.

**Proposed wording if unchanged**

> Exceptions escaping the four informational structure readings are recorded without degrading the run. Volume sentiment has an additional recovery path: if either five-candle weighted mean raises `ZeroDivisionError`, both are replaced by unweighted means and that substitution is not recorded. The requirement to record a failed reading is therefore not fully implemented for this path.

This is not a claim that the substitution changes authorization. No deciding consumer reads the resulting sentiment.

---

### 12. R27: BTCUSDT still prints an unavailable-context section

**Should change.**

> “A run on BTCUSDT itself has no such section: there Bitcoin is the asset.”

**What is wrong**

There is no separate BTC fetch or calculated context, but the renderer still emits its unavailable-context section.

**Evidence**

`core/engine_core.py`, `Phase7Engine.run()`:

```python
btc_context = {"available": False}
```

```python
if symbol.upper() != "BTCUSDT":
```

`core/panel_render.py`, `render_panel()`’s unavailable branch:

```python
f"BTC Market Context (informational only): unavailable this run -- {asset} analysis above is unaffected.\n\n"
```

**Proposed wording**

> A run on BTCUSDT itself performs no separate Bitcoin-context analysis: Bitcoin is the asset. Its panel nevertheless prints the standard BTC-context “unavailable this run” note.

---

### 13. R28: qualify the persistence guarantee

**Should change.**

> “The next run whose direction is measured is compared with that one, and a change it reports then says ‘since the last measured run’.”

**What is wrong**

The state-update logic implements the ruling. Persistence is best-effort, however. A failed write can leave an older state, including an older unmeasured-run count, for the next run.

**Evidence**

`core/engine_core.py`, `Phase7Engine._save_state()`:

```python
os.replace(tmp_path, path)
```

with failure handled by:

```python
logger.warning(f"Could not persist engine state for next run's Exit Watch comparison: {e}")
```

There is no error returned to the caller. `run()` subsequently completes.

`models/exit_model.py`, `build_exit_watch()` correctly uses:

```python
if unmeasured_runs_in(prior_state) > 0 else "the last run"
```

but can only use the state successfully retained.

**Proposed wording**

> When the saved state can be read and written, the next measured direction is compared with the last measured one, and an intervening unmeasured run changes the wording to “since the last measured run”. A failed state write is warned of but does not stop the run, so this cross-run guarantee depends on persistence succeeding.

---

### 14. R29: distinguish the complete obligation from the four implemented paths

**Must change.**

> “The process log’s line that names the action, the simulated order and the chart of a run with a plan say it in the same words.”

**What is wrong**

The four enumerated paths do carry identical text. But the cited 20 December ruling says **every place an action is shown**, not merely the successful router’s log line, panel, order and chart.

The warning identified in B’s K6 is a concrete additional action-bearing output. It does not occur on an ordinary engine run, but that distinction is absent from R29’s account of the obligation.

**Evidence**

The four implemented uses agree:

- `core/panel_render.py`, `render_panel()`:

  ```python
  f"UNTESTED      : {UNTESTED_TEXT}\n"
  ```

- `models/signal_router.py`, `route_and_execute()`:

  ```python
  f"UNTESTED: {UNTESTED_TEXT}"
  ```

- `live_trading.py`, `_build_simulated_order()`:

  ```python
  "untested": UNTESTED_TEXT,
  ```

- `utils/plotting.py`, `plot_engine_chart()`:

  ```python
  ax.set_xlabel(f"UNTESTED: {UNTESTED_TEXT}", fontsize=12)
  ```

The additional output is in `DecisionModel._determine_final_action()`:

```python
logger.warning("Invalid input types for decision engine, defaulting to WAIT")
```

**Proposed wording**

> The ruled labeling obligation applies wherever an action or trade side is presented, not only to the four normal output paths listed here. Those four use `UNTESTED_TEXT`. A direct call to the decision model with a nondictionary input additionally logs a WAIT warning without that text; the engine’s own assembly does not supply such inputs.

Keep the sentence directing the auditor to grade Item 7 on its own words. I am identifying a difference in scope, not issuing that grade.

---

### 15. R30: unavailable price is not equivalent to absent forming candle

**Must change.**

> “A pinned file and a reply with no forming candle have no such price, and the panel then says which of the two it was.”

**What is wrong**

There is a third code path: a forming candle is present, but its close is nonfinite. Numeric conversion accepts NaN and infinity, closed-frame validation does not inspect that row, and the renderer treats the price as unavailable.

Its message then falsely says the exchange sent no forming candle.

**Evidence**

`data/data_fetcher.py`, `DataFetcher.fetch_ohlc()`:

```python
"live_price": (float(dropped["close"].iloc[-1])
               if len(dropped) else None),
```

`core/panel_render.py`, `render_panel()`:

```python
live_price = safe_float(struct_candle.get("live_price"), float("nan"))
```

and, when that is not finite:

```python
elif struct_candle.get("basis") == "live":
```

selects:

```python
"CURRENT PRICE : not available -- the exchange sent no forming "
"candle this run\n"
```

It does not inspect `forming_candles_dropped`.

**Proposed wording if unchanged**

> The panel and chart show the forming candle’s close when it is finite. Pinned runs say there is no live candle. On a live run without a finite current-price value, the current panel message says that no forming candle was sent; that explanation is inaccurate when a forming candle was present but its close was unreadable.

Again, repairing the message and then stating the intended distinction would be preferable to retaining this caveat indefinitely.

---

### 16. Section 4a: the upper threshold is inclusive

**Should change.**

> “…the close’s place against the band and the risk regime decide `AGGRESSIVE` above the upper one (R20).”

**What is wrong**

“At” the threshold also qualifies for the upper-tier branch. R20 states it correctly.

**Evidence**

`models/decision_model.py`, `_apply_quality_gate()`:

```python
if quality < upper:
    ...
    return f"CONSERVATIVE {side}"
```

Equality proceeds to AGGRESSIVE eligibility. The 11 November tier ruling says “70 and over.”

**Proposed wording**

> …the close’s place against the band and the risk regime decide AGGRESSIVE **at or above** the upper one (R20).

---

### 17. Section 6: Unknown findings and customer-only impact

**Must change.**

> “A Not verifiable verdict gets the same fields when the rule, if it were broken, could matter to a decision…”

**What is wrong**

This condition excludes a possible finding whose impact is on a customer rather than a calculated decision. The supplied finding schema permits Unknown findings and expressly includes customer reach in its severity language. It says each audit finding should record the schema, not only Unknown findings affecting a decision.

This is also in tension with Section 8’s abbreviated instruction for the other Not verifiable findings.

**Evidence**

Constitution, “how a finding gets recorded”:

> “Each audit finding, once made, should record the following fields…”

Its severity row says:

> “…could reach a live decision **or a customer**.”

The 20 December C3/C4 ruling preserves the rubric rather than narrowing it.

**Proposed wording**

> Every formal finding uses the nine fields, including a finding recorded as Not verifiable/Unknown. An Unknown finding can concern a decision or a customer and can have a severity despite its uncertainty. Routine verdict-table entries need not repeat a finding already recorded elsewhere.

Use the same instruction in Part 3’s output specification.

---

### 18. Section 8, release gate: findings from this audit are not the entire unresolved-finding ledger

**Must change.**

> “State whether it is met, on your findings alone.”

**What is wrong**

The actual gate concerns **any unresolved** Tier 1 Critical finding. Its definition of unresolved includes fix and re-audit history. The auditor is deliberately denied the earlier reports and the decision record carrying that ledger.

It can determine whether this report identifies an obstacle. Absence of a newly found obstacle does not establish that every earlier one has been resolved.

**Evidence**

Constitution, “The release gate”:

> “Unresolved means no fix has landed and been re-audited.”

> “Which Tier 1 findings rated Critical remain unresolved is recorded in docs/PHASE7_DECISIONS.md.”

A says that decision record is not in the auditor’s package.

**Proposed wording**

> State whether your findings identify an unresolved Tier 1 Critical obstacle to relying on the engine. If they do not, say that this report identifies no such obstacle; do not certify that earlier findings have been resolved without their fix and re-audit evidence. The project must reconcile that separate history before declaring the gate open.

This preserves blindness without asking for a conclusion unsupported by the evidence supplied.

---

### 19. Section 5: model-strength language supplies an irrelevant grading cue

**Should change.**

> “You were selected for that independence, not for being the strongest model available. Grade accordingly…”

**What is wrong**

The selection claim may be the project’s sincere account, but “Grade accordingly” connects an unverified assessment of model strength to grading. The following instruction not to be generous or harsh is sufficient.

**Evidence**

The relevant decision supplied here—20 December, C3/C4—requires application of the unchanged rubric. Nothing in it gives model strength a role in grading.

**Proposed wording**

> Selection was based on the project’s claim of independence. Apply the same evidential standard regardless of model identity; do not compensate by being either generous or harsh.

## Other changed behavior claims I compared and found to hold

These do not need changes on the supplied evidence:

- **Section 1’s action vocabulary:** I compared the listed strings with the decision model and entry model. There are sixteen named outcomes in that vocabulary.
- **The four unavailable ordinary-engine outcomes:** AGGRESSIVE is excluded by the floor/regime combination; the router rejects an absent risk verdict; plan and action sides share the measured direction. The direct-call cases in B are a different scope.
- **No exchange execution:** The supplied running path uses public candle GET requests. The simulator constructs and writes local objects; it submits no exchange order.
- **Panel ordering:** The cited market-reading, price/gate/plan, quality, decision/status, reasoning, Exit Watch and BTC blocks appear in the described order.
- **The rebuilt direction and scoring paths:** Direction comes from the EMAs; entry quality is D+H; the removed confidence, EV and trend-health calculations do not survive as executable calculations in these files.
- **The named post-round-8 source repairs:** I compared the risk classifier’s inputs, the time-axis rejection, band-distance wording, accepted cleaning methods, renamed volume-weighted locals, stateless regime function and ADX failure consequence. Those descriptions hold. The test-runner repairs cannot be checked from the supplied material.
- **R29’s four named implementations:** Their use of one `UNTESTED_TEXT` definition holds, independently of the scope correction above.
- **A’s description of the parts list:** It correctly presents the list as an authored claim to be checked, not as independent proof.

## Reading A as the first-message auditor

### Clarity and feasibility

The first/second-message boundary is clear. The distinction between verdicts, findings outside the Constitution and opinions is useful. Instructions to quote source rather than count bundle lines are workable.

The main impossible conclusion is the unqualified release-gate answer discussed above. Exact historical or empirical claims also remain claims unless the first-message package actually supplies their evidence; A generally acknowledges that appropriately.

The unavailable version-13 draft is a limitation of **this outside check**. A deliberately gives the eventual auditor requirements rather than the underlying decision record, so I am not treating its absence from that later package as a packaging defect.

### Verdict pressure

A contains substantial anchoring material:

- previous finding counts and severities;
- assertions about especially valuable findings;
- “the check the project most wants a second opinion on”;
- the instruction:

  > “Search the branches nothing can reach, first rather than last.”

Those are genuine prioritization cues. They do not force a verdict, and A repeatedly tells the reader to verify claims and not manufacture findings. I would not classify the whole instruction as verdict-directed. I would remove the model-strength cue and fix the release-gate instruction.

### Does A reveal the four scored defects or their existence?

**I found no direct identification in A of H3, H6, H7 or H8, and no explicit announcement that a current hidden scoring set exists.**

Two general instructions make their kinds easier to find:

> “A comment or docstring that turns out to be wrong about the code it sits next to is itself a finding, and a sharp one.”

> “Search the branches nothing can reach, first rather than last.”

The first is particularly relevant to H8; the second encourages attention to unused or defensive code. They are ordinary review directions, not disclosures of those particular defects.

The actual existence hints are in the **source**, as B says: the H1 replacement paragraph and the held-back H2 comment. Those compromise complete blindness to the existence of such a practice. A’s statement that source comments were retained explains their presence; it does not undo their influence.

### Is A false by omission once B is read?

I found no promise in A that all known defects were fixed, all known defects were disclosed, or the report would automatically be adopted. Consequently, the hidden measure does not contradict such a promise.

It does withhold a material fact about **how the project will select which report’s ratings it uses**. B acknowledges that deliberately. That limits what can honestly be claimed about the later selection process, but it is not itself a false description of engine behavior in A.

The more concrete omissions are the requirement/ruling discrepancies identified above. An auditor could fairly object to those regardless of the hidden measure.

# Part 3 — The Part 7 document

## H3, H6, H7 and H8

| Entry | Check |
|---|---|
| **H3** | **Present; substantially correctly described.** `LiveTradingSimulator.run_once()` checks error status, not action, before `_build_simulated_order()` and `_log_simulated_trade()`. Successful WAIT and NO-TRADE runs can therefore write those files with plan levels. No engine reader feeds them back into action, entry, stop or targets. The human-facing artifact remains consequential even without computational feedback. |
| **H6** | **Present; correctly described for the supplied production source.** `_safe_float` is defined in `models/decision_model.py`; I found no production call in the supplied files. It cannot reach a decision while unused. Tests were not supplied, so I did not verify the broader claim against test callers. |
| **H7** | **Present; correctly described.** `render_panel()` binds `trend = decision.get("trend", {}) ...` and does not subsequently read that local. The binding does not influence a decision or panel field. |
| **H8** | **Present; correctly described.** The class docstring still names `{bias, trend, entry, risk}`, while `evaluate()` accepts `bias`, `entry`, `risk` and keyword-only degradation. The later removal comment does not repair the earlier input list. Prose, not a decision input. |

The new UNTESTED field in the simulator does not fix H3. It changes the labeling of the file, not the unconditional creation of it.

B’s statement that the parts list does not **name these as defects** holds. Its simulated-order row names the component and a purpose, not the H3 fault.

## K1–K13

| Entry | Check |
|---|---|
| **K1** | **Holds on the code.** `_determine_final_action()` returns the failed-risk label before reading direction. It can change WAIT to a refusal label without authorizing a trade. The cited test was not checked. |
| **K2** | **Holds for the supplied production source.** `StructureAnalysisResult` is declared, but no supplied function is annotated with it and no supplied consumer uses it. |
| **K3** | **Holds.** `title_line = f"    PHASE-7 STRUCTURAL DYNAMIC ENTRY QUALITY ENGINE\n"` has no replacement field. No decision effect. |
| **K4** | **Holds.** `degradation = list(degradation) if degradation else []` treats omission as empty; the engine/router path explicitly supplies its list. A direct-caller issue, not an ordinary engine omission. |
| **K5** | **Holds.** `detailed_bias = raw_bias` and `btc_detailed_bias = btc_raw_bias` establish the duplicate values by assignment. |
| **K6** | **Holds.** The nondictionary-input warning names WAIT without the shared status text. The supplied engine constructs dictionaries. The three normal paths named as repaired now contain `UNTESTED_TEXT`; the historical timing of that repair was not independently checked. |
| **K7** | **Partly wrong — Must change.** AGGRESSIVE is unreachable for the stated reason. But “A side that would be AGGRESSIVE is a plain LONG or SHORT” conflates two cases: LOW/MEDIUM setups fail the target floor; HIGH setups that reach quality can be plain LONG/SHORT but are ineligible for AGGRESSIVE on regime. |
| **K8** | **Core direct-call example holds; heading needs scope — Should change.** The decision model trusts a passed risk verdict and recorded net distance, and `_refuse_incoherent_plan()` lets an unread target direction stand. But the unqualified “No gate asks…” can be read as saying the whole engine has no numeric stop check; `validate_risk_parameters()` explicitly has one. |
| **K9** | **Holds, with a wording improvement — Should change.** The tolerance admits one-sided zeros in an otherwise valid series. “Very small” is price-dependent, and the exact two bounds would be clearer. This conflicts with the 17 December entry’s explicit zero-pair rule. The archive count was not checked. |
| **K10** | **Recording claim holds; numerical-equivalence claim cannot be fully checked — Should change.** Successful fallback branches do not record that they ran. The supplied material does not include the primary library implementation or executable equivalence evidence, and the decision reports finite test comparisons, not a universal equality proof. |
| **K11** | **Holds.** Chart names, the process-log filename and the simulator’s default directory do not separate pinned/live runs; decision/failure logs, archives and saved state do. I found no engine read-back of those three shared outputs. |
| **K12** | **Holds for action/entry/stop/target outcomes under the supplied settings.** Outside EXTREME, the maximum stop is 6.48%, so the 8% and 15% limits cannot independently alter those outputs. The 15% branch can still change the refusal reason. The 0.40 fee can now independently change the floor result. |
| **K13** | **Holds as the described conditional code path.** A cp1252 failure at `print(panel)` is caught; rendering returns None, the router ignores that return, and `main.py` can return success after the decision was logged. I did not reproduce the stated Linux experiment or verify Windows defaults. |

## Changes to B

### B1. K7 and the Section 3.2 summary need to distinguish refusal from relabeling

**Must change.**

> “K7 [changes] whether a trade is labelled AGGRESSIVE.”

> “A side that would be AGGRESSIVE is a plain LONG or SHORT.”

The first is especially misleading when describing the current engine: the branch is unreachable, so it currently relabels no authorized trade.

**Evidence**

`DecisionModel.evaluate()` calls:

```python
final_action = self._apply_target_floor_gate(final_action, risk, reasons)
```

before `_apply_quality_gate()`. The latter requires:

```python
aggressive_allowed = regime in ("NORMAL RISK", "LOW RISK")
```

**Proposed wording**

> K7 concerns an unreachable label, not an additional authorization. LOW and MEDIUM setups are refused by the target floor before tier selection. A HIGH-volatility setup that reaches the upper quality tier can receive plain LONG or SHORT, but its regime excludes AGGRESSIVE.

---

### B2. Scope K8 explicitly to the decision model’s trust boundary

**Should change.**

> “No gate asks whether the plan’s stop and targets are numbers.”

**Evidence**

`RiskModel.validate_risk_parameters()` does ask:

```python
if not (np.isfinite(current_price) and np.isfinite(atr_stop)):
```

The missing check described by K8 is in the later decision-model interface.

**Proposed wording**

> **K8. The decision model does not independently validate all plan levels.** Given otherwise passing gate inputs, it trusts `risk_valid` and the recorded net T1 distance, and its coherence check permits an unread target direction. A direct caller can therefore obtain LONG with malformed plan levels. The ordinary engine constructs the plan first and applies its upstream price, ATR, stop and T1 checks.

This preserves the valid direct-call finding without denying checks that do exist.

---

### B3. Give K9’s bounds rather than calling the tolerance “very small”

**Should change.**

> “…passes when the other figure is worth no more than about a hundredth of one coin and a cent…”

**Evidence**

The actual acceptance inequalities are those quoted in Part 2.4.

**Proposed wording**

> In an otherwise valid series, zero base volume can pass with turnover up to `high × 0.01 + 0.01`. Zero turnover can pass with base volume up to `0.01 + 0.01/low`. Thus, at a price of 100,000, zero base volume can coexist with about 1,000 of turnover and still pass this check.

That is easier to verify and makes the scale dependence explicit.

---

### B4. K10 should not turn tested agreement into unrestricted equality

**Should change.**

> “The number is the same…”

The supplied 22 December decision reports agreement to a stated tolerance on tested frames and lengths. That is useful evidence, but not the same assertion.

**Proposed wording**

> The repaired fallbacks are intended to reproduce the pinned pandas_ta calculations; the 22 December entry records the comparisons made. A successful fallback is still not identified in the run record, so which calculation path ran cannot be determined afterwards.

I am not asserting that these fallbacks currently produce a wrong decision. I am declining to certify universal equivalence from comments and a reported finite test set.

## Section 3.2’s authorization claim

The claim is supported for the inspected engine paths, **subject to the unresolved equivalence premise in K10**:

- K1 changes a nontrading label.
- K2, K3, K5 and the unreachable K7 branch do not change authorization.
- K4, K6 and K8 have the stated direct-caller qualification.
- K11 and K13 affect artifacts or their availability, not the computed authorization.
- K12’s limits are redundant under the current formula.
- K9 can admit input the recorded rule says to reject, and is correctly singled out.

Do not broaden this to “none affects any output.” Several plainly affect records, messages or their availability.

## Section 2’s measure

**Its limitation statement is appropriately restrained. No mandatory rewrite is needed.**

It expressly says:

- the measure is worth little alone;
- H6 and H7 reward the same habit;
- none tests market arithmetic;
- a careful reviewer could omit the four as cosmetic;
- public availability and source comments weaken blindness.

Those admissions prevent the document from presenting two-of-four as a general validation of audit quality. A pass remains a project selection rule, not evidence that numerical edge cases, the Constitution or the entire engine were checked well.

### One ambiguity in “Found means”

**Should change the surrounding scoring clarification, not the fixed sentence.**

For H3, it is not entirely clear whether a report saying:

> “`run_once` writes simulated orders for WAIT and NO-TRADE because it never checks action”

counts without separately spelling out the stop/target consequence.

The fixed sentence combines fault and consequence. Section 2’s “same place and same fault” suggests that recognizing the unconditional write should suffice, but the promised 23 December adjudication notes are not supplied here. Those notes should settle that precise example before scoring.

H6, H7 and H8’s fixed criteria are otherwise sufficiently specific.

# Part 4 — What I did not check

## Material unavailable

1. **Tests, test runners and fixtures.** I did not verify what a cited test executes, whether it can fail for the right reason, golden outputs, replay counts or the parts list’s with/without comparisons.
2. **The approved redesign draft, version 13.** The 12 November entry incorporates it but does not reproduce it. This prevents a full authority check of the exact formula and trigger details in R18/R19 and the complete approved gate specification.
3. **The intentionally omitted decision entries.** In particular, I checked the code behind unchanged R9, R17, R22 and R24 without their original entries. I did not infer the omitted selection rulings’ exact contents from B’s account of them.
4. **The original pre-record rulings of 29 August and 2 September.** Their source quotations and attributions are supplied; an independent original record is not.
5. **The primary dependencies’ implementations.** In particular, pandas_ta source and an executable environment were not supplied. I did not treat fallback-equivalence comments as proof of library equivalence.
6. **The complete Constitution.** I compared A’s relevant instructions with the five supplied passages only. I did not grade any rule or verify the whole document’s rule count, extraction integrity or redaction completeness.
7. **The complete generated audit package.** No actual manifest, bundles, transcripts or version-control-history file was supplied for this check.

## Checks expressly excluded by your instructions

I did not check:

- citation line numbers;
- commit counts or changed-file lists;
- git history or provenance of historical changes;
- historical archive statistics;
- occurrence counts of model names or audit language;
- the package builder, sender, log-copying script or provider records;
- the send-time token limit, cost, model availability or independence ledger.

The SEND marks themselves were not treated as defects.

## Reading depth

I read both documents and compared the relevant executable bodies across all supplied source files. No source file was omitted from the comparison.

The long historical comment blocks were **selectively read for the claims being checked**, not audited sentence by sentence as independent historical records. That applies particularly to:

- `core/code_fingerprint.py`’s historical motivation;
- `core/decision_log.py`’s long fingerprint-history comments;
- `core/engine_core.py`’s accounts of removed stages;
- `indicators/indicators.py`’s histories of prior fallbacks;
- `models/decision_model.py`, `models/entry_model.py` and `models/risk_model.py`’s dated redesign/remediation narratives.

Likewise, I read the supplied decision entries’ operative rulings, implementation readings and qualifications for this comparison; I did not independently reproduce their historical measurements or audit their session narratives.

I did not execute the code, make network requests or inspect a repository outside this message.

# Part 5 — Engine defects encountered while checking the documents

These are the additional or clarified defects encountered through the requested comparisons. The scored defects and K entries already discussed in Part 3 are not repeated in full.

## 1. A NaN forming open bypasses the live chain check

- **File/function:** `data/data_fetcher.py`, `DataFetcher.fetch_ohlc()` and `_broken_chain()`.
- **Fault:** The forming row is excluded from OHLCV validation, but its open is subsequently compared without a finiteness check.
- **Relevant code:**

  ```python
  apart = off > CHAIN_TOLERANCE_PCT
  ```

- **When it matters:** An otherwise usable live USDT reply contains a forming open parsed as NaN. The chain check passes instead of establishing that the decision close and forming open agree within the required tolerance.
- **Reach:** It can let the run continue past a check described as mandatory. The forming open does not directly set an indicator or plan price.

## 2. An invalid forming close is reported as an absent forming candle

- **File/function:** `data/data_fetcher.py`, `fetch_ohlc()`; `core/panel_render.py`, `render_panel()`.
- **Fault:** A nonfinite forming close becomes an unavailable current price, but the renderer attributes it to the exchange sending no forming candle.
- **Relevant code:**

  ```python
  elif struct_candle.get("basis") == "live":
  ```

  selects the no-forming-candle explanation without checking the drop count.
- **When it matters:** The forming candle exists and its close parses as NaN or infinity.
- **Reach:** Incorrect human-facing explanation; the decision calculation does not read that price.

## 3. Weighted-volume sentiment silently becomes unweighted sentiment

- **File/function:** `structure/structure.py`, `StructureEngine._volume_sentiment_simple()`.
- **Fault:** A zero-total-weight failure replaces both weighted means with ordinary means without recording the substitution.
- **Relevant code:**

  ```python
  except ZeroDivisionError:
      vw_mean_recent = c_recent.mean()
      vw_mean_prev = c_prev.mean()
  ```

- **When it matters:** Either of the two five-candle volume windows sums to zero while the overall series has usable nonzero volume. Such a series is not necessarily rejected by validation.
- **Reach:** The displayed and recorded sentiment can be based on a different calculation from the one described. It does not change authorization because sentiment has no deciding reader.

## 4. Requested row count does not enforce the ruled closed-row count

- **File/function:** `core/engine_core.py`, `Phase7Engine.run()`; `data/data_fetcher.py`, `fetch_ohlc()`.
- **Fault:** Requests of 201 daily rows and 31 floor rows rely on one forming row being removed; no exact 200/30 closed-row cap follows.
- **When it matters:** A successful reply contains no forming candle, a case the fetcher explicitly permits. Pinned requests also do not subtract a forming row.
- **Reach:** An extra daily candle can change EMA_50 and its comparison with the close. For the floor series, the extra row changes the validated/archived input set, although the floor still reads the same final turnover.

## 5. ACTIVITY’s explanation of a score of 10 is false with ties

- **File/function:** `indicators/activity.py`, module docstring; also the 31 December decision’s explanatory text.
- **Fault:** The claim that 10 means strictly above at least 28 of 30 does not follow from half-weighted ties.
- **Relevant code:**

  ```python
  halves = 2 * above + sum(v == now for v in before)
  ```

- **When it matters:** For example, twenty-five comparison volumes are lower and five equal. The implemented, ruled formula produces 10.
- **Reach:** Incorrect explanatory prose, not an incorrect implementation of the ranking formula. ACTIVITY does not affect decisions.

## 6. A decision-model docstring claims a nonexistent finite-target gate

- **File/function:** `models/decision_model.py`, `DecisionModel._apply_target_floor_gate()`.
- **Fault:** Its docstring says gate 1 refuses nonfinite targets. `_determine_final_action()` checks block types and the risk verdict, not target finiteness.
- **When it matters:** A reader relies on that explanation when assessing the direct-call behavior described in K8.
- **Reach:** The prose conceals the actual trust boundary. The direct-call weakness is already B’s K8; this is its incorrect supporting description.

The nonfatal logging and state-write policies are **not listed here as newly discovered engine defects**. Their documentation promises more certainty than those policies provide; changing that policy is a separate decision.