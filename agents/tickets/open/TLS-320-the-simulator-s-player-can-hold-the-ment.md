---
id: TLS-320
team: tools
owner_team: engineering
title: The simulator's player can hold the mentor's late gifts
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: balance.lead
evidence: agents/work/ideas-1/late-game-gifts-table.md
depends_on: BAL-052, BAL-053
paths: agents/sim/sim.py, agents/sim/README.md, app/src/monotype/sim.c, app/src/monotype/teams.c, app/include/monotype.h, tests/unit/monotype/sim_levers.c
assignee: -
reviewer: -
tests: make check -j4 TESTS="Monotype"; python3 tests/tools_check.py
tokens: 0
---

## What
The simulator gives its player the second guardian's stone and no later gift (app/src/monotype/teams.c: 'no Mega Stones or choice items'), so the mentor's gifts from Badge 7 on (BAL-052) cannot be measured.

## Expected outcome


## Proposed change
A switch power_ups (0, as today and the default, or 1) gives the simulator's team what a player could hold at its Badges: the mentor's and the Den's stones that are due (BAL-052), and the Mart's battle items the team could afford (BAL-053). With 1, a stone goes to a team member of its family, and only one Pokémon holds a stone. agents/sim/README.md says it. The simulator is changed, never started: every run is a job of the queue.

## Accepted when
A test in tests/unit/monotype/sim_levers.c shows both settings; 0 gives the same team as before. plan.py --lever power_ups=1 prints lines that the simulator accepts (checked without starting a run).

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/sim/sim.py, agents/sim/README.md, app/src/monotype/sim.c, app/src/monotype/teams.c, app/include/monotype.h, tests/unit/monotype/sim_levers.c' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4 TESTS="Monotype"; python3 tests/tools_check.py' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BAL-052' (it was '-').
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: depends_on set to 'BAL-052, BAL-053' (it was 'BAL-052').
