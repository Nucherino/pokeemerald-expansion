---
id: BUG-023
team: bugs
owner_team: engineering
title: The inner rooms of Terra Cave and Marine Cave are washed out: walls and floor are hard to tell apart
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 2
found_by: The engineering lead (bugs, docs), round ideas-1
evidence: agents/saved_runs/fire-average-1-r4s/bugs.md, line 18 (bug-18.png); agents/saved_runs/ground-average-2-r4s/bugs.md, line 15 (bug-15.png); app/data/maps/MarineCave_End/map.json, lines 9 and 10; app/data/maps/TerraCave_End/map.json, lines 9 and 10; app/src/overworld.c, line 1781; agents/results/ideas-1/audit/bugs-engine-room.md, finding 10; agents/results/ideas-1/review-engineering.md; agents/results/ideas-1/qa-balance-and-engineering.md
depends_on: -
paths: agents/teams/known_not_faults.md, app/data/maps/MarineCave_End/map.json, app/data/maps/TerraCave_End/map.json
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
Two of 126 games of round 4 reported that the last room of each storm cave is pale cream to near white under an overlay, 'like snow or sand dunes'; the entrance rooms look right. Both reports were written in Marine Cave's room and name both caves; neither says the player was held up. The auditor and the reviewer looked at the two pictures: clearly washed out, the wall columns faint but there. No picture of Terra Cave's room is among them.

What the first version left open is answered by the files. Both rooms are set to the weather 'horizontal fog' and are underground maps, and the plain game sets the same for both (pret's pokeemerald, https://raw.githubusercontent.com/pret/pokeemerald/master/data/maps/MarineCave_End/map.json and its sibling for Terra Cave, which I fetched; the reviewer read that the fog's blend is the same too). The hack's colours by time of day cannot be the cause: they reach only towns, cities, routes and sea routes (app/src/overworld.c, MapHasNaturalLight). So this is most likely the base game's own look. Not compared: the rooms' tiles and colours, and no picture of the plain game was taken. Every run passes one of these rooms on the way to the League, and Maxie or Archie is fought there; the rooms stay under A, B and C. It does not depend on the type, except for which cave a type enters.

## Expected outcome
The owner has decided, with one picture of our rooms beside the plain game's, whether the fog stays; and either the look is entered as the base's own or the rooms read as caves.

## Proposed change
One comparison first, with no tokens beyond one inspector: a picture of each of the two rooms in our game and in the plain game (the ROM the patch is made against), taken by the orchestrator when emulators are free.
- If ours differs from the plain game, it is a fault of the hack and is put right as one, with no choice for the owner.
- If it is the same, the owner chooses one of three:
  1. Leave it and enter both rooms in the list of known non-faults (the usual practice, and now my pick: it is Emerald's own scene, nobody was held up, and two of 126 games spoke of it).
  2. Another weather the engine has for the two rooms, such as the diagonal fog or shade: each is shown to the owner as a picture of the room with the scene running before anything is chosen.
  3. No weather in the two rooms, as in their entrance rooms.

Cost: one small ticket. Risk under 2 and 3: the fog may be part of the scene, so the picture is taken with the scene running.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review points are put right. Both maps are underground with horizontal fog, the natural-light rule excludes them, and both bug lines exist. needs_owner yes, paths fit. Should-fix: the comparison needs a plain Emerald ROM, which I did not find on this machine (search to depth 4); say who supplies it. The bound for the brightness measure is still to be set from today's picture.

## Accepted when
- The four pictures were looked at by an inspector, who says whether ours and the plain game's differ.
- Option 1: a search of the known non-faults finds both rooms' fog. Today it finds no such line.
- Options 2 and 3: a picture of each inner room stands beside its entrance room, and the owner has said it reads as a cave. A measure goes with it: the difference in brightness between a wall cell and a floor cell of the picture, taken on today's picture first; it counts only if today's picture fails the bound that the new one passes. The story check's scene in each room still plays.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-engineering.md.
