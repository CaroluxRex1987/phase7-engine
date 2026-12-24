#!/usr/bin/env python3
"""
Builds the Phase-7 Engineering Constitution, version 1.1, ratified by Viktor on
24 December 2026, and its text; and the copy an auditor is given, and its text.

    python docs/build/build_constitution_v1_1.py

writes four files:

    docs/Phase7_Engineering_Constitution_v1.1_RATIFIED.pdf      the document
    docs/Phase7_Constitution_v1.1_full_text.txt                 its text
    docs/audit_package/Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.pdf
    docs/audit_package/Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.txt

It needs reportlab (docs/build/README.md) and pdftotext (poppler). The PDFs are
built without a time stamp, so the same script and the same reportlab give the
same bytes.

HOW IT STANDS TO VERSION 1.0. Version 1.0 is built by build_constitution_rev1.py,
which stays as it is, so that v1.0 can still be rebuilt. This script began as a copy
of it. What the two documents say differently is v1.1: the changes are
docs/Phase7_Constitution_v1.1_draft.md, with the outside reviewer's wording where it
gave one (docs/PHASE7_DECISIONS.md, "Ruling, 24 December 2026 -- v1.1 of the
Constitution is ratified ..." and the decision after it). Ratified text is not edited
here. A later change is a new version, with a script of its own.

THE AUDITOR'S COPY. An auditor is given the whole document, less the words that say
how an earlier audit came out. Those words are wrapped in outcome() below, where they
stand. The document prints them; the auditor's copy prints a numbered note in their
place. Version 1.0's copy was cut at page 29 instead, which also cut Amendment control,
the release gate and the glossary, and the outside review of 24 December 2026 found
that an audit cannot be held against rules its auditor was not given.
tests/test_send_audit_round.py compares the two texts: they are the same, word for
word, but for those passages and the notes that take their place.
"""

import hashlib
import os
import subprocess
import sys

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)

import _output

OUTPUT_PATH = _output.output_path("Phase7_Engineering_Constitution_v1.1_RATIFIED.pdf")
FULL_TEXT_PATH = _output.output_path("Phase7_Constitution_v1.1_full_text.txt")
AUDIT_COPY_PATH = os.path.join(_output.DOCS_DIR, "audit_package",
                               "Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.pdf")
AUDIT_TEXT_PATH = AUDIT_COPY_PATH[:-len("pdf")] + "txt"

PAGE_HEADER = "Phase-7 Engineering Constitution — RATIFIED v1.1"
TITLE = PAGE_HEADER + " (December 24, 2026)"

# The passages the auditor's copy leaves out (the docstring). The script builds the
# document's story twice, by running itself as a module: once with this list left
# as it fills, once with each passage replaced.
OUTCOMES = 5
AUDIT_COPY = "--as-audit-copy" in sys.argv
_withheld = []


def outcome(text):
    """Words that record how an earlier audit came out."""
    _withheld.append(text)
    if not AUDIT_COPY:
        return text
    return (f"[Passage {len(_withheld)} of {OUTCOMES} left out of this copy: it says how "
            "an earlier audit came out.]")

# ============================================================
# STYLES
# ============================================================

styles = getSampleStyleSheet()

NAVY = colors.HexColor("#1a2b4a")
STEEL = colors.HexColor("#3d5a80")
STEEL_HEX = "#3d5a80"
LIGHT_BG = colors.HexColor("#f3f6fa")
GREEN = colors.HexColor("#1e7d32")
AMBER = colors.HexColor("#b06f00")
GREY = colors.HexColor("#5a5a5a")
MAROON = colors.HexColor("#8a2f2f")
REVIEWER4 = colors.HexColor("#5a5a5a")
PURPLE = colors.HexColor("#5b3d80")

styles.add(ParagraphStyle(name="ReportTitle", fontName="Helvetica-Bold", fontSize=24,
    leading=29, textColor=NAVY, spaceAfter=6, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="ReportSubtitle", fontName="Helvetica", fontSize=13,
    leading=17.5, textColor=STEEL, spaceAfter=4))
styles.add(ParagraphStyle(name="MetaLine", fontName="Helvetica", fontSize=10,
    leading=14, textColor=GREY, spaceAfter=2))
styles.add(ParagraphStyle(name="H1", fontName="Helvetica-Bold", fontSize=16.5,
    leading=21, textColor=NAVY, spaceBefore=20, spaceAfter=10))
styles.add(ParagraphStyle(name="H2", fontName="Helvetica-Bold", fontSize=12.3,
    leading=16, textColor=STEEL, spaceBefore=13, spaceAfter=6))
styles.add(ParagraphStyle(name="Body", fontName="Helvetica", fontSize=9.8,
    leading=14.3, textColor=colors.HexColor("#222222"), spaceAfter=7, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="BodySmall", fontName="Helvetica", fontSize=8.7,
    leading=12.5, textColor=colors.HexColor("#333333"), spaceAfter=5))
styles.add(ParagraphStyle(name="Cell", fontName="Helvetica", fontSize=8.5,
    leading=12, textColor=colors.HexColor("#222222")))
styles.add(ParagraphStyle(name="CellBold", parent=styles["Cell"], fontName="Helvetica-Bold"))
styles.add(ParagraphStyle(name="CellHeader", fontName="Helvetica-Bold", fontSize=8.8,
    leading=11, textColor=colors.white))
styles.add(ParagraphStyle(name="Callout", fontName="Helvetica-Oblique", fontSize=9.3,
    leading=13.5, textColor=STEEL, spaceBefore=4, spaceAfter=8, leftIndent=14))
styles.add(ParagraphStyle(name="WarnCallout", fontName="Helvetica-Oblique", fontSize=9.3,
    leading=13.5, textColor=MAROON, spaceBefore=4, spaceAfter=8, leftIndent=14))
styles.add(ParagraphStyle(name="TOCItem", fontName="Helvetica", fontSize=10.3,
    leading=18, textColor=colors.HexColor("#222222")))
styles.add(ParagraphStyle(name="ItemLabel", fontName="Helvetica-Bold", fontSize=8.3,
    leading=11, textColor=colors.white))
styles.add(ParagraphStyle(name="TagText", fontName="Helvetica-Bold", fontSize=7.6,
    leading=10, textColor=colors.white, alignment=TA_CENTER))
styles.add(ParagraphStyle(name="Directive", fontName="Helvetica-Bold", fontSize=12.5,
    leading=18, textColor=colors.white, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="DirectiveLabel", fontName="Helvetica-Bold", fontSize=8.5,
    leading=11, textColor=colors.HexColor("#b7c4da"), alignment=TA_LEFT))
styles.add(ParagraphStyle(name="GlossHead", fontName="Helvetica-Bold", fontSize=9.6,
    leading=13, textColor=NAVY, spaceBefore=6, spaceAfter=1))

def P(text, style="Body"):
    return Paragraph(text, styles[style])

def cell(text, header=False, bold=False):
    if header:
        return Paragraph(text, styles["CellHeader"])
    if bold:
        return Paragraph(text, styles["CellBold"])
    return Paragraph(text, styles["Cell"])

def wrap_table(rows):
    wrapped = []
    for r_idx, row in enumerate(rows):
        wrapped_row = []
        for c_idx, val in enumerate(row):
            if isinstance(val, Paragraph):
                wrapped_row.append(val)
            elif r_idx == 0:
                wrapped_row.append(cell(str(val), header=True))
            else:
                wrapped_row.append(cell(str(val), bold=(c_idx == 0)))
        wrapped.append(wrapped_row)
    return wrapped

row_style = TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("VALIGN", (0, 0), (-1, -1), "TOP"), ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#c7cfda")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_BG]),
    ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("FONTSIZE", (0, 0), (-1, -1), 8.2),
])

def on_page(canvas_obj, doc):
    canvas_obj.saveState()
    width, height = LETTER
    canvas_obj.setFont("Helvetica", 8)
    canvas_obj.setFillColor(GREY)
    canvas_obj.drawString(0.75 * inch, 0.55 * inch, PAGE_HEADER)
    canvas_obj.drawRightString(width - 0.75 * inch, 0.55 * inch, f"Page {doc.page}")
    canvas_obj.setStrokeColor(colors.HexColor("#d5dbe3"))
    canvas_obj.line(0.75 * inch, 0.72 * inch, width - 0.75 * inch, 0.72 * inch)
    canvas_obj.restoreState()

def section_header(title, intro_text):
    return [KeepTogether([P(title, "H1"), P(intro_text, "Body")])]

def invariant_box(number, title, statement_text, rationale_text):
    data = [[
        Paragraph(f"{number}", styles["ItemLabel"]),
        Paragraph(f"<b>{title}</b>", ParagraphStyle(
            name=f"InvTitle{number}", fontName="Helvetica-Bold",
            fontSize=10, textColor=colors.white, leading=13)),
        Paragraph("INVARIANT", styles["TagText"]),
    ]]
    t = Table(data, colWidths=[0.42 * inch, 4.68 * inch, 1.4 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (1, -1), STEEL),
        ("BACKGROUND", (2, 0), (2, -1), MAROON),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (2, 0), (2, 0), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (0, 0), 10), ("LEFTPADDING", (1, 0), (1, 0), 4),
        ("ALIGN", (0, 0), (0, 0), "CENTER"),
    ]))
    statement = P(f"<i>“{statement_text}”</i>", "Body")
    rationale = P(f"<b>Why it's non-negotiable:</b> {rationale_text}", "BodySmall")
    return [KeepTogether([t, Spacer(1, 4), statement, Spacer(1, 3), rationale, Spacer(1, 8)])]

def revision_box(number, title, body_text, tag_text, accent_color):
    data = [[
        Paragraph(f"{number}", styles["ItemLabel"]),
        Paragraph(f"<b>{title}</b>", ParagraphStyle(
            name=f"RevTitle{number}", fontName="Helvetica-Bold",
            fontSize=10, textColor=colors.white, leading=13)),
        Paragraph(tag_text, styles["TagText"]),
    ]]
    t = Table(data, colWidths=[0.42 * inch, 4.28 * inch, 1.8 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (1, -1), NAVY),
        ("BACKGROUND", (2, 0), (2, -1), accent_color),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (2, 0), (2, 0), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (0, 0), 10), ("LEFTPADDING", (1, 0), (1, 0), 4),
        ("ALIGN", (0, 0), (0, 0), "CENTER"),
    ]))
    body = P(body_text, "Body")
    return [KeepTogether([t, Spacer(1, 4), body, Spacer(1, 8)])]

# ============================================================
# GLOSSARY — numbered explanatory notes for a non-engineer reader
# ============================================================
# Order below = the number that appears as a superscript marker
# in the body text (note("key")). Grouped thematically, not strictly
# by first appearance, so the appendix reads as a sensible reference.

GLOSSARY_ORDER = [
    "tier", "invariant", "ratify", "scope_frozen",
    "look_ahead", "determinism", "reproducibility", "data_integrity",
    "traceability", "epistemic", "semantics", "circular_reasoning",
    "hidden_state", "fail_safe", "conviction_risk", "empirical_theoretical",
    "complexity_value", "isolation_blast_radius",
    "read_only_key", "api_credential", "withdrawal_permission",
    "credential_exposure", "operator_credential", "telemetry",
    "interface_contract",
    "regression_test", "hypothesis_driven", "rollback", "adr", "cicd",
    "robustness_optimization", "generalization_overfitting", "explainability_opacity",
    "audit_labels", "severity", "confidence_probability", "computationally_validated",
    "minimum_viable_audit", "backtesting",
    "duhem_quine", "ergodicity", "kill_condition", "calibration", "reflexivity",
    "moral_crumple_zone",
    "independent_auditor", "authorship_vs_judgment",
]
GLOSSARY_NUM = {key: i + 1 for i, key in enumerate(GLOSSARY_ORDER)}

