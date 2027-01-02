"""
Entry 2: a candle that is possible and still wrong is read for.

RULED 17 DECEMBER 2026 (Viktor's, by agreeing to Claude's suggestion;
docs/PHASE7_DECISIONS.md, "Ruling, 17 December 2026 -- entry 2 ..."). Until then
data/validation.py rejected, on price, NaN, inf, non-positive values and
impossible candles, and nothing else: a wrong price that still made a possible
candle reached every indicator unaltered, and since finding 7 nothing
downstream erased it either. Three checks, and what each may claim:

  1. every candle opens at the close before it (data/data_fetcher.py), live
     data only, because how close the two lie is the exchange's. The candle
     still forming confirms the decision candle's close;
  2. turnover divided by volume lies between the low and the high
     (data/validation.py). True of any market, to the rounding of the two;
  3. a range over 5 times the usual on under 2 times the usual volume, in the
     last 20 candles, degrades the run (indicators/indicators.py). A judgement,
     so it rejects nothing, and for the asset's own 4h candles alone.

The numbers they were ruled on, and what they refused of the real candles
(none), are in the ruling's entry. The candles themselves are not in the
repository, so nothing here repeats that measurement.

THE MOVE TO OKX, 27 December 2026 (DECISIONS, "Decision, 27 December 2026 --
how OKX's candles are read ..."). The first check was exact while the candles
were MEXC's, which wrote the open and the close before it as one number. OKX's
candles open up to 0.3% off, so it allows one percent, and a wrong close nearer
than that is no longer seen by it. The other two are as they were. The replies
are tests/made_up_okx.py's.

No fixtures, per run_tests.py. The tests of the third check and of the engine
path need pandas_ta.
"""

import contextlib
import io
import os
import shutil
import sys
import tempfile

import pandas as pd
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import made_up_okx as okx
from data import validation
from data.data_fetcher import CHAIN_TOLERANCE_PCT, DataFetcher
from data.validation import validate_ohlcv

HERE = os.path.dirname(os.path.abspath(__file__))
PINNED_BTC = os.path.join(HERE, "fixtures", "pinned", "BTCUSDT_4h.csv")

STEP = pd.Timedelta(hours=4)
BOUNDARY = pd.Timestamp("2026-12-17 16:00:00")
NOW = BOUNDARY + pd.Timedelta(minutes=5)


def _replies(n=30, forming=True):
    """
    n closed 4h candles, the last closing at BOUNDARY, and the one forming,
    oldest first. Prices walk 1.00, 1.01, 1.02 ... and each opens at the close
    before it.
    """
    rows = []
    for i in range(n + (1 if forming else 0)):
        low, high = 1.00 + 0.01 * i, 1.01 + 0.01 * i
        rows.append(okx.candle(BOUNDARY - (n - i) * STEP, f"{low:.2f}", f"{high + 0.01:.2f}",
                               f"{low - 0.01:.2f}", f"{high:.2f}", "100.00",
                               f"{100 * (low + high) / 2:.4f}", closed=i < n))
    return rows


def _fetch(rows):
    with okx.serving({("TEST-USDT", "4H"): rows}):
        return DataFetcher().fetch_ohlc("TESTUSDT", "4h", limit=len(rows), now=NOW)


def _error(rows):
    out = _fetch(rows)
    assert isinstance(out, dict) and "error" in out, out
    return out["error"]


# --- 1. each candle opens at the close before it -----------------------------

def test_candles_that_open_where_the_one_before_closed_are_accepted():
    """The control for every refusal below."""
    out = _fetch(_replies())
    assert not isinstance(out, dict), out
    assert len(out) == 30


def test_a_candle_that_opens_away_from_the_close_before_it_is_refused():
    """
    A close that is wrong and still inside its candle. Everything the engine
    checked before entry 2 accepts this candle.
    """
    rows = _replies()
    rows[12][4] = "1.115"                      # recorded 1.13; its low is 1.11
    error = _error(rows)
    assert "open more than 1% from where the candle before closed" in error, error
    assert str(BOUNDARY - 17 * STEP) in error, error
    assert "at 1.13, after a close of 1.115" in error, error
    assert "still forming" not in error, error


