---
id: TXT-040
team: text
owner_team: player-experience
title: The first trial's call says what the three trials are for, and a later demand before a door is told when its first piece opens
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The player-experience lead (text), round ideas-1
evidence: agents/results/ideas-1/audit/text-2-game-words.md, findings 3 and 4, read with its part of agents/results/ideas-1/checks.md; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/results/ideas-1/review-player-experience.md); looked up for this correction: app/data/scripts/monotype_trials.inc lines 265 to 296 (the two calls) and 505 to 521 (Wallace), app/src/monotype/mentor.c lines 926 to 962 (the Three Trials entry), app/src/braille_puzzles.c line 98, the Gym scripts' NoRematch, app/data/maps/EverGrandeCity/scripts.inc lines 61 to 76, agents/tickets/archive/TXT-031 (the owner, Dec 28); agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/data/scripts/monotype_trials.inc, app/src/monotype/mentor.c, tests/unit/monotype/, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
assignee: -
reviewer: -
tests: make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
What is wrong, and it is less than the first version said. The first of the three trials opens at Badge 3 with a phone call that gives an order and no reason (It's guarding something old. That is your trial.). The Three Trials entry appears in QUESTS with that call, as the owner decided on Dec 28, and says where the guardian is and when the next trial opens. Neither says what the trials are for or that anything waits on them. The first person to say so is Wallace, in the Cave of Origin and at the Sky Pillar's door (The PILLAR stays silent until you have passed them all.), with how many are left and where the next one is.

What is not wrong: the League's demands. The first version said they are told too late. The review showed, and the code confirms, that every piece of them opens only with the eighth Badge: the sealed ruins, the Cave of Origin and the Leaders' rematches all ask for it, and Juan names the demands at that moment; the gate's official repeats them with the player's counts. So today the telling and the first piece already meet, and nothing changes there.

How sure. The texts were read in the scripts and hold. The play evidence does not show a harm. Of round 4's 206 hint requests the reviewer matched 61 to the legends or the gate; all 61 ask where, which or how, and 59 came with eight Badges, after Juan's speech: they show AI players who could not find places, not players told too late. About 10 hints were on the trials by the audit's rough match, not counted again. The two code comments the first version offered record faults that the same code has since put right. So the case for today's game is one of sense: a task given without a reason. The larger case is the next version: directions A, B and C may each open trials, legendary places or other demands earlier, and then a late telling would become real.

What other hacks do, and what players say. The owner's paper lists a rule the game does not tell among the reasons players stop a long hack, and names critical information placed in one line that can be missed as a likely mistake (one thread; the owner's own research). Emerald Legacy's makers are said to publish a checklist in play order with the optional goals listed where they open: https://mryakobo.github.io/poke-emerald-legacy-docs/ (the reviewer's reader was cut off before the checklist, so this is not confirmed). Neither the researcher nor the reviewer found a hack that tells a gate's demands inside the game.

Monotype and the 18 types. The trials, their places and their guardians differ by type; the sentence that says what they are for does not, and both calls are one text for all 18 mentors.

## Expected outcome
From the first trial on a player knows that there are three and that something later in the story waits on them. And whatever the chosen direction requires before a door opens, the player hears it from a person the first time a piece of it can be done, and can read it again in QUESTS from that moment.

## Proposed change
Three whole options for the owner.

Option 1, my pick: the call says it. Both versions of the Badge 3 call get one sentence: there are three trials, and what stays shut without them. The Three Trials entry says the same while a trial is open. With it the rule is written into the story check, so that it holds for whatever the next version adds: at the scene where the first piece of a requirement opens, the text there or the QUESTS entry names what it counts for. The League's demands pass that step today.

Option 2, the entry only: no word is added to the call, and the Three Trials entry alone gets the sentence. Nobody speaks more than today, which fits the owner's remark that the mentor takes part too often; it rests on players opening the log.

Option 3: no change to today's words. Only the rule and its step in the story check, for the next version's chapters.

Taken out after the review: an entry in QUESTS from the first Badge that lists everything the League will ask. It goes against the owner's decision of Dec 28 that the Three Trials entry stays hidden until the mentor first speaks of the trials, and it shows the late game early.

How much the sentence may give away at Badge 3 is the story team's and the owner's: the legendary of the type is first named after Badge 6. The least it says is that there are three and that a way later in the story stays shut without them. Stays as it is: Juan's speech, the official's two texts, Wallace's lines, the entry's place in the list and when it appears.

Cost of option 1: two changed texts and one entry, a small coder ticket. Risk: one more line in a call of the mentor. It cannot be built side by side with the proposals on levels and on the rules: all three change mentor.c. First: the owner's pick and the wording from the story team; under direction C it is part of the rewrite.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right (League half dropped, paths). The calls in monotype_trials.inc and TXT-031's owner decision hold. It shares mentor.c with P2 and P3. This is the sixth proposal of the player-experience file.

## Accepted when
- A unit test fails when the Three Trials entry, with the first trial open and none passed, does not say that there are three and what waits on them, or does not fit its panel, for any of the 18 types. It fails today.
- The story check has a step that stands at the scene where the first piece of each requirement opens and fails when neither the text there nor the QUESTS entry names what it counts for; it runs for at least three types with different trial places, fails for the Badge 3 call as it is today and passes for the League's demands.
- docs/STORY.md and the hints of agents/mcp/play/story.py say the same as the new text.
- The next play round asks its one question on the tasks that are not a Gym.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-player-experience.md.
- 2027-01-01, the orchestrator: paths set to 'app/data/scripts/monotype_trials.inc, app/src/monotype/mentor.c, tests/unit/monotype/, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py' (it was 'app/data/scripts/monotype_trials.inc, app/src/monotype/mentor.c, tests/unit/monotype.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py').
