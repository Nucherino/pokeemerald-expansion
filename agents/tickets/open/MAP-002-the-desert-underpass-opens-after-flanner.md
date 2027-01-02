---
id: MAP-002
team: maps
owner_team: art
title: The Desert Underpass opens after Flannery
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes to all nine
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: app/data/maps/Route114_FossilManiacsTunnel/scripts.inc, lines 7 and 16
depends_on: BAL-055
paths: app/data/maps/Route114_FossilManiacsTunnel, app/data/maps/DesertUnderpass, app/data/scripts/hall_of_fame.inc, app/src/monotype/data/places.h, tests/unit/monotype/wild.c, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
assignee: coder-90
reviewer: -
tests: python3 agents/orchestrator/map_check.py DesertUnderpass Route114_FossilManiacsTunnel; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
The tunnel under the desert opens after Juan, when nobody needs it.

## Expected outcome
With Flannery's Badge the Fossil Maniac lets the player in. Five trainers stand inside. Its wild Pokémon are those of Norman's stretch (Route 111's desert) until the variety work sets a list.

## Proposed change
Ask for Badge 4 in both checks. Place the five trainers. Give the map a row in places.h. Give the maniac a line for a player who comes before the tower fell. Correct the hint after the credits and DESIGN.md, line 518. The five trainers are BAL-055's, with the table's teams. The maniac's new line is in the builder's report, old beside new, and is shown to the owner before this reaches dev.

## Accepted when
A story-check stop is stopped with three Badges, enters with four and meets the five. A unit test finds the stretch's picks there for all 18 types. Both fail today.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BAL-055' (it was '-').
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes to all nine"
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 1, 2027, 23:45 UTC, answer 8 of part 1's nine: the Underpass uses the wild lists of Norman's stretch for now; its five trainers have the owner's yes of Jan 2 (BAL-055).
- 2027-01-02, the orchestrator: assignee set to 'coder-90' (it was '-').
- 2027-01-02, orchestrator: Built in a worktree on the session branch's 5661108e, which holds BAL-055 (847dac0b); BAL-055 is reviewed and not yet complete, so the tool keeps this ticket at approved until then.