GLOSSARY_DEFS = {
    "tier": ("Tier", "One of the four ranked categories of rules in this document (plus Tier 0 "
        "above all of them). Higher tiers always win if a lower tier's preference would "
        "conflict with them — that ranking is the whole point of organizing the document this way."),
    "invariant": ("Invariant", "A rule that must never be broken, no matter how good the "
        "alternative looks. This is different from a Tier 4 “preference,” where reasonable "
        "engineers could disagree — an invariant isn't up for debate case by case."),
    "ratify": ("Ratify / ratification", "To formally approve a document as official and now in "
        "effect, after review. Version 1.0 of this document was ratified by Viktor on August "
        "26, 2026, and version 1.1 on December 24, 2026 — see Version History for the exact "
        "records."),
    "scope_frozen": ("Scope frozen", "A decision to stop adding new rules to this document until "
        "a specific future event happens — here, until the audit (see “Minimum Viable Audit” "
        "and the Next Steps section) had actually run. That happened on August 27, 2026. Since "
        "then the rules and their wording can change, but only through Amendment control. See "
        "“The Scope Freeze” in How This Document Works for the full explanation."),
    "look_ahead": ("Look-ahead bias", "When a system accidentally uses information from the "
        "future to make a decision about the past — for example, a moving average computed "
        "using a price that hadn't happened yet at that timestamp. It makes backtests look "
        "better than the strategy would actually perform live, which is exactly why it's "
        "treated as one of the most dangerous mistakes possible."),
    "determinism": ("Determinism", "Same inputs, same code, same settings should always produce "
        "the same output. Without this, there's no way to tell whether a code change actually "
        "fixed something, since the result could just be random variation."),
    "reproducibility": ("Reproducibility", "The ability to recreate an old result later — using "
        "the same data, the same code version, and the same settings — to check it's still "
        "correct, or to understand why a past decision was made."),
    "data_integrity": ("Data integrity", "Actively checking incoming data for problems — missing "
        "candles, impossible prices, timestamps out of order, weird values like NaN "
        "(“Not a Number”) — before trusting it, instead of assuming the data feed is always clean."),
    "traceability": ("Traceability (lineage)", "The ability to trace any output — a decision, a "
        "score — step by step, backward, all the way to the raw market data it came from. If "
        "that trail breaks anywhere, the output can't be fully trusted."),
    "epistemic": ("Epistemic / epistemic honesty", "“Epistemic” means “relating to knowledge — "
        "what is known, and how well it's known.” Epistemic honesty means always being clear "
        "about whether something is a directly observed fact, a calculation, an interpretation, "
        "a guess, or something nobody has checked yet — instead of letting those blur together."),
    "semantics": ("Semantics", "The actual meaning behind a word or number, as opposed to just "
        "its label. “Consistent semantics” means a term like “confidence” has to mean exactly "
        "the same thing every time it's used — this project was bitten once by two code paths "
        "using the same word for two different things."),
    "circular_reasoning": ("Circular reasoning", "Using the same original signal multiple times, "
        "dressed up differently at each step, and then treating the results as several "
        "independent pieces of evidence — when really it's one signal talking to itself."),
    "hidden_state": ("Hidden state", "Information a piece of code “remembers” secretly between "
        "runs, invisibly, in a way that can change the result without anyone being able to see "
        "why. It's what makes a bug feel impossible to reproduce."),
    "fail_safe": ("Fail safely / fail-safe", "Designing a system so that when something goes "
        "wrong — bad data, a missing value — it becomes less confident or stops producing "
        "output, rather than confidently generating a wrong answer that looks fine on the surface."),
    "conviction_risk": ("Conviction vs. risk", "Being sure about a direction (“price will likely "
        "rise”) is a completely different question from whether it's wise to bet heavily on "
        "that. This document keeps those two judgments separate on purpose, since a confident "
        "read can still be a bad bet."),
    "empirical_theoretical": ("Empirical vs. theoretical", "“Empirical” means based on real, "
        "measured results; “theoretical” means based on reasoning, math, or a formula. This "
        "document rules that when the two disagree, the real measured behavior wins — a "
        "beautiful formula that doesn't hold up in practice doesn't get special protection."),
    "complexity_value": ("Complexity earning its place", "Every indicator, model, calculation "
        "or layer, new or existing, must solve a demonstrated problem or provide measurable "
        "value and demonstrate its stated purpose, as Item 16 specifies."),
    "isolation_blast_radius": ("Isolation / blast radius", "Designing a subsystem (here, "
        "backtesting) so that if it breaks, the damage is contained to that subsystem and "
        "cannot spread into, corrupt, or destabilize the live engine. “Blast radius” is the "
        "informal engineering term for how far the damage from a failure can reach."),
    "interface_contract": ("Interface / contract", "An agreement about exactly what a piece of "
        "code accepts as input and promises to return as output, so that other code can rely on "
        "it without needing to read or understand its internals."),
    "regression_test": ("Regression test", "A test that checks a new change hasn't accidentally "
        "broken something that used to work correctly. Named because the bug it catches is a "
        "“regression” — a step backward."),
    "hypothesis_driven": ("Hypothesis-driven development", "Deciding, in advance, what you "
        "expect a change to do and exactly how you'll check whether it worked — before making "
        "the change — instead of tweaking something and seeing what happens after the fact."),
    "rollback": ("Rollback capability", "The ability to undo a change and return cleanly to the "
        "previous working version, without guesswork about what state things were in before."),
    "adr": ("ADR (Architectural Decision Record)", "A short, dated, written note recording a "
        "significant design decision and the reasoning behind it, so that six months later "
        "nobody has to guess why something was built a certain way."),
    "cicd": ("CI/CD", "Short for “Continuous Integration / Continuous Deployment” — a common "
        "software practice where tests (and sometimes deployment) run automatically every time "
        "code changes, rather than being run by hand occasionally."),
    "robustness_optimization": ("Robustness vs. optimization", "A robust design holds up "
        "reasonably well across many different, even unfamiliar, market conditions. An "
        "over-optimized one is finely tuned to perform great in one narrow condition and poorly "
        "everywhere else."),
    "generalization_overfitting": ("Generalization vs. overfitting", "A system that "
        "“generalizes” would likely keep working on new, unseen data or a different asset. One "
        "that's “overfit” has essentially just memorized the specific history it was built or "
        "tested against, and may fall apart the moment conditions change."),
    "explainability_opacity": ("Explainability vs. opacity", "“Opacity” means it's hard to see "
        "or explain why a system produced a given output — a “black box.” Explainability is the "
        "opposite: being able to state, in plain terms, why a particular result came out the "
        "way it did."),
    "audit_labels": ("Compliant / Non-compliant / Unknown", "The three allowed answers when "
        "checking whether a piece of code actually follows one of this document's rules. "
        "“Unknown” is a fully legitimate answer — it means “not yet checked closely enough to "
        "know,” not a guess dressed up as a real finding."),
    "severity": ("Severity (Critical / Major / Moderate / Minor)", "A separate ranking of how "
        "serious an audit finding is, independent of whether it's Compliant, Non-compliant, or "
        "Unknown. An “Unknown” finding can still be rated Critical — not knowing whether "
        "something dangerous is happening can itself be a critical problem."),
    "confidence_probability": ("Confidence vs. probability", "A “confidence” score isn't "
        "automatically a real statistical probability. A genuine 70% probability means “this "
        "happens about 70% of the time it's predicted” — and that has to be specifically tested "
        "and shown to be true, not just assumed because a number looks precise."),
    "computationally_validated": ("“Computationally validated, empirically unvalidated”", "A "
        "precise, honest way of describing a feature's status: the math and code have been "
        "checked and do exactly what they were designed to do, but nobody has yet proven — with "
        "real, measured results — that the feature actually predicts anything useful."),
    "minimum_viable_audit": ("Minimum Viable Audit", "Checking the smallest, highest-priority "
        "set of rules first — before auditing everything else — so that the most dangerous "
        "possible problems get caught early rather than waiting behind a long list of "
        "lower-stakes checks."),
    "backtesting": ("Backtesting", "Testing a trading strategy or model against historical "
        "market data to see how it would have performed, without risking real money. This "
        "project's own history is part of why it's treated so carefully here — see “A Note on "
        "Backtesting.”"),
    "duhem_quine": ("The Duhem-Quine problem", "When a test fails, it never tells you on its "
        "own which piece of the system was wrong — the indicator, the data, the sizing, or an "
        "assumption nobody wrote down. You can always “rescue” a broken system by quietly "
        "adjusting some other belief, and each individual fix can look reasonable. The defense "
        "is keeping changes narrow enough that a failed test only has one real candidate cause."),
    "read_only_key": ("Read-only API key", "An access credential an exchange issues that can "
        "fetch information — prices, balances, order history — but is technically incapable of "
        "placing a trade or moving money. The restriction is enforced by the exchange, not by "
        "the software using the key, which is what makes it a much stronger guarantee than "
        "software that merely chooses not to trade."),
    "api_credential": ("API credential", "The key, secret, or token a program uses to prove to "
        "an exchange that it's allowed to connect to a particular account. Functionally a "
        "password for software rather than a person — and like a password, anyone who obtains a "
        "copy can use it, which is why where it's stored matters as much as how strong it is."),
    "withdrawal_permission": ("Withdrawal permission", "A permission setting on an exchange key "
        "that allows moving funds out of the account. It's the single most dangerous permission "
        "a key can carry, it's optional on every major exchange, and no analytical or "
        "decision-support task ever requires it."),
    "credential_exposure": ("Credential exposure", "Any path by which a secret ends up somewhere "
        "it can be read — a log file, a screenshot, an error message, a code repository, a "
        "support chat. Exposure is treated as compromise regardless of who is thought to have "
        "seen it, because there is usually no way to prove nobody did."),
    "operator_credential": ("Operator credential", "The exchange keys belonging to whoever is "
        "running the engine, in the case where that's someone other than the person who built "
        "it. The distinction matters because the consequences of losing them fall on that "
        "person rather than on the project."),
    "telemetry": ("Telemetry", "Data a program sends back to its developers automatically — "
        "crash reports, usage statistics, diagnostic dumps. Useful for finding bugs, and a "
        "common accidental route for secrets to leave a user's machine without anyone intending "
        "it, because the data being collected is rarely inspected line by line."),
    "ergodicity": ("Ergodicity", "A system is “ergodic” when averaging one path over a long "
        "time gives the same answer as averaging across many separate parallel attempts at the "
        "same instant. Markets and trading strategies usually aren't: a bet with good average "
        "expected value across many parallel worlds can still ruin you with near certainty "
        "along the one actual path you live through, because losses compound. This is the "
        "mathematical reason where entry, stop, and target prices sit relative to each other "
        "matters as much as being directionally right — not a statement about how much money "
        "to put on a trade, which this engine never recommends."),
    "kill_condition": ("Kill condition", "A specific result, decided and written down before a "
        "test runs, that would make you abandon an edge or the engine itself. Without one, "
        "there's no outcome that counts as being proven wrong — which means the engine isn't "
        "really being tested, just being watched hopefully."),
    "calibration": ("Calibration", "Checking whether a stated confidence level matches reality "
        "over many predictions — if the engine says “70% confident” a hundred times, roughly 70 "
        "of those should actually happen. A calibration log records every confidence value "
        "alongside the real outcome so this can actually be checked, rather than assumed."),
    "reflexivity": ("Reflexivity", "Unlike a physics experiment, a market is made of other "
        "people (and other algorithms) who are themselves watching and reacting to the same "
        "patterns. An edge can stop working simply because enough people find it and trade "
        "against it — the object being studied changes because it's being studied. This is why "
        "a real edge needs a story for who's reliably on the other side of the trade and why "
        "that doesn't just get arbitraged away."),
    "moral_crumple_zone": ("Moral crumple zone", "A situation where a human is kept “in the "
        "loop” of an automated system mainly so there's someone for blame to land on if "
        "something goes wrong — not because they're actually positioned to catch the mistake. "
        "A panel that shows a confident verdict and a number, rather than what was actually "
        "observed and inferred, risks turning the person reading it into exactly this."),
    "independent_auditor": ("Independent auditor", "A party that evaluates the engine against "
        "this document without having written either one. In this project's case, a separate AI "
        "model commissioned for the audit rather than the assistant that co-drafted these rules "
        "and helped build the engine. The independence being bought is freedom from a stake in "
        "the answer — not a claim that the auditor is smarter or more reliable."),
    "authorship_vs_judgment": ("Authorship independence vs. judgment independence", "Two "
        "different things that are easy to confuse. An outside reviewer is independent in "
        "<i>authorship</i> — it has no investment in the work looking good. It is not "
        "automatically independent in <i>judgment</i>: language models share training data and "
        "reasoning habits, so a second model can confidently repeat a mistake the first one "
        "made. Agreement between them is therefore weaker evidence than it feels like, for the "
        "same reason four reviewers agreeing about this document was earlier corrected from "
        "“validation” to “a plausibility check.”"),
}

def note(key):
    return f'<super><font size=6 color="{STEEL_HEX}">{GLOSSARY_NUM[key]}</font></super>'

def glossary_entry(key):
    n = GLOSSARY_NUM[key]
    term, definition = GLOSSARY_DEFS[key]
    return P(f"<b>{n}. {term}</b> — {definition}", "BodySmall")

# ============================================================
# ASSEMBLY
# ============================================================

story = []

# ---------- TITLE PAGE ----------
story.append(Spacer(1, 1.2 * inch))
story.append(P("The Phase-7 Engineering Constitution", "ReportTitle"))
story.append(P("Governing Principles for Development of the Structural Quant Engine", "ReportSubtitle"))
story.append(Spacer(1, 10))
story.append(HRFlowable(width="100%", thickness=1.2, color=STEEL))
story.append(Spacer(1, 14))
story.append(P("What the engine is: <b>an analytical and decision-support tool. It reads public "
    "market data and helps a trader judge an entry price, three targets, a stop, and whether "
    "the trade's risk is acceptable. It holds no credentials, sends no orders, and has no "
    "capacity to execute a trade or move money — see Items 1 and 18. It is not a trading "
    "system, and a reader assessing this document against the standards owed by one will "
    "reach conclusions calibrated to a product that does not exist.</b>", "MetaLine"))
story.append(Spacer(1, 6))
story.append(P("Status: <b>RATIFIED — v1.1, ratified December 24, 2026</b>", "MetaLine"))
story.append(P("Date: <b>December 24, 2026 (version 1.1); August 26, 2026 (version 1.0)</b>",
    "MetaLine"))
story.append(P("Scope: <b>21 Tier 1 invariants, 7 Tier 2 principles, 10 Tier 3 process items, 6 "
    "Tier 4 preferences — a 44-rule register. Revision 6 was the first revision to change this "
    "count, permitted only because the scope freeze begins at ratification and ratification had "
    "not yet happened. Revisions 7 and 8 changed no rule. The freeze lifted on August 27, 2026. "
    "Version 1.1 changes the text of Items 7 and 16 and leaves the count as it was.</b>",
    "MetaLine"))
story.append(P("Origin: <b>Synthesized from a joint principles discussion between Viktor and Claude "
    "(Cowork); revised after independent review by three AI assessments (Microsoft Copilot, "
    "Google Gemini, OpenAI ChatGPT) and their cross-referenced synthesis, revised again after a "
    "fourth, independently-requested review by Claude (Opus 5) in a separate session, revised "
    "again after a philosophical input on epistemics and market structure, revised again to "
    "correct scope drift Viktor caught in that revision, revised again to add credential-"
    "security invariants and name an independent auditor before ratification, revised again to "
    "credit Reviewer 4's identity and name what it implies, and revised a final time to name "
    "Grok as Viktor's decided choice for that auditor</b>", "MetaLine"))
story.append(P("What changed in Revision 1: see <b>“Improvements Made in This Revision &amp; "
    "Reviewer Impressions,”</b> immediately after the contents page. Revision 2 added one new "
    "explanatory section — <b>“The Scope Freeze.”</b> Revision 3 fixed a self-referential "
    "evidence claim, tightened one invariant's wording, and added audit-independence "
    "safeguards. Revision 4 sharpened two rationale texts and added five new Future Amendment "
    "Candidates. Revision 5 corrected a rationale text that had drifted toward implying the "
    "engine should size positions. Revision 6 added Tier 1 Items 18–21 and gave the audit a "
    "named independent auditor. Revision 7 named Reviewer 4 as Claude (Opus 5) and used that "
    "fact to sharpen the independent-auditor discussion. Revision 8 named Grok as the intended "
    "auditor, per Viktor's decision — see Version History for the full account, "
    "<b>Phase7_Credential_Security_Protocol.pdf</b> for the operational security detail, and "
    "<b>Phase7_Tier0_Companion.pdf</b> for the philosophical material behind Revision 4.",
    "MetaLine"))
story.append(P("How to read this document: <b>small numbers like this</b>" + note("tier") +
    " <b>point to plain-language notes in the Glossary at the very end</b> — added for a reader "
    "without a formal engineering background.", "MetaLine"))
story.append(P("Licence: <b>Phase-7 Engineering Constitution © 2026 by Viktor Ljungberg is "
    "licensed under CC BY 4.0.</b> Reuse and adaptation are permitted, commercially included; "
    "attribution is the only condition. Full terms: "
    "<b>https://creativecommons.org/licenses/by/4.0/</b>. The engine's source code is licensed "
    "separately under the MIT Licence — the two are not interchangeable.", "MetaLine"))
story.append(Spacer(1, 24))
story.append(P(
    "<i>This document exists because backtesting broke this engine before. This is the third "
    "build. Roughly forty test runs and validations went into getting here. Before backtesting "
    "is attempted again, the engine needs rules it cannot quietly bend under its own weight — "
    "this is that document. It was revised eight times before version 1.0 was ratified on "
    "August 26, 2026, and amended, after outside review, as version 1.1 on December 24, "
    "2026.</i>", "Callout"
))
story.append(PageBreak())

# ---------- CONTENTS ----------
story.append(P("Contents", "H1"))
toc_items = [
    "Improvements Made in This Revision &amp; Reviewer Impressions",
    "How This Document Works",
    "Tier 1 — Fundamental Invariants",
    "Tier 2 — Architectural Principles",
    "Tier 3 — Engineering Process",
    "Tier 4 — Engineering Preferences",
    "A Note on Backtesting",
    "Next Steps: The Audit Sequence",
    "Future Amendment Candidates (Not Yet Adopted)",
    "Version History",
    "Amendment Control",
    "The Release Gate",
    "Glossary &amp; Explanatory Notes",
]
for item in toc_items:
    story.append(P(item, "TOCItem"))
story.append(PageBreak())

# ---------- IMPROVEMENTS MADE IN THIS REVISION ----------
story.extend(section_header("Improvements Made in This Revision &amp; Reviewer Impressions",
    "Viktor asked three independent AI assessments to evaluate the original v1.0 draft, then "
    "had those three cross-referenced into a synthesis document — that became Revision 1. "
    "Revision 2 added one explanatory section at Viktor's own request. Viktor then commissioned "
    "a fourth, independent review of the revised document — sharper than the first three — and "
    "Revision 3 responded to it directly. Viktor then brought a philosophical input on "
    "epistemics and market structure, asked what could be learned from it, and Revision 4 is "
    "the result. Viktor then read Revision 4 and caught a rationale text drifting toward scope "
    "it shouldn't have implied — Revision 5 corrects it. Revision 6 changed the rules "
    "themselves: four credential-security invariants Viktor called for directly, and a named "
    "independent auditor closing the gap the fourth review opened. Revision 7 changed no rule "
    "— Viktor confirmed Reviewer 4's identity, and that fact turned out to bear directly on the "
    "independent-auditor discussion Revision 6 had just written. Revision 8 also changed no "
    "rule — Viktor decided who that auditor will actually be. These pages record exactly what "
    "changed across all eight revisions, what deliberately didn't change, and a candid, "
    "source-attributed impression of what each input actually contributed."
))

story.append(P("What changed in Revision 1", "H2"))
story.extend(revision_box(1, "Tier 0 Wording Fixed",
    "The original text read “Four tiers, in strict order of authority,” immediately followed "
    "by a header introducing “TIER 0” — technically a fifth thing inside a stated four-tier "
    "count. Reworded to “A governing purpose, followed by four tiers, in strict order of "
    "authority.” This was the one genuine defect any of the three reviewers found in the "
    "document's own text — credit to ChatGPT for catching it.", "CHATGPT", AMBER))

story.extend(revision_box(2, "Audit Given an Explicit Starting Gate",
    "The Next Steps section now names a “Minimum Viable Audit”" + note("minimum_viable_audit") +
    " — Items 2, 3, and 6 checked first, before the full 17-item sweep — since a failure in "
    "any of those three would undermine trust in every other finding. This doesn't change the "
    "audit sequence itself, only the order within Step 3. Credit to Gemini.", "GEMINI", GREEN))

story.extend(revision_box(3, "A Defined Structure for Audit Findings",
    "Next Steps now spells out exactly what fields an audit finding should record: Principle, "
    "Status, Severity" + note("severity") + ", Evidence, Impact, Required action, "
    "Verification, Re-audit. This operationalizes the “record Compliant / Non-compliant / "
    "Unknown” step that was already agreed on, rather than leaving it as free-text notes. "
    "ChatGPT and Copilot proposed close variants of this independently, without seeing each "
    "other's work — that convergence is why it made the cut.", "CONSENSUS", NAVY))

story.extend(revision_box(4, "Two Scoping Notes Added for the Audit",
    "First, a working rule that “confidence is not probability”" + note("confidence_probability") +
    " unless empirically calibrated as one. Second, a note that Item 9's distinction between a "
    "measurement, a derived quantity, a heuristic score, a model output, and an interpretation "
    "gets resolved during the audit itself, under Item 8 — not by adding a new invariant now. "
    "Both from ChatGPT, and both are audit-time guidance rather than document changes.", "CHATGPT", AMBER))

