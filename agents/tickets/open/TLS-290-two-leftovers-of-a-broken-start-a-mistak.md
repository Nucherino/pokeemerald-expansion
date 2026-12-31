---
id: TLS-290
team: tools
owner_team: engineering
title: Two leftovers of a broken start: a mistaken start's session logs after a restore, and a half-written table
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, from QA of TLS-285, TLS-283, TLS-240 and TLS-226
evidence: agents/players/backup.py (restore copies the saved session logs over the run's folder of sessions and leaves higher-numbered ones of the mistaken start; save then stores them with the restored game); agents/players/playthrough.py (report writes agents/results/.playthrough_runs.csv.PID first); QA of TLS-240 and TLS-226 (their Logs, Dec 31)
depends_on: -
paths: agents/players/backup.py, .gitignore, tests/tools_check.py
assignee: -
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
A game started anew by mistake and then restored keeps the mistaken start's session logs where their numbers are higher than the restored
game's. The next save stores them with the restored game, so its record of sessions holds some that are not its own. And a launcher that is
killed while it writes the table of games leaves a file beside it that git does not ignore, so it can be committed by mistake.

## Expected outcome
A restored game's folder of sessions holds that game's sessions only. A half-written table never gets into a commit.

## Proposed change
restore moves the run's own session logs aside, into a folder beside it that says so, before it copies the saved ones; nothing is deleted.
One line more in .gitignore for the table's temporary name.

## Accepted when
- A test: a mistaken start with three sessions, a restore of a game with one, then a save: the saved game holds one session, and the three lie in the folder set aside.
- `git check-ignore` names the table's temporary file.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-f.md.
