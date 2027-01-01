---
id: BAL-042
team: balance
owner_team: balance
title: Poison variety: Shelmet and Tangela as second Poison types
status: approved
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
assignee: coder-37
reviewer: -
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Poison stands at 44. Grass players' Tangela gains a Psychic weakness, so their runs change.

## Expected outcome
Poison 46.

## Proposed change
Shelmet and Accelgor Bug/Poison (Shelmet adds Acid Spray 20), no slot. Tangela and Tangrowth Grass/Poison (Acid Spray 14, Sludge Bomb 36), slot 7: Hoenn's tables hold Tangela only on Mirage Island. Reserve: Carnivine.

## Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Accelgor's two Poison moves are at level 1 only, by the move reminder. The runs of Grass are measured on the owner's dated yes.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from proposals-variety.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, orchestrator: the owner's yes taken back: "2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'". Reason: The owner, Jan 1, 2027, asked 'May I change that one path entry, from tests/unit/monotype.c to tests/unit/monotype/, on the tickets that carry your yes?': 'Yes you may change the path entry'. The test file was split by area (TLS-306); nothing else of the ticket changes, and the yes is recorded again with its own day and words.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md' (it was 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-16' (it was '-').
- 2027-01-01, orchestrator: Built on a cloud machine of its own, side by side with the other variety tickets from one start (03a4c40b), on the owner's word of Jan 1, 2027; its state follows when its report is in.
- 2027-01-01, coder-16: The builder's machine stopped in step 5 and published half (branch claude/build-slot-1, 99b682b1, 24 minutes, not reviewed): Tangela and Tangrowth as second Poison types are built. Shelmet is not: it evolves only with a Karrablast in the party, which a Poison run cannot have, and the test that every evolution of a pick can be had fails on it. Waiting for the owner: how Shelmet evolves for Poison (the Linking Cord the shop sells, a level, or Shelmet left out).
- 2027-01-01, orchestrator: The owner's answer of Jan 1, 2027, about 18:00 UTC: 'Shelmet evolves with the linking chord': Shelmet becomes Accelgor with the Linking Cord the shop already sells. The first builder's work (Tangela and Tangrowth built, Shelmet not) is on claude/build-slot-1 (99b682b1).
- 2027-01-01, the orchestrator: assignee set to 'coder-37' (it was 'coder-16').
- 2027-01-01, orchestrator: A second builder (coder-37) finishes the ticket on a machine of its own, from the session branch as it is now. The first builder's partial work (claude/build-slot-1, 99b682b1: Tangela and Tangrowth) is read as material.
