"""
Entries 16 and 25 of PHASE7_NEXT.md's list, measured on the archived candles.

Written 19 December 2026 for "Decision, 19 December 2026 -- entries 16 and 25
..." in PHASE7_DECISIONS.md, which files what it printed and what Claude
ruled from it under Viktor's delegation of 23:01 on 18 December. Where this
script and that entry differ, the entry holds.

It reads the 44 archives named in ARCHIVES, from the folder given (the
engine's logs/archive), rebuilds each run's 4h frame and daily frame with
core.lineage.rebuild_frame, and stitches the frames of one pair into one
series each. The archives were chosen from the 1,622 on Viktor's disk at
11:13 on 19 December 2026: per pair, the oldest, then the first more than 30
days after the last one taken, and the newest. A 4h frame spans 449 closed
candles (about 75 days) and a daily frame 99, so successive picks overlap
and each stitched series has no gap; the script counts the gaps and prints
them. Where two archives hold the same candle, open, high, low, close and
volume must agree, and the count of candles that do not is printed;
quote_volume is not compared, because archives written before the redesign's
stage 1 (14 November 2026) do not carry it. Where they differ, the newer
archive's candle is kept (ARCHIVES is oldest first). On 19 December one
candle of each frame differed, both AEROUSDT's from the oldest archive,
written at 20:34 UTC on 20 September: the 4h candle of 20:00 UTC and the
daily candle of that day, whose close it holds as 0.6561 and every later
archive as 0.6591. That archive predates finding 16 (26 September), when the
engine still read the candle forming, so neither had closed.

Entry 16 -- the volume-spike guard in indicators.add_technical_indicators.
On every 4h candle with a full 449-candle frame behind it (and 19 more, for
the third reading), three answers to "would this run be degraded":
  W20       the guard as built: a candle in the last VOLUME_SPIKE_WINDOW (20)
            over SPIKE_RATIO (10) times their median;
  W449      the same with the window the volume profile reads, the whole
            frame of 449: a candle over 10 times the frame's median;
  own20     every candle of the 449 against the median of the 20 candles
            ending at it, the guard's own baseline carried over the frame.
The ratio and the window are read from the engine's modules, not copied.

Entry 25 -- macro's EMA_50. On every daily candle with at least LONG_MIN
candles stitched behind it, pandas_ta's EMA_50 on the last 99 closed candles
(what the engine reads, macro_limit 100 less the forming candle) against
EMA_50 on every stitched candle up to it; how far apart, and whether the
side macro reads, close above or below the average, differs.

    python docs/build/measure_entries_16_25.py logs\\archive

Needs pandas_ta. Reads nothing but the archives, writes nothing.
tests/test_measure_entries_16_25.py checks it on synthetic series only.
"""

import collections
import gzip
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FRAME = 449          # closed 4h candles in a run's frame (450 fetched, the forming one dropped)
ENGINE_DAILY = 99    # closed daily candles the engine reads (macro_limit 100)
LONG_MIN = 149       # at least 50 candles more than the engine's 99
COMPARED = ("open", "high", "low", "close", "volume")

