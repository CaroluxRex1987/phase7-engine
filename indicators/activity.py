"""
How much the decision candle traded, as a number from 1 to 10. Shown, and read by nothing that decides.

Viktor's ruling of 31 December 2026, 05:46 (docs/PHASE7_DECISIONS.md, "Ruling, 31 December 2026 --
the panel shows how much the decision candle traded ..."). The rule was written here and there on
1 January 2027, before the replay was run:

  - The volume of the decision candle, the last closed one, is set against the volumes of the candles
    that opened at the same time of day on each of the ACTIVITY_DAYS days before it, and no others.
    The time of day is UTC's, which the candles are cut by. Base-asset volume, as in gate 8.
  - The same time of day, because against every hour the number tells the clock: the candle that opens
    at 12:00 UTC trades about 1.6 times as much as a coin's usual one.
  - Its place among them, from 0 (under all) to 1 (over all), an equal one counted as half, times ten
    and rounded up, and never under 1. So 5 and 6 are the middle, and 10 is over at least 28 of the 30
    when none is equal; 25 lower and 5 equal give 10 as well.
  - All ACTIVITY_DAYS candles have to be there and readable. With one missing there is no number, and
    `problem` says why. That is no degraded input: nothing was going to read it.

The word beside the number is made from the number, by activity_word, and is not recorded.
"""

import logging
import math

import pandas as pd

logger = logging.getLogger(__name__)

ACTIVITY_DAYS = 30


def read_activity(candles):
    """
    The reading for the last row of `candles`, closed candles indexed by their opening time.

    Returns `number` (1 to 10, or None), `above` (how many of the earlier candles traded less, or
    None), `compared_with` (how many there were to compare with) and `problem` (None, or why there is
    no number). It never raises: a run goes on without it.
    """
    found = 0
    try:
        opened, volumes = candles.index[-1], dict(zip(candles.index, candles["volume"]))
        before = [volumes.get(opened - pd.Timedelta(days=day)) for day in range(1, ACTIVITY_DAYS + 1)]
        before = [float(v) for v in before if v is not None and _readable(v)]
        found = len(before)
        if not _readable(volumes[opened]):
            return _no_number(found, "the decision candle's volume could not be read")
        if found < ACTIVITY_DAYS:
            return _no_number(found, f"too little history, {found} of the {ACTIVITY_DAYS} days before have "
                                     f"a candle to compare with")
        now = float(volumes[opened])
        above = sum(v < now for v in before)
        halves = 2 * above + sum(v == now for v in before)
        # Whole numbers only, so no machine's last digit can move it: ten times the place, rounded up.
        number = max(1, -(-10 * halves // (2 * ACTIVITY_DAYS)))
        return {"number": number, "above": above, "compared_with": found, "problem": None}
    except Exception as exc:
        logger.warning(f"The activity number could not be worked out: {exc}")
        return _no_number(found, "it could not be worked out")


def activity_word(number):
    """LOW for 1 to 3, MEDIUM for 4 to 7, HIGH for 8 to 10; None for anything else."""
    if isinstance(number, bool) or not isinstance(number, int) or not 1 <= number <= 10:
        return None
    return "LOW" if number <= 3 else "MEDIUM" if number <= 7 else "HIGH"


def _readable(volume):
    return math.isfinite(float(volume)) and float(volume) >= 0.0


def _no_number(found, problem):
    return {"number": None, "above": None, "compared_with": found, "problem": problem}
