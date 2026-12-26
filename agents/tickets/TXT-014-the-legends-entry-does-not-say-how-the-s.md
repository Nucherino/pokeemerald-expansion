---
id: TXT-014
team: text
title: The LEGENDS entry does not say how the sealed ruins open
status: open
needs_owner: no
size: small
seen: 44
found_by: text lead
evidence: 44 of 48 games asked about the ruin doors or the Route 134 dive (4 of 48 in round 1); no r2x54 battles.csv has a Regi; app/src/monotype/mentor.c:807-818
tokens: 32520
---

## What
LEGENDS (app/src/monotype/mentor.c, QUEST_LEGENDS) lists the DESERT RUINS, ISLAND CAVE and ANCIENT TOMB as places
where one sleeps, and only its last line says 'What opens the ruins is under the sea: DIVE on ROUTE 134.' The doors are
shut rock with no message. The real chain is: DIVE at a spot in the Route 134 currents, surface in the SEALED CHAMBER,
use DIG on its far wall (braille says so; any Pokemon offers DIG with 8 Badges, party_menu.c:3174), then read the wall
in the inner room with two Pokemon in the party (braille_puzzles.c:92). DIG is never said. Most games walked to the
doors first. Round 1 rarely saw this entry (TXT-005 made it visible). agents/results/agent_reports.md (r2x54), 'Lost, and asked for help'; agents/runs/*-r2x54/hints.md.


## Proposed change
In LEGENDS, put how to open them before the three places, and only while FLAG_REGI_DOORS_OPENED is unset. Replace
'Sealed ruins hide others.' with:
  'Sealed ruins hide others. Their'
  'doors are shut until you DIVE in'
  'the currents of ROUTE 134, come'
  'up, use DIG on the far wall and'
  'read the wall in the room beyond.'
and drop the last line 'What opens the ruins...'. Change agents/mcp/play/story.py with it. The players' `go` has no route
into the SEALED CHAMBER, so part of the count is the tools'. Test: the unit test of the entry.


## Log
