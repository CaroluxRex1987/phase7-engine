"""
The decision-object contract.

Sequence item 10 (T2-3). This module declares the shape of the two objects the
engine passes around, so that a field change is checked against its consumers
instead of discovered by them.

WHY THIS EXISTS

T2-3's own evidence is an incident recorded in this project's Engineering Notes:
a rename broke fourteen modules at once. Nothing declared what the fields were,
so nothing could say what depended on them. The remediation items still ahead —
9 adds fields for degraded state, 11 renames the overloaded trend_health, 13
removes the position-sizing block — are all field changes on that same object.
Declaring the shape first is the guard those edits need.

TWO OBJECTS, NOT ONE

    ENGINE OUTPUT     what Phase7Engine.run() returns
                      consumed by SignalRouter only

    DECISION OBJECT   what SignalRouter.route() returns, built from the above
                      consumed by panel_render, live_trading, the golden
                      snapshot and the tests

They are different shapes. The router reads the engine's output by key and
emits an object of its own, some passed through, some replaced. A rename in the
lower layer breaks the router; a rename in the upper layer breaks everything
else. Only the upper one is pinned by the golden snapshot, which is why the
lower one needs declaring too.

WHY TypedDict AND NOT A VALIDATION SCHEMA

The types below are the single source of truth. tests/test_decision_contract.py
introspects them at runtime — it does not carry a second copy of the field list.
Two parallel declarations would drift, and drift between a schema and its
checker is a new failure mode rather than a guard against one.

ON mypy

Step 5's item 10 says "mypy does not exist in the repository (checked); adding
it is apparatus belonging to this item." The check is right; the conclusion is
not, and this is a deliberate departure from the plan, ruled by Viktor on
30 August 2026.

mypy would not have caught the incident this item exists to prevent. Every
consumer reads these objects with decision.get("risk_amount") or
decision["risk"] — string keys on a plain dict. mypy says nothing about either
unless the object is a TypedDict *and* every consumer is annotated to receive
it, which is a much larger refactor than item 10. Adding mypy without that
means configuring it loosely enough to pass on a fully untyped codebase: a
guard that cannot fail, which is the pattern this project has spent a week
removing.

The declarations below are TypedDicts precisely so that nothing is foreclosed.
If mypy and consumer annotations arrive later, the types are already here to
make it worth running.

WHAT ITEM 10 RECORDED AND ITEM 13 REMOVED

This file was written at item 10 to declare the shape honestly, including the
parts of it that were wrong. Four defects were declared rather than fixed,
because a field change needs verification and item 13 was where that lived:

  trend.health          duplicated trend.trend_health
  trend.momentum        duplicated trend.momentum_mode
  risk.risk_score       held bias_score
  risk.signal_strength  held bias_score

  risk.position_size, position_value, risk_amount,
  account_balance, risk_percent

All nine are gone as of sequence item 13. The two trend pairs were exact
duplicates assigned from the same expression; the two risk fields were a third
and fourth name for bias.score, read by nobody; the five sizing fields fell to
Viktor's ruling of 29 August 2026 that the engine must not compute monetary
position sizing.

The mechanism worked as intended and is worth recording. SCHEDULED_FOR_REMOVAL
and CANONICAL_ALIASES below are now empty, and the tests that watched them
fired when item 13 landed — which is what forced this file to be updated in the
same commit rather than left describing an engine that no longer existed.
"""

from typing import Any, Dict, List, Tuple

try:
    from typing import TypedDict
except ImportError:                      # Python < 3.8
    TypedDict = None                     # type: ignore


# ============================================================
# The decision object — SignalRouter.route()
# ============================================================

class BiasBlock(TypedDict):
    raw: str
    detailed: str
    # Stage 5 of the redesign, 15 November 2026: `score` was declared here,
    # the weighted sum. It left with the sum (models/bias_engine.py), whose
    # one remaining reader was the confidence score.
    regime: str
    volatility: str


