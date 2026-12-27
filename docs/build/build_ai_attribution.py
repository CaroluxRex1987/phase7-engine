#!/usr/bin/env python3
"""
Builds the Phase-7 AI-Attribution Statement -- item 5 of the six
portfolio-ready criteria in docs/PHASE7_DECISIONS.md ("Two goals, and the order
they finish in"): "What Viktor designed, decided, tested and ruled on,
versus what Claude produced."

It is a separate document from Phase7_Portfolio_Document.pdf (item 4). That one
tells the project's story; this one says who did what, and where each claim can
be checked.

Rewritten on 27 December 2026, read against the record at commit e3d118a. The
text of 14 September 2026 is kept at the tag `portfolio-v1`; the commit that
rewrote it says what was wrong with it.

How its numbers were counted, so that they can be counted again:

  lines of code   `git blame --line-porcelain HEAD` at e3d118a on every .py file
                  in core, data, indicators, models, structure and utils, with
                  main.py, live_trading.py and test_live.py; comments and blank
                  lines included. A line belongs to the commit that last changed
                  it, and the commit to the model on its Co-Authored-By line.
  Grok's commits  name no model. docs/PHASE7_DECISIONS.md does, "Correction, 27
                  December 2026"; its source is `git show
                  8fd6edd:docs/PHASE7_HISTORY.md`, at "CLOSED 7-8 September 2026
                  (Grok session)" and under Kimi's Finding 2.
  rulings         every entry in docs/PHASE7_DECISIONS.md headed "Ruling, <a date
                  from 1 October 2026 on>" was read for how it says it was made.
  decisions       every entry there headed "Decision, <a date from then on>".
"""

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)

import _output

OUTPUT_PATH = _output.output_path("Phase7_AI_Attribution.pdf")

styles = getSampleStyleSheet()

NAVY = colors.HexColor("#1a2b4a")
STEEL = colors.HexColor("#3d5a80")
LIGHT_BG = colors.HexColor("#f3f6fa")
GREY = colors.HexColor("#5a5a5a")

styles.add(ParagraphStyle(name="ReportTitle", fontName="Helvetica-Bold", fontSize=22,
    leading=27, textColor=NAVY, spaceAfter=6, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="ReportSubtitle", fontName="Helvetica", fontSize=12.5,
    leading=17, textColor=STEEL, spaceAfter=4))
styles.add(ParagraphStyle(name="MetaLine", fontName="Helvetica", fontSize=10,
    leading=14, textColor=GREY, spaceAfter=2))
styles.add(ParagraphStyle(name="H1", fontName="Helvetica-Bold", fontSize=15,
    leading=19, textColor=NAVY, spaceBefore=14, spaceAfter=7, keepWithNext=1))
styles.add(ParagraphStyle(name="H2", fontName="Helvetica-Bold", fontSize=11.4,
    leading=15, textColor=STEEL, spaceBefore=8, spaceAfter=4, keepWithNext=1))
styles.add(ParagraphStyle(name="Body", fontName="Helvetica", fontSize=9.8,
    leading=14, textColor=colors.HexColor("#222222"), spaceAfter=7, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="Cell", fontName="Helvetica", fontSize=8.6,
    leading=11.6, textColor=colors.HexColor("#222222")))
styles.add(ParagraphStyle(name="CellHeader", fontName="Helvetica-Bold", fontSize=8.6,
    leading=11, textColor=colors.white))


def P(text, style="Body"):
    return Paragraph(text, styles[style])


def cell(text, header=False):
    return Paragraph(text, styles["CellHeader" if header else "Cell"])


def on_page(canvas_obj, doc):
    canvas_obj.saveState()
    width, _ = LETTER
    canvas_obj.setFont("Helvetica", 8)
    canvas_obj.setFillColor(GREY)
    canvas_obj.drawString(0.75 * inch, 0.55 * inch, "Phase-7 AI-Attribution Statement")
    canvas_obj.drawRightString(width - 0.75 * inch, 0.55 * inch, f"Page {doc.page}")
    canvas_obj.setStrokeColor(colors.HexColor("#d5dbe3"))
    canvas_obj.line(0.75 * inch, 0.72 * inch, width - 0.75 * inch, 0.72 * inch)
    canvas_obj.restoreState()


def box(paragraphs, border_color=STEEL, bg=LIGHT_BG):
    t = Table([[paragraphs]], colWidths=[7.0 * inch])
    t.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 1.1, border_color),
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    return [t, Spacer(1, 8)]


