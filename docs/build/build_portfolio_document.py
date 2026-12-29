#!/usr/bin/env python3
"""
Builds the Phase-7 Portfolio Document: the fourteen sections that the career plan
asks for, item 4 of the six portfolio-ready criteria in docs/PHASE7_DECISIONS.md
("Two goals, and the order they finish in"). Item 5, who did what, is a document of
its own (build_ai_attribution.py).

It declares nothing. The release gate, the portfolio milestone and whether the engine
is finished are Viktor's to rule. What this says of them is what the record says.

Rewritten on 29 December 2026, read against the code and the record at 31603fc. The
text of September is kept at the tag portfolio-v1 (99e022e), and the one before this
is `git show 31603fc:docs/build/build_portfolio_document.py`. The commit that rewrote
it says what was wrong with it.

Where its numbers come from, so that they can be counted again:

  commits, test files   `git rev-list --count 31603fc`, and tests/test_*.py there
  tests                 docs/PHASE7_NEXT.md, "Test suite"
  audits, Criticals     README.md, "The audits" and "The Criticals"
  LONG trades a year    docs/PHASE7_DECISIONS.md, the two entries on the structure
                        gate, 27 and 28 December 2026
  live records          decision_log_backups/ at e3d118a: every record since the merge
                        of 22 November, of the pairs that the timer has run
  scheduled runs        the live logs on Viktor's PC, 29 December: a run is counted when any
                        pair has a record within eight minutes of the run's time
  thresholds, factors   the module that section 3 names beside the step
"""

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, CondPageBreak, HRFlowable,
    KeepTogether
)
from reportlab.platypus.tableofcontents import TableOfContents

import _output

OUTPUT_PATH = _output.output_path("Phase7_Portfolio_Document.pdf")

styles = getSampleStyleSheet()

NAVY = colors.HexColor("#1a2b4a")
STEEL = colors.HexColor("#3d5a80")
LIGHT_BG = colors.HexColor("#f3f6fa")
GREY = colors.HexColor("#5a5a5a")
INK = colors.HexColor("#222222")
RULE = colors.HexColor("#c7cfda")

styles.add(ParagraphStyle(name="ReportTitle", fontName="Helvetica-Bold", fontSize=22,
    leading=27, textColor=NAVY, spaceAfter=6, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="ReportSubtitle", fontName="Helvetica", fontSize=12.5,
    leading=17, textColor=STEEL, spaceAfter=4))
styles.add(ParagraphStyle(name="MetaLine", fontName="Helvetica", fontSize=10,
    leading=14, textColor=GREY, spaceAfter=3))
styles.add(ParagraphStyle(name="H1", fontName="Helvetica-Bold", fontSize=15.5,
    leading=20, textColor=NAVY, spaceBefore=16, spaceAfter=7, keepWithNext=1))
styles.add(ParagraphStyle(name="H2", fontName="Helvetica-Bold", fontSize=11.4,
    leading=15, textColor=STEEL, spaceBefore=8, spaceAfter=4, keepWithNext=1))
styles.add(ParagraphStyle(name="Body", fontName="Helvetica", fontSize=9.8,
    leading=14, textColor=INK, spaceAfter=7, alignment=TA_LEFT, allowWidows=0,
    allowOrphans=0))
styles.add(ParagraphStyle(name="Cell", fontName="Helvetica", fontSize=8.6,
    leading=11.6, textColor=INK))
styles.add(ParagraphStyle(name="CellHeader", fontName="Helvetica-Bold", fontSize=8.6,
    leading=11, textColor=colors.white))
styles.add(ParagraphStyle(name="Contents", fontName="Helvetica", fontSize=10,
    leading=16, textColor=INK))


# The page less its margins and the frame's own padding of six points a side.
TEXT_WIDTH = LETTER[0] - 1.5 * inch - 12


def P(text, style="Body"):
    return Paragraph(text, styles[style])


def cell(text, header=False):
    return Paragraph(text, styles["CellHeader" if header else "Cell"])


def on_page(canvas_obj, doc):
    canvas_obj.saveState()
    width, _ = LETTER
    canvas_obj.setFont("Helvetica", 8)
    canvas_obj.setFillColor(GREY)
    canvas_obj.drawString(0.75 * inch, 0.55 * inch, "Phase-7 Portfolio Document")
    canvas_obj.drawRightString(width - 0.75 * inch, 0.55 * inch, f"Page {doc.page}")
    canvas_obj.setStrokeColor(colors.HexColor("#d5dbe3"))
    canvas_obj.line(0.75 * inch, 0.72 * inch, width - 0.75 * inch, 0.72 * inch)
    canvas_obj.restoreState()


def box(paragraphs):
    t = Table([[paragraphs]], colWidths=[TEXT_WIDTH])
    t.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 1.1, STEEL),
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
        ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    return [t, Spacer(1, 8)]


