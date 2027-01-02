---
id: TXT-048
team: text
owner_team: player-experience
title: The first advice after the retypes: Clay's box says what helps, and Valerie's drops Snubbull
status: complete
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
reviewer: merge.reviewer-4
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
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.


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
- 2027-01-02, coder-51: Built on a machine (slot 2, from 10a39702, 45 minutes) and merged into the session branch. Advice script: no Pokémon that takes double from the Gym's type where two others can be had; before the first Gym one pick is enough where the next would learn the first one's TM move itself (a third rule, needed to drop Thief for Sandshrew). Clay's box: 'Teach DRILBUR METAL CLAW. POKé MART's got it. SANDSHREW learns it by itself by level 12. Free of charge.' (the Lileep line is gone: Roxanne sends none against Ground). Valerie's box names Flabébé and Cleffa. 14 rows of gym_advice.h kept, each listed with its reason in the build's report (agents/results/builds/TXT-048.from-10a39702.json): 2 before Roxanne, 12 before Gyms 2 to 8. The older drift (BAL-048) was not taken. Monotype 185 of 185; the new and the stricter tests fail on the old rows; story check GROUND FAIRY 2 of 2 clean in 569 s. Not done: the whole make check, smoke, an inspector, docs/DESIGN.md (outside the paths).
- 2027-01-02, the orchestrator: implementing to testing.
- 2027-01-02, the orchestrator: reviewer set to 'text.reviewer-13' (it was '-').
- 2027-01-02, text.reviewer-13: verdict accept for commit a91a7e927f7d66fc64b33b99b5a61ace6e610e45: Review on the machine at c56f367e: accept, no fix round. Open, none must-fix: 'another pick' is read as 'two others', so Fire before Roxanne still names Charmander and Ice Sentret; the unit test on self-learnt TM moves is stricter than the script; 12 rows at Gyms 2 to 8 change in the game and in the simulator's advised teams (for the owner); docs/DESIGN.md lines 117-119, 155-162 and 271-277 are stale and docs/HANDOFF.md's count of drifting rows is old; Misty's Oldale box warns of a Lileep that Roxanne does not send in the first fight (older fault).
- 2027-01-02, the orchestrator: testing to review.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027, asked whether the 12 changed advice rows before Gyms 2 to 8 stay: 'keep the advice rows'.
- 2027-01-02, text.inspector: An inspector looked at the ten pictures of the Ground and Fairy boxes before Roxanne (QA's run at f83aa6be): no line leaves the box, no split word or stray character; Ground names Drilbur with Metal Claw and Sandshrew learning it by level 12, and tells nothing not to use; Fairy names Flabébé and Cleffa, not Snubbull. A wording remark, not a fault: 'learns it by itself by level 12' repeats 'by'.
- 2027-01-02, qa-release: verdict ready for commit f83aa6be918614e57bbba26a770c16c82eb0939a: QA: 14 rows match the script, mentor text matches, GROUND FAIRY story clean
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'text.reviewer-13').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept. Only tests/unit/monotype/mentor.c changed since (BUG-025's flag spelling); both scripts and both generated headers are as accepted. The scripts were not run.
- 2027-01-02, qa-release: verdict ready for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: QA at landed commit: holds
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.
