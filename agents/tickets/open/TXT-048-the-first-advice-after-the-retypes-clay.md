---
id: TXT-048
team: text
owner_team: player-experience
title: The first advice after the retypes: Clay's box says what helps, and Valerie's drops Snubbull
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator
evidence: agents/work/ideas-1/reviews/qa-variety15.md
depends_on: -
paths: app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, tests/unit/monotype/mentor.c
assignee: coder-51
reviewer: -
tests: make check -j4 TESTS="Monotype"; uv run tests/play/story_check.py GROUND FAIRY
tokens: 0
---

## What
Two of the mentors' boxes in Oldale, and their advice rows before Roxanne, were left behind by the retypes. (1) Ground, Clay: the box says 'METAL CLAW on DRILBUR, THIEF on SANDSHREW. POKé MART's got both.' THIEF adds no damage against Roxanne, and Sandshrew (Ground/Steel since BAL-044) learns Metal Claw by itself at level 12. The owner, Jan 1, 2027, on the review's point of TXT-046: 'Say what helps the player' (the option as asked: Clay tells the player to teach Drilbur Metal Claw and that Sandshrew learns it by itself by level 12; the advice table's row for Sandshrew changes with it). (2) Fairy, Valerie: the box says 'WATER PULSE for a CLEFFA or a SNUBBULL', and the row holds Snubbull with Water Pulse. Since BAL-045 Snubbull is Fairy/Fire and takes double damage from Rock (QA, agents/work/ideas-1/reviews/qa-variety15.md). A text fault that a retype left behind. This ticket takes the place of TXT-047 and is the second round of TXT-046.

## Expected outcome


## Proposed change
In the advice script (app/dev_scripts/monotype_gym_advice.py): for a Gym, (a) no TM is advised for a Pokémon that learns that same move by level before the Gym's ace level, and (b) no Pokémon is picked that takes double or more from the Gym's type when the type has another pick. For Ground before Roxanne the row keeps Drilbur with Metal Claw and holds no THIEF for Sandshrew; for Fairy before Roxanne the row loses Snubbull. In the mentor script (app/dev_scripts/monotype_mentor_text.py): Clay's box tells the player to teach Drilbur METAL CLAW and that Sandshrew learns it by itself by level 12, in his voice; Valerie's box names Cleffa alone, or the pick that replaces Snubbull. Each box stays within six lines of 34. Only rows that held such a pick or such a TM may change: the builder lists every changed row of gym_advice.h with the reason, and stops and says so if a row changes for another reason (the older drift of BAL-048 is never taken whole). Both finished boxes are shown to the owner.

## Accepted when
The mentor script's own assertions pass for all 18 types; unit tests in tests/unit/monotype/mentor.c say that no first advice row holds a TM for a move its Pokémon learns by level before Roxanne, and none holds a Pokémon doubly weak to Rock where the type has another pick, and both fail on today's rows; the mentor scene of the story check passes for GROUND and FAIRY; an inspector has looked at both boxes' pictures.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, tests/unit/monotype/mentor.c' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4 TESTS="Monotype"; uv run tests/play/story_check.py GROUND FAIRY' (it was '-').
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: proposed to approved. Text faults left by retypes; no rule changes (CLAUDE.md: text faults are built without asking). Clay's words follow the owner's 'Say what helps the player' of Jan 1, 2027; both boxes are shown to the owner
- 2027-01-02, the orchestrator: assignee set to 'coder-51' (it was '-').
- 2027-01-02, the orchestrator: approved to implementing.