def table(rows, col_widths):
    """`col_widths` are shares of the text's width. A row that is one string is a group's
    name, across the whole width."""
    data, groups = [], []
    for i, row in enumerate(rows):
        if isinstance(row, str):
            groups.append(i)
            data.append([cell(f"<b>{row}</b>")] + [""] * (len(col_widths) - 1))
        else:
            data.append([cell(c, header=(i == 0)) for c in row])
    t = Table(data, colWidths=[TEXT_WIDTH * w / sum(col_widths) for w in col_widths],
              repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.5, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ] + [("SPAN", (0, i), (-1, i)) for i in groups]
      + [("BACKGROUND", (0, i), (-1, i), LIGHT_BG) for i in groups]
      + [("NOSPLIT", (0, i), (-1, i + 1)) for i in groups]))
    return [t, Spacer(1, 9)]


class Document(SimpleDocTemplate):
    """Puts each section in the contents list, with its page, and in the PDF's outline."""

    def afterFlowable(self, flowable):
        if getattr(flowable, "style", None) is not styles["H1"]:
            return
        text = flowable.getPlainText()
        key = "section-" + text.split(".")[0]
        self.canv.bookmarkPage(key)
        self.canv.addOutlineEntry(text, key, level=0, closed=False)
        self.notify("TOCEntry", (0, text, self.page, key))


story = []


def section(number, title, room=1.2):
    """`room` is how many inches the section wants below it, or it starts a new page."""
    story.append(CondPageBreak(room * inch))
    story.append(P(f"{number}. {title}", "H1"))


# ============================================================
# TITLE
# ============================================================
story.append(P("Phase-7 Structural Quant Engine", "ReportSubtitle"))
story.append(P("Portfolio Document", "ReportTitle"))
story.append(P("29 December 2026, at commit 31603fc. The text of September is kept at the tag "
               "portfolio-v1.", "MetaLine"))
story.append(P("Viktor Ljungberg's project. Claude, Anthropic's model, wrote this text and most of "
               "the code. The AI-Attribution Statement, beside this document in the repository, "
               "says who did what.", "MetaLine"))
story.append(Spacer(1, 6))
story.append(HRFlowable(width="100%", thickness=1, color=RULE))
story.append(Spacer(1, 9))

story.extend(box([
    P("<b>In short.</b> Phase-7 reads the public prices of one cryptocurrency pair and answers "
      "LONG, SHORT or no trade, with a stop, three targets and its reasons. It cannot place an "
      "order. It has not been shown to predict anything, and nothing here claims that it has.",
      "Body"),
    P("What there is to show so far is how it was built: a written standard of 44 rules, nine "
      "audits by other companies' models, 1,312 tests, and a record of what was decided and of "
      "what went wrong.", "Body"),
    P("The document has the fourteen sections that a career plan asks for, and describes the "
      "engine of 29 December 2026. It declares nothing. Whether the release gate opens, and "
      "whether the engine is finished, are Viktor's to rule.", "Body"),
]))

contents = TableOfContents(dotsMinLevel=0)
contents.levelStyles = [styles["Contents"]]
story.append(P("Contents", "H2"))
story.append(contents)

# ============================================================
# 1. OBJECTIVE
# ============================================================
section(1, "Objective")
story.append(P(
    "The engine reads the price history of one pair and gives a direction, an entry price, a stop, "
    "three targets and a verdict on the risk. It holds no key to an exchange, places no orders and "
    "cannot move money. That is by design and for good: it informs a decision that a person makes."))
story.append(P(
    "What it may and may not do is written in the Phase-7 Engineering Constitution: 44 rules in "
    "four tiers, ratified on 26 August 2026 and in version 1.1 since 24 December. One sentence "
    "stands above them, as Tier 0: <i>“The engine must never be optimized to appear intelligent. "
    "It must be optimized to produce reliable, testable, interpretable information and decisions "
    "under real-world conditions.”</i>"))
story.append(P(
    "There are two goals, kept apart so that the second cannot delay the first. <b>Goal A</b> was a "
    "portfolio project, for a change of career into AI implementation, digitalisation and IT "
    "project coordination. It had to show architecture, testing, debugging and decisions made "
    "under constraints, and it did not have to make money. Viktor declared it reached on "
    "15 September 2026. <b>Goal B</b> is a finished engine. Since his ruling of 28 September that "
    "means one that is profitable after fees, by a test written down before there is any result "
    "(Future Development, 14). A negative answer is a result too, as long as the evidence is shown."))

# ============================================================
# 2. PROBLEM DEFINITION
# ============================================================
section(2, "Problem Definition")
story.append(P(
    "Read by eye, the same chart looks different to the same person on different days, and nothing "
    "makes a trader apply the same criteria twice. The engine applies one fixed set of rules to "
    "every run, rules that can be read and checked, whoever is looking and however the market has "
    "behaved lately."))
story.append(P(
    "This is the third build. The first two broke. The second was lost to work on backtesting, "
    "done before the project had version control, known-good checkpoints or a fixed set of data to "
    "test against. No change could be shown to be safe, and a working engine went with it. That is "
    "why this build has a written standard, and why backtesting waits until there is a net under it."))
story.append(P(
    "So the first question is not whether the engine can predict a market. It is whether it says "
    "only what it knows, and says it the same way every time. A confident number computed from "
    "broken input is worse than no number, because nothing about it looks wrong."))