story.extend(revision_box(5, "A Lightweight Amendment Note Added",
    "Version History now includes a short paragraph describing, briefly, how a future v1.1 "
    "would actually get proposed and reviewed — so that process doesn't have to be invented "
    "from scratch whenever the scope freeze eventually lifts. Credit to Gemini for flagging "
    "that this was missing.", "GEMINI", GREEN))

story.extend(revision_box(6, "Six Future Candidates Logged, None Adopted",
    "Copilot independently drafted six complete candidate principles for a future v1.1. None "
    "were added — the frozen-scope rule Viktor set is respected exactly as written — but "
    "they're now recorded in a new appendix page so they aren't lost before the audit is far "
    "enough along to revisit them.", "COPILOT", STEEL))

story.extend(revision_box(7, "Explanatory Glossary Added",
    "Every technical term in this document now has a small numbered marker, like this one" +
    note("epistemic") + ", pointing to a plain-language explanation in the new Glossary at "
    "the very end — Viktor's own request for this pass, not something any of the three "
    "reviewers raised, since none of them were asked to consider a non-engineer reader.", "VIKTOR", MAROON))

story.append(Spacer(1, 4))
story.append(P("What changed in Revision 3", "H2"))
story.append(P(
    "A fourth review, requested independently of the first three, read this document more "
    "critically than any prior pass — including finding a defect in how this very page talked "
    "about the first three reviewers. Every item below responds directly to that review.", "Body"
))

story.extend(revision_box(1, "Self-Referential Evidence Removed from This Page",
    "This page previously argued that three reviewers finding nothing structurally wrong was "
    "“a real signal the original drafting session got the substance right” — treating "
    "correlated agreement as validation, which is precisely what Tier 1, Item 11" +
    note("circular_reasoning") + " and Item 7 forbid the engine itself from doing. Both "
    "instances of that reasoning, below and in “Impressions,” are rewritten to state plainly "
    "that reviewer agreement is a plausibility check, not proof — credit to Reviewer 4 for "
    "catching the document violating its own rules.", "REVIEWER 4", REVIEWER4))

story.extend(revision_box(2, "Item 5 Reworded from Preference to Invariant",
    "Reproducibility" + note("reproducibility") + " read “every analysis <i>should</i> be "
    "reconstructable” and “...<i>should</i> all be recoverable,” the only Tier 1 item written "
    "as a preference in a list where every other item says must or never — exactly the kind of "
    "drift Items 9 and 10 exist to catch. Both instances changed to “must.” Wording only; the "
    "requirement itself was already understood to be non-negotiable.", "REVIEWER 4", REVIEWER4))

story.extend(revision_box(3, "Escape Hatches on Items 4 and 12 Given Audit-Time Guidance",
    "Determinism" + note("determinism") + " and Hidden State" + note("hidden_state") +
    " both carry a legitimate exception clause — “unless nondeterminism is explicitly and "
    "deliberately intended” and “...an explicit, documented part of the design” — but neither "
    "said who authorizes an exception or where it has to be recorded, leaving both "
    "unfalsifiable at audit time. Fixed with audit-time guidance, not a new rule: an exception "
    "only counts if it was documented before the audit began. Anything claimed afterward is "
    "Non-compliant. See the rationale text under Items 4 and 12.", "REVIEWER 4", REVIEWER4))

story.extend(revision_box(4, "The Freeze-Lifting Trigger Now Has a Definition",
    "“The audit has run” unfreezes this document's scope, but the phrase itself was never "
    "defined — an ambiguous trigger on the rule that governs every other rule's stability. Now "
    "defined in Next Steps: the freeze lifts once every Tier 1 item has a recorded finding — "
    "Compliant, Non-compliant, or Unknown — regardless of whether fixes have landed yet.",
    "REVIEWER 4", REVIEWER4))

story.extend(revision_box(5, "Ratification Given a Mechanical Definition",
    "Ratification" + note("ratify") + " gates the entire audit sequence but had no stated act "
    "that actually performs it. Now defined in Next Steps: Viktor writes “ratified,” and a "
    "dated row is added to Version History. Nothing heavier than that.", "REVIEWER 4", REVIEWER4))

story.extend(revision_box(6, "Severity Levels and an Effort Field Defined",
    "The finding schema named Critical / Major / Moderate / Minor" + note("severity") +
    " with no rubric, and Step 5 of the audit sequence sorts findings by “severity and "
    "effort” even though effort was never a field in the schema. Both fixed: each severity "
    "level now gets a one-line definition, and Effort joins the finding schema table in Next "
    "Steps.", "REVIEWER 4", REVIEWER4))

story.extend(revision_box(7, "Audit Independence Named and Mitigated",
    "The most important finding: Claude holds the technical and architectural judgment calls, "
    "wrote much of the engine, co-drafted these rules, and would also be the party auditing "
    "the engine against them — grading its own homework, never named anywhere in this "
    "document. Now named directly in Next Steps, with three concrete safeguards: every "
    "finding's Evidence must be independently verifiable without re-running Claude's "
    "reasoning; the Minimum Viable Audit" + note("minimum_viable_audit") + " gate items get a "
    "second check from a reviewer who didn't write the code; and where Claude marks something "
    "Compliant, Viktor can demand the artifact, not the argument.", "REVIEWER 4", REVIEWER4))

story.append(Spacer(1, 4))
story.append(P("What changed in Revision 4", "H2"))
story.append(P(
    "Viktor asked a separate question — not “is this document correct,” but “what "
    "philosophical questions should I be asking myself about the engine” — and brought back an "
    "input worth taking seriously. Applying the input's own stated test (a question earns its "
    "place only if answering it differently produces a different engine), five of its points "
    "were concrete enough to act on now; two more sharpened rationale text already in this "
    "document; the rest sit above the engine and now live in a new companion document instead.",
    "Body"
))

story.extend(revision_box(1, "Controlled Changes Rationale Sharpened",
    "Tier 3's Controlled Changes principle already does the right thing; it never explained "
    "why. Added: the Duhem-Quine problem" + note("duhem_quine") + " — a failed test alone "
    "never says which component failed — is the actual reason a change has to stay narrow "
    "enough to isolate one candidate cause.", "PHILOSOPHY INPUT", PURPLE))

story.extend(revision_box(2, "Item 14 Rationale Sharpened",
    "“Risk Is Not Conviction” was already correct; ergodicity" + note("ergodicity") +
    " is the mathematical reason why — a positive-expected-value strategy can still ruin you "
    "with near certainty, because you live one path, not the average of all possible ones. "
    "Cross-referenced directly to the configurable-risk-tolerance feature idea in Engineering "
    "Notes, Entry #5: it's the reason entry/stop/target price geometry deserves as much "
    "engineering care as the directional read. It is not a reason for the engine to size "
    "positions or recommend money amounts — that stays the trader's decision alone, per Item 1.",
    "PHILOSOPHY INPUT", PURPLE))

story.extend(revision_box(3, "Five New Future Amendment Candidates",
    "A written kill condition" + note("kill_condition") + " decided before a backtest runs; a "
    "confidence calibration log" + note("calibration") + " that turns “confidence is not "
    "probability” from a definition into a checked fact; a requirement that every claimed edge "
    "state a hypothesis for why it should persist (reflexivity" + note("reflexivity") + "); "
    "UI-level enforcement of Item 1 so the panel can't relay a verdict without showing what was "
    "observed, inferred, and unknown (the moral crumple zone" + note("moral_crumple_zone") +
    " risk); and a two-analyst test for whether a Tier 1, Item 9 quantity is a measurement or "
    "a lens. All five recorded in Future Amendment Candidates below — none adopted, per the "
    "frozen scope.", "PHILOSOPHY INPUT", PURPLE))

story.append(P("What changed in Revision 5", "H2"))
story.extend(revision_box(1, "Item 14 Rationale Corrected — Position-Sizing Drift Removed",
    "Revision 4's ergodicity rationale under Item 14 drifted into implying the engine should "
    "have a hand in position sizing or money-amount recommendations. It shouldn't have implied "
    "that, and Viktor caught it directly: the engine's output is the entry price and the "
    "T1/T2/T3 target prices, plus a read on the safety and quality of the trade — never how "
    "much money is put on, or should be put into, a specific trade. The engine does take the "
    "trader's chosen risk-tolerance percentage as an input, per the configurable-risk-tolerance "
    "feature idea in Engineering Notes, Entry #5, and uses it to shape where entry, stop, and "
    "target prices sit — but how many dollars that percentage represents, and whether to trade "
    "at all, stays the trader's decision alone, per Item 1. Item 14's rationale text below is "
    "corrected accordingly. The Revision 4 box above is left exactly as it was written — this "
    "box documents the correction rather than rewriting history.", "VIKTOR", MAROON))

story.append(P("What changed in Revision 6 — the first real scope change", "H2"))
story.append(P(
    "Every revision before this one ended with the same sentence: scope unchanged, still "
    "17 / 7 / 10 / 6. This one doesn't. Revision 6 adds four Tier 1 invariants and names a party "
    "that was previously unnamed, which makes it the first revision since v1.0 to change what "
    "the rules actually are rather than how they're worded. That is legitimate for exactly one "
    "reason, and it's worth being precise about it: the scope freeze" + note("scope_frozen") +
    " begins at ratification, and this document is not ratified. After Viktor writes "
    "“ratified,” a change of this size would require the audit to run first and turn up a gap. "
    "Before that moment, it costs nothing. That timing is the whole reason both items below are "
    "being handled now rather than filed as Future Amendment Candidates.", "Body"
))
story.extend(revision_box(1, "Four Credential-Security Invariants Added to Tier 1",
    "Items 18 through 21: read-only market access stated categorically rather than as a default; "
    "withdrawal permissions never enabled, kept as a separate floor that survives any future "
    "amendment to Item 18; credentials never exposed through the specific channels they actually "
    "leak from; and operator credentials never conveyed to the project, written before any "
    "multi-user capability exists rather than after. The strongest of the four is Item 18, and "
    "not because of what it forbids — a read-only key" + note("read_only_key") + " moves Item "
    "1's guarantee out of the code and into the exchange, where the engine cannot overrule it. "
    "That converts “tool, not autonomous actor” from a behavioral promise into a structural "
    "property. This closes the gap logged as Engineering Notes Entry #1 and the Item 1 "
    "credential check flagged by the fourth reviewer in Entry #6. Operational detail — storage, "
    "rotation, revocation, allowlisting, incident response — lives in the companion "
    "Phase7_Credential_Security_Protocol.pdf, deliberately, so this document stays a register of "
    "things that must never be violated rather than an operations manual.",
    "VIKTOR", MAROON))
story.extend(revision_box(2, "The Audit Given an Independent Auditor",
    "Next Steps specified what gets checked, in what order, and how findings get recorded — but "
    "never who does the checking, which left the fourth reviewer's audit-independence finding "
    "mitigated rather than solved. Steps 3, 4, and 8 now belong to an independent auditor" +
    note("independent_auditor") + " that wrote neither this document nor the engine. Claude "
    "prepares the package and writes zero findings; the auditor produces them; Claude answers "
    "each one adversarially, including against its own work; Viktor adjudicates. Two things are "
    "stated explicitly rather than assumed: the auditor is independent in authorship but not "
    "presumed independent in judgment" + note("authorship_vs_judgment") + ", and the package "
    "carries failure <i>classes</i> rather than conclusions, so the audit tests hypotheses "
    "instead of confirming hints.", "VIKTOR", MAROON))

story.append(P("What changed in Revision 7 — a name, and what it means", "H2"))
story.append(P(
    "Revision 6 left Reviewer 4 unattributed and asked Viktor to credit it by name if he knew "
    "the source. He did: Claude, Opus 5, in a separate chat session with no memory of "
    "co-drafting this document.", "Body"
))
story.extend(revision_box(1, "Reviewer 4 Identified — and the Independent-Auditor Section Sharpened",
    "The name alone would be a footnote. What it implies isn't. Reviewer 4 — already credited, "
    "before this revision, as the sharpest and most valuable of the four — turned out to share "
    "its base model family with the assistant whose document it was auditing, and with the "
    "assistant writing this sentence. It had genuine authorship independence: it didn't write "
    "these rules or this engine, and it caught a defect none of the other three thought to "
    "check. Revision 6's distinction between authorship independence and judgment independence" +
    note("authorship_vs_judgment") + " was written as a general caution about how the "
    "independent auditor for Steps 3, 4, and 8 might turn out. It is no longer only that — "
    "Reviewer 4 is the documented case where exactly this happened once already, and it worked "
    "reasonably well. The “who performs the audit” section now says plainly that if the actual "
    "auditor also turns out to be Claude, that result should be weighted as weaker than a "
    "genuinely different model family would produce, not treated as equivalent. Filed here "
    "rather than edited into Revision 6's own account of itself, per this document's practice "
    "of recording what changed as a new dated entry rather than rewriting history.",
    "VIKTOR", MAROON))

story.append(P("What changed in Revision 8 — the auditor named", "H2"))
story.append(P(
    "Revision 7 sharpened a warning: if the independent auditor for Steps 3, 4, and 8 turns out "
    "to be Claude, that result carries less weight than a genuinely different model family "
    "would. Viktor answered it directly, and firmly enough that this document treats it as "
    "settled rather than pending.", "Body"
))
story.extend(revision_box(1, "Grok Named as the Intended Independent Auditor",
    "Viktor's own words: “I am considering implementing Grok 4.7 to be the sole auditor when it "
    "releases. In fact i know i will. It is decided.” Recorded in Next Steps as the current plan "
    "rather than folded into the independent-auditor requirement itself, for a reason worth "
    "stating plainly: a vendor and version number is an operational choice, not an invariant, "
    "and this document's own discipline throughout — the Credential Security Protocol split out "
    "for exactly this reason, Item 18 stated categorically rather than tied to any particular "
    "exchange — has been to keep specific tooling choices revisable without requiring a "
    "constitutional amendment. What the Constitution actually requires is unchanged: a model "
    "with no stake in this engine and no shared authorship with the party that built it. Grok "
    "satisfies the harder half of Revision 7's warning — different company, different training "
    "data, genuinely different lineage from Claude. It was never evidence, on its own, of the "
    "other half: no stake in the outcome. That still has to hold regardless of which model ends "
    "up in the role. One dependency worth naming honestly: Grok 4.7 has not released as of this "
    "writing, so Step 3 cannot begin until it does and Viktor judges it capable of the task. "
    "That blocks the audit itself. It does not block ratification, and it does not block Step "
    "2a — Claude can assemble the audit package now, on its own timeline, so the package is "
    "ready the moment the auditor is.",
    "VIKTOR", MAROON))

story.append(Spacer(1, 4))
story.append(P("What still did <i>not</i> change, and why that matters", "H2"))
story.append(P(
    "The original 17 Tier 1 invariants" + note("invariant") + ", the 7 Tier 2 principles, the 10 "
    "Tier 3 process items, and the 6 Tier 4 preferences are word-for-word the same rules as "
    "before. Nothing was rewritten, reordered, softened, or removed across eight revisions — the "
    "four new invariants were appended as Items 18 through 21 rather than woven in, for the same "
    "reason Item 17 was appended rather than reordered: renumbering would silently invalidate "
    "every cross-reference in the document. Between four reviewers, the substantive critique has "
    "concerned phrasing, sequencing, future scope, and — from the fourth review — this "
    "document's own epistemic conduct, not the content of the original 40 rules. That's worth "
    "stating honestly rather than as more than it is: four separately-prompted reviewers finding "
    "no rule they consider structurally wrong is a plausibility check, not a validation. They "
    "are not independent of each other — overlapping training data, the same prompt, the same "
    "document — and they are not independent of the document's co-author. Correlated agreement "
    "is weak evidence of correctness. It is worth having. It is not proof, and this document no "
    "longer claims otherwise.", "Body"
))

