---
id: TXT-046
team: text
owner_team: player-experience
title: The Oldale mentor's box for Ground names the moves the new advice gives
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes update Mays advice [the owner's own words, Jan 1, 2027, about 18:00 UTC, in answer to: 'May the Oldale mentor's box for Ground change to match the new advice (for example "METAL CLAW on DRILBUR, THIEF on SANDSHREW. POKe MART's got both."), or does it stay as it is?']
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: app/dev_scripts/monotype_mentor_text.py, app/dev_scripts/monotype_gym_advice.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/dialogue/, tests/unit/monotype/
assignee: coder-46
reviewer: -
tests: make check -j4 TESTS="Monotype"
tokens: 0
---

## What
The Ground mentor's box in Oldale says 'METAL CLAW on DRILBUR or SANDSHREW', and the Gym advice row for Ground before Roxanne was kept as committed for that reason when the variety batch was joined. The advice script now gives Metal Claw for Drilbur and another move for Sandshrew (Sandshrew learns Metal Claw by level at 12). Asked of the owner on Jan 1, 2027 ('May the Oldale mentor's box for Ground change to match the new advice (for example METAL CLAW on DRILBUR, THIEF on SANDSHREW. POKe MART's got both.), or does it stay as it is?'); the answer: 'Yes update Mays advice', read as the yes to that question.

## Expected outcome


## Proposed change
In app/dev_scripts/monotype_mentor_text.py the Ground mentor's box names what the advice script gives for Ground before Roxanne (as asked: METAL CLAW on DRILBUR, THIEF on SANDSHREW, and where to get them), within the box's width and line count; the generated dialogue header is made again by the script; the Ground row of app/src/monotype/data/gym_advice.h before Roxanne is made again by its script so that box and table agree. No other mentor's words change.

## Accepted when
The mentor script's own assertion (box against advice) passes without an exception for Ground. The box fits (the text-box sheet of the scene is looked at by an inspector). make check TESTS="Monotype" passes. Only Ground's box and Ground's first advice row differ.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'app/dev_scripts/monotype_mentor_text.py, app/dev_scripts/monotype_gym_advice.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/dialogue/, tests/unit/monotype/' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'make check -j4 TESTS="Monotype"' (it was '-').
- 2027-01-01, the orchestrator: needs_owner set to 'yes' (it was 'no').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes update Mays advice [the owner's own words, Jan 1, 2027, about 18:00 UTC, in answer to: 'May the Oldale mentor's box for Ground change to match the new advice (for example "METAL CLAW on DRILBUR, THIEF on SANDSHREW. POKe MART's got both."), or does it stay as it is?']"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-46' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