# ============================================================
# 3. ARCHITECTURE
# ============================================================
section(3, "Architecture", room=4.6)
story.append(P(
    "main.py hands each pair to the signal router, which runs the engine once and asks the "
    "decision model for the action. A run goes one way through the steps below, and ends in a "
    "complete decision or in an error that is recorded as one."))
story.extend(table([
    ["Step", "Where", "What happens"],
    ["1. Fetch and check", "data/",
     "Four series of closed candles. A series with missing, repeated, stale or impossible candles is "
     "refused before anything reads it."],
    ["2. Measure", "indicators/, structure/",
     "Two moving averages, EMA20 and EMA50; RSI for momentum, ADX for the strength of the trend, ATR "
     "for ordinary movement; SuperTrend; the swings; and the price at which most was traded, the "
     "high-volume node (HVN)."],
    ["3. Direction", "models/bias_engine.py",
     "Up, down or neither, from EMA50's slope and the order of the two averages. Nothing else "
     "chooses a side."],
    ["4. Readings", "models/entry_model.py",
     "What the gates compare: the strength of the trend, the daily trend, the turnover, the trigger "
     "candle and entry quality."],
    ["5. Plan", "models/risk_model.py",
     "The stop, three targets, what the first target is worth after fees, and the verdict on the "
     "risk."],
    ["6. Decision", "models/decision_model.py",
     "The gates in their order (Decision Logic, 6). The first that fails names the answer."],
    ["7. Show and record", "core/, utils/",
     "The panel in the terminal, a chart, and one permanent record. A run that failed leaves a "
     "record in a log of its own."],
], [1.35, 1.75, 3.9]))
story.append(P(
    "Three modules make a run checkable afterwards. lineage.py hashes everything that was read and "
    "keeps the raw candles for ninety days, so that a decision can be made again from them. "
    "code_fingerprint.py hashes the engine's code, so that every record names the version that made "
    "it. decision_contract.py declares the fields that a decision must have, and the tests hold a "
    "real run to it."))
story.append(P(
    "That the engine cannot trade is checked as well. Six tests scan the source and the "
    "requirements files: for order calls, for trading libraries that are imported, for those that "
    "are declared, for trading addresses, for credentials, and for any address other than the "
    "exchange's public candles."))
story.append(P(
    "At this commit the repository holds 501 commits and 132 test files."))

# ============================================================
# 4. DATA SOURCES
# ============================================================
section(4, "Data Sources")
story.append(P(
    "There is one source: the public candles of OKX's European exchange, which need no account and "
    "no key. Until 27 December 2026 it was MEXC. The engine moved because MEXC has no licence under "
    "the EU's crypto law, and the year of paper trading that will judge the engine should rest on "
    "the prices and the fee of an exchange that has one."))
story.append(P(
    "SUIUSDT is read when no pair is named, and the scheduled runs read ten: ETH, SOL, XRP, DOGE, "
    "ADA, LINK, SUI, NEAR, UNI and PEPE. The engine refuses any timeframe but 4h, since its numbers "
    "were chosen for that one. It decides on closed candles only: the one still forming is dropped, "
    "and the exchange must have marked the last one as closed."))
story.append(KeepTogether([P("Each run reads four series:")] + table([
    ["Series", "What it is read for"],
    ["The coin against USDT, 4h, 449 closed candles", "Everything that decides, but for the next two rows."],
    ["The same pair, daily, 200 closed candles",
     "One fact: whether the last close is above or below its EMA50."],
    ["The coin against USDC, 4h, 30 closed candles",
     "One number: what was traded in the decision candle's four hours. This is the pair that a "
     "customer in the European Economic Area (EEA) can trade."],
    ["Bitcoin against USDT, 4h", "How the pair moves with Bitcoin. It is shown, and decides nothing."],
], [2.9, 4.1])))
story.append(P(
    "Every series is checked as it arrives: for missing, repeated or misplaced candles, impossible "
    "prices, a turnover that does not fit the prices, and old data. In the pairs against USDT a "
    "candle must also open within 1% of the last close. What a refused series costs depends on what "
    "it decides. Without the 4h candles the run ends in an error. Without the daily ones, or the "
    "turnover, it goes on, is marked as degraded, and cannot trade. Without Bitcoin's, only "
    "Bitcoin's section is lost."))
story.append(P(
    "Live prices cannot be fetched twice, so no change to the engine could be compared with what "
    "was there before. A run can therefore be given a folder of saved candles instead, as the tests "
    "do. A file that is missing there is an error, and never a quiet return to the live exchange."))

# ============================================================
# 5. MODULES
# ============================================================
section(5, "Modules")
story.append(P(
    "One line for each file. Claude wrote most of them. The first code came out of sessions in "
    "August with the tool Aider and five models: Claude Sonnet 4, Claude 3 Haiku, DeepSeek V3, "
    "DeepSeek R1 and Mistral Nemo. From 7 to 9 September Grok wrote a sweep of fourteen small fixes "
    "and two patches more. The AI-Attribution Statement counts the lines."))

