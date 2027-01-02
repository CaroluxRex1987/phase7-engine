"""
Finding 16 -- decisions are made on closed candles.

Ruled by Viktor, 26 September 2026 (docs/PHASE7_DECISIONS.md, "Ruling, 26
September 2026 -- decisions are made on closed candles (finding 16)"):

  1. Decisions are made on closed candles only, on every series the engine
     fetches.
  2. Nothing that decides reads the forming candle. The panel shows the live
     price on one line, labelled as information only, with its distance from
     the decision candle's close.
  3. Staleness is measured from the decision candle's close time. A series
     fails unless its decision candle is the latest one that should have
     closed, allowing a short grace for exchange delay; inside the grace the
     run fails rather than deciding on the previous candle (the reading
     Viktor confirmed on 26 September 2026).
  4. The decision log records, for each series, the decision candle's open
     time and whether a forming candle was dropped.

Before the fix, data/data_fetcher.py kept every row, so the close, the volume
and every indicator at the decision bar came from the candle still forming.

THE MOVE TO OKX, 27 December 2026 (DECISIONS, "Decision, 27 December 2026 --
how OKX's candles are read ..."). OKX marks a candle as closed or still
forming, where MEXC sent the time it ends. So the clock's answer is held to
the exchange's: a candle that has ended and has no mark is not yet final, and
the run is refused as it is inside the grace. The replies are
tests/made_up_okx.py's.

Fixture-free on purpose: run_tests.py calls every test_* with no arguments, and
every fetch passes its own `now`. Nothing touches the network or logs/.
"""

import json
import os
import re

import pandas as pd

import made_up_okx as okx
from data import validation
from data.data_fetcher import DataFetcher

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
PINNED_DIR = os.path.join(TESTS_DIR, "fixtures", "pinned")
GOLDEN = os.path.join(TESTS_DIR, "fixtures", "golden_decision.json")

STEP_MS = 4 * 60 * 60 * 1000
# A 4h boundary: 2026-09-26 16:00:00 UTC.
BOUNDARY = pd.Timestamp("2026-09-26 16:00:00")
BOUNDARY_MS = int(BOUNDARY.value // 1_000_000)

CLOSED_CLOSE = "1.05"
FORMING_CLOSE = "1.20"


def _rows(last_open_ms, n=30, forming_open_ms=None, unmarked=()):
    """
    n regular 4h candles, oldest first, the last opening at last_open_ms.
    Every candle closes at CLOSED_CLOSE, except the one opening at
    forming_open_ms, which closes at FORMING_CLOSE and has no mark -- so a
    test can tell which candle a price came from. Each opens at the close
    before it. `unmarked` takes the mark off the candles that open at the
    times it names.
    """
    out = []
    previous_close = CLOSED_CLOSE
    for i in range(n):
        open_ms = last_open_ms - (n - 1 - i) * STEP_MS
        forming = open_ms == forming_open_ms
        close = FORMING_CLOSE if forming else CLOSED_CLOSE
        out.append(okx.candle(open_ms, previous_close, "1.30", "0.90", close,
                              "100", "105", closed=not (forming or open_ms in unmarked)))
        previous_close = close
    return out


def _fetch(rows, now, limit=None):
    with okx.serving({("TEST-USDT", "4H"): rows}):
        return DataFetcher().fetch_ohlc("TESTUSDT", "4h", limit=limit or len(rows), now=now)


# --- 1. the forming candle leaves the frame ----------------------------------

def test_the_forming_candle_is_dropped_and_its_close_is_not_the_decision_close():
    now = BOUNDARY + pd.Timedelta(hours=1)
    rows = _rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS)
    out = _fetch(rows, now)
    assert not isinstance(out, dict), out
    assert len(out) == 29, len(out)
    assert out.index[-1] == BOUNDARY - pd.Timedelta(hours=4), out.index[-1]
    assert out["close"].iloc[-1] == float(CLOSED_CLOSE), (
        "the decision close is the forming candle's close -- finding 16"
    )
    candles = out.attrs["candles"]
    assert candles["basis"] == "live"
    assert candles["forming_candles_dropped"] == 1
    assert candles["live_price"] == float(FORMING_CLOSE)
    assert list(out.columns) == ["open", "high", "low", "close", "volume",
                                 "quote_volume"], (
        "the mark must not leave the fetcher; quote_volume does, since "
        "stage 1 of the redesign"
    )


def test_no_candle_is_dropped_when_the_exchange_has_not_opened_one():
    now = BOUNDARY + pd.Timedelta(minutes=5)
    rows = _rows(BOUNDARY_MS - STEP_MS)          # ends with the candle closing at BOUNDARY
    out = _fetch(rows, now)
    assert not isinstance(out, dict), out
    assert len(out) == 30
    assert out.attrs["candles"]["forming_candles_dropped"] == 0
    assert out.attrs["candles"]["live_price"] is None


