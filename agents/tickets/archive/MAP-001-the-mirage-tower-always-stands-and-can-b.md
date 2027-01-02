---
id: MAP-001
team: maps
owner_team: art
title: The Mirage Tower always stands, and can be climbed on foot
status: complete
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
reviewer: maps.reviewer-9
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
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready.


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes to all nine [the owner's own words, Jan 1, 2027, 23:45 UTC, to part 1's nine questions as the pasted paper answered them; answer 7: the tower always stands and needs no bike]"
- 2027-01-02, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-52' (it was '-').
- 2027-01-02, the orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'maps.reviewer-9' (it was '-').
- 2027-01-02, coder-52: Built on a builder machine (slot 2) in 55 minutes: the tower stands at every entry to Route 111 until it falls (the coin toss is gone); on 2F four cracked tiles became plain floor, a solid way round the rocks (seven stay and still drop a walker); 3F and 4F need Rock Smash. The hiker's middle sentence is new: 'It shimmers in the heat, like something that isn't really there.' Monotype tests 163 of 163 on its commit, smoke 55 of 55, story check scene x for Fire and Normal clean; the new test fails without the change. Outside its paths and not changed: May's and Brendan's Match Call lines still say the tower 'comes and goes'; FLAG_FORCE_MIRAGE_TOWER_VISIBLE is written and no longer read. Report: agents/results/builds/MAP-001.from-102687ff.json.
- 2027-01-02, maps.reviewer-9: verdict accept for commit 085af8c7c87713545a92c59c6c26d97f5ee2350e: Accept after one fix round (docs/STORY.md said nothing of the change; fixed). The reviewer ran the whole unit suite and scenes x and s for all 18 types on the first commit. Open notes: the hiker's line is now practically never seen; the unread flag; the showcase's data after dev.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit 2d27e97b6c35a44ab8bf160eac2f5182f54d5941: QA: test fails on the old code, tower walk clean for 18 types. Match Call still says comes and goes.
- 2027-01-02, maps.inspector: An inspector looked at the hiker's three boxes and floor 2 from QA's run: the boxes fit and read as one speech; the floor shows no seam or wrong tile (the ladders are outside the picture; the walk is QA's story check).
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready.