story.append(Spacer(1, 4))
story.append(P("Impressions of the reviewers", "H2"))
story.append(P(
    "<b>Gemini</b> was the most concise and, word for word, the most operationally useful — "
    "the Minimum Viable Audit ordering is a genuinely good idea, delivered in two pages instead "
    "of twenty. It also deserves credit for immediately recognizing Item 17 as evidence of real "
    "operational scars rather than textbook caution, which is exactly the right read.", "Body"
))
story.append(P(
    "<b>ChatGPT</b> did the deepest structural reading of the three, sorting all 17 Tier 1 "
    "invariants into failure-class categories as an unprompted exercise, and it found the one "
    "genuine defect in the document's own wording. Its proposed audit-finding structure is "
    "probably the single most practically useful addition in this revision. It also showed real "
    "judgment restraint — recommending the Item 9 nuance be handled during the audit rather than "
    "inflating the document with a new invariant just because it noticed something.", "Body"
))
story.append(P(
    "<b>Copilot</b> was the most generous and ambitious reviewer, going well beyond what was "
    "asked by drafting six complete future amendment candidates on its own initiative — real "
    "engineering effort, not just commentary. Two of the six turned out to be well-aimed, "
    "converging with content already in this document. Its rocky start is worth naming honestly "
    "rather than glossing over: its first response claimed the file couldn't be read, and only "
    "produced a real assessment after Viktor pasted the text in directly — which is part of why "
    "some of its critique (particularly around Claude's authority) was flagged with a caveat in "
    "the synthesis document rather than taken at face value. Worth noting in hindsight: that's "
    "the one external critique aimed at Claude's authority that got discounted — and the "
    "fourth review below suggests that may be a pattern worth watching, not just a one-off "
    "judgment call.", "Body"
))
story.append(P(
    "<b>Reviewer 4</b> (Claude, Opus 5, in a separate chat session with no memory of drafting "
    "this document) did the least generous and most valuable review so far. It didn't sort "
    "invariants into categories or draft new material; it audited this "
    "document's own conduct and found it wanting by the exact standards the document sets for "
    "the engine. Catching this page's self-referential evidence claim, and naming the audit-"
    "independence gap outright, is exactly the kind of finding that's easier to produce with "
    "real distance between reviewer and author — which is itself a small piece of evidence for "
    "the point it's making. The wording defects and undefined triggers it also caught (Item "
    "5's stray “should,” the unowned escape hatches on Items 4 and 12, an undefined "
    "freeze-lifting condition, an undefined act of ratification, an unrubric'd severity scale) "
    "are individually small, but finding five of them in one pass, after two prior revisions "
    "each reviewed by someone, says something about how finished a document can look while "
    "still not being finished.", "Body"
))
story.append(P(
    "<b>Overall:</b> four reviewers, four different kinds of value. The first three found one "
    "real wording defect and several genuinely useful process refinements, and were generous "
    "with the document. The fourth found sharper problems: an unearned claim on this very page "
    "about what reviewer agreement proves, and a structural gap none of the first three named "
    "— that the party co-drafting these rules and largely writing the engine is also the party "
    "positioned to audit it. Both are corrected here rather than defended. That's the actual "
    "point of running an audit process and a scope freeze in the first place: the document "
    "needs to be able to survive being told it's wrong, not just collect agreement.", "Body"
))
story.append(P(
    "<b>The philosophy input</b> (source not yet attributed in this document) wasn't reviewing "
    "the Constitution at all — Viktor asked it a different question, “what philosophical "
    "questions should I ask myself about this engine,” and brought the answer back here to see "
    "what applied. That's a different and useful kind of contribution: not auditing what's "
    "already written, but testing whether the document's philosophical foundations are as "
    "solid as its process. Applying its own stated filter honestly meant most of its ten "
    "questions turned out to be about Viktor and the project, not the engine — and those "
    "correctly stayed out of this document rather than being forced in to look thorough. The "
    "five that passed the filter are real, checkable additions to the audit's future work; the "
    "rest are in Phase7_Tier0_Companion.pdf, where they belong.", "Body"
))

# ---------- HOW THIS DOCUMENT WORKS ----------
story.append(PageBreak())
story.extend(section_header("How This Document Works",
    "A governing purpose, followed by four tiers" + note("tier") + ", in strict order of "
    "authority. Tier 1 cannot be violated by a prettier result. Tier 2 is how the system must "
    "be shaped to make Tier 1 achievable. Tier 3 is how changes get made without breaking "
    "either. Tier 4 is legitimate taste — real trade-offs reasonable engineers could weigh "
    "differently, and the only tier allowed to bend."
))

directive_data = [[Paragraph(
    "The engine must never be optimized to appear intelligent. It must be optimized to produce "
    "reliable, testable, interpretable information and decisions under real-world conditions.",
    styles["Directive"]
)]]
directive_table = Table(directive_data, colWidths=[6.5 * inch])
directive_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), NAVY),
    ("TOPPADDING", (0, 0), (-1, -1), 16), ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
    ("LEFTPADDING", (0, 0), (-1, -1), 18), ("RIGHTPADDING", (0, 0), (-1, -1), 18),
]))
story.append(P("TIER 0 — GOVERNING PURPOSE", "DirectiveLabel"))
story.append(Spacer(1, 4))
story.append(directive_table)
story.append(Spacer(1, 6))
story.append(P(
    "This isn't a rule to check code against. It's the reason the other rules exist, and the "
    "test for any future suggestion — including ones I make myself. If a proposed change makes "
    "the engine sound smarter without making it more reliable, testable, or interpretable, it "
    "doesn't belong, no matter how impressive it looks.", "BodySmall"
))

story.append(Spacer(1, 10))
story.append(P("<b>The development sequence, once this is ratified" + note("ratify") + ":</b>", "Body"))
story.append(P(
    "Principles v1.0 &#8594; version/freeze &#8594; audit the current engine &#8594; record "
    "Compliant / Non-compliant / Unknown" + note("audit_labels") + " for each item checked "
    "&#8594; prioritize findings &#8594; fix deliberately &#8594; regression test" +
    note("regression_test") + " &#8594; re-audit &#8594; only then build the backtesting" +
    note("backtesting") + " architecture, carefully. The principles do not move while the "
    "engine is being judged against them — inventing the rules and grading the system by rules "
    "still in motion would itself violate epistemic honesty" + note("epistemic") +
    " (Tier 1, Item 8).", "Body"
))
story.append(P(
    "<b>“Unknown” is a legitimate audit result — not a placeholder for laziness, a real "
    "outcome.</b> If it isn't yet clear whether a module violates a principle, the honest "
    "answer is Unknown, pending inspection — never compliant or non-compliant based on a guess. "
    "This document used that status once before ratification, on purpose: see Layer 5 in the "
    "Next Steps section.", "Body"
))

story.append(Spacer(1, 12))
story.append(KeepTogether([
    P("Roles &amp; Authority", "H2"),
    P(
        "This document assigns Claude the technical and architectural judgment calls. That is "
        "not blind authority, and it isn't meant to read as one. The working relationship is: "
        "Claude proposes, reasons, challenges, implements, and tests; Viktor reviews, "
        "questions, performs QA, and ultimately accepts or rejects the change. Neither side "
        "gets to declare something true merely because it sounds reasonable — evidence gets "
        "the final vote, on both sides of that relationship, including when the evidence "
        "contradicts a judgment call made in this very document.", "Body"
    ),
]))

story.append(Spacer(1, 12))
story.append(KeepTogether([
    P("The Scope Freeze" + note("scope_frozen"), "H2"),
    P(
        "This freeze lifted on August 27, 2026, when every Tier 1 item had a recorded finding. "
        "What follows is the rule as it held until then, and why; changes since then go through "
        "Amendment control, after Version History. One rule does not end with it: the "
        "principles do not move while the engine is being judged against them (above).", "Body"
    ),
    P(
        "The frozen-scope rule says the list of rules in this document stops growing the "
        "moment it's ratified, and stays stopped until one specific thing happens: the audit "
        "(Next Steps) actually runs against the current engine and turns up something not yet "
        "covered here. It isn't frozen forever — it's frozen until that particular trigger, not "
        "“whenever it seems like a good idea.”", "Body"
    ),
    P(
        "The reason ties directly back to epistemic honesty" + note("epistemic") + " (Item 8). "
        "Once real code is being checked against these rules — each item marked Compliant, "
        "Non-compliant, or Unknown" + note("audit_labels") + " — the rules themselves have to "
        "hold still. Being allowed to invent a new rule, or reword an existing one, mid-audit "
        "would make it possible to quietly turn a Non-compliant finding into a Compliant one by "
        "moving the goalpost instead of fixing the code. That's grading a test while still "
        "writing the questions. The freeze is what makes an audit finding mean something.", "Body"
    ),
    P(
        "What's actually frozen is narrow: the count and substance of the rules — 21 Tier 1 "
        "invariants" + note("invariant") + ", 7 Tier 2 principles, 10 Tier 3 process items, and "
        "6 Tier 4 preferences. Nothing gets added, nothing gets removed, until the audit says "
        "otherwise. What isn't frozen is wording, phrasing, and explanatory material — which is "
        "how this document could be revised five times (see Version History) without breaking "
        "its own rule: no revision through Rev 5 changed what any rule requires.", "Body"
    ),
    P(
        "One point of precision, since Revision 6 did change the count. The freeze did not "
        "start when the document was written — it started when version 1.0 was <b>ratified</b>" +
        note("ratify") + ", on August 26, 2026. That's why four credential invariants and a "
        "named independent auditor could be added in Revision 6, before ratification, without "
        "violating anything: there was no freeze in force to violate. From ratification until "
        "the freeze lifted, a change of that size required the audit to run first and turn up "
        "a gap.", "Body"
    ),
    P(
        "When the freeze lifted, the Future Amendment Candidates appendix — the candidates "
        "listed there, none adopted — became the starting pool for amendments, each made the "
        "way described under Version History and Amendment control: a short note on what "
        "changes, why, and what it weakens; Claude proposes, a party that is not Claude reviews "
        "any change to Tier 1 or Tier 2, Viktor decides, and it gets a new dated row. Not "
        "adopting a candidate before the initial audit was not a judgment on the idea. It "
        "followed the freeze then in force: the engine was to be checked against the agreed "
        "rules before those rules changed.", "Body"
    ),
]))

# ---------- TIER 1 ----------
story.append(PageBreak())
story.extend(section_header("Tier 1 — Fundamental Invariants",
    "These cannot be violated because doing so produces a better-looking result. A change that "
    "requires breaking one of these isn't a trade-off to weigh — it's disqualified before the "
    "rest of the conversation starts."
))

story.extend(invariant_box(1, "Tool, Not Autonomous Actor",
    "The engine is an analytical and decision-support system. It must never independently "
    "execute trades or otherwise take irreversible external action.",
    "Analysis ≠ authority. This is the one invariant that isn't about whether the analysis "
    "is good — it governs what the system is allowed to do with it regardless of how confident "
    "it becomes. A 99.7-confidence read still doesn't get to touch an exchange."))

story.extend(invariant_box(2, "No Future Information / Look-Ahead Bias" + note("look_ahead"),
    "Information unavailable at the exact decision timestamp must never influence that "
    "decision, whether directly or through a derived signal.",
    "This is the invariant backtesting infrastructure most commonly violates by accident — a "
    "moving average computed with a centered window, or an indicator quietly peeking one bar "
    "ahead, can make a system look prescient in testing and useless live. Given backtesting is "
    "the next major build, this is the invariant to protect most carefully. Minimum Viable "
    "Audit" + note("minimum_viable_audit") + " status: checked in the audit's first gate, "
    "before the full sweep — see Next Steps."))

story.extend(invariant_box(3, "Data Integrity" + note("data_integrity"),
    "The engine must actively distrust its inputs. Missing candles, duplicated candles, "
    "impossible prices, timestamp inconsistencies, NaN/Inf values, stale data, malformed API "
    "responses, and abnormal volume must be detected before they become analysis.",
    "Garbage data must never quietly become good-looking output. A confident number computed "
    "from broken input is worse than no number at all, because it doesn't announce itself as "
    "broken. Minimum Viable Audit status: checked in the audit's first gate — see Next Steps."))

story.extend(invariant_box(4, "Determinism" + note("determinism"),
    "Given identical inputs, configuration, and code version, the engine must produce the same "
    "result, unless nondeterminism is explicitly and deliberately intended.",
    "Without this, debugging becomes archaeology. If the same input can produce two different "
    "outputs on two different runs, there is no way to know whether a fix actually fixed "
    "anything. Audit guidance: the exception clause only counts if the intended nondeterminism "
    "was documented before the audit began — a module claiming this retroactively, once the "
    "audit is already underway, is Non-compliant regardless of the explanation offered."))

story.extend(invariant_box(5, "Reproducibility" + note("reproducibility"),
    "Every analysis must be reconstructable later — its data timestamp, data source and "
    "version, engine version, configuration, and parameters must all be recoverable.",
    "Six months from now, “why did the engine produce this decision” needs to be an "
    "answerable question, not an archaeological one. Recording this metadata describes the "
    "input, but doesn't by itself guarantee the input can be recovered if an exchange's API "
    "later revises or rolls off historical data — whether raw pulls need to be archived, and "
    "for how long, is a retention decision the audit should force explicitly rather than leave "
    "implicit."))

story.extend(invariant_box(6, "Traceability" + note("traceability"),
    "Every major output must have an explainable lineage: decision &#8592; decision components "
    "&#8592; normalized signals &#8592; raw signals &#8592; indicators &#8592; validated market "
    "data &#8592; raw source data.",
    "You should be able to walk backward through the chain from any panel output to the exact "
    "raw candles that produced it. If that walk breaks anywhere, the output can't be trusted, "
    "no matter how reasonable it looks. Minimum Viable Audit status: checked in the audit's "
    "first gate — see Next Steps."))

story.extend(invariant_box(7, "No Unsupported Predictive Claims",
    "The engine must distinguish between describing current market conditions and predicting "
    "future price behavior. Any predictive component must be empirically" +
    note("empirical_theoretical") + " tested before it is presented as predictive.<br/><br/>"
    "One exception applies to the engine’s LONG or SHORT prediction, however represented, that "
    "price reaches T1 before the stop, using the entry and outcome definitions in the Goal B "
    "specification identified in this amendment’s Version History entry. That prediction may be "
    "shown before testing if its test status accompanies it. This exception does not extend to "
    "other predictive claims.<br/><br/>"
    "Every panel, chart, message or file that presents an engine action or trade side to a "
    "person must show that the prediction is untested unless an applicable Goal B result has "
    "been recorded. Where an applicable result exists, it must give the recorded "
    "T1-before-stop outcome measure and Goal B’s comparative verdict, identifying what each "
    "measures, favourable or not, and naming the engine version tested.<br/><br/>"
    "A result is not applicable to changed decision behaviour: if code, configuration or "
    "parameter changes can make the engine decide differently on the same inputs and from the "
    "same starting state, the changed engine is untested by that result.<br/><br/>"
    "A record stored solely as data, such as the decision log, needs no display label. That "
    "exemption does not apply when the record is rendered or supplied as a human-facing action "
    "or trade-side output.",
    "A trade suggestion reads as a forecast whether it is labelled one or not. Showing a "
    "forecast that has not been tested as if it were known claims knowledge the engine does not "
    "have."))

story.extend(invariant_box(8, "Epistemic Honesty" + note("epistemic"),
    "The engine must distinguish, at all times, between what is directly observed, what is "
    "mathematically derived, what is interpreted, what is hypothesized, what has been "
    "empirically validated, and what remains unknown.",
    "This is the parent principle several others are specific cases of — Item 7 is epistemic "
    "honesty applied to predictions, Item 11 is epistemic honesty applied to evidence "
    "independence. A number that blurs “hypothesized” into “validated” is "
    "dishonest even if every digit in it was computed correctly."))

story.extend(invariant_box(9, "Every Measurement Has a Precise Definition",
    "Terms such as trend strength, momentum, alignment, confidence, and risk each need an "
    "explicit mathematical or semantic" + note("semantics") + " definition.",
    "A number with two decimal places is not automatically meaningful. If nobody can state "
    "exactly what “confidence: 74.32” means, it doesn't matter how precise it looks. Audit "
    "scoping note: whether this term should also formally distinguish a measurement from a "
    "derived quantity, a heuristic score, a model output, and an interpretation is a decision "
    "for the audit itself, under Item 8 — see Next Steps."))

story.extend(invariant_box(10, "Consistent Semantics" + note("semantics"),
    "The same term, score, or scale must mean the same thing in every module that uses it.",
    "This is the rule the earlier confidence-score bug violated — one code path treated "
    "“confidence” as a real computed value, another silently passed through a "
    "differently-scaled number under the same name. Same word, two meanings, one bug."))

story.extend(invariant_box(11, "No Circular Reasoning" + note("circular_reasoning"),
    "A signal must not be allowed to reinforce itself through multiple derived layers and then "
    "be presented as independent confirmation.",
    "Five layers all quietly descended from the same original signal can look like five "
    "independent pieces of evidence when they're really one piece of evidence talking to "
    "itself in five accents."))

story.extend(invariant_box(12, "No Hidden Decision-Affecting State" + note("hidden_state"),
    "Modules must not secretly remember things that influence a later decision, unless that "
    "state is an explicit, documented part of the design.",
    "Hidden state is what makes a bug feel impossible to reproduce — the same inputs produce a "
    "different answer because something invisible changed between runs. Audit guidance: the "
    "same rule as Item 4 applies here — a module's state only counts as “explicit, documented "
    "design” if that documentation existed before the audit began. Otherwise the claim is "
    "unfalsifiable and the finding is Non-compliant."))

