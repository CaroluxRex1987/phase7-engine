# Decision-log backups

This directory holds one committed copy of every live log the engine writes,
under the log's own name: `logs/phase7_decision_log_<pair>.jsonl`, its
decisions, and `logs/phase7_failed_runs_<pair>.jsonl`, its runs that ended in
an error. `.gitignore` excludes `logs/` from the repo entirely, so without this
directory the logs have no second copy anywhere.

Ruled by Viktor, 11 September 2026 (Rulings, "The live decision log"):
committed snapshots in preference to an ad-hoc manual step, with automation if
it is available. Placed at the repo root rather than under `Claude outputs/`,
so a backup location does not depend on that directory's own `.gitignore`
question. Reshaped by his ruling of 3 December 2026, by agreeing to Claude's
suggestion (docs/PHASE7_DECISIONS.md, "Ruling, 3 December 2026 — the backup
keeps one committed copy of each live log …"), after the command built on
12 September was found never to have been run. The failure logs are in it by
Claude's decision of the same day, his to reverse.

## How a copy is kept

- One copy per log. git keeps every committed version with its date, so each
  backup commit is a dated snapshot.
- A copy is replaced only when its live log extends it byte for byte. A live
  log that no longer begins with its committed copy — records changed or
  removed, as on 6 September — is refused, and so is a backed-up log whose
  live file is gone. The script then writes and stages nothing: consult first;
  `--force` goes on past the refusal.
- Copies are stored as bytes (`.gitattributes`: `decision_log_backups/*.jsonl
  -text`), so a copy is its log's own bytes on every platform: CRLF lines where
  Windows wrote them, LF since the move to Ubuntu on 22 December 2026.
- A last line still being written is left for the next backup.
- Runs on pinned data (`logs/pinned/`) are not backed up.

## Taking a backup

With nothing else staged, four commands. The script finds its own folder, so
the console's folder does not matter:

    /home/msi/phase7_venv/bin/python /home/msi/phase7_engine/utils/decision_log_backup.py
    git -C /home/msi/phase7_engine commit -F decision_log_backup_commit_message.txt
    rm /home/msi/phase7_engine/decision_log_backup_commit_message.txt
    git -C /home/msi/phase7_engine push

The script stages each copy by name, checks that git staged the bytes it
wrote, and writes the commit message with its `Verified-Tree:` line, so the
commit-msg hook lets the commit through. It prints the last three commands
itself, with the folder it is in. `--dry-run` shows what it would do and
changes nothing.

## When

`git push` asks. `docs/build/session_handover_check.py`, which the pre-push
hook runs, stops a push (its section 7) when a live log has held records its
committed copy lacks for more than seven days, does not begin with its copy,
or is gone. Seven is `MAX_UNBACKED_DAYS` in the script: Claude's number,
Viktor's to tune.

## What else is here

`phase7_decision_log_aerousdt_20260906.jsonl` — the one snapshot of the
earlier, dated design, taken ad hoc on 6 September before this directory
existed (it lived under `Claude outputs/` until it was committed). It holds
ten records the test suite wrote before `fc35a2f` stopped the suite from
writing into the live log at all, and record 11, the 10:51 AEROUSDT live run.
Untouched, kept at the `* text=auto` it was committed under, and left out of
the script's comparison. Read on 3 December 2026: the live AERO log still
begins with it byte for byte.

## Not done by this script

The suite-written records inside the live AERO log (see Rulings, 11
September: "keep the records ... tag them") are not touched here. Tagging
those ten records as suite output, in place, in a file git does not track, is
a separate, un-built piece of the same ruling and needs its own approach --
flagged, not done, in docs/PHASE7_DECISIONS.md, "Rulings, 11 September 2026".
