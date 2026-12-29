---
id: TLS-036
team: tools
owner_team: engineering
title: heal names the last Center it tried, not the one it chose, when the way fails
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 21
found_by: coder of TLS-028
evidence: agents/mcp/play/services.py heal's fallback; ice-average-1 bug-15
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What


## Proposed change


## Log
- tools lead, all54: in 20 runs a heal or go from MagmaHideout_4F (Maxie still there) tried every Center in turn, each looping (stops.log), passed 120 s, then named PetalburgCity_PokemonCenter_1F (bug-average-1 talk lines 1112-1117). Trying one Center and naming Maxie would fix both.
- Cause: each fallback Center's reply replaced the chosen one's.
- Fix: `heal` gives the chosen Center's reason, and stops trying once a second Center names the same blocker (two tries, not all of them). Step in check_play.py `check_tools`, with `go` replaced by one that is always blocked; not run from MagmaHideout_4F itself.
