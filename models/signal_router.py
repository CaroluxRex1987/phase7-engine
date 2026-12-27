# `import os` was here. Its only two uses were the eager makedirs removed
# from route() -- see the note there. Left in place it would be a
# declaration nothing reads, which is what sequence item 14 spent its
# time removing from this codebase.
from typing import Dict, Any, Optional, List
import logging
import math

from core import config, decision_log
from core.panel_render import UNTESTED_TEXT, render_panel
from models.decision_model import DecisionModel
# GLM F-7, extended -- 6 September 2026. See models/risk_model.py.
from models.risk_model import read_risk_verdict
# 13 October 2026, the fallback sweep: for NOT_MEASURED_LABEL, read as an
# attribute rather than imported by name (see fix 2's note on module
# constants, core/decision_log.py's FINGERPRINTED_MODULES).
import models.btc_context as btc_context_module

logger = logging.getLogger(__name__)

class SignalRouter:
    """
    Routes raw engine data into unified decision objects and handles panel rendering.

    ROADMAP LAYER 1 FIX: this router previously contained its own decision
    logic (_determine_final_action) -- diagnosed in the original roadmap as
    architecturally wrong ("Router contains decision logic (should not)").
    That logic now lives in models/decision_model.py; this router is a pure
    assembler: run the engine, call DecisionModel.evaluate(...), assemble
    the unified decision object, render it.
    """

    def __init__(self, engine_core: Optional[Any] = None, decision_model: Optional[DecisionModel] = None) -> None:
        if engine_core is None:
            from core.engine_core import Phase7Engine
            self.engine_core = Phase7Engine()
        else:
            self.engine_core = engine_core

        self.decision_model = decision_model if decision_model is not None else DecisionModel()

    def _validate_engine_output(self, raw_output: Dict[str, Any]) -> bool:
        """
        Validate that engine output contains required sections.

        Args:
            raw_output: Raw engine output dictionary

        Returns:
            bool: True if valid, False otherwise
        """
        if not isinstance(raw_output, dict):
            logger.error("Engine output is not a dictionary")
            return False

        if "error" in raw_output:
            return True  # Error states are valid data payloads containing failure notices

        required_sections = ["bias", "trend", "structure", "entry", "risk"]
        missing_sections = [section for section in required_sections if section not in raw_output]

        if missing_sections:
            logger.error(f"Engine output missing required sections: {missing_sections}")
            return False

        # GLM F-7 AS EXTENDED, 6 September 2026. This function checked that
        # the key "risk" was PRESENT and never what was under it, so
        # {"bias": ..., "risk": {}} passed here, satisfied
        # _determine_final_action's isinstance(risk, dict) guard, and reached
        # a gate whose default turned an unassessed block into a pass. That
        # composition -- a validator that checks presence, a consumer that
        # defaults permissively -- is what made the defect reachable rather
        # than latent.
        #
        # Rejecting here rather than only refusing downstream, because the
        # engine output IS malformed and this is the function whose job is to
        # say so. The refusal in decision_model.py stays as well: DecisionModel
        # is called directly by tests and is a public class, so a caller that
        # never passes through here must still not be able to buy a pass by
        # omission.
        if read_risk_verdict(raw_output.get("risk")) is None:
            logger.error(
                "Engine output's risk section carries no pass/fail verdict "
                "(risk_valid absent or not a boolean); risk was not assessed"
            )
            return False

        return True

    def route_and_execute(self, symbol: str, timeframe: str) -> Dict[str, Any]:
        """
        Executes the engine core workflow, builds the decision object,
        and renders the output panel.

        Args:
            symbol: Trading symbol
            timeframe: Analysis timeframe

        Returns:
            Dict containing unified decision object
        """
        try:
            # Validate inputs
            if not symbol or not isinstance(symbol, str):
                error_obj = {"error": "Invalid symbol parameter"}
                return self._failed(symbol, timeframe, error_obj)
            if not timeframe or not isinstance(timeframe, str):
                error_obj = {"error": "Invalid timeframe parameter"}
                return self._failed(symbol, timeframe, error_obj)

            # SEQUENCE ITEM 14 corrected these from the literals "Logs/Charts"
            # and "Logs" to the config paths. VIKTOR'S RULING, 2 September
            # 2026, removes them outright.
            #
            # They wrote nothing. Every writer in this engine creates its own
            # directory, on demand, inside its own error handling:
            # decision_log.write (returns None), engine_core._save_state
            # (warns), plotting.plot_engine_chart (warns), and
            # lineage.write_archive (returns None). These two calls duplicated
            # all four.
            #
            # What they added was a failure mode. Unguarded, at the top of
            # route(), BEFORE the analysis runs -- so an unwritable log
            # directory raised here, the broad handler below turned it into
            # "Router execution failed: [Errno 20] Not a directory", and the
            # operator lost not just the log but the entire analysis. Four
            # independently recoverable conditions collapsed into one total
            # failure, at the one point in the run where nothing had been
            # computed yet to lose.
            #
            # Found while writing the halt-safety test for the raw-input
            # archive; verified present before that work, so it long predates
            # it. It is the same class as item 14's own REQUIRED_DIRS finding
            # -- "read by nothing at all -- the directories are created on
            # demand by the code that writes into them" -- which removed the
            # list and left these two calls standing.
            #
            # RULED, and this is the part that is a judgment rather than a bug
            # fix: a run whose decision log cannot be written STILL AUTHORIZES
            # A TRADE. It warns, the panel makes no claim that anything was
            # logged, and the operator decides. Viktor's 29 August
            # degrade-not-halt ruling applied literally: a disk problem must
            # not destroy an analysis that was computed correctly, and must not
            # veto one either.
            #
            # The cost is stated rather than hidden. Item 6 is Critical, and
            # the one decision acted on without a record is the one an auditor
            # would ask about first. Recorded in docs/PHASE7_NEXT.md (moved to
            # docs/PHASE7_HISTORY.md, "Findings 6 and 7", on 18 September 2026)
            # as a decision with its trade-off, so a re-audit reads a ruling
            # and not an oversight.

            # THIS router owns rendering exclusively (see class docstring / C1
            # fix), using the one complete decision object as the single source
            # of truth for the panel.
            #
            # SEQUENCE ITEM 5b: the call used to pass render=False. That
            # parameter is gone -- engine_core no longer renders at all, so the
            # exclusivity this comment asserts is now enforced by the code
            # rather than by every caller remembering to ask for it.
            raw_output = self.engine_core.run(symbol, timeframe)

            # Validate engine output format
            if not self._validate_engine_output(raw_output):
                error_obj = {"error": "Engine produced invalid output format"}
                return self._failed(symbol, timeframe, error_obj)

            if "error" in raw_output:
                return self._failed(symbol, timeframe, raw_output)

            # Build unified decision dictionary with dynamic decision logic
            try:
                # 13 OCTOBER 2026, the fallback sweep (DECISIONS, "Ruling,
                # 13 October 2026 -- the fallback sweep"): every key below was
                # read with a default -- {} for the sections, [] for
                # degradation and exit_watch, NEUTRAL for macro_bias.
                # engine_core writes all of them on every result that is not
                # an error (the one decision_object it returns), so none could
                # fire. Read directly now: a missing one is a broken engine
                # contract, and it fails here as one -- through the handler
                # below, which has never written a record or carried lineage.
                # degradation mattered most: an absent list read as [] told
                # the decision model the run was complete. macro_bias is
                # printed and recorded only, so it keeps a fallback, the
                # router's own word for an absent reading.
                decision = self._build_decision_object(
                    symbol=symbol,
                    timeframe=timeframe,
                    bias=raw_output["bias"],
                    trend=raw_output["trend"],
                    structure=raw_output["structure"],
                    entry=raw_output["entry"],
                    risk=raw_output["risk"],
                    exit_data=raw_output["exit"],
                    degradation=raw_output["degradation"],
                    provenance=raw_output["provenance"],
                    # AUDIT FINDING 7 (Item 6): the lineage chain, passed
                    # through with provenance. This assembly is a whitelist --
                    # a key engine_core produces and this call does not name is
                    # silently dropped -- so a record that never reaches the
                    # decision log is the default outcome of adding one.
                    lineage_record=raw_output["lineage"],
                    exit_watch=raw_output["exit_watch"],
                    btc_context=raw_output["btc_context"],
                    macro_bias=raw_output.get("macro_bias", "UNKNOWN"),
                    # Stage 5, 15 November 2026: read directly, like the ten
                    # sections above and unlike macro_bias beside it --
                    # engine_core writes it on every result that is not an
                    # error, so a missing one is a broken engine contract and
                    # fails here as one. macro_bias keeps its fallback for the
                    # reason the fallback sweep gave it; a NOTE has no
                    # equivalent of the word UNKNOWN, and inventing a sentence
                    # for an absent one is the fabrication that ruling removed.
                    macro_note=raw_output["macro_note"],
                    # SEQUENCE ITEM 14: the default was a hardcoded
                    # f"Logs/Charts/chart_{symbol}_{timeframe}.png" — a fourth
                    # copy of a path config declares, in a directory whose name
                    # was already the wrong case. engine_core always sets this
                    # key (to None when charting failed), so the default never
                    # fired; it was a literal waiting to be believed.
                    chart_path=raw_output.get("chart_path")
                )

                # ENTRY 79, 22 December 2026 (found by GPT-6 Astra's review,
                # its Part 5, point 1): _build_decision_object catches what
                # goes wrong inside it and returns an error, and that return
                # was not looked at here. So it was written to the decision
                # log, whose every line is a decision, and left no failure
                # record -- against the ruling on entry 24. It is a run that
                # returned an error, and goes the way of the others.
                if "error" in decision:
                    return self._failed(symbol, timeframe, decision)

                # SEQUENCE ITEM 12 (Item 6): write the log the panel has
                # claimed since the engine was built, and record whether it
                # actually happened. The panel prints the line only when there
                # is a path — an engine that says "logged" after a failed write
                # is the same defect with a new filename.
                logged_to = decision_log.write(decision, config)
                decision["decision_log_path"] = logged_to or ""
                if not logged_to:
                    logger.warning("decision log could not be written for this run")

                # This line names the action, so it carries the test status, in
                # the panel's words (Item 7 of the Constitution, version 1.1).
                logger.info(f"Signal router successfully processed {symbol} [{timeframe}] -> Action: {decision.get('exit', {}).get('action', 'UNKNOWN')}; "
                            f"UNTESTED: {UNTESTED_TEXT}")
                render_panel(decision)
                return decision

            except Exception as e:
                logger.error(f"Failed to build decision object: {e}")
                error_obj = {"error": f"Decision object construction failed: {str(e)}"}
                return self._failed(symbol, timeframe, error_obj)

        except Exception as e:
            logger.error(f"Router execution failed: {e}")
            error_obj = {"error": f"Router execution failed: {str(e)}"}
            return self._failed(symbol, timeframe, error_obj)

    def _failed(self, symbol: Any, timeframe: Any, error_obj: Dict[str, Any]) -> Dict[str, Any]:
        """
        Render a run's error, record it, and return it. Every return of an
        error from route_and_execute() goes through here.

        ENTRY 24, 2 December 2026 (Viktor's ruling of that day, by agreeing
        to Claude's suggestion; docs/PHASE7_DECISIONS.md, "Ruling,
        2 December 2026 -- entry 24 ..."). Until then each of the six
        returns that now call this rendered the error and returned it before
        decision_log.write, so a failed run left no record of its own: only
        the process log main.py writes held a line of it, and a run made
        another way -- live_trading.run_once, a direct call -- left none
        (round 8's Part 7 reply, section 1(5)). Each now appends one record
        to the pair's failure log (core/decision_log.py, write_failure),
        never to its decision log, whose every line is a decision. A seventh
        joined them on 22 December 2026 (entry 79): the assembly that fails
        inside _build_decision_object, which until then went to the decision
        log.

        That one ran the engine to its end, so its error carries the run's
        provenance and lineage, and its record keeps both: the run_hash that
        names its archive, and the hashes of its candles (the 6 September
        note at the end of _build_decision_object). The other six carry
        neither, and their records hold what they held.

        Live or pinned is the answer of this router's engine
        (Phase7Engine._is_live_run, the question it asks for the run's own
        records), asked rather than worked out again here, so that a failure
        record and a decision record are placed by one rule. An engine that
        cannot answer -- a stand-in, or one whose answer raises -- has the
        record filed with the pinned runs, which keeps it out of the live
        record.

        Rendered first, as before, then recorded. If the panel raised inside
        the try in route_and_execute(), its handler comes back here with its
        own error, so that run is recorded once, under the handler's error.
        tests/test_a_failed_run_is_recorded.py holds that every return in
        route_and_execute() is the decision or a call to this method, so an
        error path added later cannot return without its record.
        """
        render_panel(error_obj)
        try:
            live = self.engine_core._is_live_run()
        except Exception:
            live = False
        written = decision_log.write_failure(
            symbol, timeframe, error_obj.get("error"), live=live, config=config,
            provenance=error_obj.get("provenance"),
            lineage=error_obj.get("lineage"))
        if not written:
            logger.warning("the record of this failed run could not be written")
        return error_obj

    def route(self, symbol: str, timeframe: str) -> Dict[str, Any]:
        """
        Alias for route_and_execute to match main.py calls.

        Args:
            symbol: Trading symbol
            timeframe: Analysis timeframe

        Returns:
            Dict containing unified decision object
        """
        return self.route_and_execute(symbol, timeframe)

    def _build_decision_object(
        self,
        symbol: str,
        timeframe: str,
        bias: Dict[str, Any],
        trend: Dict[str, Any],
        structure: Dict[str, Any],
        entry: Dict[str, Any],
        risk: Dict[str, Any],
        exit_data: Dict[str, Any],
        macro_bias: str,
        macro_note: str,
        chart_path: str,
        exit_watch: List[Any],
        degradation: List[str],
        provenance: Dict[str, Any],
        lineage_record: Dict[str, Any],
        btc_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Convert engine output into a unified trade decision object.
        Pure assembly: all decision logic (final_action, explanation --
        confidence, trade_quality and ev until the redesign's stage 5,
        15 November 2026) comes from
        self.decision_model.evaluate(). (btc_adjusted was on that list until
        N5, 9 October 2026.)

        ENTRY 33, 5 December 2026 (DECISIONS, "Ruling, 5 December 2026 --
        entry 33 ..."): exit_watch, degradation, provenance and
        lineage_record have no defaults, and a value of the wrong type is
        refused with a TypeError naming it. Each defaulted to None and was
        coerced to [] or {}, and an exit_watch that was not a list was
        recorded as []. The engine's call above passes all four by
        subscript, so none of that could fire on its path; it served direct
        callers, which are tests, and there an absent degradation read as []
        told the decision model the run was complete -- the shape the
        fallback sweep removed from the call. A caller now says "nothing
        degraded" by passing [].
        """
        for name, value, kind in (("exit_watch", exit_watch, list),
                                  ("degradation", degradation, list),
                                  ("provenance", provenance, dict),
                                  ("lineage_record", lineage_record, dict)):
            if not isinstance(value, kind):
                raise TypeError(f"{name} must be a {kind.__name__}, "
                                f"got {type(value).__name__}")
        degradation = list(degradation)
        provenance = dict(provenance)
        lineage_record = dict(lineage_record)

        try:
            # SEQUENCE ITEM 9a: degradation is passed INTO the decision model
            # rather than stapled onto the object afterwards. Viktor's ruling
            # says a degraded result does not by itself authorize trading, so
            # the model has to know before it decides — an annotation added
            # after the fact would describe a decision already made.
            # ITEM 11 RE-AUDIT (Finding 4): `structure` is no longer passed
            # to evaluate() -- DecisionModel's confidence calculation stopped
            # reading it (see decision_model.py's _compute_confidence). It is
            # still used below, to build this function's own "structure"
            # block of the decision object.
            # WORK ORDER G, 27 September 2026: macro_bias is no longer
            # passed. The decision model stopped reading it when the
            # CONSERVATIVE clause went (see decision_model.py). It is still
            # this function's parameter because the decision object records
            # it, below.
            # N5, 9 October 2026: btc_context and symbol are no longer
            # passed. Their only reader in the decision model was the
            # BTC-adjusted confidence, removed by Viktor's ruling of
            # 5 October (point 7: Bitcoin is reference only). btc_context
            # still feeds this function's own BTC block, below.
            # THE REDESIGN'S STAGE 5, 15 November 2026: `trend` is no longer
            # passed either. _compute_trade_quality was its last reader in
            # the decision model and goes with confidence and EV, so
            # evaluate() returns the action and the explanation and nothing
            # else. The trend block still feeds this function's own "trend"
            # section below, which keeps the price/RSI disagreement and its
            # direction.
            dm_result = self.decision_model.evaluate(
                bias, entry, risk,
                degradation=degradation,
            )
            final_action = dm_result["final_action"]
            explanation = dm_result["explanation"]

            # ROUND 6 (Meta Muse Spark 1.3), F3 -- Item 13 / Item 8, Minor.
            # This defaulted an absent or malformed targets tuple to
            # (0.0, 0.0, 0.0) -- three finite prices this instrument never
            # traded, presented downstream exactly like three real targets.
            # Unreachable today (engine_core always sets "targets"), same
            # fabrication shape as the close*0.99 / swing_struct=current_price
            # defects already removed. NaN now, consistent with
            # structure.hvn/lvn and _finite_or_nan below.
            targets = risk.get("targets", (float("nan"), float("nan"), float("nan")))
            if not isinstance(targets, (list, tuple)) or len(targets) < 3:
                targets = (float("nan"), float("nan"), float("nan"))

            return {
                "symbol": symbol,
                "timeframe": timeframe,
                "macro_bias": macro_bias,
                # Stage 5, 15 November 2026: what is left of the validation
                # block -- one sentence on how the higher timeframe stands
                # relative to this bias, printed under MACRO TREND. It
                # decides nothing: gate 6 is what acts on the macro.
                "macro_note": str(macro_note),

                "bias": {
                    "raw": str(bias.get("raw", "UNKNOWN")),
                    "detailed": str(bias.get("detailed", "UNKNOWN")),
                    # THE REDESIGN'S STAGE 5, 15 November 2026: "score" stood
                    # here, the weighted sum, read through _finite_or_nan.
                    # engine_core no longer produces it, and left in place
                    # this line wrote NaN into every record -- an absent
                    # reading published as a measured gap, and NaN != NaN, so
                    # two identical runs compared unequal. Caught by
                    # test_lineage's archive rebuild and by
                    # test_direction_is_the_slow_trends_side, not by review.
                    "regime": str(bias.get("regime", "UNKNOWN STRUCTURE")),
                    "volatility": str(bias.get("volatility", "UNKNOWN"))
                },

                "trend": {
                    # THE REDESIGN'S STAGE 5, 15 November 2026. Four keys
                    # stood here and are gone with what produced them
                    # (indicators/trend_health.py):
                    #
                    #     "trend_health"     the 0-100 score
                    #     "exhaustion"       trend_exhaustion
                    #     "momentum_mode"    the RSI-intensity label
                    #     "trend_direction"  a second direction, from the
                    #                        slope's sign
                    #
                    # The block keeps the price/RSI disagreement and its
                    # direction, which the confirmation gate and the exit
                    # watch both read. They were momentum_divergence and
                    # divergence_direction until 17 December 2026.
                    #
                    # 13 OCTOBER 2026, the fallback sweep: the first of them
                    # defaulted to False -- no disagreement -- when absent. A
                    # bool has no UNKNOWN, and compute_trend_readings writes it
                    # on every one of its returns, so it is read directly: a
                    # missing one is a defect, and the handler at the end of
                    # this function records it as one, with provenance and
                    # lineage.
                    "price_rsi_disagreement": bool(trend["price_rsi_disagreement"]),
                    "disagreement_direction": str(trend.get("disagreement_direction", "UNKNOWN")),
                },

                "structure": {
                    "regime": str(structure.get("regime", "UNKNOWN STRUCTURE")),
                    "sequence": str(structure.get("sequence", "UNKNOWN")),
                    "hvn": self._finite_or_nan(structure.get("hvn")),
                    "lvn": self._finite_or_nan(structure.get("lvn")),
                    "volume_sentiment": str(structure.get("volume_sentiment", "UNKNOWN VOLUME")),
                    # KIMI FINDING 5 ITEM 6, 6 September 2026. This default was
                    #
                    #     exit_data.get("current_price", 0.0)
                    #
                    # the consumer half of the fabrication fixed in
                    # structure.py this commit, on the same field: a structure
                    # block that carried no swing level got the current price
                    # written in as one, into the panel and into the decision
                    # log. It is reachable by the same composition as GLM F-7 --
                    # _validate_engine_output checks that "structure" is
                    # PRESENT, so an engine output whose structure block is {}
                    # passes validation and arrives here, where the default
                    # fires. An absent price level is NaN, which is what
                    # engine_core's own .get default on this field already
                    # uses and what panel_render prints as "not located".
                    "swing_struct": self._finite_or_nan(structure.get("swing_struct"))
                },

                "entry": {
                    # ROUND 6 (Meta Muse Spark 1.3), F3: zone_lower/zone_upper/
                    # distance_from_zone were float(entry.get(..., 0.0)) -- an
                    # absent zone became a located one at price zero, 0.00% away.
                    # panel_render.py already reads these three with a NaN
                    # default (its own "not located"/"not measured" handling),
                    # so this was the one place still capable of fabricating
                    # them.
                    "zone_lower": self._finite_or_nan(entry.get("zone_lower")),
                    "zone_upper": self._finite_or_nan(entry.get("zone_upper")),
                    # 13 OCTOBER 2026, the fallback sweep: the two signals and
                    # score_clipped defaulted to False, and every number in
                    # this block to 0.0, 1.0 or 100.0 -- a score, five
                    # sub-scores and a reconciliation nobody computed, and a
                    # STATUS of ACTIVE ENTRY ZONE. engine_core builds this
                    # section from calculate_entry_quality by subscript, and
                    # that function returns every key on all three of its
                    # returns, so none could fire. The booleans are read
                    # directly (a bool has no UNKNOWN); the numbers go through
                    # _finite_or_nan, the router's own value for an absent
                    # number; the status falls back to UNKNOWN.
                    "long_signal": bool(entry["long_signal"]),
                    "short_signal": bool(entry["short_signal"]),
                    # Work order F. An absent list is recorded as absent, not
                    # as an empty one: an empty list would read as "confirmed".
                    "long_signal_blockers": self._blocker_list(entry.get("long_signal_blockers")),
                    "short_signal_blockers": self._blocker_list(entry.get("short_signal_blockers")),
                    # Stage 3 of the redesign, 15 November 2026. Each is
                    # passed through as the engine measured it, None when it
                    # did not: a refusal label that is None is a side no gate
                    # refused, and the other four, the turnover the floor is
                    # read from among them, are None when not measured
                    # (`trigger` also when there is no side to read it for).
                    # None of them is given a value here.
                    "long_signal_refusal": self._optional_label(entry.get("long_signal_refusal")),
                    "short_signal_refusal": self._optional_label(entry.get("short_signal_refusal")),
                    "floor_pair": self._optional_label(entry.get("floor_pair")),
                    "floor_turnover": self._optional_number(entry.get("floor_turnover")),
                    "liquidity_floor": self._finite_or_nan(entry.get("liquidity_floor")),
                    "trigger": self._optional_flag(entry.get("trigger")),
                    "trigger_volume": self._optional_number(entry.get("trigger_volume")),
                    "trigger_volume_median": self._optional_number(entry.get("trigger_volume_median")),
                    # THE REDESIGN'S STAGE 4, 15 November 2026. Entry
                    # quality is D + H, and a part of it that could not be
                    # read makes the whole quality NOT MEASURED, which the
                    # engine spells None (models/entry_model.py). So `score`
                    # and the four numbers below go through
                    # _optional_number, which passes None through, and not
                    # _finite_or_nan, which would write NaN into the record
                    # for a value the engine already called None -- one
                    # value under two spellings, in the two places a reader
                    # compares (F8, one name for one meaning). `score` read
                    #
                    #     self._finite_or_nan(entry.get("score"))
                    #
                    # until this stage, when it could not be None.
                    "score": self._optional_number(entry.get("score")),
                    "distance_atr": self._optional_number(entry.get("distance_atr")),
                    "distance_pts": self._optional_number(entry.get("distance_pts")),
                    "hvn_distance_atr": self._optional_number(entry.get("hvn_distance_atr")),
                    "hvn_pts": self._optional_number(entry.get("hvn_pts")),
                    # The fact the AGGRESSIVE tier reads. None when the band
                    # was not available: a close has no position against a
                    # band nobody located, and _optional_flag never writes
                    # False for an absence.
                    "close_inside_band": self._optional_flag(entry.get("close_inside_band")),
                    # Entry 4, 20 December 2026: whether the HVN lies on the
                    # side's way to Target 1, the fact the HVN gate reads.
                    # None under NEUTRAL and when it was not measured.
                    "hvn_before_t1": self._optional_flag(entry.get("hvn_before_t1")),
                    "distance_from_zone": self._finite_or_nan(entry.get("distance_from_zone")),
                    "entry_status": str(entry.get("entry_status", "UNKNOWN")),

                    # 5 September 2026's reconciliation block stood here --
                    # ema_pos_pts, atr_dist_pts, vwma_pts, rsi_pts,
                    # struct_pts, base_score, component_max_points, the
                    # three multipliers, their product, scaled_score,
                    # score_ceiling and score_clipped. It was added because
                    # the panel printed five sub-scores and a total they did
                    # not add up to; the parts and the multipliers it
                    # explained are gone, and D + H is its own
                    # reconciliation. The warning the block carried still
                    # holds and is why `distance_atr` and the three beside
                    # it are named here: this method rebuilds the entry
                    # section field by field, so anything the engine adds
                    # and this list does not name is silently dropped
                    # before the panel or the decision log sees it.
                },

                "risk": {
                    # ROUND 6 (Meta Muse Spark 1.3), F3: atr_stop and targets
                    # were float(..., 0.0) -- an absent stop or target set
                    # became a real-looking price of zero. NaN-passthrough,
                    # consistent with the targets fallback above and
                    # structure.hvn/lvn.
                    "atr_stop": self._finite_or_nan(risk.get("atr_stop")),
                    "targets": tuple(self._finite_or_nan(t) for t in targets[:3]),
                    # GLM F-7 AS EXTENDED, 6 September 2026. This read
                    # bool(risk.get("risk_valid", True)) and wrote the
                    # invented True into the decision log and the panel, so
                    # the permanent record of a run on which risk was never
                    # assessed said risk passed.
                    #
                    # The contract still declares this bool rather than
                    # Optional[bool], and that is now a guarantee rather than
                    # a hope: _validate_engine_output above rejects an engine
                    # output whose risk block carries no verdict, so nothing
                    # reaching this assembly can produce None here. Declaring
                    # it Optional would have been the weaker fix --
                    # tests/test_decision_contract.py's _type_ok returns True
                    # for any Union, so the field would have stopped being
                    # type-checked at all.
                    "risk_valid": read_risk_verdict(risk),
                    "risk_reason": str(risk.get("risk_reason", "UNKNOWN")),
                    # ITEM 14 RE-AUDIT (Finding 5): risk_model.py's
                    # classify_risk_regime() always computed this; only its
                    # EXTREME-RISK/not boolean reached risk_valid above.
                    # DecisionModel now reads the regime itself to gate
                    # whether an AGGRESSIVE action label may be used --
                    # directional conviction is no longer the only thing
                    # deciding it.
                    "risk_regime": str(risk.get("risk_regime", "UNKNOWN RISK")),
                    # Entry 9, 20 December 2026: Target 1's distance after the
                    # round trip fee, the fact the floor reads -- None under
                    # NEUTRAL and when it was not measured, and negative when
                    # Target 1 lies on the wrong side -- and the floor and fee
                    # it is judged against.
                    "t1_net_pct": self._optional_number(risk.get("t1_net_pct")),
                    "t1_net_floor_pct": self._finite_or_nan(risk.get("t1_net_floor_pct")),
                    "round_trip_fee_pct": self._finite_or_nan(risk.get("round_trip_fee_pct")),
                    # SEQUENCE ITEM 13: the five position-sizing fields were
                    # removed here under Viktor's ruling of 29 August 2026.
                    # They were fed by engine_core.py from a placeholder
                    # 10,000 balance in config.py; both the computation and
                    # the constants are gone.
                    # THE REDESIGN'S STAGE 5, 15 November 2026. Eight more
                    # leaves stood here and are gone:
                    #
                    #     "confidence_score"       abs(bias.score)
                    #     "trade_quality_proposed" entry.score again
                    #     "validation_state"       the 70 / 45 bands
                    #     "validation_score"       50 +/- two deltas
                    #     "validation_note"        the two notes joined
                    #     "ev_r"                   a rescaling of confidence
                    #     "assumed_win_rate"       confidence, as a percent
                    #     "avg_reward_r"           AVG_REWARD_R, 2.0
                    #
                    # The first and the last three went with
                    # DecisionModel._compute_confidence and _compute_ev; the
                    # second is entry.score, which this object already
                    # carries; the three validation leaves went with
                    # core/engine_core.py's validation block, of which the
                    # macro note survives as the top-level macro_note below.
                },

                "exit": {
                    "action": final_action,
                    # ROUND 6 (Meta Muse Spark 1.3), F3: was
                    # float(exit_data.get("current_price", 0.0)) -- an absent
                    # price read as a real zero rather than not measured.
                    "current_price": self._finite_or_nan(exit_data.get("current_price"))
                },

                # C3 BUILD: advisory-only Exit Watch flags, passed straight
                # through from engine_core.py -- see exit_model.py's
                # build_exit_watch() for what feeds into this. Entry 33,
                # 5 December 2026: a list by the check at the top of this
                # method; one that was not was recorded as [] until then.
                "exit_watch": list(exit_watch),

                # SEQUENCE ITEM 9a: what this analysis was computed without,
                # and whether that blocks it from authorizing a trade.
                "degradation": {
                    "degraded": bool(degradation),
                    "missing_inputs": list(degradation),
                    "trading_authorized": not bool(degradation),
                },

                # BTC MARKET CONTEXT: engine_core.py's BTC-side analysis
                # (bias/regime/correlation/beta) -- reference only, never
                # changes BIAS/DECISION/confidence above. Until N5,
                # 9 October 2026, it was merged with DecisionModel's
                # BTC-adjusted confidence, which is gone.
                "btc_context": self._merge_btc_context(btc_context),

                "explanation": explanation,

                # SEQUENCE ITEM 12 (Item 5): what this run saw, passed
                # straight through from engine_core.
                "provenance": provenance,

                # AUDIT FINDING 7 (Item 6, Traceability): the walkable chain
                # from this decision back to the raw candles -- decision
                # components, normalized signals, raw signals, indicator values
                # at the decision bar, the validated-input hashes, and the
                # archive holding the input itself.
                "lineage": lineage_record,

                # Filled in below, after the log is written. Empty string means
                # nothing was logged, and the panel prints no claim.
                "decision_log_path": "",

                # AUDIT FINDING (2 September 2026): this was str(chart_path).
                # plot_engine_chart returns None when it could not write --
                # an unwritable directory, a matplotlib failure -- and
                # str(None) is the four-character string "None", which is
                # TRUTHY. panel_render gates the chart line on
                # `decision.get("chart_path") or ""`, so the gate passed and
                # the panel printed:
                #
                #     Chart saved to None
                #
                # naming a file that does not exist, in the same shape as the
                # trade-log claim sequence item 12 removed for being a claim
                # about a file nothing wrote.
                #
                # The convention was already here, two fields up:
                # decision_log_path uses "" to mean nothing was written and
                # the panel prints no claim. chart_path simply never followed
                # it. It does now.
                "chart_path": str(chart_path) if chart_path else ""
            }

        except Exception as e:
            logger.error(f"Failed to build decision object layout: {e}")
            # AUDIT, Item 6. Found by the Section 11 confirmation run on
            # 6 September 2026, and by neither reviewer: this record used to be
            # {symbol, timeframe, error} and nothing else, while the healthy
            # record beside it in the same log carries `lineage` and
            # `provenance` -- input_hashes, run_hash, and the flag saying
            # whether the run was pinned. decision_log.write() serialises
            # whatever it is handed, so every failed assembly stored a record
            # that cannot be traced to any input, inside the one item this
            # project raised to Critical.
            #
            # A run that failed still has a lineage. Losing the analysis is not
            # a reason to also lose the identity of the inputs that produced
            # it -- that is the difference between a defect and a defect nobody
            # can reconstruct. Both names are already normalised to dicts above
            # the try, so they are defined here however the assembly failed.
            #
            # Entry 79, 22 December 2026: the record is the failure log's now,
            # not the decision log's, and write_failure() keeps both of them.
            return {
                "symbol": symbol,
                "timeframe": timeframe,
                "error": f"Decision object construction failed: {str(e)}",
                "provenance": provenance,
                "lineage": lineage_record,
            }

    @staticmethod
    def _blocker_list(value: Any) -> List[str]:
        """Work order F: a signal's blocker list, or a named absence."""
        if isinstance(value, list):
            return [str(v) for v in value]
        return ["the confirmation signal was not computed on this run"]

    @staticmethod
    def _optional_label(value: Any) -> Optional[str]:
        """A label the producer may not have: a string, or None."""
        return value if isinstance(value, str) else None

    @staticmethod
    def _optional_flag(value: Any) -> Optional[bool]:
        """True or False as measured; None for anything else, never False."""
        return value if isinstance(value, bool) else None

    @staticmethod
    def _finite_or_nan(value: Any) -> float:
        """Measurement level: None/non-finite -> NaN; real finite kept. Sweep 1-5."""
        if value is None:
            return float("nan")
        try:
            number = float(value)
        except (TypeError, ValueError):
            return float("nan")
        return number if math.isfinite(number) else float("nan")

    @staticmethod
    def _optional_number(value: Any) -> Optional[float]:
        """
        A quantity the producer may legitimately not have, passed through
        rather than replaced.

        KIMI ROUND 4, FINDING 1 (Major), confirmed end to end by the Section 11
        run on 6 September 2026 before this fix was written. The two call sites
        below read

            float(btc_context.get("correlation", 0.0))

        which looks like a default for a missing key and is not one. The key is
        always present: engine_core writes it with the value None when the
        quantity could not be measured (engine_core.py 771-788, the same
        spelling that file already uses for atr -- and for structural_level
        until finding 6, 27 September 2026 -- and the
        one that serialises to JSON null). So the default never fired,
        float(None) raised TypeError, and _build_decision_object's broad except
        turned a complete and correct AERO analysis into an error dict because
        an OPTIONAL Bitcoin number was unavailable. Two indexes sharing no
        timestamps is enough to reach it: one candle closing between two API
        calls, an exchange gap, a stale feed.

        None is returned rather than 0.0 deliberately. A correlation of 0.00 is
        a measurement -- it is what a real pair of independent assets produces
        -- so substituting it would report a finding the engine does not have.
        That is the defect this codebase already removed from btc_context.py's
        (0.0, 0.0, 0), from trend_health's 50.0 and from RSI's 50.0, and
        reintroducing it at the merge would put it back one layer down.

        panel_render (its _correlation_lines) and decision_model (its
        correlation_measured test) both already read None as "not measured".
        This is the third module agreeing with them instead of crashing on
        them.

        NOT changed, and stated rather than left to be found: the other fields
        in the merge below still carry invented defaults -- "NEUTRAL",
        "NORMAL", 0.0 for trend_health. They are not covered here because they
        are not optional measurements; engine_core computes them
        unconditionally. That is the same "the producer always sets it"
        argument that was made about this line and was wrong, so it is recorded
        as an open question rather than as a guarantee.
        """
        if value is None:
            return None
        try:
            number = float(value)
        except (TypeError, ValueError):
            return None
        return number if math.isfinite(number) else None

    def _merge_btc_context(
        self,
        btc_context: Optional[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        engine_core.py's BTC-side analysis (bias/regime/volatility/
        correlation/beta), as one dict for panel_render.py and the record.

        N5, 9 October 2026. Until then this merged that analysis with
        DecisionModel's BTC-adjusted confidence, and the block was available
        only when both were. The adjustment is gone (Viktor's ruling of
        5 October, point 7: Bitcoin is reference only), so there is one
        source, and whether the block is available is engine_core's answer
        alone. The name is kept: the audit reports, HISTORY and DECISIONS
        cite it.
        """
        btc_context = btc_context if isinstance(btc_context, dict) else {}

        if not btc_context.get("available"):
            return {"available": False}

        # 13 OCTOBER 2026, the fallback sweep: broad_market_stress and
        # degraded_inputs defaulted to False and [] -- no stress, nothing
        # degraded -- and correlation_label to WEAK / NO CLEAR RELATIONSHIP,
        # a reading of a correlation nobody measured. engine_core writes
        # every key of an available block in one literal, so none could fire.
        # The two with no UNKNOWN are read directly; the label falls back to
        # btc_context.NOT_MEASURED_LABEL, the panel's own value for it.
        # A missing key is a defect in the BTC block, and a defect there
        # makes the block unavailable -- what engine_core does with any BTC
        # failure -- rather than turning a complete analysis of the asset
        # into an error, which is how an optional Bitcoin field once did
        # exactly that (KIMI ROUND 4, FINDING 1, below). Bitcoin is
        # reference only (Viktor's ruling, 5 October 2026, point 7).
        # Entry 47, 16 December 2026: None is carried as None. It is
        # classify_stress's "not measured", and bool(None) is False, the calm
        # market the function no longer reports for it.
        try:
            broad_market_stress = btc_context["broad_market_stress"]
            if broad_market_stress is not None:
                broad_market_stress = bool(broad_market_stress)
            degraded_inputs = list(btc_context["degraded_inputs"])
        except (KeyError, TypeError) as e:
            logger.warning(f"BTC context block is missing a field ({e}); "
                           f"reported as unavailable")
            return {"available": False}

        return {
            "available": True,
            "raw": str(btc_context.get("raw", "UNKNOWN")),
            "detailed": str(btc_context.get("detailed", "UNKNOWN")),
            "regime": str(btc_context.get("regime", "UNKNOWN STRUCTURE")),
            "volatility": str(btc_context.get("volatility", "UNKNOWN")),
            # Stage 5, 15 November 2026: "trend_health" stood here, BTC's own
            # score. It went with the score itself (the record is in
            # indicators/trend_readings.py); this block keeps BTC's direction,
            # regime, volatility and the correlation readings.
            # KIMI ROUND 4, FINDING 1 -- see _optional_number below. These two
            # were float(...get(key, 0.0)) and raised TypeError on the value
            # engine_core actually writes.
            "correlation": self._optional_number(btc_context.get("correlation")),
            "correlation_label": str(btc_context.get(
                "correlation_label", btc_context_module.NOT_MEASURED_LABEL)),
            "beta": self._optional_number(btc_context.get("beta")),
            "broad_market_stress": broad_market_stress,
            "n_observations": int(btc_context.get("n_observations", 0) or 0),
            # N5, 9 October 2026: "btc_adjusted_confidence" and "reasons"
            # stood here, both from the BTC-adjusted confidence.
            # RULING, 12 September 2026 (Viktor). Carried through for the
            # decision log's sake, same as every other btc_context field
            # here -- never read by panel_render.py, never fed into the
            # top-level `degradation` block.
            "degraded_inputs": degraded_inputs,
        }