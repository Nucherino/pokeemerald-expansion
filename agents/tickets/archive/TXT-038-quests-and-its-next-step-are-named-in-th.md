---
id: TXT-038
team: text
owner_team: player-experience
title: QUESTS and its Next Step are named in the first hour
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: small
seen: 1
found_by: The player-experience lead (text), round ideas-1
evidence: agents/results/ideas-1/audit/text-2-game-words.md, finding 1 (app/data/scripts/monotype_trials.inc, line 282; app/data/maps/EverGrandeCity/scripts.inc, line 76; app/data/scripts/monotype_quests.inc, line 20), with the correction in agents/results/ideas-1/checks.md; the review, which accepts it, agents/results/ideas-1/review-player-experience.md (until the round ends agents/results/ideas-1/review-player-experience.md); agents/results/ideas-1/research/text-writing.md, findings 10 and 11; agents/results/ideas-1/research/ui-2-look-and-comfort.md, part 5 (one voice, not yet checked by a second agent); agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h, app/include/constants/monotype_lines.h, app/data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc, tests/unit/monotype.c, tests/play/story_check.py, docs/STORY.md
assignee: coder-5
reviewer: merge.reviewer
tests: make -j4; make check -j4; the story check's step for the lab; python3 tests/docs_check.py
tokens: 0
---

## What
What is missing. The quest log holds the next step of the story for every one of its steps, the mentor, the field moves, the trials and the legends. The menu shows QUESTS from the first Pokémon, and no scene of the first hours names it. The word is spoken in the mentor's call after the third Badge (Your QUESTS list has the details.), by the League's official after the eighth, and in the notice of a side quest the player happens to accept. The checker confirms the three places and corrects the audit's word never: not early, but not never.

How sure of the effect. Not at all. Round 4's AI players got the Next Step line from their tools, so no round has shown whether a player finds the log alone. That is a guess until a person plays or a play round hides that line from the players' tools.

