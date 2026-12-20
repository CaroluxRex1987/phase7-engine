"""
Entry 72 -- DECISIONS, "Ruling, 18 December 2026 -- entry 72: an unmeasured
direction keeps the last measured bias as the prior ...".

1. When no direction could be read, the engine keeps the last measured bias
   as the next run's prior and prints no bias change for that run.
2. A change reported after one or more unmeasured runs says "since the last
   measured run", not "since the last run".

Until this patch such a run saved NEUTRAL -- the word for "no side" -- as the
next run's prior, printed a change to it, and the next run printed a change
from it: two changes nobody measured.

The engine path forces an unmeasured direction by making engine_core's
direction_from_emas answer None, which is what it answers when EMA50's slope,
EMA_20 or EMA_50 cannot be read at the decision bar.

No fixtures and no pytest import outside the skip: run_tests.py calls each
test with no arguments (entry 35).
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

from models.exit_model import (build_exit_watch, unmeasured_runs_in,
                               UNMEASURED_RUNS_KEY)


def _skip_without_pandas_ta():
    try:
        import pandas_ta  # noqa: F401
    except ImportError:
        import pytest
        pytest.skip("pandas_ta not installed")


def _flags(raw, prior, measured=True):
    return build_exit_watch(
        trend={}, structure={}, bias={"raw": raw}, current_price=1.0,
        supertrend_direction=None, target_t1=0.0, prior_state=prior,
        direction_measured=measured)


def _changes(flags):
    return [f for f in flags if f.startswith("Bias state changed")]


# --- Exit Watch -------------------------------------------------------------------

def test_an_unmeasured_run_prints_no_change():
    assert _changes(_flags("NEUTRAL", {"raw_bias": "BULLISH"}, measured=False)) == []


def test_a_change_with_nothing_unmeasured_between_is_since_the_last_run():
    assert _changes(_flags("BEARISH", {"raw_bias": "BULLISH",
                                       UNMEASURED_RUNS_KEY: 0})) == [
        "Bias state changed from BULLISH to BEARISH since the last run."]
    # a state file from before entry 72 has no count, and means the same
    assert _changes(_flags("BEARISH", {"raw_bias": "BULLISH"})) == [
        "Bias state changed from BULLISH to BEARISH since the last run."]


def test_a_change_after_unmeasured_runs_is_since_the_last_measured_run():
    assert _changes(_flags("BEARISH", {"raw_bias": "BULLISH",
                                       UNMEASURED_RUNS_KEY: 2})) == [
        "Bias state changed from BULLISH to BEARISH since the last measured run."]


def test_the_count_is_read_safely():
    for state, count in (({}, 0), (None, 0), ({UNMEASURED_RUNS_KEY: 3}, 3),
                         ({UNMEASURED_RUNS_KEY: -1}, 0),
                         ({UNMEASURED_RUNS_KEY: True}, 0),
                         ({UNMEASURED_RUNS_KEY: 1.0}, 0),
                         ({UNMEASURED_RUNS_KEY: "2"}, 0)):
        assert unmeasured_runs_in(state) == count, (state, count)


# --- the engine path: the state it saves and what the next run says -----------

def _run_with_direction(prior, measured):
    import core.engine_core as engine_core
    import test_golden_path as golden

    original = engine_core.direction_from_emas
    try:
        if not measured:
            engine_core.direction_from_emas = lambda *args, **kwargs: None
        decision = golden._run(seed=prior)
    finally:
        engine_core.direction_from_emas = original
    with open(golden._state_path()) as handle:
        state = json.load(handle)
    return decision, state


def test_an_unmeasured_run_keeps_the_prior_and_counts_itself():
    _skip_without_pandas_ta()
    decision, state = _run_with_direction({"raw_bias": "BEARISH"}, measured=False)
    assert decision["bias"]["raw"] == "NEUTRAL"
    assert decision["lineage"]["direction"].get("result") is None, decision["lineage"]["direction"]
    assert _changes(decision["exit_watch"]) == [], decision["exit_watch"]
    assert state["raw_bias"] == "BEARISH", state
    assert state[UNMEASURED_RUNS_KEY] == 1, state


def test_a_second_unmeasured_run_counts_two():
    _skip_without_pandas_ta()
    _, state = _run_with_direction({"raw_bias": "BEARISH", UNMEASURED_RUNS_KEY: 1},
                                   measured=False)
    assert state["raw_bias"] == "BEARISH" and state[UNMEASURED_RUNS_KEY] == 2, state


def test_with_no_prior_an_unmeasured_run_saves_no_bias():
    _skip_without_pandas_ta()
    _, state = _run_with_direction(None, measured=False)
    assert state["raw_bias"] is None and state[UNMEASURED_RUNS_KEY] == 1, state


def test_the_next_measured_run_says_since_the_last_measured_run_and_resets():
    _skip_without_pandas_ta()
    decision, state = _run_with_direction(
        {"raw_bias": "BEARISH", UNMEASURED_RUNS_KEY: 1}, measured=True)
    assert decision["bias"]["raw"] == "BULLISH"
    assert _changes(decision["exit_watch"]) == [
        "Bias state changed from BEARISH to BULLISH since the last measured run."]
    assert state["raw_bias"] == "BULLISH" and state[UNMEASURED_RUNS_KEY] == 0, state
