---
id: TLS-036
team: tools
title: heal names the last Center it tried, not the one it chose, when the way fails
status: open
needs_owner: no
size: small
seen: 21
found_by: coder of TLS-028
evidence: agents/mcp/play/services.py heal's fallback; ice-average-1 bug-15
tokens: 0
---

## What


## Proposed change


## Log
- tools lead, all54: in 20 runs a heal or go from MagmaHideout_4F (Maxie still there) tried every Center in turn, each looping (stops.log), passed 120 s, then named PetalburgCity_PokemonCenter_1F (bug-average-1 talk lines 1112-1117). Trying one Center and naming Maxie would fix both.