story.extend(table([
    ["File", "What it does"],
    "Entry points",
    ["main.py", "Runs the default pair, or each pair named on the command line."],
    ["live_trading.py", "Runs the engine and writes the decision to a file in an order's form, to "
                        "look at. It sends nothing."],
    ["test_live.py", "Does that once, by hand."],
    ["run_tests.py", "A second test runner, which finds and calls the tests without pytest's "
                     "machinery."],
    "core/",
    ["config.py", "Settings: the pair, the timeframe, the exchange's address, the lengths of the "
                  "indicators. No credentials."],
    ["engine_core.py", "The pipeline itself, Phase7Engine.run()."],
    ["panel_render.py", "The panel in the terminal: the decision, what it rests on, and a line that "
                        "says that the action is an untested prediction."],
    ["threshold_text.py", "Prints a number beside its limit without rounding it across."],
    ["decision_contract.py", "Declares the fields of a decision. The tests read it; a live run does "
                             "not."],
    ["decision_log.py", "Writes one permanent record for each decision, and one for each run that "
                        "failed."],
    ["lineage.py", "Hashes the inputs and the run, and archives the raw candles for ninety days. "
                   "The hashes are kept for good."],
    ["code_fingerprint.py", "Gives the engine's code one hash, comments left out."],
    "data/",
    ["data_fetcher.py", "Fetches the candles, from OKX or from saved files, and drops the one still "
                        "forming."],
    ["validation.py", "Checks what is true of any candle of any market (Data Sources, 4)."],
    "indicators/ and structure/",
    ["indicators.py", "Computes EMA20, EMA50 and its slope, RSI, ADX, ATR and SuperTrend. One that "
                      "fails loses its column and is named. It also names a volume spike, or a wide "
                      "move on ordinary volume, and either stops a trade."],
    ["trend_readings.py", "Reads the ADX, and whether price and RSI disagree."],
    ["volume_profile.py", "Finds the prices at which most and least was traded."],
    ["structure.py", "Finds the swing highs and lows, their sequence, and which way the last closes "
                     "lean. None of them decides anything; the last one did until 28 December."],
    "models/",
    ["bias_engine.py", "The one source of direction, and the state of the volatility."],
    ["btc_context.py", "Correlation with Bitcoin, beta and market stress. Shown, and decides "
                       "nothing."],
    ["entry_model.py", "Gates 3 to 7, whether the HVN is in the trade's way, the trigger candle, and "
                       "entry quality."],
    ["risk_model.py", "The stop, the targets, what the first is worth after fees, and the verdict on "
                      "the risk."],
    ["exit_model.py", "Warnings on the panel for a trade that is already open. They decide nothing."],
    ["decision_model.py", "Runs the gates in order and names the action and its reason."],
    ["signal_router.py", "Runs the engine, refuses a result with a part missing, and sends the "
                         "decision to the log and the panel."],
    "utils/",
    ["plotting.py", "Draws the chart. No decision reads it."],
    ["decision_log_backup.py", "Keeps one committed copy of each live log, and refuses to replace it "
                               "with a log that does not extend it."],
], [1.75, 5.25]))

# ============================================================
# 6. DECISION LOGIC
# ============================================================
section(6, "Decision Logic", room=5.6)
story.append(P(
    "The engine tests one idea, a pullback in a trend. Buy when the 4h trend is up and strong and "
    "the price has come back near its average, because established trends tend to go on, and because "
    "it avoids buying the top of a swing. A SHORT is the mirror image."))
story.append(P(
    "The direction comes from one place. Everything else is a gate, which can refuse a trade and "
    "never choose its side. The gates run in this order, and the first that fails names the "
    "answer:"))
story.extend(table([
    ["Gate", "What it asks for", "If it fails"],
    ["0. Inputs", "The engine's inputs are well formed.", "WAIT"],
    ["1. Risk", "A verdict on the risk, and a pass. Extreme volatility fails, and so does a stop more "
                "than 8% or less than 0.2% from the close.",
     "NO-TRADE (RISK TOO HIGH), or (RISK NOT ASSESSED) with no verdict"],
    ["2. Direction", "EMA50 rising with EMA20 above it, for a long. EMA50 falling with EMA20 below it, "
                     "for a short.", "WAIT"],
    ["3. Trend strength", "ADX at 20 or more.", "NO-TRADE (SIGNAL UNCONFIRMED)"],
    ["5. Price and RSI", "Over four candles the two do not disagree against the trade.",
     "NO-TRADE (SIGNAL UNCONFIRMED)"],
    ["6. Daily trend", "No long while the daily close is below its EMA50.", "NO-TRADE (MACRO AGAINST)"],
    ["7. Liquidity", "The coin's USDC pair turned over at least 10,000 USDC in the decision candle's "
                     "four hours.", "NO-TRADE (THIN MARKET)"],
    ["First target", "It is worth at least 3% after a fee of 0.40% for the round trip.",
     "NO-TRADE (TARGET TOO CLOSE)"],
    ["High-volume node", "It does not lie between the close and the first target.",
     "NO-TRADE (HVN IN THE WAY)"],
    ["8. Trigger", "The candle closes beyond its open and the last close, the trade's way, on more "
                   "volume than the median of the 20 candles before it.", "WAIT"],
    ["9. Entry quality", "At least 50 points of 100.", "WAIT"],
], [1.25, 3.4, 2.35]))
story.append(P(
    "There is no gate 4. It was the structure gate, which asked that the last five closes lean the "
    "trade's way, and in a pullback they lean the other way. Viktor's ruling of 28 December 2026 took "
    "it out (Major Problems, 9)."))