def table(rows, col_widths):
    data = [[cell(c, header=(i == 0)) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=[w * inch for w in col_widths], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#c7cfda")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_BG]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return [t, Spacer(1, 8)]


story = []

# ============================================================
# TITLE
# ============================================================
story.append(P("Phase-7 Structural Quant Engine", "ReportSubtitle"))
story.append(P("AI-Attribution Statement", "ReportTitle"))
story.append(P("27 December 2026, at commit e3d118a. The text of 14 September is kept at the tag "
               "portfolio-v1.", "MetaLine"))
story.append(Spacer(1, 6))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#c7cfda")))
story.append(Spacer(1, 8))

story.extend(box([
    P("This says who decided, who wrote and who checked what in this project, and where each "
      "claim can be checked. In short:", "Body"),
    P("<b>Viktor Ljungberg</b> started the project and owns it. He rules on what the engine "
      "should do, and nothing enters the repository unless he lands it.", "Body"),
    P("<b>Claude</b>, Anthropic's model, wrote most of the code, the tests and the text, this "
      "text included. Since October it has also made the technical decisions, each of them "
      "Viktor's to reverse.", "Body"),
    P("<b>Other companies' models</b> wrote some of the code and the words of two of the "
      "Constitution's rules, and made every audit.", "Body"),
]))

# ============================================================
# 1. THE CODE
# ============================================================
story.append(P("Who wrote the code", "H1"))
story.append(P(
    "Since 2 September every commit that changes code names the model that wrote it, on its "
    "Co-Authored-By line, but for Grok's. This is where each line of today's engine comes from, "
    "by the commit that last changed it:", "Body"))
story.extend(table([
    ["The engine's 14,683 lines, comments included", "Lines", "Share"],
    ["<b>Claude, named by the commit.</b> Opus 5: 4,610. Opus 5.5: 3,460. Fable 5.2: 969. "
     "Sonnet 4, through the tool Aider: 710. Opus 5.6: 701. Sonnet 5: 405. Sonnet 5.5: 49.",
     "10,904", "74.3%"],
    ["<b>Claude, by the project's record.</b> The commits of 29 August to 1 September name no "
     "model. docs/PHASE7_NEXT.md as it stood at c4dfcc7 calls it code that Claude fixed.",
     "2,037", "13.9%"],
    ["<b>No model named.</b> The engine as it was first published on 26 August (1,257), most of it "
     "Claude's by the Constitution's own word, and commits made with Aider on 24 August (393). "
     "Five models ran through Aider then: Claude Sonnet 4, Claude 3 Haiku, DeepSeek V3, "
     "DeepSeek R1 and Mistral Nemo.",
     "1,650", "11.2%"],
    ["<b>Grok</b> (xAI), 7 to 9 September: a sweep of fourteen small fixes and two patches more. "
     "Commits 22afea2, 4d56f2a, c3b0d43, 5e2e9f3 and ef00765.",
     "92", "0.6%"],
], col_widths=[5.6, 0.7, 0.7]))
story.append(P(
    "Of the tests' 41,784 lines, 88% come from commits that name Claude, and the rest, but for one "
    "line of Grok's, from those of 29 August to 1 September.", "Body"))

# ============================================================
# 2. THE TEXT
# ============================================================
story.append(P("Who wrote the text", "H1"))
story.append(P(
    "Claude drafted the Constitution from a discussion of principles between the two of them, and "
    "revised it eight times before Viktor ratified it on 26 August. It also wrote the entries that "
    "record his rulings, README, the engineering log, the commit messages and this statement.",
    "Body"))

# ============================================================
# 3. THE DECISIONS
# ============================================================
story.append(P("Who decided", "H1"))
story.append(P(
    "The rulings are Viktor's. docs/PHASE7_DECISIONS.md holds them, and since the end of September "
    "it says how each was made. The order used to be that he wrote his position first and Claude "
    "criticised it. That has become rare. From 1 October to 27 December 2026 the file gained 93 "
    "rulings: 84 record that he agreed to what Claude suggested, eight are his own words or his own "
    "position, and one he handed to Claude. In the same time it gained 50 decisions of Claude's.",
    "Body"))

story.append(P("Some rulings that were his own, or went against Claude's advice", "H2"))
story.extend(table([
    ["Date", "What he ruled", "Where to check it"],
    ["26 August", "The four rules on credentials, Items 18 to 21 of the Constitution. The engine "
                  "may never hold a key that can trade.",
     "The Constitution, Version History, Revision 6"],
    ["27 August", "He had the Constitution read by a hostile reviewer, on his own, while Claude "
                  "was not available. The release gate came out of it.",
     "Engineering Notes, Entry #28"],
    ["29 August", "Degrade, don't halt. A failed input is recorded and the run goes on, but it "
                  "cannot authorize a trade. The reviewer and Claude both leaned the other way.",
     "Commit f8bc825; models/decision_model.py, _apply_degradation()"],
    ["2 September", "A run whose decision log cannot be written may still authorize a trade, "
                    "with a warning. Claude advised against it.",
     "tests/test_unwritable_log_dir.py; commit d26509f"],
    ["14 September", "A NEUTRAL reading prints no line about direction. Claude had added one "
                     "that nobody asked for.",
     "Commit 39e0e79"],
    ["21 September", "The independent audit waits, and the engine is worked on first.",
     "PHASE7_DECISIONS.md, that date"],
    ["28 September", "What the engine claims: a LONG should reach its first target before its "
                     "stop, and that target must leave at least 3% after fees. Spot only.",
     "PHASE7_DECISIONS.md, that date"],
    ["29 September", "What has to be true before backtesting may be built.",
     "PHASE7_DECISIONS.md, that date"],
    ["20 December", "The stop and the three targets stay as they are.",
     "PHASE7_DECISIONS.md, that date"],
], col_widths=[0.95, 3.95, 2.1]))

story.append(P("What he has handed to Claude", "H2"))
story.extend(table([
    ["Date", "What", "Where to check it"],
    ["31 August", "The three rulings that the second audit asked for, on Items 3, 11 and 14.",
     "PHASE7_DECISIONS.md, \u201cThree rulings\u201d"],
    ["2 September", "The rule on what clears a model that has already seen the project.",
     "The same file, 25 December, point 4"],
    ["4 October", "Every decision needed to get the next independent audit made. Accepting or "
                  "refusing its result stays Viktor's.",
     "The same file, \u201cDelegation\u201d"],
    ["29 October", "Technical questions. His words: \u201cyou are the engineer and the brain of "
                   "this project. I am just the manager.\u201d",
     "The same file, 30 October"],
    ["1 November", "What to work on next.", "The same file, that date"],
    ["18 December", "The last entries on the list of work before the audit.",
     "The same file, that date, entry 17"],
], col_widths=[0.95, 3.95, 2.1]))
story.append(P(
    "What stays his: whether a change goes in, whether an audit's result is accepted, every "
    "amendment to the Constitution, what opens backtesting, and anything that is paid for or "
    "sent.", "Body"))

story.append(P("How a change gets in", "H2"))
story.append(P(
    "Claude delivers a patch with a message that says what it does, what to expect and what was "
    "tested. Viktor lands it on his own machine with one command, which applies it, runs the "
    "tests, commits and pushes, and stops at the first difference. A change to the engine's code "
    "waits for a run on live prices as well, and Claude reads its record before the commit. So the "
    "record shows what was put to Viktor and that he accepted it. It does not show that he "
    "reviewed the code, which the text of September claimed.", "Body"))

# ============================================================
# 4. OTHER MODELS
# ============================================================
story.append(P("What came from other companies' models", "H1"))
story.extend(table([
    ["What", "Whose"],
    ["Code", "Grok's five commits, and what DeepSeek V3, DeepSeek R1 and Mistral Nemo wrote "
             "through Aider in August. No commit says how much that was."],
    ["Two rules of the Constitution", "Items 7 and 16 of version 1.1, in force since 24 December, "
                                      "are in the words of GPT-6 Astra (OpenAI)."],
    ["The first remediation plan", "GLM 5.3 (Zhipu). docs/Phase7_Remediation_Plan.pdf is its "
                                   "text, unedited."],
    ["Reviews of the Constitution", "Copilot, Gemini and ChatGPT read its drafts, and GPT-5.6 Luna "
                                    "Pro and GPT-6 Astra the ratified text. What each led to is in "
                                    "its Version History."],
    ["Every audit", "README.md, \u201cThe audits\u201d: who made each, what came back, and whether "
                    "it counts as independent."],
], col_widths=[2.0, 5.0]))
story.append(P(
    "Neither Viktor nor Claude can declare the engine compliant. Claude prepares what an auditor "
    "is given and writes none of the findings; the auditor produces them; Claude answers each one; "
    "and Viktor adjudicates. A lab whose model has worked on the engine's code cannot audit it. "
    "That rules out Anthropic, DeepSeek, Mistral and xAI.", "Body"))

# ============================================================
# 5. WHERE CLAUDE WAS WRONG
# ============================================================
story.append(P("Some places where Claude was wrong", "H1"))
story.extend(table([
    ["Date", "What was wrong", "How it came to light"],
    ["26 August", "In the fourth revision of the Constitution a reason drifted toward the engine "
                  "sizing positions.",
     "Viktor caught it on his own reading, before he ratified it."],
    ["1 September", "Claude told Viktor that nine findings were still open. It had read that in "
                    "an audit report; three of them were already fixed.",
     "Claude opened each place that the report quoted."],
    ["3 September", "Five errors in one session, all of one shape: a conclusion stated with the "
                    "same confidence whether or not it had been checked.",
     "Viktor named the pattern. His rule since: a claim that has not been checked says so."],
    ["14 September", "This statement quoted the Constitution as saying that the auditor writes "
                     "none of the findings. It says that of Claude. The statement also dated a "
                     "ruling of 29 August two days early, and did not say that Grok had written "
                     "code.",
     "Claude, reading it against the record on 27 December."],
    ["11 November", "A reading projected 311 trades a year. It rested on eight SHORTs, which open "
                    "nothing on a spot market, and said nothing about LONGs.",
     "Claude, in the records, on 24 December."],
], col_widths=[0.95, 3.75, 2.3]))

doc = SimpleDocTemplate(OUTPUT_PATH, pagesize=LETTER,
    leftMargin=0.75 * inch, rightMargin=0.75 * inch,
    topMargin=0.75 * inch, bottomMargin=0.85 * inch,
    title="Phase-7 AI-Attribution Statement", author="Claude, for Viktor Ljungberg")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print(f"Built: {OUTPUT_PATH}")
