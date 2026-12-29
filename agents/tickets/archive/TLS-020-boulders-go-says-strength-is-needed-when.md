---
id: TLS-020
team: tools
owner_team: engineering
title: Boulders: go says Strength is needed when the player has it
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 6
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/walking.py:351; travel.py:405-437; notes of poison, bug, ice, fairy (Victory Road B1F), normal (Seafloor Cavern)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 110238
---

## What
Victory Road confused six games. `go` and `walk_to` cannot push boulders: `go` takes them off the map and writes that in the journal (by design), but where it does not, the answer is 'PUSHABLE BOULDER ... It needs Strength (4th Badge)' to a player with 8 Badges. Several players then reported the game's Strength as broken. The game's own script allows the push with the Badge alone.

## Proposed change
When the Badge is there, say what is true: 'a boulder is in the way; face it, press A to use Strength, then walk into it'. Say in the reply, not only in the journal, when boulders were taken off.

## Log

- Night 1 bugs round: message and script read; the B1F corridors not replayed.
- Cause: `go` took boulders off only if the way it then found led elsewhere (a place on the same map reads as `()`, which
  counted as no way), and only once per set of boulders a trip, though they are back when the map is entered again.
  Both fixed. `go` and `walk_to` now push a boulder for real where one push opens the way; where not, `walk_to` says it
  is a puzzle and names the squares, and `go` takes the map's boulders off (as before) and says so in its reply.
  "It needs Strength" is said only without the Badge.
- Tested on Victory Road B1F (saves/victory-road.sav). The Seafloor Cavern was not replayed, and no go through it has
  been checked with the change.
