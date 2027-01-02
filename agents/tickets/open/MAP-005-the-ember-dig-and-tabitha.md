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
Where the tower stood there is a pit. Below, five grunts and Tabitha (Lv. 42) dig for the seal and fail. Beaten, they leave. It is optional. The mentor waits by the pit until Tabitha is beaten, and says that Norman is next.

## Proposed change
Build the picked plan as a new map at the end of its group. The pit shows in the fallen layout and in the fall's last picture. Tabitha's words fit a player with and without the sleeper.

## Accepted when
A story-check stop cannot enter before the fall, enters after it, meets the mentor, beats Tabitha and finds the cave empty. Pictures were looked at.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BAL-055, MAP-003, STY-001, MAP-004' (it was '-').
