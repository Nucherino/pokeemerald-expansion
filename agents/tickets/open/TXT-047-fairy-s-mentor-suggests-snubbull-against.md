---
id: TXT-047
team: text
owner_team: player-experience
title: Fairy's mentor suggests Snubbull against Roxanne, which now takes double from Rock
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: qa-release
evidence: agents/work/ideas-1/reviews/qa-variety15.md
depends_on: -
paths: app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, tests/unit/monotype/
assignee: -
reviewer: -
tests: make check -j4 TESTS="Monotype"; uv run tests/play/story_check.py FAIRY
tokens: 0
---

## What
Valerie's box in Oldale says 'WATER PULSE for a CLEFFA or a SNUBBULL', and Fairy's advice row before Roxanne holds Snubbull with Water Pulse. Since BAL-045 Snubbull is Fairy/Fire and takes double damage from Rock. Nothing said is false, but the advice sends the player to Roxanne with a Pokémon weak to her. A text fault that a retype left behind.

## Expected outcome


## Proposed change
The advice script (app/dev_scripts/monotype_gym_advice.py) no longer picks, for a Gym, a Pokémon that takes double or more from that Gym's type when the type has another pick; for Fairy before Roxanne the row loses Snubbull, and the box (app/dev_scripts/monotype_mentor_text.py) names Cleffa alone or the pick that replaces it, within the box's six lines of 34. Only rows that held such a pick may change: the builder lists every changed row of gym_advice.h, and stops and says so if a row changes for another reason (the older drift of BAL-048 is never taken whole). The finished box is shown to the owner.

## Accepted when
The mentor script's own assertions pass for all 18 types; a unit test in tests/unit/monotype/ says that no first advice row holds a Pokémon doubly weak to Roxanne's type where the type has another pick, and fails on today's row; the mentor scene of the story check passes for FAIRY; an inspector has looked at the box's picture.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, tests/unit/monotype/' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4 TESTS="Monotype"; uv run tests/play/story_check.py FAIRY' (it was '-').
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: proposed to approved. A text fault left by a retype; no rule changes (CLAUDE.md: text faults are built without asking); the owner is shown the box
