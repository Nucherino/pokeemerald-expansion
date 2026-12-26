---
id: TLS-047
team: tools
title: The hint's tile "25,8" is taken on whatever map you are in
status: open
needs_owner: no
size: small
seen: 10
found_by: tools lead
evidence: "No way to (25, 8)" 11 times in 10 runs, 9 runs from FortreeCity_DecorationShop (stops.log); agents/mcp/play/story.py STORY_STEPS_5, flag 0x3C9
tokens: 0
---

## What
The hint says: go back to Fortree City, go(to="25,8"). A tile is read on the current map, so a player who is inside a building gets "No way".

## Proposed change
Word it go(to="FortreeCity") first, "and once there" go(to="25,8"), or let `go` take "FortreeCity 25,8". Look at the other tile hints in story.py the same way.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