class TrendBlock(TypedDict):
    # `health` and `momentum` were declared here as duplicates of
    # trend_health and momentum_mode and removed at sequence item 13.
    #
    # Stage 5 of the redesign, 15 November 2026: four more left this block
    # with the readings that produced them (indicators/trend_health.py) --
    # trend_health (float), exhaustion (bool), momentum_mode (str) and
    # trend_direction (str). The two fields below are what remains, and
    # the block is kept rather than folded away because they are a trend
    # reading and the confirmation gate reads them.
    #
    # 17 December 2026: they were momentum_divergence and
    # divergence_direction, and a record written before that day carries
    # those names for the same two values. Renamed for what is compared: this
    # candle's close and RSI against the close and RSI four candles back.
    price_rsi_disagreement: bool
    # Work order F, 21 September 2026: which way a disagreement points --
    # "BULLISH", "BEARISH" or "NONE". The confirmation gate reads it; the
    # record carries it so a blocked trade can be checked against it.
    disagreement_direction: str


class StructureBlock(TypedDict):
    # No gate reads `regime` since 28 December 2026, when the structure gate
    # was taken out. It is recorded, so a record can still be asked what that
    # gate would have said: a side passed it when this was the side's own trend.
    regime: str
    sequence: str
    hvn: float
    lvn: float
    volume_sentiment: str
    swing_struct: float


class ActivityBlock(TypedDict):
    """
    1 January 2027: how much the decision candle traded against the candles of
    the same time of day on the 30 days before, from 1 to 10
    (indicators/activity.py). The panel shows it and nothing that decides
    reads it, which is why it is a block of its own and not in `entry`.
    """
    number: Any                   # int 1-10, or None when there is none
    above: Any                    # int, how many of them traded less, or None
    compared_with: int            # how many there were to compare with
    problem: Any                  # None, or str: why there is no number


class EntryBlock(TypedDict):
    zone_lower: float
    zone_upper: float
    # Work order F, 21 September 2026: these CONFIRM the side decision_model
    # chooses (Viktor's ruling). A side's signal is True exactly when its
    # blocker list is empty; the lists say why a side is not confirmed. Both
    # can be True since 28 December 2026: the direction alone picks the side.
    long_signal: bool
    short_signal: bool
    long_signal_blockers: List[str]
    short_signal_blockers: List[str]
    # THE REDESIGN'S STAGE 3, 15 November 2026 (gates 6 to 8). The blocker
    # lists above now carry gate 6's reason (no LONG under a bearish daily
    # trend) and gate 7's (the liquidity floor) beside gates 3 and 5's.
    # `*_signal_refusal` is the NO-TRADE label of the first gate that side
    # does not pass -- SIGNAL UNCONFIRMED, MACRO AGAINST or THIN MARKET --
    # and None when it passes them all. `floor_pair` is the coin's pair
    # against USDC, `floor_turnover` its turnover, in USDC, in the decision
    # candle's four hours, and `liquidity_floor` the line that is set against
    # (27 December 2026; until then `quote_volume`, the decision candle's own
    # turnover in USDT). `trigger` is gate 8's price test for the direction's
    # side; `trigger_volume` and `trigger_volume_median` are the decision
    # candle's volume and the median of the twenty before it. Each of these
    # but the pair and the line is None when it was not measured, and
    # `trigger` also when the direction is NEUTRAL and there is no side to
    # read it for.
    long_signal_refusal: Any      # str, or None when no gate refuses the side
    short_signal_refusal: Any     # the same
    floor_pair: str
    floor_turnover: Any           # float, or None when not measured
    liquidity_floor: float
    trigger: Any                  # bool, or None: not measured, or no side
    trigger_volume: Any           # float, or None when not measured
    trigger_volume_median: Any    # float, or None when not measured
    # THE REDESIGN'S STAGE 4, 15 November 2026: entry quality is D + H.
    # `score` is D + H out of 100, and each of the four numbers below is
    # the part or the distance it was computed from; `close_inside_band` is
    # the close's position between EMA_20 and EMA_50 with the ends included,
    # and it is what the AGGRESSIVE tier reads (Viktor's ruling of
    # 7 November 2026). Each is None when it was not measured, and when the
    # score is None entry quality was not computed at all: the run is
    # degraded with the missing input named, and gate 9 reads it as a WAIT.
    # `score` was `float` until this stage, when nothing could stop the
    # engine computing one.
    #
    # `entry_status` now carries the close's POSITION -- INSIDE THE BAND,
    # ABOVE THE BAND, BELOW THE BAND, with ZONE NOT AVAILABLE and NO DATA
    # unchanged. ACTIVE ENTRY ZONE, NEAR ZONE, APPROACHING ZONE, AWAY FROM
    # ZONE and ZONE HAS NO WIDTH go with the band widths of 1, 2 and 3.5
    # that set them. The field is no longer read by anything that decides.
    score: Any                    # float 0-100, or None when not measured
    distance_atr: Any             # float, or None when not measured
    distance_pts: Any             # float 0-80, or None when not measured
    hvn_distance_atr: Any         # float, or None when not measured
    hvn_pts: Any                  # float 0-20, or None when not measured
    close_inside_band: Any        # bool, or None when the band is absent
    # Entry 4, 20 December 2026: whether the HVN lies on the side's way from
    # the close to Target 1 (models/entry_model.py, hvn_before_t1). True
    # refuses the side. None under NEUTRAL, and when not measured.
    hvn_before_t1: Any            # bool, or None
    # From the band's midpoint, as a percentage of the close (round 8, F5).
    # NaN, not None, when the band could not be located: the spelling this
    # field has had since round 6's F3, unchanged by this stage.
    distance_from_zone: float
    entry_status: str

    # 5 SEPTEMBER 2026's reconciliation stood here: ema_pos_pts,
    # atr_dist_pts, vwma_pts, rsi_pts, struct_pts, base_score,
    # component_max_points, macro_multiplier, trend_multiplier,
    # structure_multiplier, combined_multiplier, scaled_score, score_ceiling
    # and score_clipped -- how the five sub-scores became `score`. Declared
    # because the panel printed five numbers and a total they did not add up
    # to. The five parts and the three multipliers leave with the redesign's
    # stage 4 (the draft's sections 3.2 and 3.3, the second by Viktor's
    # ruling of 7 November 2026), and D + H is its own reconciliation.