def test_a_wrong_close_nearer_than_that_is_no_longer_seen():
    """
    What the move cost: on MEXC this one was refused, by an exact comparison.
    Written as a test so that the limit is stated where the check is held.
    """
    rows = _replies()
    rows[12][4] = "1.12"                       # recorded 1.13, 0.9% away
    out = _fetch(rows)
    assert not isinstance(out, dict), out
    assert 1.12 in set(out["close"])


def test_the_line_is_over_one_percent_and_not_at_it():
    """Above and below the last close, on candles whose own prices allow it."""
    def fetched(open_):
        rows = [okx.candle(BOUNDARY - (30 - i) * STEP, 100, 105, 95, 100, 10, 1000,
                           closed=i < 30) for i in range(31)]
        rows[13][1] = repr(float(open_))
        return _fetch(rows)

    assert CHAIN_TOLERANCE_PCT == 1.0
    for open_ in (101, 99, 100.31):            # the last: as far as OKX's own have been
        assert not isinstance(fetched(open_), dict), open_
    for open_ in (101.01, 98.99):
        out = fetched(open_)
        assert isinstance(out, dict) and "open more than 1% from" in out["error"], (open_, out)


def test_the_forming_candle_confirms_the_decision_candles_close():
    """
    The decision close has no later closed candle to confirm it. The candle
    forming now opened near it, so a wrong one is seen, and said to be that.
    """
    rows = _replies()
    rows[29][4] = "1.285"                      # recorded 1.30; its low is 1.28
    error = _error(rows)
    assert "at 1.3, after a close of 1.285" in error, error
    assert "the close in doubt is the decision candle's" in error, error


def test_a_decision_close_nothing_confirms_is_still_decided_on():
    """
    No forming candle in the reply: the close cannot be confirmed, and the
    record's forming_candles_dropped, 0, is what says so.
    """
    rows = _replies(forming=False)
    rows[29][4] = "1.285"
    out = _fetch(rows)
    assert not isinstance(out, dict), out
    assert out.attrs["candles"]["forming_candles_dropped"] == 0


def test_a_forming_candle_without_a_readable_open_confirms_nothing_and_is_refused():
    """
    2 January 2027. NaN is over no tolerance, so the
    comparison let it pass where it refused every wrong number. Its other
    fields are not asked: nothing that decides reads them.
    """
    for unreadable in (None, "NaN", "Infinity"):
        rows = _replies()
        rows[30][1] = unreadable
        error = _error(rows)
        assert "came without an open that can be read" in error, (unreadable, error)
        assert str(BOUNDARY) in error and "close of 1.3." in error, error
    rows = _replies()
    rows[30][2] = rows[30][3] = rows[30][4] = None
    assert not isinstance(_fetch(rows), dict)


def test_a_missing_candle_is_named_as_missing_and_not_as_a_broken_chain():
    """Each defect validation names also breaks the chain; its name comes first."""
    rows = _replies()
    del rows[12]
    error = _error(rows)
    assert "irregular interval" in error, error
    assert "from where the candle before closed" not in error, error


def test_a_pinned_file_is_not_held_to_how_okx_writes_a_candle():
    """
    How close the two lie was read on OKX, and a pinned file need not be OKX's.
    The golden test's own BTC series does not follow it.
    """
    tmp = tempfile.mkdtemp(prefix="phase7_entry2_")
    try:
        rows = [[okx.ms(BOUNDARY + i * STEP), 1.00, 1.30, 0.90, 1.05, 100]
                for i in range(30)]
        pd.DataFrame(rows, columns=["timestamp", "open", "high", "low", "close",
                                    "volume"]).to_csv(
            os.path.join(tmp, "TESTUSDT_4h.csv"), index=False)
        DataFetcher.set_pinned_source(tmp)
        df = DataFetcher().get_tf("TESTUSDT", "4h")
    finally:
        DataFetcher.clear_pinned_source()
        shutil.rmtree(tmp, ignore_errors=True)
    assert df.attrs.get("fetch_error") is None, df.attrs.get("fetch_error")


# --- 2. turnover against the prices ------------------------------------------

def _frame(**changed):
    """Thirty candles of 100 units between 0.90 and 1.10, one of them changed."""
    index = pd.date_range("2026-12-01", periods=30, freq="4h")
    df = pd.DataFrame({"open": 1.0, "high": 1.10, "low": 0.90, "close": 1.0,
                       "volume": 100.0, "quote_volume": 100.0}, index=index)
    for column, value in changed.items():
        df.loc[index[7], column] = value
    return df


