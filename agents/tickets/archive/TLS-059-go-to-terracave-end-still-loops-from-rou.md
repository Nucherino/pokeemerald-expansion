---
id: TLS-059
team: tools
owner_team: engineering
title: `go(to="TerraCave_End")` still loops from Route 118 (TLS-044 did not hold)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 4
found_by: tools lead
evidence: 13 "round in a loop" replies for TerraCave in 4 r2x54 games, 11 after the tool batches arrived; bug-average-0-r2x54 session 19 (play time 8:13), from Route118 (9, 7); stops.log
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 28752
---

## What
From Route 118, `go` to the Terra Cave's end or entrance still says it is going round in a loop, the fault TLS-044 was to end. Seen less often (4 games, 30 before).

## Proposed change
Reproduce from the run's saved states with the storm it had, and see which mouth the planner takes (maps.py, the storm's open mouth). Test: add that case to check_routes.

## Log
- tools lead, r2x54: counted over the 48 games' session replies (both rounds); code read, nothing run in the game.
- coder: cause, Route 118's file has two storm mouths and the plan took whichever was nearer; the west one, (9, 6), is where the totem stands. Only the open storm's mouth is walked into now (land routes; underwater maps as before). Reproduced from bug-average-0 bug-10.sav with the storm written in (loop before, TerraCave_End after). A case in check_routes.
- coder: checks on t/TLS-053: check_play.py, check_server.py, check_harness.py, docs_check.py all passed.
