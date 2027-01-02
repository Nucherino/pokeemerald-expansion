---
id: BAL-055
team: balance
owner_team: balance
title: Room for the new trainers, and their teams
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-7; agents/work/ideas-1/campaign-piece-1-final.md, question 1
depends_on: TLS-313
paths: app/include/constants/opponents.h, app/src/data/trainers.party, app/src/monotype/data/bosses.h, tests/unit/monotype/bosses.c
assignee: -
reviewer: -
tests: make check -j4 TESTS="test/monotype/bosses.c"; python3 agents/sim/check_sets.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
All 864 trainer places are taken. Part 1 needs 20, the whole road 107 (the plan, "The ladder").

## Expected outcome
20 new trainers stand ready in the files, not yet placed: 5 in the Underpass, 4 on the tower's floors, 4 of the Gym, Brandon, 5 in the Ember Dig, Tabitha.

## Proposed change
Raise the limit once, for the whole campaign (a save from before does not load rightly after it; docs/DESIGN.md allows that). Levels by the plan's model: Underpass and floors 37, Gym trainers 39, Brandon's ace 41, Dig 38, Tabitha 42. Brandon gets a new entry as a Leader; the one he has is the Battle Frontier's. His team, and whether it changes with the player's type, is the owner's pick from the Balance lead's table.

## Accepted when
A test in tests/unit/monotype/bosses.c finds all 20 with legal teams and the levels above, and Brandon with the class of a Leader and the team the owner picked. It fails without them.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
