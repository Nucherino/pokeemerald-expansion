---
id: TLS-058
team: tools
owner_team: engineering
title: `go` does not know the TOTEM DEN, which the game's own text names (TLS-046 left over)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 5
found_by: tools lead
evidence: "Nothing is called TOTEM DEN" 6 replies in 5 r2x54 games; bug-average-2 and dragon-average-1 after a rematch (the Leader says to take the Bottle Cap to your mentor there); two reports say no such place exists
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 28752
---

## What
Leaders' rematch text and the quest log send the player to the mentor at the TOTEM DEN on Route 118. `go` does not take the name, so players decide the place does not exist.

## Proposed change
`go(to="TOTEM DEN")` goes to the den's map on Route 118. Test: check_tools, the name is found.

## Log
- tools lead, r2x54: counted over the 48 games' session replies (both rounds); code read, nothing run in the game.
- coder: `go(to="TOTEM DEN")` walks to the cave's mouth on Route 118 (9, 7) and says what is there; tried in a lab copy, `interact` started the totem battle. A line in check_tools.
- coder: checks on t/TLS-053: check_play.py, check_server.py, check_harness.py, docs_check.py all passed.
