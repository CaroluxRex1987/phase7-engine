"""
The OpenRouter key, asked for by the script that needs it, and not shown.

Every send script under docs/build takes the key from here. Until 24 December 2026
each read it from the shell's environment, so a send began with two commands of its
own, one to read the key into the shell and one to export it. On that day those two
went wrong (PHASE7_DECISIONS.md, "Decision, 24 December 2026 -- v1.1 is built ...").
Now there is nothing to prepare: the script asks when everything that can be checked
without paying has been checked, the key is pasted, and nothing appears on the screen.

What it does with the key: returns it to the script, which puts it in the request's
header. It is not printed, not written to a file, not put in the environment, and no
message here repeats any of it. A key left in the shell's environment is not read.
"""

import getpass
import re
import warnings

PROMPT = "OpenRouter key (paste it and press Enter; nothing is shown): "
TRIES = 3
# OpenRouter's keys start this way. What follows is not checked beyond being one
# unbroken run of plain characters: a wrong key is refused by OpenRouter, free.
KEY = re.compile(r"sk-or-[A-Za-z0-9_-]{16,}")
# What some terminals put around a paste.
PASTE_MARKS = ("\x1b[200~", "\x1b[201~")


def ask_key(read=None) -> str:
    """The key. SystemExit, with nothing sent, when none is given, when what was
    given is not shaped like one three times over, or when the terminal cannot hide
    what is typed."""
    read = read or getpass.getpass
    for left in range(TRIES - 1, -1, -1):
        try:
            with warnings.catch_warnings():
                # getpass falls back to showing the text, with a warning. Not here.
                warnings.simplefilter("error", getpass.GetPassWarning)
                given = read(PROMPT)
        except getpass.GetPassWarning:
            raise SystemExit("This terminal cannot hide what is typed, so the key was not "
                             "asked for. Run the command in an ordinary terminal window. "
                             "Nothing was sent.") from None
        except (EOFError, KeyboardInterrupt):
            raise SystemExit("\nNo key was given. Nothing was sent.") from None
        for mark in PASTE_MARKS:
            given = given.replace(mark, "")
        given = given.strip()
        if KEY.fullmatch(given):
            return given
        print(f"That is not an OpenRouter key: {len(given)} characters came in, and a key is "
              "one unbroken line that starts with sk-or-."
              + (" Try again." if left else ""))
    raise SystemExit("No key was given. Nothing was sent.")
