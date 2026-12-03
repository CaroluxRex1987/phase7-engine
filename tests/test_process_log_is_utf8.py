"""
main.py opens the process log in UTF-8, whatever the machine's locale.

2 December 2026. Given no encoding, logging.FileHandler writes the locale's.
On Viktor's machine that is cp1252 (inferred from the failure that found this,
not read by name), where an em dash is the one byte 0x97, which the process
log's readers -- docs/build/count_forward_measurement.py and
tests/test_main_takes_pairs.py -- read as UTF-8 and so as U+FFFD; and a
character cp1252 has no byte for makes the handler raise, so that its line
never reaches the file. Found when test_main_takes_pairs.py's failed-pair test
failed on his machine at entry 24's apply, its error holding an em dash.

READ FROM THE PARSE TREE, NOT BY RUNNING main.py. In the Linux sandbox the
locale is UTF-8, so a handler given no encoding writes UTF-8 there and a test
of the bytes it writes passes against the defect; on his machine it fails.
The keyword reads the same on both. test_main_takes_pairs.py's failed-pair
test is the run, and it fails against the defect only where the locale is not
UTF-8.

The encoding must be given by keyword, as a string naming UTF-8. Given
positionally, or as a name, this test fails though the handler would write
UTF-8: it fails rather than passes on what it cannot read.
"""

import ast
import codecs
import os

from conftest import REPO_ROOT

MAIN = os.path.join(REPO_ROOT, "main.py")


def _file_handler_calls(tree):
    """Every call of FileHandler, as logging.FileHandler(...) or FileHandler(...)."""
    calls = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if ((isinstance(func, ast.Attribute) and func.attr == "FileHandler")
                or (isinstance(func, ast.Name) and func.id == "FileHandler")):
            calls.append(node)
    return calls


def test_main_opens_its_process_log_in_utf8():
    with open(MAIN, encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=MAIN)
    calls = _file_handler_calls(tree)
    assert len(calls) == 1, (
        f"main.py calls FileHandler {len(calls)} times; this test reads one, "
        f"the process log's")
    call = calls[0]
    encoding = [k.value for k in call.keywords if k.arg == "encoding"]
    assert encoding, (
        f"main.py's FileHandler (line {call.lineno}) is given no encoding "
        f"keyword: it writes the machine's locale encoding, cp1252 on Windows")
    value = encoding[0]
    assert isinstance(value, ast.Constant) and isinstance(value.value, str), (
        f"main.py's FileHandler (line {call.lineno}) is given an encoding this "
        f"test cannot read: {ast.dump(value)}")
    try:
        name = codecs.lookup(value.value).name
    except LookupError:
        name = None
    assert name == "utf-8", (
        f"main.py's FileHandler (line {call.lineno}) writes {value.value!r}, "
        f"not UTF-8, which every reader of the process log reads it as")