story.extend(invariant_box(13, "Fail Safely" + note("fail_safe"),
    "When data is missing, invalid, stale, or contradictory, the engine must become less "
    "confident or halt output — never invent a confident-looking answer.",
    "A broken data feed must never quietly produce “BUY, confidence 94.” It should "
    "produce something closer to “ANALYSIS INVALID / INSUFFICIENT DATA.” Confidence "
    "earned from real evidence and confidence manufactured to fill a gap must never look the "
    "same on the panel."))

story.extend(invariant_box(14, "Risk Is Not Conviction" + note("conviction_risk"),
    "Directional conviction must never be treated as equivalent to risk. Being highly confident "
    "an asset is bullish does not automatically justify taking on high risk.",
    "Volatility, liquidity, drawdown potential, and market conditions can all make the "
    "risk/reward poor even when the directional read is strong. These are answers to two "
    "different questions, and the engine must never let one substitute for the other. "
    "Ergodicity" + note("ergodicity") + " is part of why this matters as much as it does: a "
    "strategy with positive expected value can still ruin you with near certainty, because you "
    "compound along one actual path rather than averaging across the many possible ones. "
    "That's a reason to take risk/reward geometry — where entry, stop, and targets sit relative "
    "to each other — exactly as seriously as the directional signal. It is not a reason for the "
    "engine to size positions or recommend how much to risk in money terms: that decision "
    "belongs to the trader alone, entirely outside what this engine does, per Item 1. See "
    "Phase7_Engineering_Notes.pdf, Entry #5, for the configurable-risk-tolerance feature idea — "
    "it shapes entry and target <i>prices</i>, never position size."))

story.extend(invariant_box(15, "Empirical Evidence Supersedes Theoretical Expectation" +
    note("empirical_theoretical"),
    "When live, measured behavior and mathematical elegance disagree, measured behavior wins.",
    "A beautifully derived formula that doesn't hold up against real data doesn't get to stay "
    "in the engine out of respect for the math. This is also the invariant that makes it safe "
    "to eventually kill a feature that isn't working, without that decision being personal."))

story.extend(invariant_box(16, "Complexity Must Provide Demonstrated Value" + note("complexity_value"),
    "Every indicator, model, calculation or layer, whether new or already in the engine, must "
    "exist because it solves a demonstrated problem or provides measurable value, not merely "
    "because it can be added. What each part is for must be stated.<br/><br/>"
    "Each part’s stated purposes must reflect its actual uses. A part used to determine or gate "
    "the engine’s action, entry, stop or targets is decision-affecting, even if it also serves "
    "an informational, record-keeping or safety purpose. It must be shown able to change at "
    "least one of those outputs by comparing the engine with and without that part’s "
    "contribution, on the same inputs and from the same starting state reachable by the whole "
    "engine. Other code and configuration remain unchanged; an execution failure caused merely "
    "by removing the part does not count as the required difference. The demonstration uses "
    "recorded runs where they show the effect, and otherwise a test; the engine’s documents "
    "identify which was used.<br/><br/>"
    "A part meant for something else, such as information, records or safety, must be shown to "
    "do that. A part that cannot be shown to do what it is for is an audit finding.",
    "More code is not a better engine. Every part, from the original build or added since, "
    "should be able to point to the problem it solved and show that it does its job. A part "
    "that is supposed to judge and never changes anything only looks like judgment. Showing "
    "that a part can change a decision does not by itself demonstrate that it solves a problem "
    "or provides measurable value. Whether it improves trading performance is a separate "
    "question for Goal B and the paper-trading year; existing contrary empirical evidence "
    "remains governed by Item 15."))

story.extend(invariant_box(17, "Backtesting Must Be Isolated From the Core Engine" +
    note("isolation_blast_radius"),
    "A failure in backtesting" + note("backtesting") + " or other validation tooling must "
    "never be capable of silently corrupting, destabilizing, or redefining the live analytical "
    "engine. When it fails, it must be possible to isolate the failure, identify what broke, "
    "and return to the last known-good engine state without ambiguity.",
    "The goal is not an unbreakable backtester — that's an unrealistic bar, and claiming it "
    "would itself violate epistemic honesty (Item 8). The goal is a blast radius: backtesting "
    "is allowed to fail, but it is never allowed to take the live engine down with it. This "
    "item exists because of lived history, not caution for its own sake — backtesting is what "
    "broke a previous version of this engine, and this is the invariant written specifically "
    "so that doesn't happen the same way twice. Added after the rest of this document had "
    "already been drafted, appended here rather than reordered to avoid silently invalidating "
    "every other item's cross-references — see Tier 2's “explicit, evaluated "
    "changes” entry for why that matters."))

story.extend(invariant_box(18, "Read-Only Market Access" + note("read_only_key"),
    "The engine must never hold, request, or have access to API credentials" +
    note("api_credential") + " carrying trade-execution permissions. Read-only access is not a "
    "default setting — it is the only permitted state.",
    "Item 1 says the engine is a tool, not an autonomous actor. Until now that was enforced only "
    "by the code happening not to contain order-placement logic — one convenience import, or one "
    "future contributor, away from being false. A read-only key moves the guarantee out of the "
    "code and into the exchange, where the engine cannot overrule it: even a fully compromised "
    "engine holding a read-only key cannot place a trade, because the permission does not exist "
    "to be misused. That converts Item 1 from a behavioral promise into a structural property, "
    "which is the entire point. This is stated categorically rather than as a default on "
    "purpose. A default invites an exception, and an undocumented exception is precisely the "
    "defect the fourth review found in Items 4 and 12. If an execution capability is ever "
    "genuinely wanted, it is a different product with a different risk profile, and it should "
    "cost a constitutional amendment through Tier 3 change control — not a configuration flag."))

story.extend(invariant_box(19, "Withdrawal Permissions Are Never Enabled" +
    note("withdrawal_permission"),
    "No credential the engine holds, touches, or is configured with may carry withdrawal, "
    "transfer, or fund-movement permissions. This holds in every version, under every "
    "circumstance, with no exception.",
    "Item 18 already excludes withdrawal rights, so on the surface this is redundant. It is "
    "stated separately because it is the floor that survives Item 18. If some future amendment "
    "ever relaxes read-only access to permit execution, this item does not relax with it — "
    "withdrawal rights still never exist. Separating them means a future change to one cannot "
    "quietly carry the other along with it. The asymmetry in consequences justifies the "
    "redundancy: a wrong trade loses money that was already at risk in the market, while a "
    "withdrawal permission in the wrong hands empties an account entirely, and no analytical "
    "benefit anywhere in this engine's purpose requires that permission to exist."))

story.extend(invariant_box(20, "Credentials Are Never Exposed" + note("credential_exposure"),
    "API keys, secrets, and any material that authenticates to an exchange must never be "
    "hardcoded, committed to version control, written to logs, included in error messages or "
    "stack traces, or surfaced in any panel, report, or decision-support output.",
    "This is the invariant that most often fails by accident rather than by decision. Nobody "
    "commits a key on purpose; it arrives through a debug print left in, an exception handler "
    "that dumps its configuration, a screenshot taken during a working session, or a config file "
    "that was in the repository before anyone thought about it. Because the failure mode is "
    "inattention rather than intent, the rule has to name the specific channels rather than say "
    "“keep credentials safe,” which is unauditable. Each channel named above is a thing the "
    "audit can actually check. Note the connection to Item 6 (Traceability): the engine is "
    "required to make its reasoning inspectable, and this item marks the one category of state "
    "that is deliberately exempt from that requirement — the audit trail records that a "
    "credential was used, never what it was."))

story.extend(invariant_box(21, "Operator Credentials Stay With the Operator" +
    note("operator_credential"),
    "If this engine is ever run by anyone other than its author, that operator's credentials "
    "remain entirely within their own environment. The engine must never transmit, upload, "
    "centralize, or otherwise convey any operator's credentials to the project, its author, or "
    "any third party — including indirectly, through telemetry" + note("telemetry") + ", crash "
    "reports, error reporting, usage analytics, or support workflows.",
    "The other three credential invariants protect the operator from their own tooling. This one "
    "protects a third party from this project, and the distinction matters: a leak here harms "
    "someone who trusted the engine rather than the person who built it, which makes it a "
    "categorically different failure and an irreversible one. It is written now, before any "
    "multi-user capability exists, deliberately. A security invariant that arrives after the "
    "feature it constrains is how credential leaks happen — the capability gets built, the rule "
    "gets written to describe what was built, and the convenient shortcut is already load-"
    "bearing by then. Written first, it constrains the design instead of ratifying it: no "
    "credential-upload path, no central key store, no support flow that asks an operator to "
    "share a key, and no diagnostic channel capable of carrying one out."))

# ---------- TIER 2 ----------
story.extend(section_header("Tier 2 — Architectural Principles",
    "How the system must be shaped so that Tier 1 is actually achievable, not just aspired to. "
    "These can be redesigned if a better structure achieves the same invariants — but the "
    "invariants themselves don't move."
))
tier2_rows = [
    ["Principle", "What it means"],
    ["Separation of responsibilities",
     "Data acquisition doesn't make decisions. Indicators don't manage risk. The decision "
     "layer doesn't silently redefine raw signals it receives."],
    ["Observation &#8594; interpretation &#8594; decision &#8594; risk/action",
     "EMA20 &gt; EMA50 is an observation. “Short-term trend is bullish” is an "
     "interpretation of it. These must stay distinguishable stages, never one function that "
     "quietly does all four."],
    ["Explicit interfaces/contracts" + note("interface_contract"),
     "What a module accepts and returns should be a stated contract, not something the next "
     "module has to reverse-engineer by reading the source."],
    ["Explicit configuration",
     "Important behavior (RSI period, EMA windows, confidence caps) comes from named, visible "
     "configuration — not mystery constants buried in the logic that touches them."],
    ["Modular design",
     "Each module has one clear job. This is also why bugs in this project have generally been "
     "findable — the boundaries between pieces have stayed real."],
    ["Controlled dependencies",
     "What depends on what should be an intentional, known map — not something only discovered "
     "when a change somewhere else breaks something unrelated."],
    ["Explicit, evaluated changes to interfaces or behavior",
     "Changes to interfaces, semantics, outputs, or behavior must be explicit, and their "
     "downstream effects evaluated before acceptance — the rule that would have caught a silent "
     "confidence_score &#8594; confidence rename before it broke fourteen modules downstream."],
]
t2 = Table(wrap_table(tier2_rows), colWidths=[2.15 * inch, 4.35 * inch])
t2.setStyle(row_style)
story.append(t2)

# ---------- TIER 3 ----------
story.extend(section_header("Tier 3 — Engineering Process",
    "How changes actually get made without silently breaking Tier 1 or Tier 2. This tier is "
    "process, not architecture — it governs the act of changing the system, not its shape."
))
tier3_rows = [
    ["Principle", "What it means"],
    ["Hypothesis-driven development" + note("hypothesis_driven"),
     "Problem &#8594; hypothesis &#8594; implementation &#8594; test &#8594; measurement "
     "&#8594; evaluation &#8594; accept/reject. Never “make it smarter.”"],
    ["Controlled changes",
     "One meaningful change, or one tightly defined group of changes, at a time — with what's "
     "changing and why stated before the work starts. This is the practical defense against "
     "the Duhem-Quine problem" + note("duhem_quine") + ": a failed test never says on its own "
     "which piece failed — the indicator, the data, the sizing, an unstated assumption — so "
     "the change has to be narrow enough that there's only one real candidate. Decide which "
     "component is being tested before the result comes back, not after."],
    ["Automated tests", "Every meaningful modification gets tested before it's accepted, not after."],
    ["Regression tests" + note("regression_test"),
     "A new improvement must not silently destroy previously working behavior. Existing tests "
     "and fixed datasets exist specifically to catch this."],
    ["Fixed evaluation datasets",
     "A stable, known dataset changes get measured against, so “better” and "
     "“worse” mean something consistent from one change to the next."],
    ["Version control", "Real history, not manually zipped backup folders — this is also Step 3 of Viktor's own career roadmap."],
    ["Known-good checkpoints",
     "Preserve working versions before significant modifications. Every major iteration should "
     "be recoverable, not just the current one."],
    ["Reproducible experiments",
     "Someone else — or future-you — should be able to rerun a validation test and get the same "
     "measured result."],
    ["Rollback capability" + note("rollback"),
     "If a change makes the system worse, revert it. Time already spent building something is "
     "not a reason to keep a change that made things worse."],
    ["Documentation of significant decisions",
     "Why a change was made, not just what changed — the practical instrument that makes "
     "Traceability (Tier 1, Item 6) actually real six months later. A dated Architectural "
     "Decision Record" + note("adr") + " is one concrete way to do this."],
]
t3 = Table(wrap_table(tier3_rows), colWidths=[2.15 * inch, 4.35 * inch])
t3.setStyle(row_style)
story.append(t3)

# ---------- TIER 4 ----------
story.extend(section_header("Tier 4 — Engineering Preferences",
    "Legitimate trade-offs, not invariants. Reasonable engineers could weigh these differently "
    "in a specific situation — that's what makes this tier different from the other three, and "
    "why it's the only one allowed to bend."
))
tier4_rows = [
    ["Preference", "What it means"],
    ["Robustness over optimization" + note("robustness_optimization"),
     "A design that holds up across varied conditions beats one finely tuned to perform best "
     "in one narrow condition."],
    ["Generalization over historical fit" + note("generalization_overfitting"),
     "A result that only works for AEROUSDT's specific history is weaker than one that would "
     "hold on a different symbol too."],
    ["Explainability over unnecessary opacity" + note("explainability_opacity"),
     "Avoid opaque logic merely because it produces attractive-looking results."],
    ["Stability over flashy outputs",
     "A dependable, boring number is worth more than an exciting, unreliable one."],
    ["Useful information over more information",
     "Adding another score to the panel is not automatically an improvement."],
    ["When multiple designs already satisfy every invariant equally well, prefer the simpler one",
     "This is a tie-breaker, not a requirement — Tier 1, Item 16 already requires complexity to "
     "earn its place; this only decides between options that have already cleared that bar."],
]
t4 = Table(wrap_table(tier4_rows), colWidths=[2.15 * inch, 4.35 * inch])
t4.setStyle(row_style)
story.append(t4)

# ---------- BACKTESTING NOTE ----------
story.extend(section_header("A Note on Backtesting" + note("backtesting"),
    "This section exists because of context that changes how carefully the next major build "
    "needs to be handled: this is the third build of this engine, roughly forty test runs and "
    "validations went into reaching the current version, and backtesting specifically is what "
    "broke a previous one."
))
story.append(P(
    "Backtesting was never off the table — it remains a real, planned priority, and Tier 1, "
    "Item 7 and Item 15 both depend on it eventually existing. What changes is the sequencing: "
    "given its track record, backtesting should not be attempted again until the Tier 3 safety "
    "net around it is real rather than aspirational — actual version control, actual known-good "
    "checkpoints, an actual fixed evaluation dataset. Building the safety net first is not "
    "delay for its own sake; it's the difference between a second failure being a recoverable "
    "setback and a fourth rebuild.", "Body"
))
story.append(P(
    "<b>The goal is not an unbreakable backtester.</b> That bar is unrealistic, and this "
    "document isn't going to pretend otherwise. The goal, precisely, is Tier 1 Item 17: a "
    "failure in backtesting must never be capable of silently corrupting, destabilizing, or "
    "redefining the live analytical engine. When it fails — and it may — the failure must be "
    "isolable, its cause identifiable, and the engine recoverable to its last known-good state "
    "without ambiguity. That is a containment requirement, not a perfection requirement.", "Body"
))
story.append(P(
    "When backtesting work does begin, it should be treated as a major architectural "
    "implementation in its own right, not another feature slotted into the existing build "
    "rhythm. Tier 3's hypothesis-driven and controlled-change principles apply to it more "
    "strictly than to anything else built so far — a precisely scoped definition of what's "
    "being tested and how correctness will be checked, built and verified incrementally, with "
    "each increment tested and checkpointed before the next one starts, rather than one large "
    "implementation attempted in a single pass. Tier 1, Item 2 (no look-ahead bias) deserves "
    "the most explicit, deliberate checking of any invariant in this document once that work "
    "starts, since a backtest with a hidden look-ahead leak is the single most common way a "
    "system convinces itself it works when it doesn't.", "Body"
))