def test_an_average_price_outside_the_candle_is_refused():
    for changed in ({"volume": 120.0}, {"volume": 80.0},
                    {"quote_volume": 115.0}, {"quote_volume": 85.0}):
        reason = validate_ohlcv(_frame(**changed), timeframe="4h")
        assert reason and "turnover does not fit their prices" in reason, (
            changed, reason)
        assert "first at index 7" in reason, reason


def test_a_whole_candle_at_the_wrong_price_is_refused():
    """Its four prices agree with each other; its turnover does not."""
    wrong = {c: v * 1.25 for c, v in
             (("open", 1.0), ("high", 1.10), ("low", 0.90), ("close", 1.0))}
    reason = validate_ohlcv(_frame(**wrong), timeframe="4h")
    assert reason and "turnover does not fit their prices" in reason, reason


def test_an_average_price_at_either_end_of_the_candle_is_accepted():
    for turnover in (90.0, 110.0):
        assert validate_ohlcv(_frame(quote_volume=turnover), timeframe="4h") is None


def test_the_rounding_of_a_thin_candle_is_not_a_defect():
    """
    3.004 units all traded at the low, 0.90, and the volume sent as 3.00: the
    average reads 0.9012, inside. Sent as 3.01 for 3.0051 units it reads
    0.8985, under the low, and is rounding; a turnover a tenth lower is not.
    """
    assert validation.ROUNDING_STEP == 0.01
    for volume, units in ((3.00, 3.004), (3.01, 3.0051)):
        df = _frame(volume=volume, quote_volume=round(units * 0.90, 4))
        assert validate_ohlcv(df, timeframe="4h") is None, (volume, units)
    df = _frame(volume=3.01, quote_volume=round(3.0051 * 0.81, 4))
    assert validate_ohlcv(df, timeframe="4h") is not None


def test_volume_and_turnover_come_together_or_not_at_all():
    assert validate_ohlcv(_frame(volume=0.0, quote_volume=0.0), timeframe="4h") is None
    for changed in ({"quote_volume": 0.0}, {"volume": 0.0}):
        reason = validate_ohlcv(_frame(**changed), timeframe="4h")
        assert reason and "turnover does not fit their prices" in reason, (
            changed, reason)


def test_a_small_one_of_the_two_alone_is_refused_as_a_large_one_is():
    """
    Entry 86, 2 January 2027. Within the rounding of the two figures the check
    let one pass without the other: 1,000 USDT on no volume at a price of
    100,000, or a hundredth of a coin for nothing.
    """
    dear = {"open": 100000.0, "high": 110000.0, "low": 90000.0, "close": 100000.0,
            "volume": 0.0, "quote_volume": 1000.0}
    for changed in (dear, {"volume": 0.01, "quote_volume": 0.0},
                    {"volume": 0.0, "quote_volume": 0.02}):
        reason = validate_ohlcv(_frame(**changed), timeframe="4h")
        assert reason and "has both figures or neither" in reason, (changed, reason)
        assert "first at index 7" in reason, reason
    assert validate_ohlcv(_frame(volume=0.01, quote_volume=0.01), timeframe="4h") is None


def test_a_frame_without_turnover_is_not_asked_about_it():
    df = _frame(volume=120.0).drop(columns="quote_volume")
    assert validate_ohlcv(df, timeframe="4h") is None


def test_an_impossible_candle_is_named_before_its_turnover_is():
    reason = validate_ohlcv(_frame(high=0.80), timeframe="4h")
    assert reason and "impossible candle" in reason, reason


# --- 3. a range with no volume behind it --------------------------------------

def _steady(n=60):
    """n candles, each with a range of 1 around 100 and a volume of 1000."""
    index = pd.date_range("2026-12-01", periods=n, freq="4h")
    return pd.DataFrame({"open": 100.0, "high": 100.5, "low": 99.5,
                         "close": 100.0, "volume": 1000.0}, index=index)


def _with_range(size, volume, back=5, n=60):
    """The steady candles, with one `back` from the end reaching up to `size`."""
    df = _steady(n)
    when = df.index[-back]
    df.loc[when, "high"] = 99.5 + size
    df.loc[when, "volume"] = volume
    return df, when


def _unbacked(df):
    pytest.importorskip("pandas_ta")
    from indicators.indicators import unbacked_candle
    return unbacked_candle(df)


