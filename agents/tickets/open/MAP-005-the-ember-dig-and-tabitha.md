---
id: MAP-005
team: maps
owner_team: art
title: The Ember Dig, and Tabitha
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: hard
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: agents/work/ideas-1/story-1-campaign-v4.md, "The locks"
depends_on: BAL-055, MAP-003, STY-001, MAP-004
paths: app/data/maps/map_groups.json, app/data/layouts/layouts.json, app/data/layouts/EmberDig, app/data/layouts/Route111_NoMirageTower, app/src/mirage_tower.c, app/data/maps/Route111, app/data/maps/EmberDig, app/src/monotype/mentor.c, app/src/monotype/data/places.h, app/src/monotype/data/quests.h, app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
assignee: -
reviewer: -
tests: python3 agents/orchestrator/map_check.py EmberDig; uv run tests/play/check_harness.py; uv run tests/play/check_double_ko.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Nothing explains the tower's fall, and Magma is not seen between the volcano and the hideouts.

## Expected outcome
Where the tower stood there is a pit. Below, in the two sandstone rooms of plan B (agents/work/ideas-1/ember-dig/, the owner's pick of Jan 2, 2027), five grunts and Tabitha (Lv. 42) dig for the seal and fail: the braille wall did not open. Every one of the five grunts is a fight the player cannot walk round (the owner: 'make the grunts unavoidable battles'). Beaten, they leave. Going down is optional. The mentor waits by the pit until Tabitha is beaten, and says that Norman is next.

## Proposed change
Build plan B as two new maps at the end of their group, with the grunts standing as in the plan's second drawing: each on the only way on, or with a sight line the way must cross (checked by a walk, not by reading). The pit shows in the fallen layout and in the fall's last picture; its tile is new art and has the owner's yes of its own before it is drawn into the game. Tabitha's words fit a player with and without the sleeper, and have the owner's yes before they are built.

## Accepted when
A story-check stop cannot enter before the fall, enters after it, meets the mentor, is stopped by each of the five grunts on the way to Tabitha (it tries to walk past each and cannot), beats Tabitha and finds the cave empty. The words are those of agents/work/ideas-1/ember-dig-words.md as the owner picked them on Jan 2, 2027, line for line: Tabitha's version B with his type lines, the five grunts, the mentor by the pit in 18 voices (the mentor still stands there when the player climbs out, for the line after). Pictures of both rooms, the pit and the boxes were looked at by an inspector. The owner said yes to the pit's tile.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BAL-055, MAP-003, STY-001, MAP-004' (it was '-').
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: 'Option 1 for the words': Tabitha's version B of agents/work/ideas-1/ember-dig-words.md with its new facts, the five grunts as written, the mentor by the pit in 18 voices, Brandon's ten fight lines. Still owed before it is built: the pit's tile.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