story.append(P(
    "<b>Entry quality</b> says how near the close is to a pullback, counted in ATRs, the market's "
    "ordinary movement. Up to 80 points fall to nothing as the close moves three ATRs from the "
    "middle of the band between the two averages, and up to 20 more as it moves two ATRs from the "
    "HVN. From 50 points the answer is CONSERVATIVE LONG or SHORT, and from 70 LONG or SHORT, which "
    "becomes AGGRESSIVE if the close is inside the band and volatility is low or medium."))
story.append(P(
    "<b>The plan.</b> The stop lies 1.2 ATRs from the close, times 1.35 when volatility is high and "
    "0.85 when it is low. The targets lie one, two and three times as far away on the other side. "
    "So the first target is as far away as the stop, and to be worth 3% after the fee it must be "
    "3.4% away. In low and medium volatility the stop is at most 2.4% away. The engine therefore "
    "trades only when volatility is high, and AGGRESSIVE cannot be reached today."))
story.append(P(
    "<b>When a reading fails</b> it is never replaced by a number. If a gate needs it, the run goes "
    "on, is marked as degraded and names what was missing, and any action with a side becomes "
    "NO-TRADE (DEGRADED INPUT). If no gate needs it, it is recorded and refuses nothing. Without ATR "
    "no stop can be drawn, and the run ends in an error."))
story.append(P(
    "<b>A last check of the action</b> against the plan's own targets: rising targets are a long, and "
    "falling ones a short. If the two disagree, the answer is NO-TRADE (PLAN CONTRADICTS ACTION). "
    "One of them is wrong, and the engine cannot tell which, so it does not pick."))
story.append(P(
    "<b>What an action means.</b> On spot, which is the only way Viktor trades, SHORT means to sell and "
    "wait. A LONG or a SHORT is a prediction that the price reaches the first target before the stop. "
    "No backtest has tested it, and the panel, the log, the simulated order and the chart of a run "
    "with a plan say so."))

# ============================================================
# 7. TESTING METHODOLOGY
# ============================================================
section(7, "Testing Methodology")
story.append(P(
    "The suite holds 1,312 tests at this commit and is run three ways: by pytest; by pytest without "
    "the indicator library pandas_ta, since what does not need it must pass alone; and by "
    "run_tests.py, so that the result does not rest on one test driver."))
story.append(P(
    "<b>Pinned decisions.</b> Two sets of made-up candles are kept with the exact decision that the "
    "engine must give on each: a trade refused, NO-TRADE (TARGET TOO CLOSE), and a trade taken, "
    "CONSERVATIVE LONG. The test goes in the same way as a live run and compares the whole decision, "
    "so a change in what the engine decides does not go unnoticed."))
story.append(P(
    "<b>Every deciding part has to matter.</b> The whole engine decides twice on candles that live "
    "runs kept, with the part and without it, to show that the part can change the answer. Where no "
    "recorded run shows it, some candles are altered. This shows that a part matters, not that it "
    "makes the trades better."))
story.append(P(
    "<b>A test must be able to fail.</b> A fixed defect gets a test named for the defect, and what the "
    "test guards is then broken on purpose, to see it fail. A check that refused everything would "
    "pass every test of refusal, so there is also a test that clean data is let through."))
story.append(P(
    "<b>A result is given with the place it comes from.</b> Claude tests a change in a sandbox, and "
    "again in a fresh copy of the repository. The tests run once more on Viktor's machine when he "
    "lands it, and since 25 December GitHub runs them all three ways on every push. GitHub also "
    "installs the project from nothing on Windows, on Linux and on two kinds of Mac when the "
    "instructions for that change. On a Mac one or three tests fail, known and harmless."))
story.append(P(
    "<b>A live run comes before the commit</b> when the engine's code has changed, and its record is "
    "read first."))

# ============================================================
# 8. DEBUGGING PROCESS
# ============================================================
section(8, "Debugging Process")
story.append(P(
    "<b>Run it.</b> Running the code finds what reading it does not. The first audit was four runs by "
    "two models, and all of them only read the code. Then a test harness ran the engine. It found two "
    "defects that they had missed, and showed that a third, which one of them had seen and taken for "
    "harmless, kept the published repository from starting at all on a fresh clone. Later it caught "
    "a chart drawn without its candles, an error that killed every run, and a test that contradicted "
    "the design it was written to check."))
story.append(P(
    "<b>Break it on purpose.</b> The audit of 30 August named two readings that could be missing on the "
    "decision candle and still pass as measured. Taking that one value out of each indicator in turn "
    "showed the same fault in all six."))
