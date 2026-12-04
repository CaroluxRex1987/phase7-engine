"""
No file code_hash reads holds a format spec that ends in a nested field.

4 December 2026 (docs/PHASE7_DECISIONS.md, "Correction, 4 December 2026 --
code_hash is the same only under one Python patch release ..."). code_hash is
a digest of each file's ast.dump (core/code_fingerprint.py), and ast.dump is
not the same across CPython 3.12 patch releases for one shape: a format spec
whose last part is a nested replacement field, as in f"{name:<{width}}".
Python 3.12.3, the sandbox's, parses it with an empty Constant('') after the
field; 3.12.10, Viktor's, without (CPython issue gh-110309). So a file holding
the shape has one digest in the sandbox and another on his machine, and every
code_hash the sandbox predicts for the tree is wrong on his. That is what
happened at 9ae39a1: utils/decision_log_backup.py held the shape four times,
the sandbox predicted 36d84f7f... and his runs recorded 362082f2....

A spec that ends in literal text -- f"{x:>{w}.2f}", f"{name:<{width}s}" --
parses the same on both, and so does a spec with no nested field. For a str,
str.ljust(width) writes what f"{name:<{width}}" writes.

READ FROM THE PARSE TREE, THE SAME ON BOTH. Under 3.12.3 the empty constant is
there and under 3.12.10 it is not, so this test drops empty constants before it
looks at the last part: it answers the same under either interpreter, and fails
on the shape in the sandbox and on Viktor's machine alike.

WHAT IT DOES NOT COVER. This is one difference between two patch releases, the
one found. A guard written from a list of examples inherits the gaps in that
list (rule 16): another difference would show the same way, as a recorded
code_hash that is not the predicted one while every file is the one delivered,
and is found the way this one was, by the per-file digests a run's archive
holds (meta.code.files) against the sandbox's, file by file.
"""

import ast
import os

from conftest import REPO_ROOT
from core.code_fingerprint import iter_source_files


def _ends_in_a_field(spec):
    """True when the spec's last part, empty constants aside, is a nested field."""
    parts = [v for v in spec.values
             if not (isinstance(v, ast.Constant) and v.value == "")]
    return bool(parts) and isinstance(parts[-1], ast.FormattedValue)


def _format_specs(source):
    """Every format spec in `source`, as (line, whether it ends in a nested field)."""
    return [(node.lineno, _ends_in_a_field(node.format_spec))
            for node in ast.walk(ast.parse(source))
            if isinstance(node, ast.FormattedValue) and node.format_spec is not None]


def _specs_ending_in_a_field(source):
    """The line of every format spec in `source` whose last part is a nested field."""
    return sorted(line for line, ends in _format_specs(source) if ends)


def test_no_hashed_file_holds_a_format_spec_ending_in_a_nested_field():
    files = iter_source_files(REPO_ROOT)
    assert "core/code_fingerprint.py" in files, (
        "the walk code_hash makes did not find core/code_fingerprint.py")
    read, found = 0, []
    for rel in files:
        with open(os.path.join(REPO_ROOT, rel), "rb") as fh:
            source = fh.read().decode("utf-8")
        specs = _format_specs(source)
        read += len(specs)
        found += [f"{rel}:{line}" for line, ends in specs if ends]
    # Not vacuous: the hashed files hold format specs (core/panel_render.py alone
    # holds more than twenty), so a walk that read none of them fails here
    # rather than passing on an empty list.
    assert read > 0, "no format spec was read in the files code_hash reads"
    assert found == [], (
        "a format spec that ends in a nested field parses differently under "
        "Python 3.12.3 and 3.12.10, so code_hash differs between the sandbox "
        "and Viktor's machine; write it another way (str.ljust, or literal "
        f"text after the field): {found}")


def test_the_check_finds_the_shape_and_nothing_else():
    ends_in_a_field = [
        'f"{a:<{w}}"',
        'f"{a:{w}}"',
        'f"{a:>{w}.{p}}"',
        'f"{a:{w}{p}}"',
    ]
    does_not = [
        'f"{a:<{w}s}"',
        'f"{a:>{w}.2f}"',
        'f"{a:{w}<}"',
        'f"{a:.2f}"',
        'f"{a}"',
        'f"{a!r}"',
        'f"{a:}"',
        '"{a:<{w}}".format(a=1, w=2)',
    ]
    for source in ends_in_a_field:
        assert _specs_ending_in_a_field(source) == [1], source
    for source in does_not:
        assert _specs_ending_in_a_field(source) == [], source
