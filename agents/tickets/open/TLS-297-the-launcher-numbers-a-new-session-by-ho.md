---
id: TLS-297
team: tools
owner_team: engineering
title: The launcher numbers a new session by how many logs there are, not by the highest number
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: what the last tool reviews and the filming of every move's animation left behind
evidence: the reviewer of TLS-269 (Dec 31, its fourth note); agents/players/playthrough.py, `play_on()`: `number = len(list(folder.glob("session-*.json")))`, then `number += 1` for each session; agents/players/interview.py, `session_logs()` and `session_running()`: the newest log is the one with the highest number
depends_on: -
paths: agents/players/playthrough.py, tests/tools_check.py
assignee: -
reviewer: -
tests: python3 -m unittest tests.tools_check.Launcher tests.tools_check.Interviewer
tokens: 0
---

## What
Where a game's folder of session logs has a gap (a log that did not come with a restored game, or one removed by hand), the launcher counts
the files and gives the next session a number that is already taken or lower than the highest. The new session then writes over an old log, or
the interviewer takes an old log for the newest and asks about a session that has ended.

## Expected outcome
A new session's number is one above the highest there is; a gap stays a gap.

## Proposed change
`play_on()` starts from the highest number in the folder, with the function the interviewer already has for it (`log_number`), kept in one
place and used by both. The bound on the number of sessions goes on counting sessions, not numbers: look at `number < sessions`.

## Accepted when
- A test with the logs 1, 2 and 4 starts session 5; with no log, session 1; it fails with today's line.
- The bound on sessions stops after as many sessions as today for a folder without gaps.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-k.md.
