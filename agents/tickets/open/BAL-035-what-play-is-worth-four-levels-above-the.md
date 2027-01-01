---
id: BAL-035
team: balance
owner_team: balance
title: What play is worth four levels above the League's aces: the one number the pick lacks that needs no build
status: approved
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: small
seen: 1
found_by: The balance lead, round ideas-1
evidence: agents/results/ideas-1/next-steps.md, lines 39 to 47 (the column four above has 'not run' for weak and strong hands); agents/results/rounds/league-above/jobs/league-above-weak/record-try1.json (the line the queue ran: 720 fights in 14.1 minutes); app/src/monotype/sim.c, lines 233 to 234, and agents/sim/README.md, line 128 (`boss_items=0` empties every held item, the Mega Stones too); agents/results/bosses_r5b.csv; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md; agents/results/ideas-1/qa-balance-and-engineering.md
depends_on: -
paths: agents/results/rounds/
assignee: orchestrator
reviewer: -
tests: the queue's records of both lines (720 fights); python3 tests/docs_check.py
tokens: 0
---

## What
Four levels above the aces only average hands were fought: 94 of 100. A team at 100 stands on average four above a League whose top is 100 (the proposal before this one), so this is the number that says whether such a League asks for decisions: how far weak and average hands lie apart there. At the aces' level they lie 29 points apart, eight above 7.

A second number was asked for in the first form of this proposal and is taken out: what the League's held items are worth. The switch that takes them away takes the five Mega Stones too, so it would measure the Megas together with the berries and orbs and could not say what an item on the ten empty Pokemon adds. It cannot be had without a tool change; the tools team is asked for a value of the switch that leaves the Mega Stones.

## Expected outcome
The owner sees, before picking a League, what play adds four levels above the aces, beside what a loss in the League made players repeat. Nothing of the game changes; all 18 types are fought.

## Proposed change
One simulator job of two lines on the build that `dev` has, on the owner's dated yes, never beside a build. The lines have the form of the stored job `league-above-weak`, with one step in place of two:

`uv run agents/sim/sim.py -j 4 --mode controlled --bosses SIDNEY PHOEBE GLACIA DRAKE WALLACE --types NORMAL FIGHTING FLYING POISON GROUND ROCK BUG GHOST STEEL FIRE WATER GRASS ELECTRIC PSYCHIC ICE DRAGON DARK FAIRY --advice partial --delta 4 --skill weak -n 4`

and the same with `--skill strong`; the queue adds `--out` and `--summary` in the job's folder. That is 360 fights a line (5 bosses, 18 types, 4 teams), 720 in all, about 13 to 15 minutes on four cores by the stored jobs' own records, no tokens. The planner prints no such line: it has no argument for the hands or for a step above the ace (the first review ran the call of the first form and got 4,860 fights at and below the ace). The base is the stored row of average hands four above with partial advice (540 fights); if the build is no longer the one of round.json, it is fought again with `--delta 4 -n 6` and no `--skill`, about 9 minutes.

Beside the job's table, at no cost: the League counts of the played games (53 runs, 20 lost at least once, a median of 4 fights more, losses by room), marked as agents on the League before Dec 29.

Not in it: five rooms in a row, which the simulator has not fought so far, and the items number named above.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Both review must-fix points are put right (the item switch is dropped; the sim.py call is written out). The call matches the stored job league-above-weak with one level step: 360 fights a line, 720 in all; the planner has no argument for hands or a step above the ace. needs_owner yes. Should-fix before the yes: Accepted when edits agents/work/ideas-1/next-steps.md, which paths (agents/results/rounds/) do not hold. The number is fought again if the base is moved; it is cheap.

## Accepted when
The table of next-steps.md, 'Measured already', has no 'not run' left in its column four above, each new figure stands with its fights and its median turns, the played games' League counts stand beside it, and the round's record names the build that fought them.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-balance.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'the queue's records of both lines (720 fights); python3 tests/docs_check.py' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2027-01-01, the orchestrator: assignee set to 'orchestrator' (it was '-').
- 2027-01-01, orchestrator: Fought on Jan 1, 2027 through the queue on the build of dev (ROM b7b9354a), two jobs of 360 fights, 6.0 and 5.4 minutes, no tokens: four levels above the League's aces, weak hands win 75.3 of 100 (271 of 360, one draw), strong hands 96.4 (347 of 360); the stored row of average hands is 94. So weak and average hands lie 19 points apart there, average and strong 2. By room, weak hands: Sidney 81, Phoebe 72, Glacia 76, Drake 76, Wallace 71. Weakest types in weak hands: Grass and Water 60, Fighting and Psychic 65, Bug and Flying 70; in strong hands Fighting 80, Normal 90. The average row was not fought again on this build (the build is not that of the stored round): that comparison mixes two builds. Records: the round league-four, in the dev checkout, not yet on dev.
- 2027-01-01, orchestrator: The average row fought again on the same build (540 fights, through the queue, no tokens): 94.4 of 100 (510 of 540), the same as the stored 94. So on one build, four levels above the League's aces: weak hands 75.3, average 94.4, strong 96.4. Weak and average lie 19 points apart; average and strong 2.
