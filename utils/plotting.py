import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import logging
import os
import numpy as np

from core import config
from core.panel_render import UNTESTED_TEXT, _price_decimals

logger = logging.getLogger(__name__)

# ENTRY 77, 21 December 2026: a candle's body is this share of the spacing
# between candles. It was a fixed 0.0008, and on a date axis the unit is a day:
# 69 seconds on candles four hours apart, narrower than the wick it lay on, so
# no open or close could be read off the chart. A picture only: no decision
# reads the chart.
BODY_WIDTH_SHARE = 0.6


def _body_width(index):
    """Body width in days: BODY_WIDTH_SHARE of the median spacing of `index`.

    With fewer than two candles there is no spacing to take a share of, and the
    body is drawn as one day's share, the date axis's own unit; no run of the
    engine draws a chart from one candle.
    """
    if len(index) < 2:
        return BODY_WIDTH_SHARE
    spacing = np.median(np.diff(mdates.date2num(index)))
    return BODY_WIDTH_SHARE * float(spacing)


def plot_engine_chart(df, entry_data, risk_data, save_path="chart_output.png",
                      live_price=None):
    """
    Modular Phase‑7 chart renderer with comprehensive error handling.
    Draws:
        - Candles
        - EMA20 / EMA50
        - Entry zone shading
        - ATR stop and targets T1 / T2 / T3, unless risk_data is None, which
          says that this run has no plan to show; and, under a chart that has
          them, that the prediction they show is untested
        - The current price, when the run has one (live_price): a solid line
          named in the legend, the price itself at its right end
    
    Returns:
        str: Path to saved chart or None if failed
    """
    
    try:
        # Validate inputs
        if df is None or df.empty:
            logger.error("Cannot plot chart: DataFrame is None or empty")
            return None
            
        if not isinstance(entry_data, dict) or not (
                risk_data is None or isinstance(risk_data, dict)):
            logger.error("Cannot plot chart: entry_data or risk_data is not a dictionary")
            return None
            
        required_cols = ["open", "high", "low", "close"]
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            logger.error(f"Cannot plot chart: missing required columns {missing_cols}")
            return None
            
        # Ensure save directory exists
        save_dir = os.path.dirname(save_path)
        if save_dir:
            os.makedirs(save_dir, exist_ok=True)

        # SEQUENCE ITEM 14: style, figure size and dpi were hardcoded here
        # while config.py declared CHART_STYLE, CHART_WIDTH, CHART_HEIGHT and
        # CHART_DPI, read by nothing. Two of the four disagreed with what this
        # file actually did (height 10 vs 8, dpi 150 vs 200); config was
        # corrected to the behaviour in use, so this change draws an identical
        # chart and makes those four constants live.
        try:
            plt.style.use(config.CHART_STYLE)
        except Exception:
            logger.warning(f"Could not set {config.CHART_STYLE} style, using default")

        fig, ax = plt.subplots(figsize=(config.CHART_WIDTH, config.CHART_HEIGHT))
    except Exception as e:
        logger.error(f"Failed to initialize matplotlib figure: {e}")
        return None

    try:
        # ============================================================
        # CANDLE PLOTTING WITH ERROR HANDLING
        # ============================================================

        # Validate price data
        #
        # SEQUENCE ITEM 6: this loop used to fill NaNs directly in the caller's
        # frame. engine_core passes df_struct here, so a chart renderer was
        # silently editing the frame the analysis had just been computed from.
        # Harmless in practice only because plotting runs last — which is a
        # statement about the current call order, not about the code.
        df = df.copy()
        price_cols = ["open", "high", "low", "close"]
        for col in price_cols:
            if df[col].isna().any():
                logger.warning(f"NaN values found in {col}, filling with forward fill")
                # Was fillna(method='ffill').fillna(method='bfill'). The
                # `method` keyword was deprecated in pandas 2.1 and removed
                # since; on the installed version this line raised TypeError:
                # "NDFrame.fillna() got an unexpected keyword argument
                # 'method'". The outer try caught it, logged "Failed to plot
                # candlesticks", and the chart rendered with EMAs, entry zone,
                # stop and targets but NO PRICE CANDLES.
                #
                # It had never been observed because the branch only runs when
                # a NaN reaches the plotter, and nothing NaN-shaped survives
                # add_technical_indicators. Found 30 August by the test-runner
                # change, which stopped discarding the output of passing tests.
                #
                # Same class as the dead gates recorded elsewhere in this
                # project: a repair path that has never been exercised and does
                # not work.
                # SEQUENCE ITEM 15 deliberately leaves the backfill here.
                # This module draws a picture; it feeds no decision, and a
                # chart with a hole at the left edge is less readable without
                # being more truthful. Every other .bfill() in the engine was
                # removed under Item 2, and this one is listed as the exception
                # in tests/test_no_lookahead.py so that it stays a decision
                # rather than an oversight.
                df[col] = df[col].ffill().bfill()

        up = df[df["close"] >= df["open"]]
        down = df[df["close"] < df["open"]]
        body_width = _body_width(df.index)

        # Candle wicks with error handling
        if not up.empty:
            try:
                ax.vlines(up.index, up["low"], up["high"], color="#22c55e", linewidth=1)
            except Exception as e:
                logger.warning(f"Failed to plot up candle wicks: {e}")
                
        if not down.empty:
            try:
                ax.vlines(down.index, down["low"], down["high"], color="#ef4444", linewidth=1)
            except Exception as e:
                logger.warning(f"Failed to plot down candle wicks: {e}")

        # Candle bodies with error handling
        if not up.empty:
            try:
                ax.bar(
                    up.index,
                    up["close"] - up["open"],
                    bottom=up["open"],
                    width=body_width,
                    color="#22c55e"
                )
            except Exception as e:
                logger.warning(f"Failed to plot up candle bodies: {e}")

        if not down.empty:
            try:
                ax.bar(
                    down.index,
                    down["open"] - down["close"],
                    bottom=down["close"],
                    width=body_width,
                    color="#ef4444"
                )
            except Exception as e:
                logger.warning(f"Failed to plot down candle bodies: {e}")
                
    except Exception as e:
        logger.error(f"Failed to plot candlesticks: {e}")
        # Continue with other chart elements

    try:
        # ============================================================
        # EMA OVERLAYS WITH ERROR HANDLING
        # ============================================================
        #
        # SEQUENCE ITEM 5a: the VWAP branch that used to sit below was
        # unreachable. Nothing in the engine ever assigns df["VWAP"] —
        # verified by searching every module for an assignment — so
        # `if "VWAP" in df.columns` was always False and the plot call inside
        # it had never executed. It read as a feature and was a no-op.
        #
        # This is the same shape as the dead gates recorded elsewhere in the
        # project: a guard testing for something no producer emits. Worth
        # noticing that a reader of this file would reasonably have believed
        # the chart could show VWAP.

        if "EMA_20" in df.columns and not df["EMA_20"].isna().all():
            try:
                ax.plot(df.index, df["EMA_20"], label="EMA20", color="#f59e0b", linewidth=1.4)
            except Exception as e:
                logger.warning(f"Failed to plot EMA_20: {e}")
                
        if "EMA_50" in df.columns and not df["EMA_50"].isna().all():
            try:
                ax.plot(df.index, df["EMA_50"], label="EMA50", color="#a855f7", linewidth=1.4)
            except Exception as e:
                logger.warning(f"Failed to plot EMA_50: {e}")

    except Exception as e:
        logger.error(f"Failed to plot indicators: {e}")

    try:
        # ============================================================
        # ENTRY ZONE SHADING WITH ERROR HANDLING
        # ============================================================

        entry_zone_lower = entry_data.get("entry_zone_lower")
        entry_zone_upper = entry_data.get("entry_zone_upper")

        if entry_zone_lower is not None and entry_zone_upper is not None:
            if np.isfinite(entry_zone_lower) and np.isfinite(entry_zone_upper):
                try:
                    ax.axhspan(
                        entry_zone_lower,
                        entry_zone_upper,
                        color="yellow",
                        alpha=0.12,
                        # FINDING 4, 27 September 2026: the band between
                        # the two EMAs, not an entry (see panel_render).
                        label="EMA band"
                    )
                except Exception as e:
                    logger.warning(f"Failed to plot entry zone: {e}")
            else:
                logger.warning("Entry zone values are not finite, skipping entry zone plot")
        else:
            logger.warning("Entry zone data missing, skipping entry zone plot")

    except Exception as e:
        logger.error(f"Failed to process entry zone: {e}")

    # ENTRY 82, 23 December 2026: no plan, no lines. engine_core passes None
    # for a run whose plan the panel withholds (core/panel_render.py,
    # plan_is_withheld). Until then a NEUTRAL run's chart drew the stop and
    # targets of the stand-in long under a panel that said "PLAN : none".
    # Nothing is logged: a withheld plan is not a missing one.
    if risk_data is not None:
        try:
            # ============================================================
            # ATR STOP & TARGETS WITH ERROR HANDLING
            # ============================================================

            # The stop and the targets show which side the plan is on, so a
            # chart that draws them carries the test status, in the panel's
            # words (Item 7 of the Constitution, version 1.1). First in this
            # block: if it cannot be written, none of the four is drawn.
            ax.set_xlabel(f"UNTESTED: {UNTESTED_TEXT}", fontsize=12)

            atr_stop = risk_data.get("atr_stop")
            targets = risk_data.get("targets", (None, None, None))
        
            if len(targets) >= 3:
                t1, t2, t3 = targets[:3]
            else:
                t1, t2, t3 = None, None, None

            if atr_stop is not None and np.isfinite(atr_stop):
                try:
                    ax.axhline(atr_stop, color="red", linestyle="--", linewidth=1.2, label="ATR Stop")
                except Exception as e:
                    logger.warning(f"Failed to plot ATR stop: {e}")
            else:
                logger.warning("ATR stop value invalid, skipping ATR stop plot")

            for target, label, color in [(t1, "T1", "green"), (t2, "T2", "lime"), (t3, "T3", "darkgreen")]:
                if target is not None and np.isfinite(target):
                    try:
                        ax.axhline(target, color=color, linestyle="--", linewidth=1.2, label=label)
                    except Exception as e:
                        logger.warning(f"Failed to plot target {label}: {e}")
                else:
                    logger.warning(f"Target {label} value invalid, skipping")

        except Exception as e:
            logger.error(f"Failed to process risk levels: {e}")

    # ============================================================
    # CURRENT PRICE
    # ============================================================
    #
    # 17 December 2026 (docs/PHASE7_DECISIONS.md, "Ruling, 17 December 2026 --
    # the panel and the chart show the current price"). The candles drawn above
    # end at the last CLOSED one (finding 16), so the chart showed no price
    # newer than the last 4h close. live_price is the forming candle's close,
    # the number the panel prints as CURRENT PRICE, with the same decimals. A
    # run without one -- pinned data, no forming candle sent, or one whose close
    # cannot be read -- draws no line and logs nothing: the panel says which.
    if live_price is not None and np.isfinite(live_price):
        try:
            ax.axhline(live_price, color="#22d3ee", linestyle="-", linewidth=1.4,
                       label="Current price")
            ax.annotate(
                f"${live_price:.{_price_decimals(df['close'].iloc[-1])}f}",
                xy=(1.0, live_price), xycoords=("axes fraction", "data"),
                xytext=(5, 0), textcoords="offset points",
                va="center", color="#22d3ee", fontweight="bold")
        except Exception as e:
            logger.warning(f"Failed to plot the current price: {e}")

    try:
        # ============================================================
        # CHART FORMATTING WITH ERROR HANDLING
        # ============================================================

        try:
            ax.set_title("Phase‑7 Structural Quant Engine — Market Structure & Signals", fontsize=14)
        except Exception as e:
            logger.warning(f"Failed to set chart title: {e}")
            
        try:
            ax.grid(True, alpha=0.25)
        except Exception as e:
            logger.warning(f"Failed to set grid: {e}")
            
        try:
            # Entry 82: a chart without a plan can have nothing named on it
            # (no EMAs and no current price either), and an empty legend makes
            # matplotlib warn on the console.
            if ax.get_legend_handles_labels()[0]:
                ax.legend(loc="upper left")
        except Exception as e:
            logger.warning(f"Failed to set legend: {e}")

        # Date formatting with error handling
        try:
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
            fig.autofmt_xdate()
        except Exception as e:
            logger.warning(f"Failed to format dates: {e}")

        try:
            plt.tight_layout()
        except Exception as e:
            logger.warning(f"Failed to apply tight layout: {e}")
            
        try:
            plt.savefig(save_path, dpi=config.CHART_DPI, bbox_inches='tight')
            logger.info(f"Chart successfully saved to {save_path}")
        except Exception as e:
            logger.error(f"Failed to save chart to {save_path}: {e}")
            return None
        finally:
            try:
                plt.close()
            except Exception as e:
                logger.warning(f"Failed to close matplotlib figure: {e}")

        return save_path
        
    except Exception as e:
        logger.error(f"Failed to format and save chart: {e}")
        try:
            plt.close()
        except Exception:
            pass
        return None