class RiskBlock(TypedDict):
    atr_stop: float
    targets: Tuple[float, float, float]
    risk_valid: bool
    risk_reason: str
    # ITEM 14 RE-AUDIT (Finding 5): risk_model.classify_risk_regime() always
    # computed this; only a boolean comparison against "EXTREME RISK" used to
    # reach risk_valid above. decision_model.py now reads the regime itself
    # as one input to whether AGGRESSIVE is allowed. SWEEP ITEM 10 (8 Sep 2026):
    # the previous wording claimed this gate is independent of trend health;
    # that is false about the code (trend_health thresholds still apply).
    # Whether the coupling itself is a Constitution issue is open decision 2.
    # CORRECTED 6 October 2026, by fix 3: "(trend_health thresholds still
    # apply)" was false from 11 September, when the regime moved from trend
    # health to ADX -- and ADX coupled it to conviction as well (round 8's
    # F2). Since fix 3 the regime comes from volatility alone (see
    # models/risk_model.py's classify_risk_regime), and it is "UNKNOWN RISK"
    # for a volatility state that function does not know.
    # ENTRY 20, 27 November 2026: and where validate_risk_parameters can
    # compute no regime at all -- a price or stop that is not a finite number,
    # a price at or below zero, its except branch -- which said "UNKNOWN"
    # until then. One word for one meaning, the one the router, decision_model
    # and the panel print for an absent regime. A stop at or below zero under a
    # positive price records EXTREME RISK since the same entry.
    risk_regime: str
    # Entry 9, 20 December 2026: Target 1's distance from the decision close
    # on the side the direction gives, in percent, less the round trip fee
    # (models/risk_model.py, t1_net_percent); under the floor the trade is
    # refused. None under NEUTRAL and when not measured.
    t1_net_pct: Any               # float, or None
    t1_net_floor_pct: float
    round_trip_fee_pct: float
    # `risk_score` and `signal_strength` both held bias_score and were removed
    # at sequence item 13.
    # The five position-sizing fields were declared here and removed at
    # sequence item 13 — see module docstring.
    #
    # STAGE 5 OF THE REDESIGN, 15 November 2026. Eight more left this block,
    # which now carries the plan and the two verdicts about it and nothing
    # else:
    #
    #     confidence_score       (float)  abs(bias.score)
    #     trade_quality_proposed (Any)    entry.score under a second name
    #     validation_state       (str)    the 70 / 45 bands
    #     validation_score       (float)  50 +/- two deltas
    #     validation_note        (str)    the macro and volume notes joined
    #     ev_r                   (float)  a rescaling of confidence
    #     assumed_win_rate       (float)  confidence, as a percent
    #     avg_reward_r           (float)  AVG_REWARD_R, 2.0
    #
    # The records are in models/decision_model.py (the first and the last
    # three), core/engine_core.py (the three validation fields, of which the
    # macro note survives as the top-level `macro_note`) and, for the second,
    # round 8's F8: one name for one meaning.


