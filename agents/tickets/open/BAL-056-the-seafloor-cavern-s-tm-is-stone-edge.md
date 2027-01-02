---
id: BAL-056
team: balance
owner_team: balance
title: The Seafloor Cavern's TM is Stone Edge
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Go with recommended options for all those questions
size: small
seen: 1
found_by: balance.lead
evidence: agents/work/ideas-1/part-1-balance-tables.md, 'The TM'
depends_on: BUG-029
paths: app/data/maps/SeafloorCavern_Room9, app/include/constants/flags.h, tests/unit/monotype/, tests/play/story_check.py, docs/DESIGN.md
assignee: -
reviewer: -
tests: make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4
tokens: 0
---

## What
Brandon gives TM Earthquake with the fifth Badge (BUG-029). The Earthquake TM that lies in the Seafloor Cavern, Room 9, then becomes a second copy of a TM the player already has.

## Expected outcome
The ball in the Seafloor Cavern, Room 9, holds TM Stone Edge (the owner, Jan 2, 2027: the recommended option to 'What lies in the Seafloor Cavern, where an Earthquake TM lies today?').

## Proposed change
In app/data/maps/SeafloorCavern_Room9/map.json the ball's item becomes ITEM_TM_STONE_EDGE; the flag keeps its value (a rename of the flag is the builder's call, with its uses). Say in the report where else Stone Edge can be had by then (a shop shelf, another ball, a gift) and whether the Gym TM script or the advice script reads this ball; if Stone Edge is already on sale before that point, stop and report instead of building. docs/DESIGN.md where it lists this TM.

## Accepted when
A story-check step or a unit test reads the ball's item as TM Stone Edge and fails today. No document still says Earthquake lies there. make and the Monotype tests pass.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/data/maps/SeafloorCavern_Room9, app/include/constants/flags.h, tests/unit/monotype/, tests/play/story_check.py, docs/DESIGN.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BUG-029' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Go with recommended options for all those questions"
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 2, 2027: the recommended option (Stone Edge) to 'What lies in the Seafloor Cavern, where an Earthquake TM lies today?'
