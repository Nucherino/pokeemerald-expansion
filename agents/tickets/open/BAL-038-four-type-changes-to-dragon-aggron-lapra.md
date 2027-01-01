---
id: BAL-038
team: balance
owner_team: balance
title: Four type changes to Dragon: Aggron, Lapras and Tropius, with Gyarados left out
status: implementing
resume: -
priority: high
needs_owner: yes
owner_yes: 2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed' And, Jan 1, 2027, about 18:00 UTC: 'Winona gets jumpluff, Juan gets Empoleon' and 'Yes add app/src/monotype/trials.c to BAL-038's paths' [the owner's own words]
size: hard
seen: 1
found_by: The balance encounter analyst, round ideas-1: variety
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
depends_on: -
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md, app/src/data/trainers.party, app/src/monotype/trials.c
assignee: senior-coder-5
reviewer: -
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
The owner allowed a type to be dropped where another hack did it. In this build Mega Aggron is Steel/Rock and Mega Gyarados Water/Flying, so each Mega follows its base. Lapras is open, the owner has not answered: my pick is Ice/Dragon, which departs from the cited hack. Gyarados is recommended to stay: Wallace's Mega Gyarados would lose its 4x Electric weakness and its Rock weakness against every type, and the precedent is not verified.
Steven fights beside the player at the Space Center with Aggron and Dragon Claw. Three base tests break as read, not run: tests/unit/battle/effectiveness.c (line 11), move_effect_secondary/salt_cure.c (lines 59 and 83), move_effect/revelation_dance.c (line 114); more may. Water's and Ice's gym advice name Lapras.

## Expected outcome
Dragon gains 3 families. Rock goes 47 to 46, Flying 53 to 52, Water 69 to 68 (with my pick). Ice is not lowered.

## Proposed change
Aron, Lairon, Aggron, Mega Aggron: Steel/Dragon; Dragon Tail 15 and Dragon Claw 34 by level.
Lapras and its Gigantamax, the owner picks one of three. A (my pick): Ice/Dragon; Dragon Breath 15 and Dragon Pulse 35; it leaves Water's list (stretch 5); Juan's pair Lapras (Dragon players) is swapped for a Water Pokémon; Water 68, Ice 46. B (as in Radical Red): Water/Dragon; Glacia's Lapras is swapped for an Ice Pokémon; Water 69, Ice 45. C: Lapras stays Water/Ice and Silicobra takes its place as Ground/Dragon (4x Ice weakness; Dragon Tail 15 and Dragon Rush 36 added; Ground players' runs change); Water 69, Ice 46. Dragon is 45 in all three.
Tropius: Grass/Dragon; Dragon Breath 15 (Outrage 46 stays). Winona fields another Flying Pokémon in its place, first fight and rematch.
Gyarados: no change. If the owner wants it: Water/Dragon for the line and the Mega, Dragon Breath 15 and Dragon Tail 18 on Magikarp, Dragon Breath 15 on Gyarados, and Tynamo is dropped from the Dragon ticket.

