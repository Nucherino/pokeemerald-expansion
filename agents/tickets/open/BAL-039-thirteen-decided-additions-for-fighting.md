---
id: BAL-039
team: balance
owner_team: balance
title: Thirteen decided additions for Fighting, Steel, Ice, Dark and Fairy
status: review
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: The owner, Dec 31, 2026: 'You can second types on catchable species. Also the nine retypes and four free additions.' The four additions without a retype and the nine retypes of species nobody catches are this ticket's thirteen.
size: hard
seen: 1
found_by: The balance encounter analyst, round ideas-1: variety
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
depends_on: -
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md
assignee: senior-coder-3
reviewer: balance.reviewer-27
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
The four additions without a retype and the nine retypes of species nobody catches were allowed on Dec 31. Six of the nine have no damaging move of the new type by level.

## Expected outcome
Fighting 47 to 52, Dark 49 to 52, Fairy 45 to 48; Steel and Ice each gain 1.

## Proposed change
List slots (today's stretch): Flamigo 8, Hisuian Sneasel 8, Aqua Tauros 4 (Fighting); Hisuian Sliggoo 6 (Steel); Panpour 6 and Pansage 7 (Fighting, Low Sweep 13, Brick Break 28); Finneon 8 (Ice, Icy Wind 13, Ice Beam 33); Patrat 4, Yungoos 6, Basculin 7 (Dark, moves already there; Watchog and Gumshoos raised to 450; totem Gumshoos takes Dark too; Basculin means Red and Blue Striped only, White-Striped Basculin and Basculegion stay Water and Water/Ghost). Fairy: Cherubi 4 (Draining Kiss 13, Dazzling Gleam 30; Sunshine form too), Gossifleur 6 (Disarming Voice 10, Dazzling Gleam 30), Alomomola 7 (Draining Kiss 13, Play Rough 33).
Normal and Grass players get some of these from the exchange aides, so their runs change too.

## Accepted when
Each of the nine retyped lines has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. The same test, or one beside it, checks that the four additions without a retype are in their stretch lists and show there. The runs of Normal and Grass are measured by the simulator on the owner's dated yes.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from proposals-variety.md.
- 2027-01-01, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner, Dec 31, 2026: 'You can second types on catchable species. Also the nine retypes and four free additions.' The four additions without a retype and the nine retypes of species nobody catches are this ticket's thirteen."
- 2027-01-01, orchestrator: the owner's yes taken back: "2026-12-31: The owner, Dec 31, 2026: 'You can second types on catchable species. Also the nine retypes and four free additions.' The four additions without a retype and the nine retypes of species nobody catches are this ticket's thirteen.". Reason: The owner, Jan 1, 2027, asked 'May I change that one path entry, from tests/unit/monotype.c to tests/unit/monotype/, on the tickets that carry your yes?': 'Yes you may change the path entry'. The test file was split by area (TLS-306); nothing else of the ticket changes, and the yes is recorded again with its own day and words.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype/, tests/unit/battle, docs/DESIGN.md' (it was 'app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md').
- 2027-01-01, orchestrator: the owner's yes of 2026-12-31 recorded: "The owner, Dec 31, 2026: 'You can second types on catchable species. Also the nine retypes and four free additions.' The four additions without a retype and the nine retypes of species nobody catches are this ticket's thirteen."
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'senior-coder-3' (it was '-').
- 2027-01-01, the orchestrator: assignee set to 'senior-coder-3' (it was 'senior-coder-3').
- 2027-01-01, orchestrator: Built on a cloud machine of its own, side by side with the other variety tickets from one start, on the owner's word of Jan 1, 2027 ('Yes run the variety tickets side by side'); one senior coder joins them. The ticket tool lets only one of tickets that share a path stand as implementing, so this ticket's state follows when its report is in.
- 2027-01-01, senior-coder-3: Built on a machine of its own (branch claude/build-slot-3, fae81e1c, 148 minutes): nine lines have their new second type on every stage with two level-up attacks of it; Watchog and Gumshoos total 450; the ticket's kinds are in the wild picks of Fighting, Steel, Ice, Dark and Fairy; exchange.h and gym_tms.h are the full output of their scripts; gym_advice.h takes only the four rows this ticket changes. The reviewer ran the whole make check and the story check on the commit. Found, not fixed: Fighting's TM after a loss to Juan goes from Close Combat (77 of 100 kinds learn it) to Energy Ball (17 of 100) by the script's rule, which takes a super effective TM once a sixth of the kinds learn it; the showcase's data holds species types and was not made again; the simulator runs for Normal and Grass of the last 'Accepted when' line are not made; the rival's and Wally's teams draw from the changed lists and are not measured.
- 2027-01-01, the orchestrator: reviewer set to 'balance.reviewer-27' (it was '-').
- 2027-01-01, balance.reviewer-27: verdict accept for commit fae81e1cf84c29f4f1e54311e56d2a933f978322: The machine's reviewer: accept after 0 fix rounds, no must-fix.
- 2027-01-01, qa-release: verdict ready for commit 137b041ae6c3cdeffec08292ae431332122e429a: QA of the joined batch (137b041a): ready. Types and moves read from the species files match the ticket on every stage and form; nothing changed that no ticket names; the shared test fails when one species' type is put back; generated tables match their scripts; whole make check 5849 of 6287 with skips unchanged; smoke 55 of 55. The ticket's simulator lines are not made yet.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 3104a1930d4b2589ddeab252acc46253b0ee6d89: QA at 3104a193 (agents/work/ideas-1/reviews/qa-variety15.md): ready. make exit 0; make check 6300 tests, 5862 passed, no FAILED; smoke 55/55; story check DRAGON STEEL GROUND 3/3 clean; types and claimed moves read from the built ROM. Not met and kept open: the simulator lines under 'Accepted when', where this ticket names them.