story.append(P(
    "<b>Mend it where the value is made.</b> One price level, which was invented when none could be "
    "found, was mended twice where it showed before the code that invented it was changed."))
story.append(P(
    "<b>Try it on the past.</b> A change can be tried on past candles before it goes in. When the "
    "structure gate was taken out, 22,623 decisions were made again without it, and each came out "
    "as its old record said it would."))
story.append(P(
    "<b>Say what was checked.</b> On 3 September 2026 Viktor caught five errors of Claude's in one "
    "session, all of one shape: a conclusion stated with the same confidence whether or not it had "
    "been checked. The rule since then: a claim that has not been checked says so, in the same sentence. "
    "Hedging everything would not have helped, since it hides the same difference."))

# ============================================================
# 9. MAJOR PROBLEMS
# ============================================================
section(9, "Major Problems")
story.append(P(
    "These eight changed the engine most, or the way the work on it is done."))

story.append(P("1. A working build was lost to backtesting", "H2"))
story.append(P(
    "It happened before this build began (Problem Definition, 2). One bad change could not be "
    "isolated or taken back, and it took the live engine with it."))

story.append(P("2. Invented numbers in place of failed ones (27 August)", "H2"))
story.append(P(
    "A failed indicator was replaced by a confident constant, with nothing to show it: RSI 50, ADX "
    "25, a bullish SuperTrend. Two such values then earned full points. A missing RSI counted as "
    "“not extended”, and a missing HVN was set to the price itself, which made the distance to it "
    "zero. A fallback in the risk model put the stop 1% below the price and the targets above it, "
    "whichever way the trade went."))

story.append(P("3. A log that was never written (27 August)", "H2"))
story.append(P(
    "Every run ended by saying that the trade had been logged, to a file that no code wrote. The "
    "repair was one line. Viktor raised it to Critical all the same: a tool whose purpose is a "
    "record had claimed one that did not exist."))

story.append(P("4. One signal counted four times (27 August)", "H2"))
story.append(P(
    "One number, trend health, was 30% of the direction score. It was added again to the confidence, "
    "it was the base of the validation score, and it was shown once more as the quality of the "
    "trade. The panel showed four signals that agreed, and there was one."))

story.append(P("5. An old value that looked new (30 August)", "H2"))
story.append(P(
    "When an indicator had no value on the decision candle, the value before it was copied forward, "
    "and the check asked only whether the indicator had failed altogether. The audit of 30 August "
    "rated this Critical. It was then left out of the project's own list of repairs, which said for "
    "two days that all five of that audit's Criticals were fixed. Reading the report again, instead "
    "of the list, found it."))

story.append(P("6. A LONG printed over a short plan (2 September)", "H2"))
story.append(P(
    "On live prices the engine printed CONSERVATIVE LONG with the stop above the price and three "
    "falling targets. Every number was right and the label was wrong: the action and the plan had "
    "read the direction from different places, and nothing compared them. Anyone who followed the "
    "label would have bought what the engine had just analysed as a short. The audits had read past "
    "it, and a live run showed it."))

story.append(P("7. A trend that voted twice (October)", "H2"))
story.append(P(
    "The daily trend could move a trade between CONSERVATIVE LONG and LONG, and so could a bonus for "
    "agreeing with the trend that the direction already came from. Both broke the rule that one "
    "piece of evidence is counted once. These are the two Criticals that are still open on the "
    "record: they are fixed, and no independent auditor has read the fixes."))

story.append(P("8. Two rules that asked for opposite things (December)", "H2"))
story.append(P(
    "Viktor called it a problem that the engine said no 99 times out of 100. Counted on the rising "
    "days since August, it took 10 LONG trades where the year of paper trading needs 34. The idea "
    "it tests is a pullback, and the structure gate asked that the last five closes lean the trade's "
    "way, which in a pullback they do not. The gate had been kept on 25 October, at Claude's "
    "suggestion, in the same ruling that made the pullback the engine's idea."))

# ============================================================
# 10. SOLUTIONS
# ============================================================
section(10, "Solutions")
story.append(P(
    "The fixes have one thing in common. The structure was changed, so that the mistake cannot be made "
    "again or is stopped when it is, where a note asking for care would have been easier."))
story.extend(table([
    ["Problem", "What was changed"],
    ["1. Backtesting",
     "An order that is written down. The portfolio milestone was tagged first, so that nothing later "
     "can damage it. A backtest may be built only after an independent auditor has found the rules "
     "it rests on met, and it must decide through the same path as a live run."],
    ["2. Invented numbers",
     "A failed indicator loses its column and is named. If a gate needs it, the run is marked as "
     "degraded and cannot trade."],
    ["3. The log",
     "The record is written, and the panel says so only when the write has returned the file's path."],
    ["4 and 7. Evidence counted more than once",
     "The weighted score, trend health and the confidence are gone. The direction is two facts about "
     "the averages, and everything else is a gate that can only refuse."],
    ["5. An old value",
     "One check for every indicator, unusable_reason(), asks whether there was a value on the decision "
     "candle itself. If not, the indicator has failed."],
    ["6. LONG over a short plan",
     "One source of direction, and the last check of the action against the plan's own targets."],
    ["8. Opposite rules",
     "The gate was taken out for what it contradicts, and not to get more trades. The engine with the "
     "gate stays in the backtest, as one of the three versions compared."],
], [1.9, 5.1]))