## Accepted when
The changed lines have the new types on every stage, Mega and Gigantamax form and two damaging Dragon moves by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change, and checks that the dropped type is gone. The two tests that use Lapras as a Water pick and the three base tests are changed with it. No Leader or Elite Four member fields a Pokémon outside their type. The owner has picked the Lapras way and Winona's replacement. Glacia, Winona (both), Juan (both, Dragon), Steven, the Space Center tag fight (Maxie and Tabitha, Steven beside the player), Steel's second guardian and the runs of Grass are measured by the simulator on the owner's dated yes. The whole `make check -j4` passes. The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from proposals-variety.md.
- 2027-01-01, orchestrator: The owner's words of Jan 1, 2027 cover part of this ticket: 'The first three of each, each with two moves of its new type added by level' and 'Allow a type to be dropped where another hack did it (Lapras, Tropius, Aggron or Gyarados as part Dragon), as you once allowed for Empoleon.' The ticket holds more than those words name (Lapras's pair, Tynamo in Gyarados's place, more than three lines for Ice), so no yes is recorded until the owner has seen the list.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, orchestrator: the owner's yes taken back: "2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'". Reason: The owner, Jan 1, 2027, asked 'May I change that one path entry, from tests/unit/monotype.c to tests/unit/monotype/, on the tickets that carry your yes?': 'Yes you may change the path entry'. The test file was split by area (TLS-306); nothing else of the ticket changes, and the yes is recorded again with its own day and words.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md, app/src/data/trainers.party' (it was 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md, app/src/data/trainers.party').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed'"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'senior-coder-2' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, orchestrator: Built on a cloud machine of its own, side by side with the other variety tickets from one start, on the owner's word of Jan 1, 2027 ('Yes run the variety tickets side by side'); one senior coder joins them. The ticket tool lets only one of tickets that share a path stand as implementing, so this ticket's state follows when its report is in.
- 2027-01-01, senior-coder-2: The builder's machine stopped in step 5 and published two of three lines (branch claude/build-slot-2, 15c534d6, 13 minutes, not reviewed): Lapras Ice/Dragon with its Gigantamax (Dragon Breath 15, Dragon Pulse 35), out of Water's list; Aron, Lairon, Aggron and the Mega Steel/Dragon (Dragon Tail 15, Dragon Claw 34). Waiting for the owner: Winona's replacement for Tropius (the ticket said it was picked; no record names one); Juan's replacement for Lapras (the builder put in Dewgong on its own); and whether app/src/monotype/trials.c may join the paths for one line of the guardians' table (Aggron: Iron Head), without which the Aggron line fails the guardians' test at level 48. Found: Winona's rematch ace Altaria is Dragon/Fairy in this build, so that team was off type before; five more base tests needed another species; showcase/index.html names Aggron as Steel/Rock.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed' And, Jan 1, 2027, about 18:00 UTC: 'Winona gets jumpluff, Juan gets Empoleon' and 'Yes add app/src/monotype/trials.c to BAL-038's paths' [the owner's own words]"
- 2027-01-01, the orchestrator: implementing to approved.
- 2027-01-01, the orchestrator: the owner's yes taken back, approved to proposed: "2027-01-01: The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed' And, Jan 1, 2027, about 18:00 UTC: 'Winona gets jumpluff, Juan gets Empoleon' and 'Yes add app/src/monotype/trials.c to BAL-038's paths' [the owner's own words]". Reason: The owner allowed one more path on Jan 1, 2027: 'Yes add app/src/monotype/trials.c to BAL-038's paths'. The yes is recorded again with the wider paths.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md, app/src/data/trainers.party, app/src/monotype/trials.c' (it was 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md, app/src/data/trainers.party').
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, in answer to 'Should Lapras become Ice/Dragon, Water/Dragon or stay Water/Ice?' and 'May I record your yes on BAL-038 and BAL-040 to BAL-046 as the plan lists them?': 'Lapras Ice/Dragon, and yes to all eight tickets as listed' And, Jan 1, 2027, about 18:00 UTC: 'Winona gets jumpluff, Juan gets Empoleon' and 'Yes add app/src/monotype/trials.c to BAL-038's paths' [the owner's own words]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'senior-coder-2' (it was 'senior-coder-2').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, orchestrator: The owner's answers of Jan 1, 2027, about 18:00 UTC: 'Winona gets jumpluff, Juan gets Empoleon' (Jumpluff in Tropius's place for Winona; Empoleon in Lapras's place for Juan, so the Dewgong the first builder put in on its own goes out) and 'Yes add app/src/monotype/trials.c to BAL-038's paths' (one line: Aggron, Steel's second guardian, gets Iron Head, so that Steel/Dragon passes the guardians' test at level 48). The paths are widened; the yes is recorded again.
- 2027-01-01, the orchestrator: assignee set to 'senior-coder-5' (it was 'senior-coder-2').
- 2027-01-01, orchestrator: A second builder (senior-coder-5) finishes the ticket on a machine of its own, from the session branch as it is now (the seven joined variety tickets in it). The first builder's partial work (claude/build-slot-2, 15c534d6: Lapras Ice/Dragon, the Aggron line Steel/Dragon, Dewgong for Juan) is read as material; Dewgong goes out for Empoleon.
