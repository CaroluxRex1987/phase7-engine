import numpy as np
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def compute_volume_profile(df: pd.DataFrame, num_bins: int = 50):
    """
    Compute a true binned price-volume profile using proportional
    candle overlap distribution with comprehensive error handling.

    Returns:
        profile (pd.Series): Volume per price bin
        hvn (float): High Volume Node (bin midpoint)
        lvn (float): Low Volume Node (bin midpoint)

    SEQUENCE ITEM 6: this function used to clean `low`, `high` and `volume`
    directly on the caller's frame — and the inf-replacement on the second line
    of that block ran on every call, not only when something was wrong. A
    function asked to compute a read-only summary was writing to its input every
    time it was invoked. It now works on its own copy.

    Not named in the Step 5 plan; found while fixing the two that were. Same
    class: modules mutating frames they don't own.

    FIXED SINCE, AT SEQUENCE ITEM 15: `fillna(0)` on `low` and `high`
    substituted a price of zero for a missing one, which would have put a
    fabricated candle at the bottom of the volume profile and dragged HVN/LVN
    toward it. See the cleaning block below. Until 21 September 2026 (work
    order E) this paragraph still read "NOT FIXED HERE", describing a
    defect the same function no longer had.
    """

    try:
        if df is None:
            logger.error("DataFrame is None")
            return pd.Series(dtype=float, name="volume"), None, None

        if not isinstance(df, pd.DataFrame):
            logger.error("Input is not a pandas DataFrame")
            return pd.Series(dtype=float, name="volume"), None, None

        if df.empty:
            logger.warning("DataFrame is empty")
            return pd.Series(dtype=float, name="volume"), None, None

        required = {"low", "high", "volume"}
        missing = required - set(df.columns)
        if missing:
            logger.error(f"Missing required columns: {sorted(missing)}")
            return pd.Series(dtype=float, name="volume"), None, None

        if num_bins < 1:
            logger.error("num_bins must be at least 1")
            num_bins = 50

        try:
            # SEQUENCE ITEM 6: was writing these back into the caller's frame.
            df = df.copy()
            # SEQUENCE ITEM 15. This block was
            #
            #     df[col] = df[col].ffill().bfill().fillna(0)
            #     df[col] = df[col].replace([inf, -inf], nan).fillna(0)
            #
            # and it is the "zero for a missing high or low" that item 9 left
            # on the table. A price of zero is not a neutral placeholder: the
            # profile bins between price_min and price_max, so one zeroed low
            # drags the range to the origin and every bin above it empties.
            # The HVN that comes out is then a structural level derived from a
            # price that never traded, and engine_core passes it to
            # calculate_stop_targets. (It did until finding 6, 27 September
            # 2026; the stop no longer reads the HVN. The entry score and
            # trend_health's reversal reading still do.)
            #
            # Forward fill only — no backfill, which would take the value from
            # a later bar, and no zero. If a gap survives, there is no profile
            # to compute and the function's existing empty return says so.
            for col in ["low", "high", "volume"]:
                df[col] = df[col].replace([np.inf, -np.inf], np.nan)
                if df[col].isna().any():
                    logger.warning(f"NaN values found in {col}, forward-filling")
                    df[col] = df[col].ffill()
                if df[col].isna().any():
                    logger.error(
                        f"'{col}' still has gaps after a forward fill — no "
                        f"volume profile can be computed from it. Substituting "
                        f"zero would place structural levels at a price that "
                        f"never traded."
                    )
                    return pd.Series(dtype=float, name="volume"), None, None
        except Exception as e:
            logger.error(f"Failed to clean input data: {e}")
            return pd.Series(dtype=float, name="volume"), None, None

    except Exception as e:
        logger.error(f"Input validation failed: {e}")
        return pd.Series(dtype=float, name="volume"), None, None

    try:
        try:
            price_min = float(df["low"].min())
            price_max = float(df["high"].max())
        except Exception as e:
            logger.error(f"Failed to calculate price range: {e}")
            return pd.Series(dtype=float, name="volume"), None, None

        if not np.isfinite(price_min) or not np.isfinite(price_max):
            logger.error("Price range contains non-finite values")
            return pd.Series(dtype=float, name="volume"), None, None

        if price_max <= price_min:
            logger.error(f"Invalid price range: max ({price_max}) <= min ({price_min})")
            price_mid = (price_max + price_min) / 2 if price_max == price_min else price_min
            price_min = price_mid * 0.999
            price_max = price_mid * 1.001

        try:
            edges = np.linspace(price_min, price_max, num_bins + 1)
            bins = pd.IntervalIndex.from_breaks(edges, closed="right")
        except Exception as e:
            logger.error(f"Failed to create price bins: {e}")
            return pd.Series(dtype=float, name="volume"), None, None

        try:
            profile = pd.Series(0.0, index=bins, name="volume")
        except Exception as e:
            logger.error(f"Failed to initialize volume profile: {e}")
            return pd.Series(dtype=float, name="volume"), None, None

    except Exception as e:
        logger.error(f"Price range and bin construction failed: {e}")
        return pd.Series(dtype=float, name="volume"), None, None

    try:
        processed_candles = 0
        skipped_candles = 0

        try:
            candle_data = df[["low", "high", "volume"]].itertuples(index=False, name=None)
        except Exception as e:
            logger.error(f"Failed to iterate over candle data: {e}")
            return pd.Series(dtype=float, name="volume"), None, None

        for candle in candle_data:
            try:
                low, high, volume = candle
                if not np.isfinite(low) or not np.isfinite(high) or not np.isfinite(volume):
                    skipped_candles += 1
                    continue
                if high < low or volume < 0:
                    skipped_candles += 1
                    continue

                candle_range = high - low
                min_range = (high + low) * 0.5 * 1e-6

                if candle_range <= min_range:
                    try:
                        # REDESIGN, STAGE 1, 14 November 2026 (found
                        # 18 October; draft section 8). A flat candle's volume
                        # goes to the bin that HOLDS its price: the interval
                        # (left, right] the price lies in, and the first bin
                        # for a price on the range's lowest edge, which no
                        # right-closed bin holds.
                        #
                        # This branch used to search for the bin whose nearest
                        # edge was closest to the price. Neighbouring bins
                        # share an edge, so for a price in the lower half of a
                        # bin the two distances tied and the strict `<` gave
                        # the volume to the bin BELOW the one the price was
                        # in. For a price that is not on an edge, the bin
                        # chosen here is where the proportional branch below
                        # puts a candle as its range shrinks to that price,
                        # so the two branches agree where they meet.
                        mid_price = (high + low) * 0.5
                        position = int(np.searchsorted(edges, mid_price,
                                                       side="left")) - 1
                        position = min(max(position, 0), len(bins) - 1)
                        profile.iloc[position] += volume
                        processed_candles += 1
                    except Exception as e:
                        logger.warning(f"Failed to process doji candle: {e}")
                        skipped_candles += 1
                    continue

                try:
                    for interval in bins:
                        try:
                            overlap_low = max(low, interval.left)
                            overlap_high = min(high, interval.right)
                            if overlap_high > overlap_low:
                                overlap = overlap_high - overlap_low
                                proportion = overlap / candle_range
                                profile.loc[interval] += volume * proportion
                        except Exception as e:
                            logger.warning(f"Failed to process bin overlap: {e}")
                            raise
                    processed_candles += 1
                except Exception as e:
                    logger.warning(f"Failed to distribute volume for candle: {e}")
                    skipped_candles += 1

            except Exception as e:
                logger.warning(f"Failed to process candle: {e}")
                skipped_candles += 1
                continue

        logger.info(f"Volume profile: processed {processed_candles} candles, skipped {skipped_candles}")
        if skipped_candles:
            # Two gates read the HVN. Until 29 December 2026 it was taken from
            # the candles that were left, and only the process log said so. No
            # frame that data/validation.py passes has such a candle.
            logger.error("A volume profile without every candle is not computed")
            return pd.Series(dtype=float, name="volume"), None, None

    except Exception as e:
        logger.error(f"Volume distribution failed: {e}")
        return pd.Series(dtype=float, name="volume"), None, None

    try:
        if profile.sum() == 0:
            logger.warning("Volume profile is empty (zero total volume)")
            return profile, None, None

        try:
            centers = pd.Series([interval.mid for interval in bins], index=bins)
        except Exception as e:
            logger.error(f"Failed to calculate bin centers: {e}")
            return profile, None, None

        try:
            hvn_idx = profile.idxmax()
            lvn_idx = profile.idxmin()
            hvn = float(centers.loc[hvn_idx])
            lvn = float(centers.loc[lvn_idx])
            if not np.isfinite(hvn) or not np.isfinite(lvn):
                logger.warning("HVN or LVN values are not finite")
                hvn = None if not np.isfinite(hvn) else hvn
                lvn = None if not np.isfinite(lvn) else lvn
        except Exception as e:
            logger.error(f"Failed to extract HVN/LVN: {e}")
            hvn, lvn = None, None

        return profile, hvn, lvn

    except Exception as e:
        logger.error(f"HVN/LVN extraction failed: {e}")
        return pd.Series(dtype=float, name="volume"), None, None
