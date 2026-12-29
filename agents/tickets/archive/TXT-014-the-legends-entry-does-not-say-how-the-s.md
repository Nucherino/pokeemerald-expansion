---
id: TXT-014
team: text
owner_team: player-experience
title: The LEGENDS entry does not say how the sealed ruins open
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 60
found_by: text lead
evidence: 44 of 48 games asked about the ruin doors or the Route 134 dive (4 of 48 in round 1); no r2x54 battles.csv has a Regi; app/src/monotype/mentor.c:807-818
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 284031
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
- 2026-12-26 coder: the entry says it before the three places, only while FLAG_REGI_DOORS_OPENED is unset: 'Their doors stay shut until you DIVE in the calm water amid the currents in ROUTE 134's south-east, swim to the far end and come up by the dots. Use DIG at the far wall, then, with two POKéMON, read the back wall of the room beyond.' The old last line is gone. Changed from the proposal after reading Underwater_SealedChamber/scripts.inc (surfacing anywhere but (12,44), by the dots, returns to Route 134), braille_puzzles.c (two Pokémon) and Route 134's map (the only deep water is a still patch at (59..62, 30..33) among the currents). The entry is 3 pages. Test: 'LEGENDS says how the sealed ruins open'; story.py names the entry. Open: inside each ruin a second wall in braille (Rock Smash, a lap along the walls, Flash) that LEGENDS says nothing of.
- Checks on the batch: `make -j4` built; `make check -j4` 5749 passed, 0 failed, exit 0; smoke 55/55; `story_check.py WATER -j 1` 1/1 clean; `check_server.py` and `check_play.py` passed (`check_faint` failed once on a loaded machine and passed on both reruns); `docs_check.py` 0 missing.
- text lead: 16 games asked about the ruin doors or the dive (44 of 48 in round 2); round 3 (r3x54) was played without this fix, so this confirms the old line, not a failure of the new one.