def test_two_candles_are_dropped_when_this_clock_is_a_little_behind():
    """
    Three seconds before the boundary by this machine's clock, the exchange has
    already opened the next candle: the candle closing at the boundary, which
    the exchange has marked as closed, and the one opening at it are both still
    forming here.
    """
    now = BOUNDARY - pd.Timedelta(seconds=3)
    rows = _rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS)
    out = _fetch(rows, now)
    assert not isinstance(out, dict), out
    assert out.attrs["candles"]["forming_candles_dropped"] == 2
    assert out.index[-1] == BOUNDARY - pd.Timedelta(hours=8)
    assert out.attrs["candles"]["live_price"] == float(FORMING_CLOSE)


def test_a_future_dated_candle_is_not_dropped_out_of_sight():
    """
    Finding 25 must survive the drop: a candle opening more than one bar after
    now is a timestamp or clock defect, not a forming candle, and dropping it
    would hide the defect.
    """
    now = BOUNDARY
    rows = _rows(BOUNDARY_MS + 2 * STEP_MS)
    out = _fetch(rows, now)
    assert isinstance(out, dict) and "future-dated data" in out["error"], out


# --- 3. staleness from the close, with the grace -----------------------------

def test_a_run_inside_the_grace_fails_rather_than_deciding_on_the_previous_candle():
    now = BOUNDARY + pd.Timedelta(seconds=30)
    rows = _rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS)
    out = _fetch(rows, now)
    assert isinstance(out, dict) and "not yet final" in out["error"], out


def test_a_run_just_after_the_grace_decides_on_the_candle_that_closed():
    now = BOUNDARY + pd.Timedelta(seconds=validation.FINALITY_GRACE_SECONDS + 1)
    rows = _rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS)
    out = _fetch(rows, now)
    assert not isinstance(out, dict), out
    assert out.index[-1] == BOUNDARY - pd.Timedelta(hours=4)


def test_a_missing_latest_candle_is_stale():
    """The candle closing at BOUNDARY should be there five minutes later."""
    now = BOUNDARY + pd.Timedelta(minutes=5)
    rows = _rows(BOUNDARY_MS - 2 * STEP_MS)      # ends with the candle closing at BOUNDARY - 4h
    out = _fetch(rows, now)
    assert isinstance(out, dict) and "stale data" in out["error"], out


def test_the_grace_is_sixty_seconds():
    assert validation.FINALITY_GRACE_SECONDS == 60
    assert not hasattr(validation, "STALE_AFTER_BARS"), (
        "the three-bars-from-the-open allowance is replaced, not kept beside"
    )


# --- the exchange's own mark ---------------------------------------------------

def test_a_candle_that_has_ended_and_has_no_mark_is_refused_as_not_yet_final():
    """
    Ten minutes after the close, long past the grace, and OKX has not closed
    the candle. The clock alone would decide on it. The refusal is in the
    grace's words, so docs/build/count_forward_measurement.py counts it as one
    and reads the candle's close from it.
    """
    now = BOUNDARY + pd.Timedelta(minutes=10)
    last_closed = BOUNDARY_MS - STEP_MS
    out = _fetch(_rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS, unmarked={last_closed}), now)
    assert isinstance(out, dict), "decided on a candle the exchange had not closed"
    assert "not yet final" in out["error"], out["error"]
    assert "has not marked it as closed" in out["error"], out["error"]
    assert re.search(r"the last candle closed at 2026-09-26 16:00:00 \(UTC\)", out["error"]), (
        out["error"])
    # The control: the same reply with the mark on.
    out = _fetch(_rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS), now)
    assert not isinstance(out, dict), out
    assert out.attrs["candles"]["exchange_marked_closed"] is True


def test_an_unmarked_candle_further_back_is_a_broken_reply():
    now = BOUNDARY + pd.Timedelta(hours=1)
    out = _fetch(_rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS,
                       unmarked={BOUNDARY_MS - 5 * STEP_MS}), now)
    assert isinstance(out, dict), out
    assert "cannot be decided from this reply" in out["error"], out["error"]
    assert "2026-09-25 20:00:00" in out["error"], out["error"]
    assert "not yet final" not in out["error"], "counted as a refusal, and it is not one"


def test_a_clock_behind_the_exchange_by_more_than_the_grace_is_refused():
    """
    The exchange has closed a candle that by this clock has minutes left. Until
    the move the engine would have decided on the candle before it and called
    it the last one.
    """
    rows = _rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS)
    out = _fetch(rows, BOUNDARY - pd.Timedelta(seconds=validation.FINALITY_GRACE_SECONDS + 1))
    assert isinstance(out, dict) and "The clock is behind" in out["error"], out
    out = _fetch(rows, BOUNDARY - pd.Timedelta(seconds=validation.FINALITY_GRACE_SECONDS))
    assert not isinstance(out, dict), out


