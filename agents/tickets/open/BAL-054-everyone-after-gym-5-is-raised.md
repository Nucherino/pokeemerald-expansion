---
id: BAL-054
team: balance
owner_team: balance
title: Everyone after Gym 5 is raised
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-11; agents/orchestrator/raise_stretch.py
depends_on: TLS-314, BUG-029
paths: app/src/data/trainers.party, app/src/monotype/monotype.c, app/src/monotype/data/bosses.h, app/src/monotype/data/rivals.h, app/src/monotype/data/legendary_spots.h, app/src/monotype/trials.c, tests/unit/monotype/bosses.c, tests/unit/monotype/wild.c, docs/DESIGN.md
assignee: -
reviewer: -
tests: python3 agents/orchestrator/level_curve.py; python3 agents/sim/check_sets.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
With 20 more fights a team of six reaches Norman at about Lv. 46. He stands at 34.

## Expected outcome
Each Gym is above the last: Brandon 41, Norman 46, Winona 53, Tate and Liza 60, Juan 65, then the League as the owner picks (78, 79, 82, 81, 83 recommended).

## Proposed change
- raise_stretch.py, one run a stretch: NORMAN_1 +12, WINONA_1 +11, TATE_AND_LIZA_1 +10, JUAN_1 +6 with the eight rematches named, SIDNEY +11 with the other four of the League and the other ten grunts at the legendary spots named.
- By hand, with the same rise as their stretch: the rival's and Wally's later fights and their Badge counts, Maxie at Mossdeep, trials 2 and 3, the other five sleepers (+6), and the Totem Den (0, 15, 19, 24, 29, 41, 42, 43, 48, 57). The owner sees these in one table first.
- The wild ceiling sNextAces: 13, 18, 25, 33, 41, 46, 53, 60, 63, 74. The gap of 2 a Badge is not touched.

## Accepted when
A unit test: each Leader's ace is above the last, and each rematch is above Juan. A second: with nine Badges and a Lv. 78 team, wild Pokémon stand at 60 or more. Both fail before.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'TLS-314, BUG-029' (it was 'TLS-314').