ARCHIVES = (
    "adausdt_4h_9466aaa31667fc5e.json.gz",
    "adausdt_4h_3b6ff20636be6b87.json.gz",
    "adausdt_4h_251f1469669146cb.json.gz",
    "adausdt_4h_f3dd47ebd1e5f34d.json.gz",
    "aerousdt_4h_d248721128d08e49.json.gz",
    "aerousdt_4h_e014399028c5f55b.json.gz",
    "aerousdt_4h_69f1195a8ca612ce.json.gz",
    "aerousdt_4h_35dbfe1f4bba1c2a.json.gz",
    "avaxusdt_4h_1b200426f6306974.json.gz",
    "avaxusdt_4h_4d003ef1a58193b6.json.gz",
    "avaxusdt_4h_8786fbaeeaeaaa76.json.gz",
    "avaxusdt_4h_548cdba3ee8e68d4.json.gz",
    "blessusdt_4h_f364d411b7fd015a.json.gz",
    "blessusdt_4h_7192e33a59e6a1df.json.gz",
    "bnbusdt_4h_cb693346274eb2ab.json.gz",
    "bnbusdt_4h_62eaeb08b14aa32f.json.gz",
    "bnbusdt_4h_483b7be68b6aef97.json.gz",
    "bnbusdt_4h_f2ba95634befca40.json.gz",
    "dogeusdt_4h_3c40f0d24494de25.json.gz",
    "dogeusdt_4h_fa4ebc2f2de30f84.json.gz",
    "dogeusdt_4h_de890d04748f03d3.json.gz",
    "dogeusdt_4h_0d19955843daf7b9.json.gz",
    "ethusdt_4h_8d76bd55fe8949c7.json.gz",
    "ethusdt_4h_29b199b8409fff6a.json.gz",
    "ethusdt_4h_f1f90e0e0bb9b6c0.json.gz",
    "ethusdt_4h_9d3210c45a7036ea.json.gz",
    "linkusdt_4h_daa36956dfefdf11.json.gz",
    "linkusdt_4h_4479ec4faf76069a.json.gz",
    "linkusdt_4h_1e660b40b01549a8.json.gz",
    "linkusdt_4h_e170076f35881423.json.gz",
    "powerusdt_4h_07773ed15c733f0a.json.gz",
    "powerusdt_4h_c80ee8fa6a8aed46.json.gz",
    "solusdt_4h_442efe2a64794ee4.json.gz",
    "solusdt_4h_e5af3f434a854df9.json.gz",
    "solusdt_4h_d906319ae01f1dcc.json.gz",
    "solusdt_4h_5e27c7b6285f51d3.json.gz",
    "suiusdt_4h_7a8904790a43fc36.json.gz",
    "suiusdt_4h_25ece317e066f6ac.json.gz",
    "suiusdt_4h_57d1782af1d604dc.json.gz",
    "suiusdt_4h_30c33c8ad844265a.json.gz",
    "xrpusdt_4h_757379f385c3e375.json.gz",
    "xrpusdt_4h_2e5d3186855d5335.json.gz",
    "xrpusdt_4h_610dd67a742d6d5f.json.gz",
    "xrpusdt_4h_feb17adfb69c9f39.json.gz",
)


def _engine():
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    from core import config
    import indicators.indicators as indicators
    return config.VOLUME_SPIKE_WINDOW, indicators.SPIKE_RATIO


def stitch(frames):
    """One series from overlapping frames: (frame, candles that disagree, gaps)."""
    import pandas as pd
    whole = pd.concat(frames)
    disagree = 0
    for _, group in whole.groupby(level=0):
        if len(group) > 1:
            cols = [c for c in COMPARED if c in group.columns]
            if (group[cols].nunique(dropna=False) > 1).any():
                disagree += 1
    series = whole[~whole.index.duplicated(keep="last")].sort_index()
    steps = series.index.to_series().diff().dropna()
    gaps = int((steps != steps.min()).sum()) if len(steps) else 0
    return series, disagree, gaps


def spike_counts(volume, window, ratio, frame=FRAME):
    """Counts of the candles on which each reading would degrade the run."""
    import numpy as np
    vol = np.asarray(volume, dtype=float)
    n = len(vol)
    own = np.full(n, np.nan)
    for i in range(window - 1, n):
        median = np.median(vol[i - window + 1:i + 1])
        own[i] = vol[i] / median if median > 0 else np.nan
    counts = collections.Counter()
    for t in range(frame - 1 + window - 1, n):
        counts["bars"] += 1
        last = vol[t - window + 1:t + 1]
        if (last > ratio * np.median(last)).any():
            counts["W20"] += 1
        whole = vol[t - frame + 1:t + 1]
        if (whole > ratio * np.median(whole)).any():
            counts["W449"] += 1
        if (own[t - frame + 1:t + 1] > ratio).any():
            counts["own20"] += 1
    largest = float(np.nanmax(own)) if np.isfinite(own).any() else float("nan")
    return counts, largest