def test_a_wide_candle_on_ordinary_volume_is_flagged_and_named():
    df, when = _with_range(8.0, 1500.0)
    failure = _unbacked(df)
    assert failure is not None
    assert failure.indicator == "candle"
    assert str(when) in failure.reason, failure.reason
    assert "ranges 8.0x" in failure.reason and "on 1.50x" in failure.reason, (
        failure.reason)
    assert "no trade is authorised" in failure.consequence


def test_the_same_candle_with_volume_behind_it_is_a_move_and_not_flagged():
    assert _unbacked(_with_range(8.0, 2000.0)[0]) is None
    assert _unbacked(_with_range(8.0, 1999.0)[0]) is not None


def test_the_line_on_the_range_is_over_five_times_and_not_at_it():
    assert _unbacked(_with_range(5.0, 1000.0)[0]) is None
    assert _unbacked(_with_range(5.01, 1000.0)[0]) is not None


def test_the_last_twenty_candles_are_read_and_the_twenty_first_is_not():
    assert _unbacked(_with_range(8.0, 1000.0, back=1)[0]) is not None
    assert _unbacked(_with_range(8.0, 1000.0, back=20)[0]) is not None
    assert _unbacked(_with_range(8.0, 1000.0, back=21)[0]) is None


def test_a_wrong_close_is_seen_by_the_gap_it_leaves():
    """
    A candle that closes 8 above where the market was and the next one back:
    both range 8, so both are flagged, and the sentence counts the second.
    """
    df = _steady()
    at, after = df.index[-5], df.index[-4]
    df.loc[at, ["high", "close"]] = 108.0
    df.loc[after, ["open", "high"]] = 108.0
    failure = _unbacked(df)
    assert failure is not None and "(1 more like it)" in failure.reason, failure


def test_with_no_usual_to_compare_with_nothing_is_flagged():
    """Fewer than twenty candles before it, or twenty that never moved."""
    assert _unbacked(_with_range(8.0, 1000.0, back=1, n=20)[0]) is None
    assert _unbacked(_with_range(8.0, 1000.0, back=1, n=21)[0]) is not None
    flat, when = _with_range(8.0, 1000.0)
    flat.loc[flat.index < when, ["high", "low"]] = 100.0
    assert _unbacked(flat) is None


def test_the_three_numbers_are_the_ones_the_code_reads_and_the_record_names():
    pytest.importorskip("pandas_ta")
    import indicators.indicators as ind
    from core.decision_log import module_snapshot

    recorded = module_snapshot()["indicators.indicators"]
    assert recorded["UNBACKED_RANGE_RATIO"] == 5.0
    assert recorded["UNBACKED_VOLUME_RATIO"] == 2.0
    assert recorded["UNBACKED_LOOKBACK"] == 20

    flagged = _with_range(8.0, 1500.0, back=15)[0]
    for name, value in (("UNBACKED_RANGE_RATIO", 9.0),
                        ("UNBACKED_VOLUME_RATIO", 1.4),
                        ("UNBACKED_LOOKBACK", 14)):
        original = getattr(ind, name)
        assert ind.unbacked_candle(flagged) is not None
        try:
            setattr(ind, name, value)
            assert ind.unbacked_candle(flagged) is None, name
        finally:
            setattr(ind, name, original)


# --- the engine path -----------------------------------------------------------

def _trade_set():
    """
    The golden test's second pinned decision as four frames, a CONSERVATIVE
    LONG (docs/build/make_pinned.py says of which seed, and why); BTC from
    the committed pinned set, whose candles open at the close before them.
    """
    import test_golden_path as golden

    tmp = tempfile.mkdtemp(prefix="phase7_entry2_")
    try:
        golden._write_pinned_set(tmp, golden.TRADE_4H)
        read = {name: pd.read_csv(os.path.join(tmp, f"{name}.csv"))
                for name in ("TESTUSDT_4h", "TESTUSDT_1d", "TESTUSDC_4h")}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    read["BTCUSDT_4h"] = pd.read_csv(PINNED_BTC)
    return read


