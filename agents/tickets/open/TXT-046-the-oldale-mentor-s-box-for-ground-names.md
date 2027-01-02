---
id: TXT-046
team: text
owner_team: player-experience
title: The Oldale mentor's box for Ground names the moves the new advice gives
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes update Mays advice [the owner's own words, Jan 1, 2027, about 18:00 UTC, in answer to: 'May the Oldale mentor's box for Ground change to match the new advice (for example "METAL CLAW on DRILBUR, THIEF on SANDSHREW. POKe MART's got both."), or does it stay as it is?'; recorded again after the path of the generated header was corrected, nothing else changed]
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: app/dev_scripts/monotype_mentor_text.py, app/dev_scripts/monotype_gym_advice.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, tests/unit/monotype/
assignee: coder-46
reviewer: text.reviewer-12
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
- 2027-01-01, the orchestrator: implementing to approved. The builder stopped: the paths name data/dialogue/, which does not exist; the generated header that holds the box is app/src/monotype/data/mentor_text.h
- 2027-01-01, the orchestrator: the owner's yes taken back, approved to proposed: "2027-01-01: Yes update Mays advice [the owner's own words, Jan 1, 2027, about 18:00 UTC, in answer to: 'May the Oldale mentor's box for Ground change to match the new advice (for example "METAL CLAW on DRILBUR, THIEF on SANDSHREW. POKe MART's got both."), or does it stay as it is?']". Reason: The paths are corrected: the ticket's own text says the generated header is made again by the script, and that header is app/src/monotype/data/mentor_text.h, not a folder data/dialogue/ (the orchestrator's mistake when the ticket was written). Nothing else changes; the owner's words are recorded again as they were.
- 2027-01-01, the orchestrator: paths set to 'app/dev_scripts/monotype_mentor_text.py, app/dev_scripts/monotype_gym_advice.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, tests/unit/monotype/' (it was 'app/dev_scripts/monotype_mentor_text.py, app/dev_scripts/monotype_gym_advice.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/dialogue/, tests/unit/monotype/').
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes update Mays advice [the owner's own words, Jan 1, 2027, about 18:00 UTC, in answer to: 'May the Oldale mentor's box for Ground change to match the new advice (for example "METAL CLAW on DRILBUR, THIEF on SANDSHREW. POKe MART's got both."), or does it stay as it is?'; recorded again after the path of the generated header was corrected, nothing else changed]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-46: Built on a machine (slot 1, from 3104a193, 7 minutes) up to the generated header, and merged into the session branch: the Ground box in monotype_mentor_text.py ends 'METAL CLAW on DRILBUR, THIEF on SANDSHREW. POKe MART's got both.' (6 lines as before, none over 34); Ground's first row of gym_advice.h (Sandshrew: METAL CLAW to THIEF), the other 24 rows of the older drift kept as they were; a unit test in tests/unit/monotype/mentor.c (no TM advised before Roxanne for a move learnt by level by 12; fails with the old row). The mentor script's assertion passes for all 18 types with no exception. make check TESTS=Monotype 184 of 184; the mentor scene of the story check for GROUND clean; the builder looked at the box's picture on its machine (whole box, nothing cut off). The builder stopped before the header because the ticket's paths named a folder that does not exist; no reviewer read the work on the machine. To decide: Clay does not say that THIEF is not super effective, though the advice script's notes say the mentor does and some other Oldale boxes do; the words the owner was shown were used.
- 2027-01-01, orchestrator: The orchestrator made app/src/monotype/data/mentor_text.h again with the script (one line differs: the Ground box of Oldale) after the paths were corrected.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'text.reviewer-12' (it was '-').
- 2027-01-01, text.reviewer-12: verdict accept for commit e4ac6dadc963823bc3ecaed56465e318e40070ae: Review at e4ac6dad: accept. The box ends as the owner saw it, 6 lines as before, none over 34; a fresh run of the script gives mentor_text.h byte for byte, all 18 assertions of box against advice pass with no exception; only Ground's Oldale box and Ground's first advice row differ; the advice script in a scratch copy gives that row again; Sandshrew can be taught THIEF (TM19) and the Mart sells TMs 1 to 22 with no Badge, Metal Claw (TM10) among them; the new test matches its name and fails on the old row (by reading). For the owner, not must-fix: THIEF is not super effective; nothing said is false, but the script rates it as adding no damage, and other boxes warn ('TIMBURR can learn THIEF. Not super effective, but it hits hard!'). Asked of the owner on Jan 1, 2027. Fixed at the merge by the orchestrator: docs/DESIGN.md said Ground before Roxanne still sells Metal Claw for Sandshrew. Not run: make, the unit tests, the story check, the box's picture.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, orchestrator: The owner on the review's open point, Jan 1, 2027: 'Say what helps the player' (option 2 as asked: Clay tells the player to teach Drilbur Metal Claw and that Sandshrew learns it by itself by level 12; the advice table's row for Sandshrew changes with it). A second round of this ticket builds it after BUG-027, whose paths meet this one's in tests/unit/monotype/: the box no longer names THIEF; the advice script gives no TM for a species that learns the advised super-effective move by level before the Gym, for Ground's row before Roxanne; if the smallest change of the script would move any other type's row or box, the builder stops and says which.
- 2027-01-02, orchestrator: The second round (Clay says what helps the player) is built as TXT-047, together with Valerie's box: this ticket's paths hold the whole folder of the unit tests and would keep BAL-051 from being built beside it. This ticket stays in review for its first round, which is on dev.