# ---------- NEXT STEPS ----------
story.extend(section_header("Next Steps: The Audit Sequence",
    "Version 1.0 was ratified" + note("ratify") + " on August 26, 2026. The audit sequence below "
    "remains applicable; its initial ratification and scope-freeze stages are complete. Two "
    "items were already known well enough to flag before ratification, and each says what has "
    "become of it; the process refinements the original draft left implicit are marked “New”."
))
story.append(P(
    "Closed: the feature described here was removed on October 9, 2026, by Viktor's ruling of "
    "October 5 that Bitcoin is reference only. What follows is what was known before the first "
    "audit, not a question about the current engine.", "Body"
))
story.append(P(
    "<b>Already known — Prediction V1's epistemic status.</b> The BTC-Adjusted AERO Prediction "
    "feature is correctness-validated (it computes what it was designed to compute) but not "
    "empirically validated (nothing has shown it actually predicts anything yet). Under Tier 1, "
    "Item 7, that status needs to be stated honestly rather than implied away — something like "
    "“Prediction V1: computationally validated, empirically unvalidated”" +
    note("computationally_validated") + " wherever the feature is presented. This doesn't "
    "require removing the feature. It requires being honest about what it currently is.", "Body"
))
story.append(P(
    "Historical pre-audit question: the multipliers described here were removed in the November "
    "2026 redesign. Entry quality became two distances with no multiplier. This retires the "
    "question about those multipliers; it does not itself resolve any recorded audit finding.",
    "Body"
))
story.append(P(
    "<b>Already known — Layer 5, classification: Unknown.</b> Entry quality's multipliers "
    "combine macro_bias, trend_direction, and structure_sequence into one score. Whether any of "
    "those three were already partly derived from each other upstream — which would make this "
    "a Tier 1, Item 11 (no circular reasoning) violation — has not actually been checked against "
    "the real code yet. Per this document's own rule that Unknown is a legitimate result, that's "
    "exactly what this is classified as until the audit inspects it directly.", "Body"
))

story.append(P("<b>New — the audit's starting gate (Minimum Viable Audit" +
    note("minimum_viable_audit") + ").</b> Rather than treating all 21 Tier 1 invariants as an "
    "equally-weighted checklist, Step 3 of the sequence below begins with a smaller, "
    "highest-leverage subset: Item 2 (Look-Ahead Bias), Item 3 (Data Integrity), Item 6 "
    "(Traceability), and Item 18 (Read-Only Market Access). A failure in any of those four "
    "would undermine trust in every other finding — the first three because they determine "
    "whether the engine's outputs mean anything, and Item 18 because if the running process "
    "holds a credential with trade permissions, then Item 1 is aspirational no matter what the "
    "code currently does. This reorders Step 3 internally — it does not change the sequence "
    "itself.", "Body"
))
story.append(P("<b>New — who performs the audit.</b> The audit sequence has always specified "
    "what gets checked and how findings get recorded, but never who does the checking. It does "
    "now, because the answer was the weakest part of the whole arrangement: the party that "
    "co-drafted these rules and helped build the engine cannot also be the party that declares "
    "it compliant. Steps 3, 4, and 8 belong to an independent auditor" +
    note("independent_auditor") + " — a separate model, commissioned for the purpose, that "
    "wrote neither this document nor the code it is judging. This document does not fix who the "
    "auditor or auditors are. Viktor chooses them for each audit, and docs/PHASE7_DECISIONS.md "
    "records the choice and its reasons. The requirement is the one above, a model with no stake "
    "in this engine and no shared authorship; the choice can change without touching a rule.",
    "Body"
))
story.append(P("The roles are separated deliberately, and the asymmetry is the point. Claude "
    "prepares the audit package and writes none of the findings. The independent auditor "
    "evaluates the engine against the complete 44-rule register and produces the findings. "
    "Claude then answers each finding adversarially, including — especially — every finding "
    "against its own work. Viktor adjudicates, and where the auditor and Claude disagree, that "
    "disagreement stays visible to him rather than being resolved inside either party's head. "
    "Neither side gets to declare itself correct: the builder cannot self-certify, and the "
    "auditor does not receive unilateral authority either.", "Body"
))
story.append(P("<b>What independence here does and does not mean.</b> The auditor is "
    "independent in authorship, not presumed independent in judgment" +
    note("authorship_vs_judgment") + ". It has no stake in this engine looking good, which is "
    "the specific problem being solved. It is not an oracle: it shares training data and "
    "reasoning habits with the assistant it is checking, so it can repeat a mistake with "
    "complete confidence. A clean audit is therefore evidence, not proof — the same correction "
    "this document already had to make about four reviewers agreeing with each other. Any "
    "reading of the audit that treats auditor agreement as validation has re-introduced the "
    "exact fallacy Revision 3 removed.", "Body"
))
story.append(P(
    "This isn't hypothetical. Reviewer 4 — credited earlier in “Improvements Made” as the "
    "sharpest and most adversarial of the four — turned out to be Claude, Opus 5, in a separate "
    "session with no memory of co-drafting this document. It had real authorship independence: it "
    "didn't write these rules or this engine, and it audited conduct the other three reviewers "
    "never thought to check. It did not have judgment independence in any strong sense — same "
    "base model family as the assistant whose conduct it was auditing, same as the one writing "
    "this sentence. That it still found a real defect is evidence the split is worth having. It "
    "is not evidence that a fresh Claude session is sufficient for Steps 3, 4, and 8. If the "
    "independent auditor commissioned for the actual audit turns out to be Claude as well, this "
    "paragraph is the reason that should be treated as a weaker result than a genuinely "
    "different model family, not a redundant precaution.", "Body"
))
story.append(P(
    "An auditor from a genuinely different model family, built by a different company, answers "
    "the concern this paragraph raises about shared lineage. It does not prove independent "
    "judgment, since training data overlap between companies too, and it does not by itself meet "
    "the earlier requirement — a model with no stake in the outcome and no shared authorship. "
    "Different lineage is necessary for judgment independence; it was never sufficient by "
    "itself for the whole thing Steps 3, 4, and 8 need.", "Body"
))
story.append(P("<b>What the audit package must contain.</b> The auditor receives the artifact "
    "and the evidence, not the Constitution plus a description of what the engine supposedly "
    "does — that is what makes Revision 3's “demand the artifact, not the argument” "
    "safeguard operational rather than aspirational. The package includes the actual source of "
    "every module of the engine, real inputs and outputs, and enough failure history to make known "
    "<i>classes</i> of failure visible: that a semantics mismatch once broke fourteen modules "
    "at once, that backtesting took down a previous build, that this is the third build. What "
    "it must not contain is the conclusions the auditor is supposed to reach independently. "
    "Telling it where to look is legitimate; telling it what it will find is contamination, and "
    "produces an auditor that confirms hints rather than one that tests them.", "Body"
))
story.append(P("Both feature-specific pre-audit questions are now retired. The reasoning below "
    "remains applicable to questions flagged before an audit. "
    "This creates one tension worth naming, because the document itself causes it. "
    "The two “Already known” items above — Prediction V1's epistemic status, and Layer 5 "
    "classified as Unknown for possible circular reasoning — are conclusions of exactly the kind "
    "the paragraph above warns against, and the auditor cannot avoid seeing them, since it has "
    "to read this section to audit against it. The resolution is to hand them over as open "
    "questions it is required to test independently rather than as findings to confirm, and to "
    "ask it explicitly what <i>other</i> unknowns exist that nobody here has flagged. If the "
    "audit comes back having confirmed exactly these two and found nothing else, that result "
    "should be read as a warning about the audit, not as a clean bill of health for the engine.",
    "Body"
))
story.append(P("<b>New — how a finding gets recorded.</b> Each audit finding, once made, should "
    "record the following fields, so findings are comparable to each other rather than "
    "free-text notes of varying detail:", "Body"
))
finding_schema_rows = [
    ["Field", "What goes here"],
    ["Principle", "Which Tier and item number the finding is checking against."],
    ["Status", "Compliant / Non-compliant / Unknown" + note("audit_labels") + " — never a guess "
     "dressed up as one of the first two."],
    ["Severity" + note("severity"), "Critical — violates a Tier 1 invariant in a way that could "
     "reach a live decision or a customer. Major — violates a Tier 1 invariant but is contained "
     "or not yet reachable. Moderate — a Tier 2 or 3 gap that weakens the system without "
     "directly breaking an invariant. Minor — cosmetic, cleanup, or a Tier 4 preference. Kept "
     "independent of Status: an Unknown finding can still be rated Critical."],
    ["Evidence", "The specific code, output, or test result the finding is based on — something "
     "Viktor (or a future second reviewer) can check directly without having to re-run or trust "
     "Claude's reasoning. A log line, a diff, a test result, a screenshot of the panel — not a "
     "paragraph of argument standing in for one."],
    ["Impact", "What actually goes wrong if this finding is left unaddressed."],
    ["Required action", "What needs to change, in concrete terms — or “none” if the "
     "finding is Compliant."],
    ["Effort", "Small / Medium / Large — a rough sizing of the work the required action takes, "
     "independent of Severity. Used together with Severity to prioritize in Step 5 below."],
    ["Verification", "How it will be confirmed the required action actually worked."],
    ["Re-audit", "Whether and when this item gets checked again after the fix."],
]
tf = Table(wrap_table(finding_schema_rows), colWidths=[1.6 * inch, 4.9 * inch])
tf.setStyle(row_style)
story.append(tf)
story.append(Spacer(1, 8))
story.append(P(
    "<b>New — two working rules for the audit.</b> First: “confidence is not probability" +
    note("confidence_probability") + "” unless it has been specifically, empirically calibrated "
    "as one — a lens for catching outputs that look statistically precise without having earned "
    "that precision. Second: Item 9's distinction between a raw measurement, a derived "
    "quantity, a heuristic score, a model output, and an interpretation gets resolved during "
    "the audit itself, under Item 8 (Epistemic Honesty) — a scope decision to make once real "
    "code is in front of it, not a document change to make now.", "Body"
))
story.append(P(
    "<b>New — audit independence safeguards.</b> Claude holds the technical and architectural "
    "judgment calls, wrote much of the engine, co-drafted these rules, and was, when this "
    "was written, also the party positioned to audit the engine against them. That's a real conflict this document didn't "
    "previously name, and naming it doesn't resolve it by itself — these three safeguards are "
    "the mitigation. First, every finding's Evidence field must be independently verifiable "
    "without re-running Claude's reasoning (see the Evidence row above). Second, the Minimum "
    "Viable Audit gate items (Items 2, 3, 6 and 18) get checked a second time by a reviewer who did "
    "not write the code under review — Viktor himself, another AI given the same code and no "
    "prior context, or a future collaborator — before being marked Compliant. Third, where "
    "anyone marks something Compliant, Viktor is entitled to demand the underlying artifact — "
    "the actual log, diff, or test output — not the written argument for why it's compliant.",
    "Body"
))
story.append(P(
    "<b>New — what “the audit has run” means.</b> The initial scope freeze" +
    note("scope_frozen") + " was to lift on this specific, checkable condition, and did on "
    "August 27, 2026: every Tier 1 invariant has a recorded finding — Compliant, Non-compliant, "
    "or Unknown — using the schema above, regardless of whether the fixes for any Non-compliant "
    "findings have actually landed yet. That was the point at which the engine had told this "
    "document something it didn't yet cover; fixing what the audit finds is Steps 6 through 8 "
    "below, and doesn't have to finish first.", "Body"
))
story.append(P(
    "<b>New — what ratification means.</b> Step 1 below gates everything after it, but had no "
    "stated act that actually performs it. It now does: ratification" + note("ratify") +
    " happens the moment Viktor writes “ratified” and a dated row is added to Version History. "
    "Nothing heavier is required.", "Body"
))
story.append(P(
    "<b>The full sequence,</b> with the party responsible for each step named explicitly. Steps "
    "1 and 2 are its initial stages, and both are complete: version 1.0 was ratified on August "
    "26, 2026, and the freeze that began then lifted on August 27. "
    "1) Principles v1.0 — <i>Viktor</i> reviews and ratifies this document, with any edits (see "
    "“What ratification means” above). 2) Version/freeze — it's version-controlled from that "
    "point forward; any future revision is a new, dated version, not a silent edit, and the "
    "principles themselves stop expanding while the audit runs. 2a) Audit package — "
    "<i>Claude</i> assembles the code, evidence, and failure history described above, and writes "
    "no findings. 3) Audit the current engine — the <i>independent auditor</i> works through the "
    "Minimum Viable Audit gate above, then module by module against all four tiers. 4) Record a "
    "real finding for each item checked — <i>independent auditor</i>, using the structure above. "
    "4a) Adversarial response — <i>Claude</i> answers every finding, including each one against "
    "its own work; unresolved disagreements go to <i>Viktor</i> to adjudicate. 5) Prioritize "
    "findings by severity and effort. 6) Fix deliberately, one controlled change at a time, per "
    "Tier 3. 7) Regression test each fix. 8) Re-audit the items that changed — <i>independent "
    "auditor</i> again, not a self-check by whoever made the fix. 9) Only then — with the safety "
    "net actually in place, and the freeze lifted per “what the audit has run means” above — "
    "build the backtesting architecture, carefully.",
    "Body"
))

# ---------- FUTURE AMENDMENT CANDIDATES ----------
future_amend_title = P("Future Amendment Candidates (Not Yet Adopted)", "H1")
future_amend_intro = P(
    "Copilot drafted six complete candidate principles for a future v1.1, on its own "
    "initiative. None of these are part of this document's scope" + note("scope_frozen") +
    " — nothing below has been adopted, and nothing below requires action now. They're recorded "
    "here, per Tier 3's own documentation-of-decisions principle, so they aren't lost before "
    "the audit has run far enough to make revisiting them worthwhile."
)
amend_rows = [
    ["Candidate", "Proposed tier", "Gist"],
    ["Explicit Observability &amp; Logging", "Tier 2",
     "Every module's decision-relevant state should be inspectable at runtime, not just "
     "reconstructable after the fact."],
    ["Architectural Decision Records (ADR)" + note("adr"), "Tier 3",
     "Significant design decisions get a short, dated written record of what was decided and "
     "why — a concrete mechanism for Tier 3's existing documentation principle."],
    ["Predictive Component Validation Protocol", "Tier 3",
     "A defined, repeatable procedure for moving any feature from “computationally validated” "
     "to “empirically validated” status — the missing operational half of Tier 1, Item 7."],
    ["Failure Classification &amp; Reporting", "Tier 3",
     "A standard way of categorizing and recording failures when they happen, closely related "
     "to the audit-finding schema now in the Next Steps section."],
    ["Backtesting Environment Isolation Contract" + note("interface_contract"), "Tier 2",
     "A concrete technical contract — not just a stated goal — for how backtesting stays "
     "sandboxed from the live engine. The implementation-level companion to Tier 1, Item 17."],
    ["Predictability Over Raw Performance", "Tier 4 (optional)",
     "A stability-flavored preference for the engine behaving predictably over squeezing out "
     "marginal performance — offered as optional since it may already be covered by existing "
     "Tier 4 preferences."],
    ["A Written Kill Condition" + note("kill_condition"), "Tier 3",
     "A condition, stated before a backtest runs, under which a specific edge or the engine "
     "itself gets abandoned — the falsifiability half of Tier 1, Item 7 that nothing currently "
     "requires in writing."],
    ["Confidence Calibration Log" + note("calibration"), "Tier 2",
     "Every confidence value the engine emits, logged against what actually happened, plotted "
     "as a reliability curve — the concrete mechanism that would make “confidence is not "
     "probability” a checked fact instead of a definition."],
    ["Edge-Persistence Hypothesis Requirement", "Tier 1 (companion to Item 7)",
     "Every claimed edge documents who is reliably on the other side of the trade and why they "
     "keep taking it — an edge with no survival story is usually a fit to noise that hasn't "
     "been embarrassed yet."],
    ["UI-Level Enforcement of Item 1", "Tier 2",
     "The panel shows what was observed, what was inferred, what remains unknown, and what "
     "would change the read — not a verdict and a number. Item 1 can be satisfied in code and "
     "violated in the interface; this closes that gap."],
    ["Two-Analyst Lens-vs-Property Test", "Tier 3 (audit methodology)",
     "For any Item 9 quantity: would two competent analysts with different reasonable "
     "parameter choices get materially different answers? If yes, it's a lens, and the panel "
     "shouldn't render it with the same visual weight as a price. Feeds directly into the term "
     "registry work already logged in Engineering Notes, Entry #6."],
]
ta = Table(wrap_table(amend_rows), colWidths=[2.1 * inch, 1.1 * inch, 3.3 * inch])
ta.setStyle(row_style)
ta.repeatRows = 1
story.append(KeepTogether([future_amend_title, future_amend_intro]))
story.append(ta)
story.append(Spacer(1, 8))
story.append(P(
    "Two of these — Backtesting Environment Isolation Contract and Failure Classification &amp; "
    "Reporting — are implementation-level companions to things already in this document (Item "
    "17 and the audit-finding schema, respectively) rather than new territory. That overlap is "
    "convergence, not validation: it suggests, and does not show, that those two existing items "
    "are pointing at something real. The final five candidates — Kill Condition through the Lens-vs-Property "
    "Test — came from a philosophical input Viktor brought in Revision 4, not from Copilot; see "
    "Phase7_Tier0_Companion.pdf for the reasoning behind each.", "BodySmall"
))

