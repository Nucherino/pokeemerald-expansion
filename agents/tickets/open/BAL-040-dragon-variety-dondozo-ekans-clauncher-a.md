---
id: BAL-040
team: balance
owner_team: balance
title: Dragon variety: Dondozo, Ekans, Clauncher and Tynamo
status: review
resume: -
priority: high
needs_owner: yes
owner_yes: 2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'
size: normal
seen: 1
found_by: The balance encounter analyst, round ideas-1: variety
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
depends_on: -
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md
assignee: coder-13
reviewer: balance.reviewer-21
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Dragon stands at 38, the fewest. The owner picked the first three on Jan 1. Tynamo is new: it takes the place of Gyarados. None of the four lines has a form that keeps the old pair.

## Expected outcome
With the four type changes' three lines and these four, Dragon stands at 45.

## Proposed change
Dondozo Water/Dragon (Dragon Tail 20; Order Up stays), slot 6. Ekans and Arbok Poison/Dragon (Dragon Tail 14, Dragon Claw 33), no slot. Clauncher and Clawitzer Water/Dragon (Dragon Breath 15, Dragon Pulse 34), slot 4. Tynamo to Eelektross and Mega Eelektross Electric/Dragon (Dragon Breath 20, Dragon Claw 44), no slot.

## Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Electric's second guardian (Eelektross) is measured by the simulator on the owner's dated yes.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from proposals-variety.md.
- 2027-01-01, orchestrator: The owner's words of Jan 1, 2027 cover part of this ticket: 'The first three of each, each with two moves of its new type added by level' and 'Allow a type to be dropped where another hack did it (Lapras, Tropius, Aggron or Gyarados as part Dragon), as you once allowed for Empoleon.' The ticket holds more than those words name (Lapras's pair, Tynamo in Gyarados's place, more than three lines for Ice), so no yes is recorded until the owner has seen the list.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, orchestrator: the owner's yes taken back: "2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'". Reason: The owner, Jan 1, 2027, asked 'May I change that one path entry, from tests/unit/monotype.c to tests/unit/monotype/, on the tickets that carry your yes?': 'Yes you may change the path entry'. The test file was split by area (TLS-306); nothing else of the ticket changes, and the yes is recorded again with its own day and words.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md' (it was 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-13' (it was '-').
- 2027-01-01, the orchestrator: assignee set to 'coder-13' (it was 'coder-13').
- 2027-01-01, orchestrator: Built on a cloud machine of its own, side by side with the other variety tickets from one start, on the owner's word of Jan 1, 2027 ('Yes run the variety tickets side by side'); one senior coder joins them. The ticket tool lets only one of tickets that share a path stand as implementing, so this ticket's state follows when its report is in.
- 2027-01-01, coder-13: Built on a machine of its own (branch claude/build-slot-4, c284fa9c, 71 minutes): Dondozo, Ekans and Arbok, Clauncher and Clawitzer, Tynamo to Eelektross (Mega too) gain Dragon with the moves the ticket names; Dragon's wild lists gain Clauncher after Badge 4 and Dondozo after Badge 6; exchange and Gym TM tables rerun; two new tests in rules.c; four base tests follow the retypes. Not run: the whole make check after the last commit; the story check for 14 of 18 types. For the join: gym_advice.h left as committed (one row of this ticket's; 35 rows moved before it); DESIGN.md's family counts not recounted. Found: Wally's Pokemon in a Poison run is Ekans, now Poison/Dragon, unmeasured; Eelektross as Electric's second guardian not simulated.
- 2027-01-01, the orchestrator: reviewer set to 'balance.reviewer-21' (it was '-').
- 2027-01-01, balance.reviewer-21: verdict accept for commit c284fa9c18f49ce9bd2fb26eb9a792b1c7f9626d: The machine's reviewer: accept after 1 fix round (a base test of Eelevate's switch AI failed on Mega Eelektross, fixed). Not must-fix: DESIGN.md line 66's counts, to recount once at the join.
- 2027-01-01, qa-release: verdict ready for commit 137b041ae6c3cdeffec08292ae431332122e429a: QA of the joined batch (137b041a): ready. Types and moves read from the species files match the ticket on every stage and form; nothing changed that no ticket names; the shared test fails when one species' type is put back; generated tables match their scripts; whole make check 5849 of 6287 with skips unchanged; smoke 55 of 55. The ticket's simulator lines are not made yet.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 3104a1930d4b2589ddeab252acc46253b0ee6d89: QA at 3104a193 (agents/work/ideas-1/reviews/qa-variety15.md): ready. make exit 0; make check 6300 tests, 5862 passed, no FAILED; smoke 55/55; story check DRAGON STEEL GROUND 3/3 clean; types and claimed moves read from the built ROM. Not met and kept open: the simulator lines under 'Accepted when', where this ticket names them.
