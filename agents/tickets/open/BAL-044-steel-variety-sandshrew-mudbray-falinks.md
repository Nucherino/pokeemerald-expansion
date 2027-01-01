---
id: BAL-044
team: balance
owner_team: balance
title: Steel variety: Sandshrew, Mudbray, Falinks and Phanpy as second Steel types
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'
size: normal
seen: 1
found_by: The balance encounter analyst, round ideas-1: variety
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
depends_on: -
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md
assignee: coder-39
reviewer: balance.reviewer-29
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Steel stands at 41. Mudsdale is Ground's first guardian, so that trial changes. A Steel player would meet a second Sandshrew beside the Alolan one. Alolan Sandshrew and Sandslash keep Ice/Steel. Ground players' own lines gain Steel, so their runs change.

## Expected outcome
With Hisuian Sliggoo (thirteen decided), Steel stands at 46.

## Proposed change
Sandshrew line Ground/Steel (adds Metal Claw 12; Gyro Ball stays). Mudbray line Ground/Steel (adds Iron Head 24; Heavy Slam stays). Falinks and Mega Falinks Fighting/Steel (Smart Strike 15, Iron Head 33), slot 2. Phanpy line Ground/Steel (Metal Claw 12, Iron Head 33). Only Falinks needs a slot.

## Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Ground's first guardian and the runs of Ground are measured by the simulator on the owner's dated yes.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from proposals-variety.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, orchestrator: the owner's yes taken back: "2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'". Reason: The owner, Jan 1, 2027, asked 'May I change that one path entry, from tests/unit/monotype.c to tests/unit/monotype/, on the tickets that carry your yes?': 'Yes you may change the path entry'. The test file was split by area (TLS-306); nothing else of the ticket changes, and the yes is recorded again with its own day and words.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md' (it was 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-18' (it was '-').
- 2027-01-01, orchestrator: Built on a cloud machine of its own, side by side with the other variety tickets, on the owner's word of Jan 1, 2027; its state follows when its report is in.
- 2027-01-01, coder-18: Built in part on a machine of its own (branch claude/build-slot-7, 6441c4d4, 86 minutes): Sandshrew and Phanpy lines Ground/Steel, Falinks and Mega Falinks Fighting/Steel, two Steel attacks by level on every stage; Falinks in Steel's second stretch; exchange and Gym TM tables rerun; the shared test in rules.c; base tests moved to other species. LEFT OUT: the Mudbray line. With Iron Head at 24 as the ticket has it, Bulldoze is pushed out and Mudsdale, a trial guardian, knows no Ground attack at levels 24 to 27, so the guardians' test fails. Waiting for the owner: Iron Head at 28; or 24 with a line for Mudsdale in the guardians' table (app/src/monotype/trials.c, outside the paths); or Mudbray stays pure Ground. Found, not fixed: gym_advice.h, Ground before Roxanne, still sells TM Metal Claw for Sandshrew, which now learns it at 12; same-type gaps in the default four moves grow (Falinks no Fighting attack at 20 to 29 and 45 to 49; Donphan no Ground attack at 15 to 29; Sandshrew no Steel attack at 24 to 35).
- 2027-01-01, the orchestrator: reviewer set to 'balance.reviewer-25' (it was '-').
- 2027-01-01, balance.reviewer-25: verdict accept for commit 6441c4d489f95f39a4e39950ba1b505351d31be9: The machine's reviewer: accept of what is built after 1 fix round (the Mudbray line failed the guardians' test and was taken out, not fixed). The ticket is not complete and must not close as it is.
- 2027-01-01, qa-release: QA of the joined batch (137b041a): what is built is ready to land; the ticket is not ready to close (the Mudbray line waits for the owner). Should-fix: docs/DESIGN.md line 107 says level 25 where it is 24 to 27.
- 2027-01-01, orchestrator: The owner's answer of Jan 1, 2027, about 18:00 UTC: 'Yes Mudbray takes Steel (BAL-044): Iron Head at level 28'. This is the part left out of the first build (joined and QA'd in part at 137b041a): Mudbray and Mudsdale Ground/Steel, Iron Head by level at 28, nothing else changed.
- 2027-01-01, the orchestrator: assignee set to 'coder-39' (it was 'coder-18').
- 2027-01-01, orchestrator: A second builder (coder-39) builds the part left out, on a machine of its own from the session branch as it is now: Mudbray and Mudsdale Ground/Steel, Iron Head by level at 28 (the owner's words of Jan 1, 2027), and whatever of the ticket's lists and tests names them (the exchange list by its script, the guardians' test).
- 2027-01-01, coder-39: The Mudbray part built by the second builder on a machine (slot 8, from f9dd87bd, 56 minutes) and merged into the session branch (the exchange list remade by its script; of the advice table the three Ground rows as the script gives them on the merged tree). Mudbray and Mudsdale Ground/Steel, Iron Head by level at 28 after High Horsepower; Mudbray in Steel's exchange list (38 lines to 39); two rows in the second-types test. Steel catches 38 families (was 37), 46 with gifts, guardians and legendaries. Seven monotype test files pass; the second-types test fails on the start commit's sources. To know: Ground's first guardian, Mudsdale, is now Ground/Steel, so a Ground player's own attacks do double damage to it (from the type chart; not played or simulated); a Mudsdale's default four drop High Horsepower at 46 and keep Iron Head.
- 2027-01-01, the orchestrator: reviewer set to 'balance.reviewer-29' (it was 'balance.reviewer-25').
- 2027-01-01, balance.reviewer-29: verdict accept for commit 35f8b2d894d6d6812d24a4b2465c74e4ab8fc304: Review on the machine at e8b85968: accept, no fix round; the reviewer ran the whole make check in its own worktree on the last commit: exit 0, no failed test. Open, none must-fix: the showcase's data still lists Mudbray as Ground alone until its script is rerun; for the owner: Ground's first trial is probably easier for a Ground player; a Mudbray caught by a Steel player has no Steel attack by level before 28.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 3104a1930d4b2589ddeab252acc46253b0ee6d89: QA at 3104a193 (agents/work/ideas-1/reviews/qa-variety15.md): ready. make exit 0; make check 6300 tests, 5862 passed, no FAILED; smoke 55/55; story check DRAGON STEEL GROUND 3/3 clean; types and claimed moves read from the built ROM. Not met and kept open: the simulator lines under 'Accepted when', where this ticket names them.