# ---------- VERSION HISTORY ----------
version_history_title = P("Version History", "H1")
version_rows = [
    ["Version", "Date", "Status", "Notes"],
    ["v1.0", "August 25, 2026", "Draft — superseded by Rev. 1 below",
     "Initial synthesis from the principles discussion between Viktor and Claude. Scope frozen "
     "at 17 Tier 1 invariants, 7 Tier 2 principles, 10 Tier 3 process items, and 6 Tier 4 "
     "preferences."],
    ["v1.0, Rev. 1", "August 25, 2026", "Draft — superseded by Rev. 2 below",
     "Revised after independent review by Copilot, Gemini, and ChatGPT: Tier 0 wording fixed, "
     "audit sequence given a starting gate and a finding schema, two audit scoping notes added, "
     "an amendment-process note added, six future candidates logged in a new appendix, and an "
     "explanatory glossary added throughout. Scope unchanged — still 17 / 7 / 10 / 6."],
    ["v1.0, Rev. 2", "August 25, 2026", "Draft — superseded by Rev. 3 below",
     "Added “The Scope Freeze” — a dedicated explanation, in How This Document Works, of what "
     "the frozen-scope rule actually means, why it exists (tied to epistemic honesty, Item 8), "
     "what it does and doesn't cover, and when it lifts. Explanatory addition only, requested "
     "directly by Viktor — scope unchanged, still 17 / 7 / 10 / 6."],
    ["v1.0, Rev. 3", "August 26, 2026", "Draft — superseded by Rev. 4 below",
     "Revised after a fourth, independent review. Fixed a self-referential evidence claim on "
     "the Improvements page (reviewer agreement was presented as validation; corrected to state "
     "it as a plausibility check). Item 5 changed from “should” to “must,” the only Tier 1 item "
     "not phrased as an invariant. Items 4 and 12's escape hatches given audit-time guidance "
     "(exceptions only count if documented before the audit began). Defined the freeze-lifting "
     "trigger, the act of ratification, severity-level rubrics, and added an Effort field to "
     "the finding schema. Added three audit-independence safeguards addressing the fact that "
     "Claude co-drafted these rules and also audits against them. Scope unchanged, still "
     "17 / 7 / 10 / 6."],
    ["v1.0, Rev. 4", "August 26, 2026", "Draft — superseded by Rev. 5 below",
     "Revised after a philosophical input on epistemics and market structure. Sharpened the "
     "rationale text under Tier 3's Controlled Changes (the Duhem-Quine problem) and Tier 1, "
     "Item 14 (ergodicity, cross-referenced to the risk-tolerance feature idea in Engineering "
     "Notes, Entry #5). Added five new Future Amendment Candidates: a written kill condition, a "
     "confidence calibration log, an edge-persistence hypothesis requirement, UI-level "
     "enforcement of Item 1, and a two-analyst lens-vs-property audit test. A new companion "
     "document, Phase7_Tier0_Companion.pdf, holds the philosophical material that sits above "
     "the engine rather than inside it. Scope unchanged, still 17 / 7 / 10 / 6. Not yet "
     "ratified."],
    ["v1.0, Rev. 5", "August 26, 2026", "Draft — superseded by Rev. 6 below",
     "Corrects a scope drift Viktor caught in Revision 4's Item 14 rationale, which had drifted "
     "toward implying the engine should size positions or recommend money amounts. Item 14's "
     "rationale, and the Revision 4 summary describing it, are both corrected: ergodicity is the "
     "reason entry/stop/target price geometry deserves as much care as the directional read, not "
     "a reason for the engine to touch position sizing — that stays the trader's decision alone, "
     "per Item 1, regardless of the risk-tolerance percentage the trader configures. No wording "
     "elsewhere required correction. Scope unchanged, still 17 / 7 / 10 / 6. Not yet ratified."],
    ["v1.0, Rev. 6", "August 26, 2026", "Draft — superseded by Rev. 7 below",
     "SCOPE CHANGED — the first revision since v1.0 to do so. Added four Tier 1 "
     "credential-security invariants at Viktor's direction: "
     "Item 18 (Read-Only Market Access, stated categorically rather than as a default), Item 19 "
     "(Withdrawal Permissions Never Enabled, kept separate as a floor surviving any future "
     "amendment to Item 18), Item 20 (Credentials Never Exposed), and Item 21 (Operator "
     "Credentials Stay With the Operator). Item 18 converts Item 1 from a behavioral promise "
     "into a structural property by moving the guarantee into the exchange's permission model, "
     "and joins Items 2, 3, and 6 in the Minimum Viable Audit gate. Also named an independent "
     "auditor as the party responsible for Steps 3, 4, and 8, added Step 2a (Claude prepares the "
     "package, writes no findings) and Step 4a (Claude answers every finding adversarially, "
     "Viktor adjudicates), distinguished authorship independence from judgment independence, and "
     "specified that the audit package carries failure classes rather than conclusions. "
     "Operational credential detail moved to a new companion, "
     "Phase7_Credential_Security_Protocol.pdf. This scope change is legitimate only because the "
     "freeze begins at ratification, which has not occurred; after ratification a change of this "
     "size requires the audit to run and find a gap first. Scope now 21 / 7 / 10 / 6 — a 44-rule "
     "register. Closes Engineering Notes Entries #1 and #6. Not yet ratified."],
    ["v1.0, Rev. 7", "August 26, 2026", "Draft — superseded by Rev. 8 below",
     "No rule changed. Viktor confirmed Reviewer 4's identity — Claude, Opus 5, in a separate "
     "chat session with no memory of co-drafting this document — and Revision 6's account of "
     "Reviewer 4 in “Improvements Made” is updated to credit it by name. The independent-auditor "
     "discussion in Next Steps is sharpened with the direct consequence: Reviewer 4 is the "
     "documented case of real authorship independence without strong judgment independence, and "
     "if the Step 3/4/8 auditor also turns out to be Claude, that result should be weighted as "
     "weaker than a genuinely different model family would produce. Register unchanged, still "
     "21 / 7 / 10 / 6. Not yet ratified."],
    ["v1.0, Rev. 8", "August 26, 2026", "Draft — pending review and ratification",
     "No rule changed. Viktor decided the independent auditor for Steps 3, 4, and 8 will be "
     "Grok, from xAI, once a version he judges capable has released — recorded in Next Steps as "
     "the current operational plan, not folded into the frozen requirement, which stays general "
     "(no stake, no shared authorship) so a future substitution needs no amendment. Grok answers "
     "Revision 7's warning on the lineage half — genuinely different company and training data "
     "from Claude — but the no-stake requirement still has to hold regardless of which model is "
     "chosen. Step 3 cannot begin until Grok releases; Step 2a, Claude assembling the audit "
     "package, is not blocked by that and can proceed now. Register unchanged, still "
     "21 / 7 / 10 / 6. Not yet ratified."],
    ["RATIFIED", "August 26, 2026", "Ratified — v1.0 now in effect",
     "No rule changed. Viktor reviewed Revision 8 — the document itself, plus a curated "
     "12-page reading excerpt and a plain-language Swedish companion covering the three "
     "judgment calls made on his behalf (Items 18, 19, 21) — and wrote: “I have read the "
     "document and i APPROVE!” Per “What ratification means” in Next Steps, that statement "
     "is recorded here as the ratifying act, since no heavier process than a dated Version "
     "History row is required. The scope freeze is now in force for the reason it was always "
     "going to take effect: no invariant, principle, process item, or preference changes "
     "again until the audit runs and finds a gap. Register frozen at 21 / 7 / 10 / 6. Step 1 "
     "of the audit sequence is complete; Step 2a (Claude assembling the audit package) may "
     "proceed now. Step 3 remains blocked on Grok's release, per the Rev. 8 row above."],
    ["LICENSED", "August 26, 2026", "Ratified — v1.0, licence added for publication",
     "No rule changed, and no rule text touched. Viktor decided to publish this document "
     "publicly, and a licence line was added to the title page so the terms travel with the "
     "file rather than living only in the repository that hosts it — a PDF is separated from "
     "its README the first time someone forwards it. Terms: CC BY 4.0, which permits reuse "
     "and adaptation including commercially, with attribution as the only condition. The "
     "engine's source code is licensed separately under MIT; Creative Commons licences are "
     "not intended for software and the split is deliberate. Recorded as its own dated row "
     "rather than folded into the RATIFIED row above, because that row describes an act that "
     "is finished and this document does not edit its own history. Register unchanged and "
     "still frozen at 21 / 7 / 10 / 6."],
    ["AUDITOR", "August 27, 2026", "Ratified — v1.0, auditor plan changed",
     "No rule changed, and no rule text touched — including the Rev. 8 text above naming "
     "Grok, which stays exactly as written. That text already said the name was “the current "
     "plan, not as a fifth thing this document requires,” and that the actual requirement is "
     "a model with no stake and no shared authorship history. The plan has changed; the "
     "requirement has not, so no revision is needed and the freeze is untouched. Two reasons. "
     "First, cost structure: Grok's capable tier requires a monthly subscription, which is a "
     "poor fit for an audit run a few times a year, while pay-per-token API access through an "
     "aggregator costs roughly one dollar per full audit run of this package — meaning the "
     "auditor should be chosen on independence and capability, not price. Second, and more "
     "importantly, independence: every model that has touched this project is now compromised "
     "to some degree — Claude wrote the document, the engine, and the audit package; Gemini "
     "and ChatGPT were among the three original reviewers, and Gemini additionally supplied "
     "the solicited praise recorded in Engineering Notes Entry #15; Copilot was the third "
     "reviewer and shares a model family with ChatGPT; and Grok read and assessed this "
     "document on August 26, 2026. The new plan is a panel of models with no prior "
     "involvement, run through a pay-per-use aggregator: Kimi K3 (Moonshot AI) as the "
     "intended primary, with DeepSeek and GLM (Z.ai) as further independent runs. The panel "
     "is not intended to make agreement into evidence — Revision 3 settled that question and "
     "its correction still stands. It is intended so that disagreement between independent "
     "auditors becomes visible, which a single auditor cannot produce. Criteria for this "
     "substitution were set in advance in Engineering Notes Entry #13. Register unchanged and "
     "still frozen at 21 / 7 / 10 / 6."],
    ["DEFECT", "August 27, 2026", "Ratified — v1.0, internal contradiction recorded, not fixed",
     "No rule changed, no rule text touched, and — deliberately — the defect below is not "
     "corrected. While verifying an external assessment against this document, Claude found "
     "that it contradicts itself about the composition of the Minimum Viable Audit gate. Next "
     "Steps defines that gate as four items — Item 2 (Look-Ahead Bias), Item 3 (Data "
     "Integrity), Item 6 (Traceability), and Item 18 (Read-Only Market Access) — and explains "
     "why Item 18 belongs there. The conflict-of-interest safeguards written in the same "
     "revision then describe “the Minimum Viable Audit gate items” as Items 2, 3 and 6 only, "
     "omitting Item 18. The consequence is specific: Item 18, the one invariant that makes "
     "Item 1 structural rather than aspirational, is currently the only gate item not covered "
     "by the requirement that gate items be checked a second time by a reviewer who did not "
     "write the code. This is recorded rather than repaired for four reasons. The party that "
     "made the error — Claude, which wrote both passages in Revision 6 — should not also be "
     "the party that decides the evidence of it is erased. A repair would remove the record "
     "that this document ever contradicted itself, where a dated row preserves it "
     "permanently. The freeze is better served by not being softened the first time something "
     "looks worth fixing, since “this change is an improvement” is precisely the discretion "
     "the freeze exists to remove. And an internal contradiction is exactly the class of gap "
     "Step 3 is meant to record a finding on, so the resolution belongs to the auditor rather "
     "than to Claude. Pending that finding, the stricter reading governs: Item 18 is a gate "
     "item and does receive the independent second check. The audit must record a formal "
     "finding resolving which passage stands. Register unchanged and still frozen at "
     "21 / 7 / 10 / 6."],
    ["AUDITED", "August 27, 2026", "Ratified — v1.0, the audit has run; the scope freeze lifts",
     "No rule changed and no rule text touched. This row records a condition being met, not a "
     "revision. Reviewer 4 objected during Revision 7 that “the audit has run” was an undefined "
     "trigger on the rule governing every other rule's stability, and Next Steps was given a "
     "mechanical definition in response: the freeze lifts once every Tier 1 item has a recorded "
     "finding — Compliant, Non-compliant or Unknown — regardless of whether fixes have landed. "
     "That condition is now satisfied. Kimi K3 (Moonshot AI), through OpenRouter, audited "
     "Items 2, 3, 6 and 18 in one run and the remaining seventeen Tier 1 invariants in a "
     "second, both against this register; the split into separate runs was forced by a token "
     "ceiling and is documented in Phase7_Audit_Execution_Instructions.pdf, Section 6. " + outcome(
     "Ten "
     "items are Compliant, ten Non-compliant, one Unknown. Item 15 is the Unknown, and it is "
     "the honest result rather than a lapse: no backtesting or calibration artefact exists yet "
     "for measurement to contradict theory against. Three findings are Critical — Item 3 (Data "
     "Integrity), Item 11 (No Circular Reasoning) and Item 13 (Fail Safely) — and four "
     "adjudications between Claude and the auditor remain open for Viktor, recorded in "
     "Engineering Notes Entries #24 and #25.") + " The DEFECT row above is resolved by the audit in "
     "favour of the four-item gate; the wording correction it calls for is now permissible but "
     "has not been made, and needs its own proposal and its own row. What lifting the freeze "
     "permits is proposing changes through the process described immediately below — it is not "
     "licence to edit, and nothing in this register has moved. Register unchanged at "
     "21 / 7 / 10 / 6, no longer frozen."],
    ["AMENDED", "August 27, 2026", "Ratified — v1.0, first amendments under the lifted freeze",
     "No rule in the register changed; it stands at 21 / 7 / 10 / 6. Three additions, all of "
     "them constraints on process rather than new principles, prompted by a hostile external "
     "review of this document commissioned by Viktor and conducted by a model with no prior "
     "involvement. First, a front-matter statement of what the engine is — analytical and "
     "decision-support, no credentials, no orders — because that review was instructed to treat "
     "it as a production trading system and did, despite Item 1 saying otherwise on page "
     "fifteen. The framing in an instruction outranks the content of the artefact, so the "
     "artefact now says it first. Second, amendment control: Tier 1 and Tier 2 changes require "
     "review by a party that is not Claude, every amendment must state what it weakens or "
     "broadens rather than only what it improves, and there is no wording-only category that "
     "bypasses either. Third, a release gate — the freeze-lifting definition established that "
     "the audit ran but attached no consequence to what it found, so no Critical Tier 1 finding "
     "may stand unresolved while the engine's output is acted on, and backtesting waits for the "
     "four gate items. A fourth gap the same review found — Item 20 not naming crash-reporter "
     "capture of the process environment — is recorded and deliberately left unfixed, because "
     "amending a Tier 1 invariant now requires the external review the second addition "
     "introduces. The review's remaining proposals, roughly nineteen further invariants aimed "
     "at fees, slippage, fills and calibration, are not adopted: they constrain execution and "
     "backtesting capabilities this engine does not have and is forbidden to acquire."],
    ["v1.1", "December 24, 2026", "Ratified — v1.1 now in effect",
     "The count of rules stays at 21 / 7 / 10 / 6. Items 7 and 16 are amended, and passages that "
     "had gone stale are repaired. The four rows below say what each change does and what it "
     "weakens, broadens, removes or newly excepts. Claude proposed. A party that is not Claude "
     "reviewed, as Amendment control requires: GPT-6 Astra, from OpenAI, rejected the first "
     "texts of Items 7 and 16 on December 21, 2026. On December 24 it was sent the third draft "
     "and the whole of version 1.0, and accepted all eight of the draft's sections, six of them "
     "with wording of its own. That wording is used, and for Items 7 and 16 it is used word for "
     "word. Viktor decided the same day. Claude's suggestion was “yes to all of v1.1, with "
     "Astra's wording for Items 7 and 16 used word for word”; his answer was “I agree to your "
     "suggestion”. Per “What ratification means” in Next Steps, that answer is recorded here as "
     "the ratifying act. The drafts, both reviews and Claude's answer to each point are in the "
     "project's repository, the answers in docs/PHASE7_DECISIONS.md. The PDF of version 1.0 "
     "stays there unchanged."],
    ["v1.1, Item 16", "December 24, 2026", "Amended — a Tier 1 rule made stricter",
     "It broadens. The rule spoke of new parts, and now covers every part already in the engine "
     "as well. What each part is for must be stated, and shown. A part that affects a decision "
     "must also be shown able to change one, which is a requirement of its own, beside the one "
     "that it solves a demonstrated problem or provides measurable value. Its documents must say "
     "whether a recorded run or a test shows it. The consequence is accepted with the rule: a "
     "useful part can fail that demonstration because another part gives the same result without "
     "it. It weakens nothing: the original requirement stands. Glossary note 17 follows it."],
    ["v1.1, Item 7", "December 24, 2026", "Amended — one exception to a Tier 1 rule, with duties",
     "The two sentences ratified on August 26, 2026 stand. It newly excepts one prediction from "
     "the second of them, on purpose, and so weakens it: the engine's own LONG or SHORT may be "
     "shown before it has been tested, if its test status is shown with it. It adds a meaning "
     "for LONG and SHORT, that price reaches T1 before the stop; a duty to show the test status "
     "wherever an action or a side is presented to a person; a limit, that a result does not "
     "carry over to an engine that can decide differently; and an exemption for records stored "
     "solely as data. The Goal B specification it relies on is the entry “Goal B — the "
     "backtesting phase, specified before it starts (15 September 2026)” in "
     "docs/PHASE7_DECISIONS.md, with the rulings that entry names, as they stand at commit "
     "8068bc8 of the project's repository. There, a trade is entered at the open of the candle "
     "after the decision candle. T1 reached before the stop is a win and the stop first is a "
     "loss; a candle that touches both counts as the stop, and a trade a signal closes before "
     "either is counted as neither. A SHORT is not traded, and is scored for whether it was "
     "right. The share of trades that reach T1 before the stop is "
     "reported beside the comparative verdict, which is POSITIVE, NEUTRAL, NEGATIVE or "
     "INCONCLUSIVE. A later change to that entry does not change this rule. The rule's “why” no "
     "longer names the BTC-Adjusted AERO Prediction, a feature removed on October 9, 2026."],
    ["v1.1, repair 1", "December 24, 2026", "Repaired — the contradiction in the DEFECT row",
     "Next Steps defines the Minimum Viable Audit gate as Items 2, 3, 6 and 18, and its “audit "
     "independence safeguards” listed Items 2, 3 and 6. The DEFECT row above recorded that and "
     "left it; the AUDITED row said that the correction needs its own proposal and its own row. "
     "This is that row. The safeguard now names Item 18 too. It weakens nothing: Item 18's "
     "second check, already required by the stricter reading, is now written where the other "
     "three are."],
    ["v1.1, the other repairs", "December 24, 2026",
     "Repaired — passages that spoke of August 2026 as the present",
     "No obligation is weakened. The document no longer says that it is not ratified, that its "
     "scope is frozen, or that no heavier process than a short note is required; the freeze "
     "lifted on August 27, 2026, and Amendment control asks for more. No auditor-independence "
     "obligation is weakened. The named operational plan is removed. The amendment expressly "
     "requires Viktor's selection for each audit and recording the choice and reasons in "
     "DECISIONS. The two questions about features that were flagged before the first audit are "
     "marked as retired, which resolves no finding. Two texts are broadened. The artifact-demand "
     "safeguard expressly covers every finding author, and the source-package requirement covers "
     "every engine module rather than a fixed count. The release gate's rules stand word for "
     "word, and the text under the first now says where the unresolved Critical findings are "
     "recorded. A statement that the engine focuses on one asset is removed from the Tier 4 "
     "preference “Generalization over historical fit”; what that preference asks for is "
     "unchanged. Contents names Amendment control and the release gate. The gap in Item 20 is "
     "still open, and still waits for its own amendment."],
]
tv = Table(wrap_table(version_rows), colWidths=[0.9 * inch, 1.2 * inch, 1.5 * inch, 2.9 * inch])
tv.setStyle(row_style)
tv.repeatRows = 1
story.append(KeepTogether([version_history_title, tv]))
story.append(Spacer(1, 10))
story.append(P("How a future amendment would actually happen", "H2"))
story.append(P(
    "The scope freeze" + note("scope_frozen") + " lifted on August 27, 2026. A proposed change "
    "is written up the same lightweight way this revision was: a short note stating what "
    "changes, why, and what it deliberately leaves untouched, reviewed the same way this "
    "document is reviewed (Claude proposes, Viktor decides), then given its own dated row in "
    "this table. Amendment control, below, adds three requirements to that.", "Body"
))
story.append(Spacer(1, 6))
story.append(P(
    "<i>This is a revised blueprint, not a final ruling. Rules, wording, and item placement can "
    "change, but only through Amendment control, below. The only thing never up for revision is "
    "that future changes get versioned, not silently made.</i>", "Callout"
))