class ExitBlock(TypedDict):
    action: str                   # DecisionModel's verdict, not exit_model's
    current_price: float          # the plan's entry: the decision close (finding 4)


class ExplanationBlock(TypedDict):
    summary: str
    reasons: List[str]


class _BtcContextRequired(TypedDict):
    """The half of the BTC block that is always present. See below."""
    available: bool


class BtcContextBlock(_BtcContextRequired, total=False):
    """
    Two legal shapes, and `available` says which one you have.

    When BTC context is unavailable — the run IS BTCUSDT, or the fetch failed —
    _merge_btc_context returns {"available": False} and nothing else. Every
    consumer must check that flag before reading any other key.

    THE SPLIT BASE CLASS IS LOAD-BEARING, not style. A single
    `class BtcContextBlock(TypedDict, total=False)` makes EVERY key optional,
    `available` included, so the contract would permit a BTC block with no
    availability flag at all — the one shape no consumer could handle. That is
    what this declaration originally said, caught on 30 August by printing
    __required_keys__ and finding it empty rather than {"available"}.

    A schema that permits the one illegal shape is worse than none: it reads as
    a guarantee.
    """
    raw: str
    detailed: str
    regime: str
    volatility: str
    # Stage 5 of the redesign, 15 November 2026: `trend_health` (float) was
    # declared here, BTC's own score, and left with the score itself.
    correlation: float
    correlation_label: str
    beta: float
    # Entry 47, 16 December 2026: None when BTC's volatility was not measured,
    # where it was False -- a market nobody classified, recorded as calm.
    broad_market_stress: Any      # bool, or None when not measured
    n_observations: int
    # N5, 9 October 2026: btc_adjusted_confidence (float) and reasons
    # (List[str]) stood here, both from DecisionModel's BTC-adjusted
    # confidence, removed by Viktor's ruling of 5 October (point 7: Bitcoin is
    # reference only). The block now carries only what engine_core measured.
    # RULING, 12 September 2026 (Viktor). What BTC's section went without is
    # recorded here for the decision log, and deliberately goes no further:
    # never appended to the top-level `degradation` block, never read by
    # panel_render.py. See engine_core.py's comment in the BTC block for why.
    # Entry 47, 16 December 2026: the readings the section's own lines lacked
    # (models/btc_context.py, name_missing_readings), where it was
    # compute_trend_readings's list, ADX and RSI, which no line reads.
    degraded_inputs: List[str]


class DegradationBlock(TypedDict):
    """
    SEQUENCE ITEM 9a. What this analysis was computed without.

    `degraded` is False and `missing_inputs` empty on a normal run.
    `trading_authorized` is the ruling made structural: a degraded result does
    not by itself authorize trading, so it is False whenever `degraded` is True.

    It is a separate field rather than a flag on `risk` because it is a
    statement about the ANALYSIS, not about the trade — it stays true whether
    the action is LONG, WAIT or NO-TRADE, and a consumer asking "can I rely on
    this?" should not have to look inside a risk block to find out.
    """
    degraded: bool
    missing_inputs: List[str]
    trading_authorized: bool