# ============================================================
# 11. RESULTS
# ============================================================
section(11, "Results")
story.append(P(
    "The engine has not been shown to predict anything. What has been shown is narrower: the same "
    "candles give the same decision, a run in which a gate's reading failed does not trade, and "
    "each record names the code and the candles it came from."))

story.append(CondPageBreak(2.4 * inch))
story.append(P("The audits", "H2"))
story.append(P(
    "Other companies' models have audited the engine nine times. Claude prepares what they are given "
    "and answers what they find, Viktor adjudicates, and neither of the two can declare the engine "
    "compliant. Since round 7 an auditor is also scored on four known defects that are kept from "
    "it."))
story.extend(table([
    ["When", "Auditor", "What came back"],
    ["27 August", "DeepSeek V4 Pro, one run; Kimi K3, three",
     "From the source alone, ten findings. Then all 44 rules: 17 Non-compliant, three of them "
     "Critical."],
    ["30 August", "GPT-5.6 Luna Pro", "All 44 rules: fifteen findings, five of them Critical."],
    ["Round 2, 2 September", "Qwen3.8-Max, then Kimi K3",
     "No report. The Constitution never reached them in a form they could read."],
    ["Round 3, 5 September", "GLM 5.3 Flash",
     "Eleven findings, all Minor. Not independent: its lab had written the plan that the fixes "
     "followed."],
    ["Round 4, 5 September", "Kimi K3", "Seven findings, none Critical."],
    ["Round 5, 12 September", "GPT-6 Astra", "Twelve findings, three of them Critical."],
    ["Round 6, 13 September", "Meta's Muse Spark 1.3",
     "Three findings, none Critical. It checked their fixes the next day."],
    ["Round 7, 30 September", "Poolside's Laguna S 2.1",
     "None of the four known defects in either of two runs, so its ratings do not count."],
    ["Round 8, 4 October", "Xiaomi's MiMo-V2.6-Pro",
     "None of the four, then two, with ten findings. The findings were taken up, and Viktor ruled that "
     "its ratings do not count. On 17 October it checked the fixes."],
], [1.6, 1.85, 3.55]))
story.append(P(
    "In all, seventeen defects have been rated or ruled Critical: fourteen from these audits, one "
    "that a live run showed, and two that Claude found. Fifteen are resolved, which means that a "
    "later independent audit has read the code with the fix in it. Two are fixed and wait for that. "
    "While one is open the release gate is closed, and nothing the engine prints may be relied on for a "
    "real trade. The gate was open from 15 September, when the project was tagged portfolio-v1, to "
    "5 October, and again from 17 to 20 October."))

story.append(P("The redesign", "H2"))
story.append(P(
    "On 25 October Viktor ruled, at Claude's suggestion, that the way the indicators decide should be "
    "made anew: one source of direction, and gates in place of a weighted score. The design went "
    "through fourteen drafts and was approved on 12 November. It was built in seven stages on a "
    "branch of its own, each run on live prices before its commit, and merged on 22 November."))
story.append(P(
    "In December the engine was made to look for candles that are possible and still wrong, and to "
    "leave a record when a run fails. It moved to OKX, and lost the gate that contradicted its idea. "
    "Version 1.1 of the Constitution was ratified on 24 December. Its two changed rules are in the "
    "words of a reviewer from another lab, GPT-6 Astra."))

story.append(P("How often it trades", "H2"))
story.append(P(
    "Since 17 October the engine has run every four hours on ten pairs, logging only. From the merge to "
    "27 December the logs of those pairs hold 861 records. Nine name a side, and all nine are SHORT, "
    "in a market whose daily trend was falling in 857 of them. A SHORT opens nothing on spot, so "
    "there is not one trade to judge yet."))
story.append(P(
    "On the prices of 2020 to 2023 today's engine gives 7.7 LONG trades a year for each pair, where "
    "it gave 3.3 with the structure gate. The year of paper trading needs 10 from each of ten pairs. Which "
    "would have won was not looked at."))

# ============================================================
# 12. LIMITATIONS
# ============================================================
section(12, "Limitations")
story.append(P(
    "<b>Nobody knows whether it works.</b> What has been checked is that the engine computes what it "
    "says it computes. Nothing yet shows that the result says anything about the next price."))
story.append(P(
    "<b>Today's engine has not been audited.</b> The redesign, the move to OKX and the loss of a gate "
    "all came after the last audit."))
story.append(P(
    "<b>It trades rarely</b> (Results, 11). Whether the structure gate kept good trades out or bad ones is "
    "not known."))
story.append(P(
    "<b>It reads one market and would be used in another.</b> A customer in the EEA cannot trade the pairs "
    "against USDT that it decides on. Over ninety days the closes of the USDT and the USDC pairs were "
    "typically 0.1% apart and at most 0.65%, so a stop can be touched in one and not in the other."))