story.append(Spacer(1, 10))
story.append(P("Amendment control — added after the freeze lifted", "H2"))
story.append(P("Adopted August 27, 2026. Supplements the paragraph above; does not replace it.", "MetaLine"))
story.append(Spacer(1, 4))
story.append(P(
    "The lightweight process described above was written while the scope was frozen, when the "
    "freeze itself was doing the protective work. It lifted on August 27, 2026, and a hostile "
    "external review of this document immediately identified what was left behind: “a short "
    "note” reviewed as “Claude proposes, Viktor decides” places no obstacle in front of an "
    "amendment that quietly weakens a Tier 1 invariant. The failure modes it named are "
    "specific and none of them are far-fetched — rewording Item 2 from <i>must never "
    "influence</i> to <i>should generally not</i>; amending Item 18 to permit execution "
    "credentials for testing; moving Item 19 into explanatory text; resolving a Critical "
    "finding by narrowing the definition of “engine” or “access”; or presenting any of these "
    "as a clarification rather than a change. That last shape is the one Engineering Notes "
    "Entry #21 already identified as the argument the freeze existed to refuse. The document "
    "recognised the danger and then did not defend its own amendment process against it.", "Body"
))
story.append(Spacer(1, 4))
story.append(P("Three requirements therefore attach to amendments from this date:", "Body"))
story.append(Spacer(1, 4))

amend_rules = [
    ("Tier 1 and Tier 2 amendments require review by a party that is not Claude.",
     "Claude co-drafted this register and wrote most of the engine it governs. An amendment "
     "process in which Claude both proposes the change and supplies the only technical "
     "judgment on it is the same conflict of interest this document already names in its "
     "audit-independence safeguards, applied to the rules instead of to the code. The reviewer "
     "need not be elaborate — an uninvolved model, given the current text and the proposed "
     "change, asked whether the change weakens anything. Tier 3 and Tier 4 amendments do not "
     "require this."),
    ("Every amendment must state, explicitly, what obligation it weakens, broadens, removes, "
     "or newly excepts.",
     "Not what it improves. A change note that says only what a revision achieves is the "
     "mechanism by which substance travels disguised as wording. If the honest answer is "
     "“nothing is weakened,” the note says that, and a reviewer can disagree with it. If the "
     "answer is that something is weakened, the amendment may still be right — but it is "
     "carried on the record rather than under it."),
    ("There is no “wording only” category that bypasses the two requirements above.",
     "Wording is where meaning lives. The distinction between a clarification and a semantic "
     "change is exactly the judgment an interested party should not be making alone, and it is "
     "precisely the discretion the freeze was written to remove. A change that genuinely alters "
     "nothing loses very little by being reviewed; a change that alters something is the reason "
     "the rule exists."),
]
for title, body in amend_rules:
    story.append(KeepTogether([P(f"<b>{title}</b>", "H2"), P(body, "Body")]))

story.append(Spacer(1, 4))
story.append(P(
    "This addition changes no rule in the register, which stands at 21 / 7 / 10 / 6. It "
    "constrains how the register may be changed in future. It was itself made without the "
    "external review it requires, because it touches no Tier 1 or Tier 2 item — and because a "
    "rule restricting Claude's own latitude is the one amendment where Claude proposing it "
    "raises no conflict.", "Callout"
))

story.append(Spacer(1, 12))
story.append(P("The release gate — added after the freeze lifted", "H2"))
story.append(P("Adopted August 27, 2026. Closes a hole in the freeze-lifting definition.", "MetaLine"))
story.append(Spacer(1, 4))
story.append(P(
    "Revision 3 gave “the audit has run” a mechanical definition, at Reviewer 4's insistence: "
    "the freeze lifts once every Tier 1 item has a recorded finding. That definition is sound "
    "and stays. What it does not do — and nobody noticed until an external review said so — is "
    "attach any consequence to what those findings say. The audit completed on August 27 " + outcome(
    "with ten Tier 1 items Non-compliant, three findings rated Critical, one Unknown, and four "
    "adjudications open") + ", and by the document's own wording the freeze lifted anyway. Nothing "
    "anywhere said the engine should not be relied on in the meantime.", "Body"
))
story.append(Spacer(1, 4))
story.append(P(
    "That was never the intent, and the gap is closed here rather than argued about:", "Body"))
story.append(Spacer(1, 4))

gate_rules = [
    ("No output of this engine may be relied on for a real trading decision while any Tier 1 "
     "finding rated Critical stands unresolved.",
     "Unresolved means no fix has landed and been re-audited. " + outcome(
     "On August 27, 2026 that was "
     "Item 3 (Data Integrity), Item 11 (No Circular Reasoning) and Item 13 (Fail Safely) — the "
     "engine could then present fabricated indicator values as measurements, count one "
     "signal four times as though it were four, and do both without saying so on the panel.") +
     " Which Tier 1 findings rated Critical remain unresolved is recorded in "
     "docs/PHASE7_DECISIONS.md. While any such finding remains unresolved, running the engine "
     "to look at is fine. Relying on its output for a real trading decision is not."),
    ("Backtesting architecture is not built until Items 2, 3, 6 and 18 are all Compliant.",
     "The Minimum Viable Audit gate exists because those four are the ones that make every "
     "other finding meaningful. " + outcome(
     "Two of them were Non-compliant on August 27, 2026. A backtester built on "
     "an engine that cannot detect a missing candle and cannot reconstruct why it decided "
     "anything will produce results that look like evidence and are not.")),
    ("Lifting the freeze permits proposing amendments. It is not a statement that the engine "
     "is sound.",
     "These are separate questions and the document previously let them run together. The "
     "audit establishes that the rules were applied, not that the system passed " + outcome(
     "— half the "
     "register came back Non-compliant, which is the register working") + "."),
]
for title, body in gate_rules:
    story.append(KeepTogether([P(f"<b>{title}</b>", "H2"), P(body, "Body")]))

story.append(Spacer(1, 4))
story.append(P(
    "One further gap the same review identified is recorded but deliberately not fixed here. "
    "Item 20 enumerates the channels through which a credential must never be exposed — "
    "hardcoding, version control, logs, error messages, screenshots — and does not name "
    "process-environment capture by a crash reporter or telemetry agent, which would exfiltrate "
    "an environment variable through a channel the rule does not cover. Closing that requires "
    "amending a Tier 1 invariant, and the rule immediately above now requires such an amendment "
    "to be reviewed by a party that is not Claude. Claude found it, Claude will not quietly "
    "patch it, and it waits for that review. The gap is real and currently costs nothing, "
    "because the engine holds no credentials at all.", "Callout"
))

# ---------- GLOSSARY ----------
story.extend(section_header("Glossary &amp; Explanatory Notes",
    "Plain-language explanations for the technical terms used throughout this document, added "
    "for a reader without a formal engineering background. Numbers below match the small "
    "superscript markers in the body text — the language of the document itself wasn't "
    "simplified; this is the supporting reference for it."
))
for key in GLOSSARY_ORDER:
    story.append(glossary_entry(key))

# ============================================================
# BUILD
# ============================================================

FULL_HEADER = """PHASE-7 ENGINEERING CONSTITUTION — RATIFIED v1.1
FULL TEXT — all {pages} pages, as extracted text

The whole of docs/Phase7_Engineering_Constitution_v1.1_RATIFIED.pdf, for reading and
searching. The PDF is the document; this is its text, written with it by
docs/build/build_constitution_v1_1.py with

    pdftotext -layout <the PDF> <this file>

and this header put above it. Nothing below the line is edited.

    Source PDF SHA-256 : {sha}
    Source PDF pages   : {pages}

THIS IS NOT THE AUDIT COPY, AND IT NEVER GOES TO AN AUDITOR. {outcomes} passages of it say how
the audit of 27 August 2026 came out. The auditor's copy is
docs/audit_package/Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.txt, which holds everything
else. A question about what the Constitution says is answered here, not there. Version 1.0 is
docs/Phase7_Constitution_v1.0_full_text.txt.
"""

AUDIT_HEADER = """PHASE-7 ENGINEERING CONSTITUTION — RATIFIED v1.1
AUDIT COPY — the whole document as text, less {outcomes} passages, each marked where it stood

WHAT THIS FILE IS

A mechanical text extraction, supplied instead of a PDF because not every model
provider can read a PDF attachment. Made by docs/build/build_constitution_v1_1.py with

    pdftotext -layout <the PDF> <this file>

from Phase7_Constitution_v1.1_RATIFIED_AUDITCOPY.pdf, which the same script builds
beside the ratified PDF from the same text.

    Source PDF SHA-256   : {sha}
    Pages of this copy   : {pages}
    Pages of the document: {full_pages} (the ratified PDF, SHA-256
                           {full_sha})

WHAT IT HOLDS AND WHAT IT DOES NOT

It holds every part of the document: the accounts of its revisions, the four tiers and
their 44 rules, Next Steps, the amendment candidates, the whole Version History,
Amendment control, the release gate and the glossary. Page numbers can differ from the
ratified PDF's by the length of what is left out.

{outcomes} passages are left out, one in the Version History's AUDITED row and {in_gate} under
"The release gate". Each said how an earlier audit of the engine came out: which rules
failed, how many, or how badly. Where each stood there is a note in square brackets,
"Passage N of {outcomes} left out of this copy". Nothing else was removed, reworded or
moved. The rules, and everything that says how an audit or an amendment is made, are
whole.

WHAT TO DO IF THIS LOOKS WRONG

Layout extraction preserves the two-column tables readably but is not pixel-perfect:
footnote markers land against the word they annotate (for example "Determinism6" or
"Fail Safely14"), and column spacing is approximate. Those are artefacts of extraction,
not of the standard.

The Version History names models that reviewed this document or audited the engine, and
says that an audit ran on August 27, 2026. That is not an outcome. If you find one -- a
count of Compliant or Non-compliant items, a rule named as failed, a list of Critical
findings -- stop and say so, per Section 2 of your instructions.
"""

BEGIN_TEXT = ("\n" + "=" * 80 + "\nBEGIN EXTRACTED TEXT\n" + "=" * 80 + "\n\n")


def _sha(path):
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def _text_of(pdf):
    """pdftotext -layout's text, and the number of pages, one form feed to a page."""
    text = subprocess.run(["pdftotext", "-layout", pdf, "-"], check=True,
                          capture_output=True).stdout.decode("utf-8")
    return text, text.count("\f")


def _write_text(path, header, body):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(header + BEGIN_TEXT + body)
    print(f"Wrote {path}")


if len(_withheld) != OUTCOMES:
    sys.exit(f"{len(_withheld)} passages are marked with outcome(), and the notes in the "
             f"auditor's copy would say {OUTCOMES}. Nothing was written.")

pdf_path = AUDIT_COPY_PATH if AUDIT_COPY else OUTPUT_PATH
doc = SimpleDocTemplate(
    pdf_path, pagesize=LETTER,
    topMargin=0.85 * inch, bottomMargin=0.9 * inch,
    leftMargin=0.75 * inch, rightMargin=0.75 * inch,
    title=TITLE + (" — audit copy" if AUDIT_COPY else ""),
    author="Claude (Cowork), with Viktor", invariant=1,
)
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print(f"Wrote {pdf_path}")

if not AUDIT_COPY:
    # The auditor's copy is this script again, in a process of its own: the story
    # is module-level, as in build_constitution_rev1.py, and a build uses it up.
    subprocess.run([sys.executable, __file__, "--as-audit-copy"], check=True)
    full, full_pages = _text_of(OUTPUT_PATH)
    copy, copy_pages = _text_of(AUDIT_COPY_PATH)
    _write_text(FULL_TEXT_PATH, FULL_HEADER.format(
        pages=full_pages, sha=_sha(OUTPUT_PATH), outcomes=OUTCOMES), full)
    _write_text(AUDIT_TEXT_PATH, AUDIT_HEADER.format(
        pages=copy_pages, sha=_sha(AUDIT_COPY_PATH), full_pages=full_pages,
        full_sha=_sha(OUTPUT_PATH), outcomes=OUTCOMES, in_gate=OUTCOMES - 1), copy)