What other hacks do, and what players say. In Syvin, a small fan game without a log, four players were stuck or asking within about a week (one of them about an item and not about the way, by the reviewer's reading) and one asked for a quest system: https://eeveeexpo.com/syvin/ . Solar Eclipse lets the player phone the rival for the next step: https://eeveeexpo.com/threads/9048/page-2 . One designer refuses logs because they turn a story into a checklist. A precedent the researcher missed and the review found: Pokémon Unbound hands the player its Mission Log in an early scene of the story, from the player's mother ( https://unboundwiki.com/walkthrough/part-1/ , a fan wiki). This evening's paper on three Emerald hacks found a log in none of them and a checklist on paper in one; it reads this game's log as ahead of all three (one researcher, makers' documents, not yet checked).

Monotype and the 18 types. One sentence serves every type. The log matters more for a one-type run, since its steps for trials and legends differ by type, and more under A, B and C alike, since each adds steps that are not a Badge, and round 4's largest group of hints was asked at such steps.

## Expected outcome
A first-time player knows before the first Gym that the menu holds a page that says where to go next, and a returning player after a week away knows where to look.

## Proposed change
Three whole options for the owner.

Option 1, my pick: Professor Birch says it in the lab, in one box, where he already names the mentor. One sentence for all 18 types, written in the boss-text generator like his line on the mentor. Why: it is the place where the game already introduces its own additions, it is what Unbound does with its log, and it costs one line.

Option 2, the usual practice of games with a log: a notice without a speaker the first time the menu is opened or the first step is set (in the style of Added to QUESTS). No person's voice is touched; easy to press through. It would change app/data/scripts/monotype_quests.inc and not the files named above.

Option 3: the mentor says it in Oldale, each in their own voice. Warmest, and 18 lines to write and keep, in the scene that is already the longest of the mentor's (6 boxes, about 20 lines).

What option 1 touches, completed after the review: the generator and the header it writes, a new line id, the lab's script that shows the line, the story check and the story document. Stays as it is: Birch's line on the mentor and every other box of the lab.

Cost of option 1: a small coder ticket. Risk: one more box in the opening. First: nothing; it holds whatever direction is chosen.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** The review accepted it. The three places that say QUESTS, the Birch lab line and the generator paths hold. The Unbound Mission Log claim is true on the page I fetched, though its sources row records something else.

## Accepted when
- A unit test fails when no line of Professor Birch in the lab holds the word QUESTS for any of the 18 types; the existing test of every type line's fit covers its width. It fails today.
- The story check's lab scene reads the new box for at least two types and both rivals, and a picture of it was looked at.
- The width test passes with the longest player name.
- If the owner allows a play round whose tools hide the Next Step line, its players are counted: how many opened QUESTS before the first Badge.

## Decided
2027-01-01: complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-player-experience.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'make -j4; make check -j4; the story check's step for the lab; python3 tests/docs_check.py' (it was 'python3 app/dev_scripts/monotype_boss_text.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, the orchestrator: assignee set to 'coder-5' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-5: built on t/TXT-038 as 6982a1a3 (on top of TXT-042 and DOC-062). The box: 'PROF. BIRCH: Your menu has QUESTS.' / 'Next Step there says where to go.' The new test 'Monotype: Prof. Birch names QUESTS in the lab, for every type' fails before (EXPECT failed) and passes after. make -j4 ok; Monotype 159 of 159; make check exit 0 (5835 passed, 18 known failing, 18 assumptions failed, 393 to do); docs_check and tools_check clean. Story check not run: the step stands in the scene mentor_introduced for both rivals. A picture of the box for Fire was taken. Not done: the ticket's optional play round, which needs the owner's own yes.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, the orchestrator: reviewer set to 'text.reviewer' (it was '-').
- 2026-12-31, text.reviewer: verdict accept for commit 6982a1a38309a422c72fd236c7c8aaa2aeb12f3a: accept. No must-fix. The generator's output matches the committed files and the line count is right; QUESTS and Next Step are written as the menu and the log write them; the first line is exactly 34 characters. In a scratch copy the new test passes, and with the four product files at the parent commit it fails at line 1910; the width test passes; docs_check clean. Both yes and no paths of the lab's script reach the box once. Notes: the test reads the line's bytes between two labels, so it would not catch a jump that skips the line; a save already past the lab never hears it. Not run: the story check, a player, the whole make check. The inspector looked at the picture of the box for Fire: both lines inside the frame, no fault found, letters unsure at that size.
- 2026-12-31, orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 5d3430c91a0303080e16f25e7802a43552a73856: ready, in a checkout of its own at the batch's commit 5d3430c9 (on dev d09b3cd7): build ok; make check 5835 passed, 0 failed, 18 known failing, 18 assumptions failed, 393 to do; docs_check and tools_check clean; smoke 55 of 55; the lab's scene of the story check for Fire and Water 2 of 2. Not run: the whole story check, which is the landing's. The report of the batch's QA holds each ticket's own points.
- 2027-01-01, orchestrator: QA's note: the owner was shown the box's words and the alternative on Dec 31 and Jan 1 and has not answered on them; the option built is the lead's pick under the owner's yes to the ticket.
- 2027-01-01, orchestrator: The owner's word on the box, Jan 1, 2027: 'PROF. BIRCH: Lost? Open QUESTS in / your menu and read its Next Step.' The builder's alternative is the one to land; the first words are replaced in a second commit.
- 2027-01-01, coder-5: second commit e6dedd22: the box reads as the owner chose. Generator, boss_text.h and docs/STORY.md changed; the test and the story check's step needed no change. make -j4 ok; Monotype tests 159 of 159 with the width test; docs_check and tools_check clean; the lab's scene of the story check for Fire and Water 2 of 2. The whole make check was not run again.
- 2027-01-01, text.reviewer: verdict accept for commit e6dedd226a6dd6dcf491e41772393008a5c7fd43: accept, for e6dedd22. The generator's output matches; the text is exactly the owner's; STORY.md and the casing hold; only the ticket's paths changed. In a scratch copy the new test passes and fails without the script's line; the width test passes. The inspector looked at the new picture: both lines inside the frame, no fault found. Not run: the story check, the whole make check.
- 2027-01-01, qa-release: verdict ready for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: QA of the batch at its tip: the box is the owner's words exactly, seen on the story sheets; its test passes; the scenes are clean for all 18 types. Report: agents/work/ideas-1/reviews/qa-batch11.md
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer' (it was 'text.reviewer').
- 2027-01-01, merge.reviewer: verdict accept for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: Review of the merged state QA checked (753649e29b): the change its first reviewer accepted is there whole and unaltered; every other hunk on the ticket's paths is another ticket's: the unit tests of BAL-037, ANI-036, ANI-037 and UI-033; ANI-037 in the story check; the merge's sentence in docs/STORY.md. No merge between the accepted commit and this one has a combined hunk. Read only; no test was run for this word.
- 2027-01-01, the orchestrator: review to complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.