story.append(P(
    "<b>Three of its rules cannot change an answer</b> as it stands: the AGGRESSIVE tier, the limit of "
    "8% on the stop, and a second one at 15%. Outside extreme volatility, which is refused in any "
    "case, no stop is over 6.5%. By the Constitution's Item 16 each of the three is a finding. "
    "Whether they stay is not decided."))
story.append(P(
    "<b>Four known minor defects are left in on purpose,</b> so that the next auditor can be scored on "
    "them."))
story.append(P(
    "<b>It trades trends only.</b> Viktor himself trades ranges, at levels drawn by hand."))
story.append(P(
    "<b>Its record has holes.</b> It runs on one PC, and a run is missed when the PC is off. Of the 436 "
    "runs scheduled from 17 October to 29 December, 174 happened. A computer that is always on is "
    "planned before the year of paper trading."))
story.append(P(
    "<b>Entry quality is a little blurred.</b> The HVN is the middle of a price bin, so the score is known "
    "to about two to four points."))
story.append(P(
    "<b>Documents fall behind.</b> Twice this month this one was found to hold statements about the "
    "engine or its history that had been wrong since September. A document is as good as the last "
    "time someone held it against the code and the record."))

# ============================================================
# 13. LESSONS LEARNED
# ============================================================
section(13, "Lessons Learned")
story.append(P(
    "<b>Another method beats another reader.</b> Reading the code and running it find different defects. "
    "A second model that read it did not find what the first run of it showed."))
story.append(P(
    "<b>The plan is not the source.</b> A whole Critical was missing from the list of repairs, and every "
    "look at that list said that the work was done. Go back to the report, the code or the log, and "
    "not to the summary of it."))
story.append(P(
    "<b>Change the structure instead of asking for care.</b> The scripts that build the documents wrote "
    "to a folder outside the repository, and a reminder to copy the files across did not work. Now "
    "no script has a path of its own. The tests that hold the engine to reading only, and the saved "
    "candles that never fall back to the live exchange, rest on the same idea."))
story.append(P(
    "<b>Test the rules against each other.</b> Each gate had been shown to do its job. That two of them "
    "wanted opposite things came out only when someone counted how often the engine said yes."))
story.append(P(
    "<b>Ask what a number rests on.</b> In November Claude projected 311 trades a year from the records. "
    "It rested on eight SHORTs, which open nothing on spot."))
story.append(P(
    "<b>A rename is not a small change.</b> Renaming confidence_score to confidence once broke fourteen "
    "modules. The fields of a decision are now declared in one place, and a test fails when one of "
    "them is gone."))
story.append(P(
    "<b>Independence has to be written down.</b> A lab whose model has worked on the code never audits it. "
    "A model that has only read the project may audit it in a new conversation, if its provider does "
    "not train on what it was sent. Kept from memory, the list of who had seen what was wrong for a "
    "week. It is now checked against the provider's own log."))
story.append(P(
    "<b>Keep the mistakes.</b> In the engineering log and in the decisions, a correction is a new entry "
    "that names the old one. What was wrong can still be read."))

# ============================================================
# 14. FUTURE DEVELOPMENT
# ============================================================
section(14, "Future Development")
story.append(P(
    "<b>An outside tester</b> gets a version on 10 January 2027, labelled as not yet audited again."))
story.append(P(
    "<b>An independent audit</b> by Amazon's Ergo 1.0, sent through OpenRouter. No model of Amazon's has "
    "been shown the project. It is to read the whole engine and is scored on the four known defects, and "
    "its ratings are the ones that count toward the release gate and toward backtesting."))
story.append(P(
    "<b>Goal B, the backtest.</b> Its rules were written before any of it was built. Three versions of the "
    "engine are compared on ten pairs from 2020 to 2023, and one of them runs once on January 2024 to "
    "May 2026, against buying and holding the same pairs. The verdict is POSITIVE, NEUTRAL, NEGATIVE "
    "or INCONCLUSIVE, by limits fixed in advance, and a negative one completes the goal as well as a "
    "positive one. After it comes a second strategy, for ranges, with a log and a verdict of its own."))
story.append(P(
    "<b>A year of paper trading,</b> on a computer that is always on. The engine is finished when one "
    "version of it has at least 100 closed trades on data it was not tuned on, at least 60% of them at "
    "the first target before the stop, a profit after fees, and a better result than random longs "
    "with the same stop and target. Results are read after 3, 6, 9 and 12 months, and a reading "
    "changes nothing."))
story.append(P(
    "The portfolio milestone stands whatever comes of this. The tag portfolio-v1 is not moved, even "
    "though later rounds found defects in the code it marks. What remains is to find out, with "
    "evidence, whether the engine works."))

doc = Document(OUTPUT_PATH, pagesize=LETTER,
    leftMargin=0.75 * inch, rightMargin=0.75 * inch,
    topMargin=0.75 * inch, bottomMargin=0.85 * inch,
    title="Phase-7 Portfolio Document", author="Claude, for Viktor Ljungberg")
doc.multiBuild(story, onFirstPage=on_page, onLaterPages=on_page)
print(f"Built: {OUTPUT_PATH}")