class ProvenanceBlock(TypedDict):
    """
    SEQUENCE ITEM 12 (Item 5, Reproducibility). What the run actually saw.

    A stored decision without these cannot be checked against anything — it is
    a receipt rather than an audit trail. `engine_version` had been defined in
    config since the engine was built and written nowhere until this item.
    """
    engine_version: str
    last_candle: Any              # str, or None on an empty frame
    row_count: int
    # The literal "pinned", or the live endpoint. This line said "the pinned
    # directory" from the commit that wrote it (e9d08d4, 30 August 2026),
    # which already recorded the literal; finding 21 (21 September) corrected
    # the same sentence in decision_log's docstring and not this one.
    # Corrected 6 October 2026 with B6, which derives the value once per run
    # and files the run's records by it.
    source: str

    # AUDIT FINDING 6 (Item 5). The four fields above identify a run only as
    # far as a timestamp and a length can, which the Step 8 re-audit pointed
    # out is not far enough to meet the clause they were written for: two
    # different frames can share a last candle and a row count, and nothing
    # stored told them apart.
    run_hash: str                 # the run's identity: inputs AND settings
    input_hashes: Dict[str, Any]  # per-frame SHA-256; None for a frame not read
    canonical_format: int         # which serialisation produced those digests
    fetch: Dict[str, Any]         # requested vs effective parameters
    # FINDING 16, 26 September 2026 (Viktor's ruling, point 4). Per series --
    # struct, macro, btc, floor -- the candle the series decided on: open_time,
    # close_time, exchange_marked_closed, forming_candles_dropped, live_price,
    # basis. A series that never became usable is None. See
    # Phase7Engine._decision_candle in core/engine_core.py.
    decision_candles: Dict[str, Any]
    prior_state: Dict[str, Any]   # what the previous run left for Exit Watch
    module_constants: Dict[str, Any]   # bias weights and threshold

    # KIMI FINDING 3, round 4 (Item 5). `engine_version` above is a release
    # label maintained by hand and unchanged across every commit in this
    # repository, and `module_constants` is an enumeration that six of the
    # seven settings the finding names structurally cannot appear in -- they
    # are function locals, class attributes and bare literals. This is a
    # SHA-256 over the docstring-stripped parse tree of every source file, so
    # two runs made on different code are distinguishable in the record
    # whatever it was that changed.
    #
    # NOT the same thing as run_hash, deliberately: run_hash says which inputs
    # under which settings, this says which code. See the call site in
    # core/engine_core.py for why they are two fields and not one.
    #
    # None when the fingerprint could not be taken -- recorded rather than
    # omitted, the same argument archive_path below makes.
    code_hash: Any                # str, or None if the fingerprint failed
    archive_path: Any             # str, or None when nothing was written


class LineageBlock(TypedDict):
    """
    AUDIT FINDING 7 (Item 6, Traceability). The chain under the conclusion.

    Item 6 asks for an explainable lineage:

        decision <- decision components <- normalized signals <- raw signals
                 <- indicators <- validated market data <- raw source data

    and each field below is one link of it:

        direction, risk_inputs         decision components
        indicators_at_decision_bar     indicators
        inputs[*]["sha256"]            validated market data
        archive["path"]                raw source data

    What the gates read is in the decision's own entry and risk blocks.

    `risk_inputs` is the second decision-component branch: the stop and the
    three targets are computed from price and ATR, and without those recorded
    a target is a number with no derivation. A structural level (the HVN) was
    a third input until finding 6 (27 September 2026) and is no longer one.

    CORRECTED 5 October 2026 (round 8's F1, fixed by fix 1): "computed from
    price and ATR" left out three inputs until that fix -- the volatility
    state, trend health (x1.0 to x1.5) and the size of bias_score (down to
    x0.667) -- and trend health was not recorded in this branch at all. Since
    fix 1 the stop is ATR x 1.2 x the volatility factor, on the side the
    sign of bias_score picks: price, atr, volatility_state and bias_score,
    all four recorded here.

    THE REDESIGN'S STAGE 2, 14 November 2026. `direction` is new: what the
    direction compared -- EMA50's slope and the order of EMA_20 and EMA_50,
    each as a word, and the result (models/bias_engine.py,
    direction_from_emas). The numbers themselves are in
    indicators_at_decision_bar. `risk_inputs` records `side` where it recorded
    bias_score: the side is passed to the stop now, not read off a sign.
    STAGE 5, 15 November 2026: `bias_components` was declared below, the
    weighted sum's breakdown -- each of the six factors' input, signed value,
    weight and contribution, the CHOCH discount, the clip and the threshold,
    thirty-four leaves in all. It explained bias.score, which confidence
    read; both are gone, so the chain above runs from the candles through the
    indicators to `direction` and the gates, with no weighted number in it.

    A note on what `archive.path` means when it is None. It means nothing was
    written for this run -- not that the path is unknown. The alternative, a
    record naming the file that WOULD have been used, is the exact defect
    sequence item 12 exists to have closed, and it is worth being explicit
    that this field cannot become that.
    """
    format: int
    run_hash: str
    inputs: Dict[str, Any]
    indicators_at_decision_bar: Dict[str, Any]
    # Entries 61 and 67, 18 December 2026: what the daily frame went without
    # that nothing reads, as `"macro <indicator>: <reason>"`; empty on a clean
    # run. Never in `degradation`: the daily frame is read for its last close
    # and its EMA_50, and only a failure of those refuses a trade.
    macro_unread: List[str]
    # Entry 71, 20 December 2026: the same for the 4h frame -- its SuperTrend,
    # which Exit Watch alone reads, as the failure's own sentence; empty on a
    # clean run. Never in `degradation`. Entry 83, 23 December 2026: and its
    # swing sequence, swing level and volume sentiment, which no gate uses.
    struct_unread: List[str]
    direction: Dict[str, Any]
    risk_inputs: Dict[str, Any]
    archive: Dict[str, Any]


