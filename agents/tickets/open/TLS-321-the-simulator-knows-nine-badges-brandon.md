---
id: TLS-321
team: tools
owner_team: engineering
title: The simulator knows nine Badges, Brandon, Tabitha and the first sleeper
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes to all nine
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: app/src/monotype/teams.c, lines 30, 111 and 115; agents/sim/sim.py, line 144
depends_on: BUG-029, TLS-320
paths: app/src/monotype/teams.c, app/src/monotype/sim.c, app/include/monotype_sim.h, agents/sim/, tests/unit/monotype/sim.c, tests/unit/monotype/sim_levers.c
assignee: -
reviewer: -
tests: make check -j4 TESTS="test/monotype/sim.c"; python3 -m unittest discover -s agents/sim/tests; python3 tests/evidence_check.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
The simulator gives the sleepers only after the last Badge and does not know Brandon. So the Lv. 40 legendary before Norman cannot be measured.

## Expected outcome
Brandon and Tabitha can be fought, and every later boss meets a nine-Badge team, with or without the Desert Ruins' sleeper.

## Proposed change
Tie Surf, the legendary, guardians and sleepers to Leaders. Add both bosses to sim.py and the planner. A new switch first_sleeper: 0 none, 1 surely on the team, from Tabitha on.

## Accepted when
A unit test builds teams before Brandon, Tabitha, Norman and Winona and finds guardians and sleeper where the road gives them. Both settings are tested, and 0 changes no other team. plan.py prints lines for Brandon and for first_sleeper=1. No run is started.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BUG-029, TLS-320' (it was 'TLS-320').
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes to all nine"
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 1, 2027, 23:45 UTC, answer 3 of part 1's nine: the Lv. 40 legendary before Norman 'is measured', and on Jan 2 the League 'measured afterwards'; this tool is what measures them. No run is started by it.
