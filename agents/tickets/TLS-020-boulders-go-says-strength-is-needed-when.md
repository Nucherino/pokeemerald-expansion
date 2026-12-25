---
id: TLS-020
team: tools
title: Boulders: go says Strength is needed when the player has it
status: building
needs_owner: no
size: small
seen: 6
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/walking.py:351; travel.py:405-437; notes of poison, bug, ice, fairy (Victory Road B1F), normal (Seafloor Cavern)
tokens: 0
---

## What
Victory Road confused six games. `go` and `walk_to` cannot push boulders: `go` takes them off the map and writes that in the journal (by design), but where it does not, the answer is 'PUSHABLE BOULDER ... It needs Strength (4th Badge)' to a player with 8 Badges. Several players then reported the game's Strength as broken. The game's own script allows the push with the Badge alone.

## Proposed change
When the Badge is there, say what is true: 'a boulder is in the way; face it, press A to use Strength, then walk into it'. Say in the reply, not only in the journal, when boulders were taken off.

## Log

- Night 1 bugs round: message and script read; the B1F corridors not replayed.