class DecisionObject(TypedDict):
    symbol: str
    timeframe: str
    macro_bias: str
    # Stage 5 of the redesign, 15 November 2026: one sentence on how the
    # higher timeframe stands relative to this bias, beside the reading it is
    # about. It is what survives risk.validation_note, and it decides
    # nothing: gate 6 is what acts on the macro.
    macro_note: str
    activity: ActivityBlock                # shown only, 1 January 2027
    bias: BiasBlock
    trend: TrendBlock
    structure: StructureBlock
    entry: EntryBlock
    risk: RiskBlock
    exit: ExitBlock
    exit_watch: List[str]
    degradation: DegradationBlock          # sequence item 9a
    provenance: ProvenanceBlock            # sequence item 12; audit Finding 6
    lineage: LineageBlock                  # audit Finding 7
    decision_log_path: str                 # sequence item 12; "" if unwritten
    btc_context: BtcContextBlock
    explanation: ExplanationBlock
    chart_path: str


# ============================================================
# The engine output — Phase7Engine.run()
# ============================================================
#
# Deliberately looser than the decision object. engine_core hands the router
# whatever its stages produced; the router is what normalises types and applies
# defaults. Declaring engine_core's blocks field-by-field would duplicate the
# router's own coercion and force both to change together for no gain.
#
# What matters here is the SET OF TOP-LEVEL KEYS, because that is the seam a
# rename breaks: the router reads them by name.

class EngineOutput(TypedDict):
    symbol: str
    timeframe: str
    macro_bias: str
    macro_note: str                        # stage 5 of the redesign
    activity: Dict[str, Any]               # shown only
    bias: Dict[str, Any]
    trend: Dict[str, Any]
    structure: Dict[str, Any]
    entry: Dict[str, Any]
    risk: Dict[str, Any]
    exit: Dict[str, Any]
    exit_watch: List[str]
    degradation: List[str]                 # sequence item 9a: flat at this layer
    provenance: Dict[str, Any]             # sequence item 12; audit Finding 6
    lineage: Dict[str, Any]                # audit Finding 7
    btc_context: Dict[str, Any]
    chart_path: Any               # None when save_chart is False


# ============================================================
# The error shape
# ============================================================
#
# Both layers return this instead of their normal object when something fails,
# and every consumer's first act is to check for "error". It is a separate
# shape rather than an optional field on the others, because a decision object
# carrying an error is not a decision object with one key extra — it has none
# of the analysis blocks at all.

class ErrorObject(TypedDict):
    symbol: str
    timeframe: str
    error: str


ERROR_KEY = "error"


# ============================================================
# Alias resolution
# ============================================================
#
# Where the object carries two names for one value, this names the survivor.
#
# Empty as of sequence item 13: the two pairs it held — trend.health /
# trend.trend_health and trend.momentum / trend.momentum_mode — were removed
# rather than merely disambiguated. It is kept, empty, because the next
# unavoidable alias should be declared here rather than left implicit, and
# because tests/test_decision_contract.py checks that whatever it names really
# does hold identical values on a live run.

CANONICAL_ALIASES = {}


# ============================================================
# Fields whose removal is already scheduled
# ============================================================
#
# Fields that exist today and are already agreed to be leaving. Declared here
# so the contract test fails the moment they go, forcing this file to be
# updated in the same commit as the removal.
#
# Empty as of sequence item 13, which removed the five position-sizing fields
# it held. The mechanism did its job: the test fired on the first run of item
# 13 and this file was updated alongside the producers rather than after them.

SCHEDULED_FOR_REMOVAL = {}
