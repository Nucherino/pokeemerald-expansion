---
id: MAP-005
team: maps
owner_team: art
title: The Ember Dig, and Tabitha
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Ember Dig option 1 (B), but make the grunts unavoidable battles / Option 1 for the words / The game's own cave mouth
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
Where the tower stood there is a way down: the game's own cave mouth (the owner, Jan 2, 2027: 'The game's own cave mouth'; drawn in place as agents/work/ideas-1/ember-dig/pit-d2.png; no new art). Below, in the two sandstone rooms of plan B (agents/work/ideas-1/ember-dig/, the owner's pick of Jan 2, 2027), five grunts and Tabitha (Lv. 42) dig for the seal and fail: the braille wall did not open. Every one of the five grunts is a fight the player cannot walk round (the owner: 'make the grunts unavoidable battles'). Beaten, they leave. Going down is optional. The mentor waits by the cave mouth until Tabitha is beaten, and says that Norman is next.

## Proposed change
Build plan B as two new maps at the end of their group, with the grunts standing as in the plan's second drawing (plan-b-v2.png): each on the only way on, or with a sight line the way must cross (checked by a walk, not by reading). The cave mouth shows in the fallen layout and in the fall's last picture, from tiles the map's tilesets already have. The words are those of agents/work/ideas-1/ember-dig-words.md as the owner picked them ('Option 1 for the words'): Tabitha's version B, which fits a player with and without the sleeper, the five grunts, the mentor in 18 voices.

## Accepted when
A story-check stop cannot enter before the fall, enters after it, meets the mentor, is stopped by each of the five grunts on the way to Tabitha (it tries to walk past each and cannot), beats Tabitha and finds the cave empty. The words are those of agents/work/ideas-1/ember-dig-words.md as the owner picked them on Jan 2, 2027, line for line: Tabitha's version B with his type lines, the five grunts, the mentor by the cave mouth in 18 voices (the mentor still stands there when the player climbs out, for the line after). Pictures of both rooms, the cave mouth on Route 111 and the boxes were looked at by an inspector. No new tile is drawn.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BAL-055, MAP-003, STY-001, MAP-004' (it was '-').
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: 'Option 1 for the words': Tabitha's version B of agents/work/ideas-1/ember-dig-words.md with its new facts, the five grunts as written, the mentor by the pit in 18 voices, Brandon's ten fight lines. Still owed before it is built: the pit's tile.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, art.environment-artist: Plan B drawn again as agents/work/ideas-1/ember-dig/plan-b-v2.png: the five grunts stand so that every way to Tabitha crosses each one's square or sight line (the folder's build.py checks every set of beaten grunts; an inspector confirmed it on the picture). Pit options drawn: A a hole with steps (new art), B a ladder with timber (new art), C a stone hatch (new art), D the tower's ladder hole (existing, does not belong), D2 a cave mouth (existing art, a way in rather than a pit). The inspector passes A and D2 for showing. Nothing was run in the game.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Ember Dig option 1 (B), but make the grunts unavoidable battles / Option 1 for the words / The game's own cave mouth"
- 2027-01-02, orchestrator: proposed to approved. Three answers of the owner on Jan 2, 2027: the plan, the words, the way down. The teams of the grunts and Tabitha are BAL-055's, which this ticket depends on.
