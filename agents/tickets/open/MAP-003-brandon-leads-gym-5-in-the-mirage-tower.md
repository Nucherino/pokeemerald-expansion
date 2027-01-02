---
id: MAP-003
team: maps
owner_team: art
title: Brandon leads Gym 5 in the Mirage Tower, and the tower falls when the player leaves
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Brandon's words option 1 (B) / Option 1 for the words
size: hard
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: app/data/maps/MirageTower_4F/scripts.inc; agents/work/ideas-1/ledger.md, Jan 1, 23:42 and 23:45 UTC
depends_on: MAP-001, BAL-055, MAP-002
paths: app/data/maps/MirageTower_1F, app/data/maps/MirageTower_2F, app/data/maps/MirageTower_3F, app/data/maps/MirageTower_4F, app/data/maps/Route111, app/data/maps/DesertUnderpass, app/data/maps/BattleFrontier_BattlePyramidTop, app/src/monotype/lines.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
assignee: -
reviewer: -
tests: python3 agents/orchestrator/map_check.py MirageTower_4F; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
The tower is empty but for two fossils, and falls when one is taken.

## Expected outcome
Four trainers on the floors, four of the Gym, and Brandon before the fossils. Once he is beaten, the tower falls when the player leaves. He says so first, and the door asks once more. Only the tower is lost: a fossil left behind lies in the Underpass. This ticket gives no Badge yet.

## Proposed change
- Brandon stands at (6,6) on the top floor, the only way into the fossils' room, and steps aside when beaten.
- Taking a fossil no longer starts the fall, and its text no longer says so. One can be taken, as today. If none was, the Underpass gives both.
- The door (after a yes), Escape Rope and Dig all lead to (19,59) on Route 111, where today's scene plays. Its line fits one or both fossils left.
- After a blackout the tower stands until the next time the player leaves it, so the warning always comes first.
- VS screen and music as for other Leaders. A second greeting at the Battle Pyramid for a player who beat him.
- His words are version B of agents/work/ideas-1/brandon-words.md, line for line (the owner, Jan 2, 2027), with the MIRAGE BADGE as the Badge's name where a later ticket gives it. His ten lines during the fight and after a lost first try are those of agents/work/ideas-1/ember-dig-words.md, line for line (the owner, Jan 2, 2027: 'Option 1 for the words'); they need the memory MONOTYPE_MEMORY_BRANDON, so the count of memories goes from 16 to 17.

## Accepted when
Story-check stops: no way to the fossils before the fight; a no at the door keeps the tower; leaving by the door and by Escape Rope makes it fall; with no fossil taken, both are had in the Underpass; a blackout leaves it standing. They fail today. Pictures of each floor and the VS screen were looked at. His words in the tower and in the fight are the owner's picks of Jan 2, 2027, line for line.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'MAP-001, BAL-055, MAP-002' (it was '-').
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: 'Brandon's words option 1 (B)': version B of agents/work/ideas-1/brandon-words.md with its four new facts, and MIRAGE BADGE.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: 'Option 1 for the words': Tabitha's version B of agents/work/ideas-1/ember-dig-words.md with its new facts, the five grunts as written, the mentor by the pit in 18 voices, Brandon's ten fight lines. His words in the tower were picked earlier the same day (version B of brandon-words.md).
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Brandon's words option 1 (B) / Option 1 for the words"
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 2, 2027: Brandon's words (version B, MIRAGE BADGE) and his fight lines; 'Yes to all nine' for the fall when the player leaves after beating him, with a warning line first, and a tower that always stands; decision B: 'Only the Mirage Tower falls permanently (nothing the player carries is ever lost)'. The teams are BAL-055's, which this ticket depends on.
