---
id: BAL-048
team: balance
owner_team: balance
title: The Gym advice table no longer matches its script: about 35 rows at the start of the variety batch, 14 more after it
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
Found by two builders and the joiner of the variety batch on Jan 1, 2027: a rerun of app/dev_scripts/monotype_gym_advice.py on the commit the batch started from already changes about 35 rows of app/src/monotype/data/gym_advice.h, of all types, among them Ice's first Gym, whose hand-written mentor box names Sentret and Swinub. No check compares the table with its script. The joined batch (BAL-040, BAL-041, BAL-043, BAL-044, BAL-045, BAL-046) moves 14 more rows (type and Gym): Fighting 6; Poison 3; Ground 1, 2, 4; Steel 3, 5; Water 6; Psychic 8; Ice 4, 5, 8; Fairy 3, 4. One row is plainly stale: Ground before Roxanne still sells TM Metal Claw for Sandshrew, which now learns it at level 12. The table was left as committed in the join, because a rerun changes what mentors advise in rows no ticket of the batch names. To analyse: why the table drifted, whether a rerun is right row by row, what the hand-written boxes need, and a check that fails when table and script differ.

## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
