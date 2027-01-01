---
id: BAL-043
team: balance
owner_team: balance
title: Bug variety: Fomantis and Zangoose as second Bug types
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
assignee: coder-17
reviewer: balance.reviewer-23
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Bug stands at 44. Both lines already learn two Bug moves by level. Norman's rematch uses Zangoose. Fomantis is 4x weak to Fire and Flying after it, and Normal and Grass players' runs change.

## Expected outcome
Bug 46.

## Proposed change
Fomantis and Lurantis Grass/Bug, totem Lurantis too; Zangoose Normal/Bug. No slots, no new moves. Reserve: Klawf.

## Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage keeps its two Bug moves by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Norman's rematch and the runs of Normal and Grass are measured by the simulator on the owner's dated yes.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from proposals-variety.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, orchestrator: the owner's yes taken back: "2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'". Reason: The owner, Jan 1, 2027, asked 'May I change that one path entry, from tests/unit/monotype.c to tests/unit/monotype/, on the tickets that carry your yes?': 'Yes you may change the path entry'. The test file was split by area (TLS-306); nothing else of the ticket changes, and the yes is recorded again with its own day and words.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md' (it was 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-17' (it was '-').
- 2027-01-01, orchestrator: Built on a cloud machine of its own, side by side with the other variety tickets, on the owner's word of Jan 1, 2027; its state follows when its report is in.
- 2027-01-01, coder-17: Built on a machine of its own (branch claude/build-slot-6, 88b7f440, 39 minutes): Fomantis, Lurantis and its totem are Grass/Bug; Zangoose is Normal/Bug (four type lines). No move, slot or wild list changed: Bug players meet both in Hoenn's own tables and at the exchange. exchange.h rerun; gym_tms.h unchanged; new test in rules.c, seen to fail without the retype.
- 2027-01-01, the orchestrator: reviewer set to 'balance.reviewer-23' (it was '-').
- 2027-01-01, balance.reviewer-23: verdict accept for commit 88b7f440b9d1cdf35f4d6170140d95b7408f0e76: The machine's reviewer: accept after 0 fix rounds.
- 2027-01-01, qa-release: verdict ready for commit 137b041ae6c3cdeffec08292ae431332122e429a: QA of the joined batch (137b041a): ready. Types and moves read from the species files match the ticket on every stage and form; nothing changed that no ticket names; the shared test fails when one species' type is put back; generated tables match their scripts; whole make check 5849 of 6287 with skips unchanged; smoke 55 of 55. The ticket's simulator lines are not made yet.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 3104a1930d4b2589ddeab252acc46253b0ee6d89: QA at 3104a193 (agents/work/ideas-1/reviews/qa-variety15.md): ready. make exit 0; make check 6300 tests, 5862 passed, no FAILED; smoke 55/55; story check DRAGON STEEL GROUND 3/3 clean; types and claimed moves read from the built ROM. Not met and kept open: the simulator lines under 'Accepted when', where this ticket names them.
