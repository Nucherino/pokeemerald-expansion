---
id: ANI-036
team: animation
owner_team: art
title: A critical hit can be seen and heard when it lands
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: small
seen: 1
found_by: The art lead (ui, sprites, animation), round ideas-1
evidence: agents/results/ideas-1/audit/animation-2-grass-to-water.md, findings 1 to 3 and "The battle's other feedback"; agents/results/ideas-1/research/animation-weight-and-pace.md, "Critical, miss, immunity, foe's super effective"; agents/tickets/archive/BUG-013-at-full-friendship-your-pokemon-crit-eve.md; docs/DESIGN.md, "Hits you can feel, music that turns" and "Friendship helps in battle"; app/src/monotype/feel.c, its head and MonotypeMegaBeat; app/src/battle_move_resolution.c, CancelerEffectivenessSound and CancelerHitAnimation; agents/results/ideas-1/review-art.md; agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/src/monotype/feel.c, app/include/monotype.h, app/src/battle_move_resolution.c, tests/unit/monotype.c, docs/DESIGN.md
assignee: coder-6
reviewer: merge.reviewer
tests: make -j4; make check -j4; uv run tests/play/smoke.py; clips at both battle speeds looked at
tokens: 0
---

## What
A critical hit has no sign of its own: only the line "A critical hit!" after the HP bar has drained. No sound, no flash, no movement. Read in the code and not seen, because the picture sheets use a fixed seed.
It is frequent here. At full friendship a Pokémon of the player's lands one on about every other attack (docs/DESIGN.md, "Friendship helps in battle"). Players of two round-4 games counted 7 of 10 and about 10 of 14, and the rule was kept (BUG-013, rejected). So the event that most often decides a turn is the one the battle shows least. The player's super effective hit has had a jolt and a tint since ANI-030; the foe's super effective hit, a miss and an immunity have nothing either.
The battle engine draws no common hit mark. A mark of the hit is part of each move's own animation, and many moves have none; what the engine itself adds to every hit is the blink, the sound of effectiveness and the HP bar. So a sign for a critical hit cannot replace a mark, as the first draft said: it is added at the blink, over whatever the move drew.
It holds under A, B and C: it does not depend on the story, and a League that still asks for good decisions at level 100 is read by the player turn by turn.
What others do: nothing solid. The researcher's two searches and the reviewer's own found no hack with a sound or a flash for a critical hit, the base's release notes show none, and no guidance was found for a sign that shows this often. Pokémon Legends: Arceus adds a hop, which the one article read calls lazy <https://daily.pokecommunity.com/2022/07/10/battle-visuals-analysis-in-pokemon-legends-arceus>. No player's voice was found. So the form is open and a matter of taste.
The recorded rule this touches (docs/DESIGN.md, "Hits you can feel", the owner's pick): "nothing waits for it", and "A partner trainer's hits and the foe's have none".

## Expected outcome
The player knows at the moment of the hit, and not one line later, that their hit was a critical hit, in all types alike. No new text box, and in my pick no turn grows by a frame. Off when BATTLE SCENE is off, like the other pieces in feel.c. Whether the foe's critical hit shows the same sign is the owner's choice, because it widens the recorded sentence that the foe's hits have none.

## Proposed change
Three options, shown as clips at both battle speeds.
A, the usual practice in action games: a sharper hit sound and a stop of 3 seen frames at the impact. The stop changes "nothing waits for it".
B, my pick: a sound and a short burst with a white edge, drawn on the target at the blink, over whatever the move drew. No stop, no flash of the screen and no shake, so it is never taken for the super effective jolt and adds no flicker. The sound is one of the base's own and plays on the second sound player, as the Mega's thud does, because the sound of effectiveness plays on the first at the same moment. The burst uses the base's own impact picture with a palette made in code, so no new art; it needs room for one small sprite and one sprite palette at the blink, which was not checked. A burst picture drawn for this would be new art and a wish for the owner or an artist.
C: the line "A critical hit!" moves before the HP bar drains, and nothing else changes.
The foe's side, asked with any of the three: I would show the sign for the foe's critical hit on the player's Pokémon too, because it tells what happened and is no reward, unlike the jolt. That changes the recorded sentence, so it is built only on the owner's word; without it, B is for the player's hits only.
Where it stands with the other signs: the one order written in the proposal on strong moves. The burst and the sound move nothing, so they may run with the jolt and with the push.
Why B: it differs from the sign that exists and bends no rule on the player's side. A alone may be missed with the sound off and needs the rule changed. C only moves text.
Cost: small to normal. One more case in feel.c at the place where the jolt starts; the sprite and its palette loaded and freed there.
Risks: at every other attack the sign must be light or it tires; at FAST it shows half as long, so its length is set by the clip at FAST; a critical and a super effective hit together (the pair is looked at for comfort); moves that hit several times (first critical strike only); no free sprite palette at the blink. The team cannot hear: only a person can judge the sound.
First: engineering's read of the free sprite palettes and tiles at the blink. Not in this proposal: the same pieces for the foe's super effective hit and for an immunity, once this one is seen.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right. The friendship 'about every other attack' line, BUG-013's figures and the lack of a common hit mark hold. Changes DESIGN's 'nothing waits for it' if option A is chosen.

## Accepted when
The test that fails without the change, in tests/unit/monotype.c: a counter beside the ones feel.c keeps for the jolt and the Mega's thud goes up by one on the player's critical hit, stays on a normal hit, on the foe's critical hit (unless the owner asks for it) and with BATTLE SCENE off, goes up once for a move that strikes several times, and the turn takes exactly as many frames as before.
The owner has seen and heard a clip of a critical hit, one with a super effective hit at once, and one at BATTLE SPEED FAST.

## Decided
2027-01-01: complete. On dev since the tenth landing. The owner heard the sign in clips with the game's sound on Jan 1, 2027: 'The clips look good both crit and fast pace have my approval.'


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-art.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'make -j4; make check -j4; uv run tests/play/smoke.py; clips at both battle speeds looked at' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2027-01-01, the orchestrator: assignee set to 'coder-6' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-6: built as option B (the player's critical hits only), commit d4ed47f5 on t/ANI-036: a burst and a chime at the blink (feel.c, monotype.h, one call in battle_move_resolution.c, four tests, DESIGN.md). The chime plays at double tempo so that it ends inside the blink. make ok; make check 5840 of 6278 passed, 0 failed; smoke 55/55 (with the main checkout's emulator). Without the change 3 of the 4 sign tests fail. Clips at both speeds are in the session's scratch folder. Nobody has heard the chime; the whole story check was not run.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'animation.reviewer' (it was '-').
- 2027-01-01, animation.reviewer: verdict accept for commit d4ed47f5db25c7c27ef29fa4b279e3af61ad72b2: accept, for d4ed47f5. The 4 sign tests pass; my own cases hold (no sign on a super effective hit alone, on the foe's or the partner's critical hit; one sound and two bursts for Surf in doubles; tiles and palette freed). Only the ticket's five paths changed. For the merge: app/README.md's line on feel.c misses the critical hit's sign. The inspector's two points (the move menu's tab sliding out, the red flash of ANI-030) are not faults of this change.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: QA of the batch at its tip: three of four sign tests fail without the call; the frame test fails when the chime is slowed and passes as built. The owner still has to see and hear the clips. Report: agents/work/ideas-1/reviews/qa-batch11.md
- 2027-01-01, orchestrator: The owner, Jan 1, 2027, about 10:30 UTC, after six clips with the game's own sound (a critical hit plain, super effective and at BATTLE SPEED FAST; Flash Cannon at both speeds; a minute of battle at FAST): 'The clips look good both crit and fast pace have my approval.'
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer' (it was 'animation.reviewer').
- 2027-01-01, merge.reviewer: verdict accept for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: The reviewed change read again in the merged state: feel.c, monotype.h and battle_move_resolution.c are the same at d4ed47f5 and 753649e2; the four tests of the critical hit's sign have the same names and bodies; every line the ticket added to the test file and to docs/DESIGN.md is there, and the later edits to DESIGN.md (Gyms, the tag battle's party screen) do not touch them. No build or test run: a reading.
- 2027-01-01, the orchestrator: review to complete. On dev since the tenth landing. The owner heard the sign in clips with the game's sound on Jan 1, 2027: 'The clips look good both crit and fast pace have my approval.'