def test_a_mark_that_is_neither_is_a_malformed_reply():
    now = BOUNDARY + pd.Timedelta(hours=1)
    for mark in ("2", "", None, 1):
        rows = _rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS)
        rows[7][8] = mark
        out = _fetch(rows, now)
        assert isinstance(out, dict) and "neither '0' nor '1'" in out["error"], (mark, out)


# --- pinned data --------------------------------------------------------------

def test_pinned_data_records_that_the_question_cannot_be_asked():
    DataFetcher.set_pinned_source(PINNED_DIR)
    try:
        df = DataFetcher().get_tf("AEROUSDT", "4h", limit=450)
    finally:
        DataFetcher.clear_pinned_source()
    assert "fetch_error" not in df.attrs, df.attrs
    candles = df.attrs["candles"]
    assert candles["basis"] == "pinned"
    assert candles["forming_candles_dropped"] is None, (
        "a pinned file carries no fetch time: 'dropped none' would be a claim"
    )
    assert candles["live_price"] is None
    assert candles["exchange_marked_closed"] is None
    assert len(df) == 450


# --- 4. the record ------------------------------------------------------------

def test_the_decision_candle_is_read_from_the_frame_the_fetcher_returned():
    # core.engine_core imports the indicators, which import pandas_ta at
    # module scope. Skipped without it, as the golden tests are.
    import pytest
    pytest.importorskip("pandas_ta")
    from core.engine_core import Phase7Engine

    now = BOUNDARY + pd.Timedelta(hours=1)
    df = _fetch(_rows(BOUNDARY_MS, forming_open_ms=BOUNDARY_MS), now)
    rec = Phase7Engine._decision_candle(df, "4h")
    assert rec == {
        "open_time": str(BOUNDARY - pd.Timedelta(hours=4)),
        "close_time": str(BOUNDARY),
        "exchange_marked_closed": True,
        "forming_candles_dropped": 1,
        "live_price": float(FORMING_CLOSE),
        "basis": "live",
    }, rec
    assert Phase7Engine._decision_candle(None, "4h") is None


def test_the_golden_record_carries_a_decision_candle_for_every_series():
    with open(GOLDEN) as f:
        golden = json.load(f)
    candles = golden["provenance"]["decision_candles"]
    assert sorted(candles) == ["btc", "floor", "macro", "struct"], candles
    for name, rec in candles.items():
        assert rec["basis"] == "pinned", (name, rec)
        assert rec["forming_candles_dropped"] is None, (name, rec)
        assert rec["open_time"] == golden["lineage"]["inputs"][name]["last_candle"], (
            name, rec)


# --- 2. the panel -------------------------------------------------------------

def _panel(provenance, current_price=0.80):
    from core.panel_render import render_panel
    return render_panel({
        "symbol": "TESTUSDT", "timeframe": "4h",
        "bias": {"raw": "NEUTRAL"}, "trend": {}, "structure": {}, "entry": {},
        "risk": {}, "exit": {"current_price": current_price},
        "provenance": provenance,
    })


def _line(panel, prefix):
    lines = [ln for ln in panel.splitlines() if ln.lstrip().startswith(prefix)]
    assert len(lines) == 1, (prefix, lines)
    return lines[0]


def test_the_panel_shows_the_live_price_as_information_only():
    panel = _panel({"decision_candles": {"struct": {
        "open_time": "2026-09-26 12:00:00", "live_price": 0.84, "basis": "live"}}})
    decision = _line(panel, "DECISION CLOSE")
    live = _line(panel, "CURRENT PRICE")
    assert "$0.8000" in decision and "2026-09-26 12:00:00" in decision, decision
    assert "$0.8400" not in decision, "the live price leaked into the decision line"
    assert "$0.8400" in live and "information only" in live, live
    assert "+5.00% from the decision close" in live, live


def test_the_panel_says_why_there_is_no_live_price():
    pinned = _line(_panel({"decision_candles": {"struct": {
        "open_time": "2025-03-16 20:00:00", "live_price": None, "basis": "pinned"}}}),
        "CURRENT PRICE")
    assert "pinned" in pinned and "$" not in pinned, pinned
    none_sent = _line(_panel({"decision_candles": {"struct": {
        "open_time": "2026-09-26 12:00:00", "live_price": None, "basis": "live"}}}),
        "CURRENT PRICE")
    assert "no forming candle" in none_sent and "$" not in none_sent, none_sent
    unread = _line(_panel({"decision_candles": {"struct": {
        "open_time": "2026-09-26 12:00:00", "live_price": None, "basis": "live",
        "forming_candles_dropped": 1}}}), "CURRENT PRICE")
    assert "without a price that can be read" in unread and "$" not in unread, unread
    absent = _line(_panel({}), "CURRENT PRICE")
    assert "not available" in absent and "$" not in absent, absent
