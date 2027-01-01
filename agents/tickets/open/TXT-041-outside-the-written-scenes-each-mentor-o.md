---
id: TXT-041
team: text
owner_team: player-experience
title: Outside the written scenes each mentor opens in their own voice: one own first line for the Gym advice, the talk after a loss and the trial call
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The player-experience lead (text), round ideas-1
evidence: agents/results/ideas-1/audit/text-1-story-words.md, findings 2, 3 and 10, read with its part of agents/results/ideas-1/checks.md; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/results/ideas-1/review-player-experience.md); looked up for this correction: app/src/monotype/mentor.c lines 352 to 393 (the advice), app/data/scripts/monotype_mentor.inc lines 263 to 270 (the first box after a loss), app/data/scripts/monotype_trials.inc lines 265 to 296 (the calls), app/dev_scripts/monotype_boss_text.py line 497 (the storm line), agents/tickets/archive/TXT-031 (the owner, Dec 28); agents/results/ideas-1/research/text-writing.md, findings 5, 6 and 8; agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/mentor_text.h, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/include/monotype.h, app/data/scripts/monotype_mentor.inc, app/data/scripts/monotype_trials.inc, tests/unit/monotype/, tests/play/story_check.py, docs/STORY.md
assignee: -
reviewer: -
tests: python3 app/dev_scripts/monotype_mentor_text.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
What is wrong. Each of the 18 mentors sounds like one person in the six written scenes, the goodbye and the practice fight (the checker's correction of the audit). Four other talks are one text for all 18, with only the name filled in: the advice before Gyms 2 to 8, the talk after a lost Gym or rival fight, the two trial calls, and the line in the storm. Jasmine, Karen and Lt. Surge say the same sentences. In 5 of 126 games of round 4 an AI player reported the name before the talk after a loss as a wrong name (LT. SURGE: WINONA's team is FLYING-type). The audit reads that as a speaker who is not remembered; it does not show that people would be confused. How often a player hears the shared texts was not counted: an advice can be heard once, the talk after a loss only after a loss.

Why it matters now. Every boss a direction adds brings one more advice and one more talk after a loss. Written per mentor that is 18 texts a boss; written once it is the same text again, in more places. The owner noted on Dec 28 that the mentor takes part too often, and that cuts are theirs to pick.

What other hacks do, and what players say. Neither the researcher nor the reviewer found a hack that gives one companion many voices at low cost. The nearest case is an official game: two named critics say the companion of Sword and Shield shows up too often and grates, more so because he also carries the tutorials: https://en.wikipedia.org/wiki/Hop_(Pok%C3%A9mon) (the reviewer read it again, and it holds). A craft guide, not player evidence, advises a distinct first line and a plain text after it. The engine has a box of its own for a speaker's name that the hack's scripts do not use ( https://expansion-docsite-kildemal.pages.dev/tutorials/how_to_namebox ); its behaviour in a battle and on the phone was not checked by anyone, and a name box alone would not tell a player who Lt. Surge is.

Monotype and the 18 types. The mentor is the type's face: one for each type. This is the part of the text where a second run with another type should feel most different, and where it now feels most alike.

## Expected outcome
When the mentor speaks before a Gym, after a loss or on the phone for a trial, the first line is theirs alone and makes plain that it is the player's mentor; what follows stays one checked text. No talk before a Gym or on the phone is longer than today. A new boss costs no new line for any mentor.

## Proposed change
Corrected after the review, which found three faults in the first version: one pool of 108 lines could not serve both the advice and the talk after a loss; the trial calls and the storm line were named and then left out; and every talk would have grown, against the owner's remark.

Three whole options for the owner.

Option 1, my pick: one own first line for each mentor in each of three situations, 54 short lines written once, and no pool. Before a Gym it takes the place of the shared first box (Good, I caught you before the GYM.), so the advice has as many boxes as today. On the phone it takes the place of the shared greeting (it's me.) in both calls, so the call is no longer. After a loss it is one new box before the shared first one, which then drops its name: the talk after a loss grows by one box, the only place where anything grows. Each line carries the tie to the player (your mentor, or the mentor's own way of saying it). No line is drawn in turn, so nothing is stored and nothing is random. Why: voice at the three places where the shared text is heard, the wrong-name reading answered in words, no growth with the number of bosses under A, B or C. If the owner wants a second line for the advice, so that seven Gyms do not open alike, it is picked by the Gym's number: 18 lines more, still nothing stored.

Option 2, the fullest: every advice and every talk after a loss written for each mentor. Today 7 advices and the talk after a loss times 18; every added boss adds 18 more. Best voice, and the cost the Gaia developer's remark warns of.

Option 3, the smallest: keep the shared texts; their first sentence says It's your mentor, NAME, once, for all 18 alike. Three lines changed. The voices stay as they are.

Left out on purpose: the mentor's line in the storm. It is a scene of the climax, which every direction rewrites or moves, so who the mentor is in that scene is a need of the story team and no part of this ticket. Also left out: how often the mentor appears; the cuts are the owner's to pick.

Beside each of the three, as a question of the look and not of the words: the speaker's name in a box of its own. That is the ui team's to show in three pictures before the owner decides.

What option 1 needs in code: the 54 lines in the mentor's generator and its header; the advice, the talk after a loss and the two calls each read their first line from there (the calls use all three of their slots today, so the call text is cut in two or gets a fourth slot). Stays as it is: the body of the advice (the Pokémon, the TMs, the Mart), the level lines after a loss, the six written scenes, the goodbye, the practice fight, and the save.

Cost of option 1: one writer's pass of 54 lines of at most one box each, one coder ticket, size normal. Risks: a line heard before seven Gyms can grate as the shared one does today; the lines must stand before any body. First: the owner's pick. It can be written before the direction is chosen, since no line names a place or an event.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right. The quoted openings in mentor.c and '5 of 126' hold. Decide after or with A2, which may change who the mentors are.

## Accepted when
- A unit test builds the advice before a Gym, the first box after a lost Gym fight and the trial call for all 18 mentors, and fails when the first box of any of the three is the same words for two mentors once the name is taken out, or when a box does not fit. It fails today for all three.
- The same test fails when the advice for a Gym has more boxes than it has today, or the call more.
- The story check's mentor and loss scenes show the new first lines for at least three types, and their pictures were looked at.
- The next play round asks its one question on the mentor.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-player-experience.md.
- 2027-01-01, the orchestrator: paths set to 'app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/mentor_text.h, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/include/monotype.h, app/data/scripts/monotype_mentor.inc, app/data/scripts/monotype_trials.inc, tests/unit/monotype/, tests/play/story_check.py, docs/STORY.md' (it was 'app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/mentor_text.h, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/include/monotype.h, app/data/scripts/monotype_mentor.inc, app/data/scripts/monotype_trials.inc, tests/unit/monotype.c, tests/play/story_check.py, docs/STORY.md').