def _route(frames, move=1.0):
    """
    One run on `frames` through the LIVE path: fetch_ohlc reads OKX's replies
    made from them, each with its forming candle, five minutes after the last
    4h candle closed. The forming candle opens at the last close, or where
    frames["forming_open"] puts it, and stands at `move` times that. A pair
    named in frames["unmarked"] has no mark on its last closed candles, and one
    in frames["none_forming"] comes without its forming candle. A run
    recorded before the floor was read from the USDC pair has no such frame,
    and its own 4h candles stand in, as they do in the backtest; with None in
    its place OKX does not trade the pair. Nothing reaches the network, and the
    records go to a temporary folder.
    """
    from core import config
    from data.data_fetcher import OKX_BARS, data_fetcher
    from models.signal_router import SignalRouter

    series = {}
    for name in ("TESTUSDT_4h", "TESTUSDT_1d", "BTCUSDT_4h", "TESTUSDC_4h"):
        symbol, timeframe = name.split("_")
        df, bar = frames.get(name, frames["TESTUSDT_4h"]), OKX_BARS[timeframe]
        if df is None:
            continue
        rows = [okx.candle(int(r["timestamp"]), r["open"], r["high"], r["low"], r["close"],
                           r["volume"], r.get("quote_volume", r["volume"] * r["close"]))
                for r in df.to_dict("records")]
        if symbol in frames.get("unmarked", ()):
            rows[-1][8] = "0"
        opened = frames.get("forming_open", {}).get(symbol, df["close"].iloc[-1])
        stands = opened * move
        if symbol not in frames.get("none_forming", ()):
            rows.append(okx.candle(int(df["timestamp"].iloc[-1]) + okx.BAR[bar], opened,
                                   max(opened, stands), min(opened, stands), stands, 1.0, stands,
                                   closed=False))
        series[(f"{symbol[:-4]}-{symbol[-4:]}", bar)] = rows

    work = tempfile.mkdtemp(prefix="phase7_entry2_run_")
    original_fetch = DataFetcher.fetch_ohlc
    original_log, original_chart = config.LOG_DIR, config.CHART_DIR
    closed_at = int(frames["TESTUSDT_4h"]["timestamp"].iloc[-1]) + okx.H4
    now = pd.Timestamp(closed_at, unit="ms") + pd.Timedelta(minutes=5)
    try:
        config.LOG_DIR = os.path.join(work, "logs")
        config.CHART_DIR = os.path.join(work, "logs", "charts")
        data_fetcher.fetch_ohlc = (
            lambda symbol, timeframe, limit=300:
            original_fetch(data_fetcher, symbol, timeframe, limit, now=now))
        with okx.serving(series), contextlib.redirect_stdout(io.StringIO()):
            return SignalRouter().route(symbol="TESTUSDT", timeframe="4h")
    finally:
        del data_fetcher.fetch_ohlc
        config.LOG_DIR, config.CHART_DIR = original_log, original_chart
        shutil.rmtree(work, ignore_errors=True)


def _wick(df, back, by):
    """A print above the market, `back` candles from the end: volume unchanged."""
    row = df.index[-back]
    df.loc[row, "high"] = df.loc[row, "high"] * by


def test_on_the_engine_path_the_live_run_trades_when_nothing_is_wrong():
    """The control for the five below: the LONG the golden snapshot pins."""
    pytest.importorskip("pandas_ta")
    decision = _route(_trade_set())
    assert not decision.get("error"), decision.get("error")
    assert decision["degradation"]["degraded"] is False, decision["degradation"]
    assert decision["exit"]["action"] == "CONSERVATIVE LONG"
    assert decision["btc_context"]["available"] is True


def test_on_the_engine_path_an_unbacked_candle_stops_the_trade():
    pytest.importorskip("pandas_ta")
    frames = _trade_set()
    _wick(frames["TESTUSDT_4h"], 6, 1.10)
    decision = _route(frames)
    assert not decision.get("error"), decision.get("error")
    assert decision["exit"]["action"] == "NO-TRADE (DEGRADED INPUT)"
    missing = decision["degradation"]["missing_inputs"]
    assert len(missing) == 1 and missing[0].startswith("candle: the candle of "), missing
    assert any("The action would have been CONSERVATIVE LONG" in r
               for r in decision["explanation"]["reasons"])