def macro_comparison(close, engine=ENGINE_DAILY, long_min=LONG_MIN):
    """(candles compared, sides that differ, percent apart for each candle)."""
    import pandas as pd
    import pandas_ta as ta
    close = pd.Series(close, dtype=float).reset_index(drop=True)
    compared, flips, apart = 0, 0, []
    for t in range(long_min - 1, len(close)):
        short = ta.ema(close.iloc[t - engine + 1:t + 1].reset_index(drop=True), length=50).iloc[-1]
        long = ta.ema(close.iloc[:t + 1], length=50).iloc[-1]
        last = close.iloc[t]
        compared += 1
        apart.append(abs(short - long) / long * 100)
        if int(last > short) - int(last < short) != int(last > long) - int(last < long):
            flips += 1
    return compared, flips, apart


def main(argv):
    import warnings
    warnings.simplefilter("ignore")
    if len(argv) != 2 or not os.path.isdir(argv[1]):
        print(__doc__)
        return 2
    import numpy as np
    window, ratio = _engine()
    from core.lineage import rebuild_frame
    frames = collections.defaultdict(lambda: collections.defaultdict(list))
    for name in ARCHIVES:
        with gzip.open(os.path.join(argv[1], name)) as f:
            archive = json.load(f)
        pair = name.split("_4h_")[0]
        for key in ("struct", "macro"):
            frame = archive["frames"].get(key) or {}
            if frame.get("canonical"):
                frames[pair][key].append(rebuild_frame(frame["canonical"]))

    print(f"ENTRY 16 -- runs the spike guard would degrade (window {window}, ratio {ratio:g})")
    print(f"{'pair':10} {'runs':>5} {'gaps':>4} {'differ':>6} {'W20':>6} {'W449':>6} {'own20':>6}  largest own20")
    total = collections.Counter()
    for pair in sorted(frames):
        series, disagree, gaps = stitch(frames[pair]["struct"])
        counts, largest = spike_counts(series["volume"], window, ratio)
        total.update(counts)
        bars = counts["bars"]
        share = (lambda k: f"{100 * counts[k] / bars:5.1f}%") if bars else (lambda k: "     -")
        print(f"{pair:10} {bars:5d} {gaps:4d} {disagree:6d} {share('W20')} {share('W449')} "
              f"{share('own20')}  {largest:.1f}x")
    print(f"{'all':10} {total['bars']:5d} {'':11} " + " ".join(
        f"{100 * total[k] / total['bars']:5.1f}%" for k in ("W20", "W449", "own20")))

    print()
    print(f"ENTRY 25 -- EMA_50 on the last {ENGINE_DAILY} closed daily candles against every stitched candle")
    print(f"{'pair':10} {'days':>4} {'gaps':>4} {'differ':>6} {'cmp':>4} {'flips':>5} {'median':>7} {'largest':>7}")
    compared_all, flips_all = 0, 0
    for pair in sorted(frames):
        series, disagree, gaps = stitch(frames[pair]["macro"])
        compared, flips, apart = macro_comparison(series["close"])
        compared_all += compared
        flips_all += flips
        if compared:
            print(f"{pair:10} {len(series):4d} {gaps:4d} {disagree:6d} {compared:4d} {flips:5d} "
                  f"{np.median(apart):6.2f}% {max(apart):6.2f}%")
        else:
            print(f"{pair:10} {len(series):4d} {gaps:4d} {disagree:6d}    0      (under {LONG_MIN} candles)")
    print(f"{'all':10} {'':16} {compared_all:4d} {flips_all:5d}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
