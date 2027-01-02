---
id: MAP-001
team: maps
owner_team: art
title: The Mirage Tower always stands, and can be climbed on foot
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes to all nine [the owner's own words, Jan 1, 2027, 23:45 UTC, to part 1's nine questions as the pasted paper answered them; answer 7: the tower always stands and needs no bike]
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: app/src/mirage_tower.c, line 310; agents/work/ideas-1/campaign-piece-1.md, CAMP-2
depends_on: -
paths: app/src/mirage_tower.c, app/data/layouts/MirageTower_2F, app/data/maps/MirageTower_2F, app/data/maps/Route111, tests/unit/monotype/story.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
assignee: coder-52
reviewer: -
tests: python3 agents/orchestrator/map_check.py MirageTower_2F MirageTower_3F; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
A coin toss decides whether the tower in Route 111's desert is there. Its second floor cracks under anyone without the Mach Bike.

## Expected outcome
Whoever can enter the desert finds the tower until it falls, and can walk all four floors. The third still needs Rock Smash.

## Proposed change
Drop the coin toss. Put solid floor on the second floor's path. Correct the hiker's line about a tower that comes and goes.

## Accepted when
A unit test asks 20 times: the tower stands each time, and is gone after the fall. A story-check stop walks from the door to the fossils without the bike. A picture of the floor was looked at.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes to all nine [the owner's own words, Jan 1, 2027, 23:45 UTC, to part 1's nine questions as the pasted paper answered them; answer 7: the tower always stands and needs no bike]"
- 2027-01-02, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-52' (it was '-').
- 2027-01-02, the orchestrator: approved to implementing.