def test_on_the_engine_path_the_same_print_in_the_daily_or_btc_frame_stops_nothing():
    """The ruling's third check is for the candles the decision is made on."""
    pytest.importorskip("pandas_ta")
    for name in ("TESTUSDT_1d", "BTCUSDT_4h"):
        frames = _trade_set()
        _wick(frames[name], 6, 1.60)
        assert _unbacked(frames[name]) is not None, name
        decision = _route(frames)
        assert decision["degradation"]["degraded"] is False, (
            name, decision["degradation"])
        assert decision["exit"]["action"] == "CONSERVATIVE LONG", name


def test_on_the_engine_path_a_broken_chain_stops_the_run_on_the_assets_candles():
    pytest.importorskip("pandas_ta")
    frames = _trade_set()
    frames["forming_open"] = {"TESTUSDT": 0.5}
    decision = _route(frames)
    assert "the close in doubt is the decision candle's" in (
        decision.get("error") or ""), decision


def test_on_the_engine_path_an_unmarked_btc_candle_costs_only_btcs_section():
    """OKX slow to close Bitcoin's candle and not the pair's: named, and the trade stands."""
    pytest.importorskip("pandas_ta")
    decision = _route(dict(_trade_set(), unmarked=("BTCUSDT",)))
    assert decision["btc_context"]["available"] is False
    assert decision["degradation"]["degraded"] is False, decision["degradation"]
    assert decision["exit"]["action"] == "CONSERVATIVE LONG"


def test_on_the_engine_path_a_broken_daily_chain_degrades_the_run():
    """As a failed daily fetch has done since item 8/13: named, and no trade."""
    pytest.importorskip("pandas_ta")
    frames = _trade_set()
    daily = frames["TESTUSDT_1d"]
    daily.loc[daily.index[40], "close"] = daily.loc[daily.index[40], "low"]
    decision = _route(frames)
    assert not decision.get("error"), decision.get("error")
    assert [m for m in decision["degradation"]["missing_inputs"]
            if m.startswith("macro timeframe fetch failed")
            and "from where the candle before closed" in m], decision["degradation"]
    assert decision["exit"]["action"] == "NO-TRADE (DEGRADED INPUT)"


def test_on_the_engine_path_a_broken_btc_chain_costs_only_btcs_section():
    """Bitcoin is reference only (Viktor, 5 October): the trade stands."""
    pytest.importorskip("pandas_ta")
    frames = _trade_set()
    btc = frames["BTCUSDT_4h"]
    btc.loc[btc.index[296], "close"] = btc.loc[btc.index[296], "low"]   # 3% under
    decision = _route(frames)
    assert decision["btc_context"]["available"] is False
    assert decision["degradation"]["degraded"] is False, decision["degradation"]
    assert decision["exit"]["action"] == "CONSERVATIVE LONG"


def test_on_the_engine_path_a_forming_open_that_cannot_be_read_stops_the_run():
    pytest.importorskip("pandas_ta")
    decision = _route(dict(_trade_set(), forming_open={"TESTUSDT": float("nan")}))
    assert "came without an open that can be read" in (decision.get("error") or ""), decision


def test_on_the_engine_path_a_forming_close_that_cannot_be_read_is_said_to_be_that():
    """Shown only, so the trade stands; the panel said that no candle was sent."""
    pytest.importorskip("pandas_ta")
    from core.panel_render import render_panel
    decision = _route(_trade_set(), move=float("nan"))
    assert decision["exit"]["action"] == "CONSERVATIVE LONG"
    candle = decision["provenance"]["decision_candles"]["struct"]
    assert (candle["forming_candles_dropped"], candle["live_price"]) == (1, None), candle
    with contextlib.redirect_stdout(io.StringIO()):
        panel = render_panel(decision)
    assert "sent the forming candle without a price that can be read" in panel
    assert "sent no forming candle" not in panel


def test_on_the_engine_path_a_reply_without_a_forming_candle_leaves_no_candle_too_many():
    """The floor's 31 asked for were 31 closed ones then, where 30 were decided."""
    pytest.importorskip("pandas_ta")
    for missing, dropped in (((), 1), (("TESTUSDC",), 0)):
        decision = _route(dict(_trade_set(), none_forming=missing))
        provenance = decision["provenance"]
        assert provenance["fetch"]["effective_rows"]["floor"] == 30, missing
        candle = provenance["decision_candles"]["floor"]
        assert (candle["forming_candles_dropped"], candle["basis"]) == (dropped, "live"), candle
        assert decision["exit"]["action"] == "CONSERVATIVE LONG", missing
