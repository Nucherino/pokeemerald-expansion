---
id: TLS-296
team: tools
owner_team: engineering
title: Talking to a person who walks about says what to do when they were not walked to
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: two small tool faults met while the first idea round and the trial were read
evidence: agents/results/trial-dec31/steel/reports.md (the review of the Steel game: `interact` "kept nudging me around the room without starting his talk until I used go"); agents/mcp/play/talking.py, `interact` (it follows a person who walks a beat only when `go` went to that person before; otherwise it gives up after six tries and says nothing of it)
depends_on: -
paths: agents/mcp/play/talking.py, tests/play/check_play.py
assignee: -
reviewer: -
tests: uv run tests/play/check_play.py --only talking
tokens: 0
---

## What
Mr. Briney walks up and down in his house. `interact` catches up with him only when the player went to him with `go` before. A player who
walked there another way presses into the air, reads no reason, and tries again. It cost a real player some of its turns on Dec 31, and an
older run 80 tries (the comment in the script).

## Expected outcome
The reply says why nothing was said and names the call that works.

## Proposed change
When `interact` gives up and a person who walks about is within six squares, its reply ends with one line: who is near, and
`go(to="...")` with that person's name as `look` shows it.

## Accepted when
- In Mr. Briney's house, `interact` without a `go` before it either starts his talk or names `go(to="...")` for him.
- A sign, a wall and an empty square get the same reply as today.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-i.md.
