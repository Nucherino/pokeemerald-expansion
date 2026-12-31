---
id: ANI-037
team: animation
owner_team: art
title: Battles keep their pace in a longer game: the fast setting is checked and shown early, and five long clips are cut
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: normal
seen: 1
found_by: The art lead (ui, sprites, animation), round ideas-1
evidence: agents/results/ideas-1/research/animation-weight-and-pace.md, "Read this first" and "Pace"; agents/results/ideas-1/audit/animation-1-bug-to-ghost.md, finding 4; agents/results/ideas-1/audit/animation-2-grass-to-water.md, finding 7; agents/results/ideas-1/audit/animation-3-every-other-move.md, "What repeats", point 4; agents/results/ideas-1/research/ui-2-look-and-comfort.md, part 5; agents/results/ideas-1/checks.md, "What every lead should know first" and "animation-weight-and-pace.md"; app/data/battle_anim_scripts.s, gBattleAnimMove_ShockWave, PikaPapowShockWave, gBattleAnimMove_ShadowSneak and gBattleAnimMove_IcyWind; app/src/main.c, line 202; agents/results/ideas-1/review-art.md; agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/data/battle_anim_scripts.s, app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/mentor_text.h, tests/unit/monotype.c, tests/play/story_check.py, tests/play/anim_sheet.py
assignee: -
reviewer: -
tests: make -j4; make check -j4; python3 tests/tools_check.py; sheets of tests/play/anim_sheet.py before and after looked at
tokens: 0
---

## What
Some clips are long for what the move is. Icy Wind runs 5.5 seconds for power 55 and stands 19 times in the mentors' TM lists. Shadow Sneak, a move that strikes first, takes 3.3 seconds (151 uses in round 4). Shock Wave 4.2 (135 uses, an early TM), Draining Kiss 5.4 (99), Flash Cannon 6.3 (165), Blizzard 7.1, Powder Snow 5.8 for power 40. Ten of the first 90 moves run 4.0 seconds or more, and 30 of the other 571 are classed "timing". Measured from the GIFs at normal speed.
It holds under A, B and C: a team of six needs 72 to 105 more trainer fights to reach level 90 (campaign-brief.md), whichever direction, so every second is paid more often.
The game already has BATTLE SPEED: NORMAL or FAST in its options; FAST runs each frame of a battle twice. Neither audit used it and nobody ran it in this round. The same option in Modern Emerald (resetes12's hack, the option by aloven) <https://github.com/resetes12/pokeemerald/pull/142> needed guards against three faults: cries skipped, the capture fanfare out of step, presses counted twice. This game guards the presses; no guard for cries or capture was seen in the lines read. That is a check to make, not a known fault. That FAST about halves a clip is by construction; waits for a sound or a cry need not halve (checks.md).
What the scripts of the named moves show (read by the reviewer and by me). Shock Wave's strike is one piece of script shared with Pika Papow at one level of friendship, which ANI-008 tuned to end on its hit. Shadow Sneak's wait of 48 frames is the running time of its white shadow, which is given the same 48. Icy Wind's wait of 55 frames is the time its snowballs travel (72 frames each). So a wait cannot simply be taken out: the effect and its wait are shortened together. Draining Kiss and Flash Cannon were not read.
What players say is thin: one request for fewer delays in Modern Emerald was closed when its 2x option came (1 voice); a poll of 2011 on the official games had 46 of 58 keep animations on. The owner's research paper counts speed controls among the comforts a long game needs (P1.2). Across the three hacks of the evening's paper, not yet checked by a second agent, the weak point of a comfort is finding it (one Emerald++ player could not find a switch; download pages of Emerald Seaglass still get asked how to turn its options on).

## Expected outcome
A player who wants pace learns of the switch in the first minutes, and it is known what FAST does to cries, fanfares and a capture. Five named clips reach a named length at NORMAL: Shadow Sneak from 3.3 seconds to 2.8 or less, Shock Wave from 4.2 to about 3.5, Icy Wind from 5.5 to about 4.5, Draining Kiss from 5.4 to about 4.5, Flash Cannon from 6.3 to about 5.0. These are my estimates from the scripts read; the trial build gives the true figure, and a clip that cannot lose half a second without losing its effect is left as it is and said so. Nothing more is promised: other weak moves stay longer than strong ones of their type (Smog 5.8 seconds against Gunk Shot 4.7; Icicle Spear 8.1 against Blizzard 7.1; Freeze-Dry 5.5 against Ice Beam 4.3) and would be tickets of their own. All types alike; no fight's result changes.

## Proposed change
Three steps, each of which stands alone.
Step 1, a check with two halves. The frames: tests/play/anim_sheet.py films at NORMAL only, so it needs a switch to film with FAST on (the tools team); then ten clips, a capture, a level-up and a Mega Evolution are filmed and what goes out of step to the eye is listed. The sound: the sheets record none, so a person listens. I ask the owner for ten minutes with the built game at FAST and a list of five things to hear (a cry at sending out, a cry at fainting, the capture fanfare, the level-up fanfare, a Mega Evolution), unless the tools team finds that the emulator can write its sound to a file. What the check finds are bug tickets (their place would be app/src/main.c and the battle's sound waits).
Step 2, how the player learns of the switch; three options. A, the usual practice: it stays in the options and the showcase names it. B, my pick: the mentor's first meeting gets one sentence that names the options for text and battle speed, written once in the generator (app/dev_scripts/monotype_mentor_text.py, which writes app/src/monotype/data/mentor_text.h) for all 18 types. C: FAST is the setting a new game starts with; that changes a default for everybody on a setting nobody has checked.
Step 3: the five clips are shortened, each in a trial build of its own with sheets before and after, and the owner picks from the clips. Shadow Sneak: the white shadow's time and its wait go down together. Icy Wind: the snowballs' travel and the wait go down together, or the gain is taken from the fade of the background in and out. Shock Wave: either the cut is made in the shared strike and Pika Papow's sheet is made and looked at too, so that it still ends on its hit, or Shock Wave gets a copy of the strike and Pika Papow is not touched; the trial says which. Draining Kiss and Flash Cannon: the script is read first.
Why B in step 2: A is what leaves players asking; C changes the feel for everybody.
Cost: step 1 one pass on the built game by the orchestrator while no other emulator runs, a small tool change and ten minutes of the owner's; step 2 small; step 3 small for each move.
Risks: a shorter effect can put a sound out of step; the foe's use of the same move changes too, which is meant; Pika Papow.
First: step 1 before the others; the text team for the sentence.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right. Clip times, delays, the shared Shock Wave strike and the Icy Wind TM count match. Add on filing: tests/play/anim_sheet.py films normal speed only and step 1 needs a FAST switch there, but it is not in paths. A new mentor sentence must respect ShortenMentorScene, which drops a fourth box in Oldale.

## Accepted when
Step 1: the list marks each event as in step or not, to the eye and to the ear, and says who looked and who listened.
Step 2, the test that fails without the change: the story check finds the words BATTLE SPEED in the first mentor scene of every one of the 18 types, and the unit test that measures the mentors' text boxes still passes. The sentence has been seen in its text box in a picture.
Step 3, the test that fails without the change: for each cut move the frame count the sheet prints is at or under the figure named in its ticket. The compare sheet of each has been looked at, Pika Papow's with Shock Wave's, the frames before and after are listed, and the tests "Move Animations don't leak" pass.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-art.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'make -j4; make check -j4; python3 tests/tools_check.py; sheets of tests/play/anim_sheet.py before and after looked at' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
