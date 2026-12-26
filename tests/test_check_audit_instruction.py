"""
docs/build/check_audit_instruction.py -- an instruction's citations are read
against the files they cite, and a citation that has drifted is reported.

Written 21 December 2026 with the script, from DECISIONS, "Ruling, 20 December
2026 -- entry 23, C5 ...", (b). The engine file and the headings below are
written out here, so each failing case is one change to the passing one, and
nothing depends on what any real instruction cites today.

No fixtures: run_tests.py calls every test with no arguments.
"""

import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL_PATH = os.path.join(os.path.dirname(HERE), "docs", "build", "check_audit_instruction.py")
D, E = "—", "…"


def _tool():
    spec = importlib.util.spec_from_file_location("phase7_check_audit_instruction", TOOL_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FILES = {"core/thing.py": "import os\n\nLIMIT = 20\n    WIDTH   = 3.0\n"}


def _read(rel):
    if rel not in FILES:
        raise FileNotFoundError(rel)
    return FILES[rel]


def test_a_citation_passes_on_its_line_and_fails_off_it():
    tool = _tool()
    # Both forms an instruction uses, a range, and a quotation broken over lines.
    good = ("`core/thing.py:3` (`LIMIT = 20`), (`core/thing.py:1`, `import os`) and "
            "`core/thing.py:4–9`\n(`WIDTH =\n3.0`)")
    assert tool.citation_problems(good, _read) == (3, [])
    for bad, said in (
            (good.replace("py:3`", "py:2`"), "core/thing.py:2"),
            (good.replace("LIMIT = 20", "LIMIT = 21"), "LIMIT = 21"),
            (good.replace("py:3`", "py:99`"), "core/thing.py:99"),
            (good.replace("core/thing.py:3", "core/gone.py:3"), "no such file")):
        _, problems = tool.citation_problems(bad, _read)
        assert len(problems) == 1 and said in problems[0], problems


def test_a_citation_with_no_quotation_is_reported():
    count, problems = _tool().citation_problems("See `core/thing.py:3` for it.", _read)
    assert count == 0
    assert problems == ["core/thing.py:3: no quotation follows it"]


def test_a_title_is_a_whole_heading_or_says_it_is_cut():
    tool = _tool()
    decisions = f"# Decisions\n\n## Ruling, 1 May 2026 {D} the stop stays\n\nText.\n"
    whole = f'"Ruling, 1 May 2026 {D} the\nstop stays"'
    assert tool.title_problems(whole, decisions) == (1, [])
    assert tool.title_problems(f'"Ruling, 1 May 2026 {D} the {E}"', decisions) == (1, [])
    for bad in (f'"Ruling, 1 May 2026 {D} the"', f'"Ruling, 2 May 2026 {D} the {E}"'):
        count, problems = tool.title_problems(bad, decisions)
        assert count == 1 and len(problems) == 1, bad


def test_a_name_broken_over_two_comment_lines_is_counted_and_a_folder_is_not():
    tool = _tool()
    bundle = tool.prose("x = 1  # per Ada\n    # Bee's report\nSKIP = 'Cyd outputs'\n")
    assert tool.count(bundle, "Ada Bee") == 1
    assert tool.count(bundle, "Cyd") == 0


def test_the_list_of_changed_files_is_held_to_git_by_name_and_by_number():
    tool = _tool()
    status = ("A\tcore/new.py\nM\tcore/thing.py\nM\trequirements.txt\nD\ttests/test_old.py\n"
              "A\ttests/sub/test_new.py\nM\trun_tests.py\n"
              # In neither bundle: a withheld test, a document's script, data, a document.
              "M\ttests/test_send_audit_round.py\nA\tdocs/build/tool.py\n"
              "A\ttests/fixtures/x.csv\nM\tREADME.md\n")
    groups = tool.changed_files(status, tool._builder())
    assert groups == {("Source", "new"): {"core/new.py"}, ("Source", "deleted"): set(),
                      ("Source", "changed"): {"core/thing.py", "requirements.txt"},
                      ("Tests", "new"): {"sub/test_new.py"},
                      ("Tests", "deleted"): {"test_old.py"},
                      ("Tests", "changed"): {"run_tests.py"}}
    good = (f"{tool.LIST}\n\n**Source, 1 new:** `core/new.py`. **2 changed:**\n"
            "`core/thing.py`, `requirements.txt`.\n\n**Tests, 1 new,** under `tests/`:\n"
            "`sub/test_new.py`.\n\n**1 deleted,** under `tests/`:\n`test_old.py`.\n\n"
            "**1 changed,** under `tests/` except `run_tests.py`:\n`run_tests.py`.\n\n"
            f"{tool.LIST_END} `tests/fixtures/`.\n")
    assert tool.list_problems(good, groups) == []
    for bad, said in (
            (good.replace(", `requirements.txt`", ""),
             "Source, changed: requirements.txt is not in the list"),
            (good.replace("`test_old.py`", "`test_old.py`, `test_older.py`"),
             "Tests, deleted: test_older.py is in the list and is not deleted"),
            (good.replace("2 changed", "3 changed"),
             "Source, changed: the list says 3, and there are 2")):
        assert tool.list_problems(bad, groups) == [said]
