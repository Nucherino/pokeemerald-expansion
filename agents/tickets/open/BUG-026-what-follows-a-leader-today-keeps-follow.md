---
id: BUG-026
team: bugs
owner_team: engineering
title: What follows a Leader today keeps following that Leader when a Gym is added
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you [the owner's own words, Jan 1, 2027, about 18:00 UTC; which tickets those are was taken from the corrected table of agents/work/ideas-1/campaign-piece-1.md]
size: hard
seen: 1
found_by: The engineering lead, campaign piece 1
evidence: agents/work/ideas-1/campaign-piece-1.md, part 2 and CAMP-4; agents/work/ideas-1/reviews/story-1-v4-second-reading.md, "Wrong", 2
depends_on: BUG-025
paths: app/include/constants/vars.h, app/include/monotype.h, app/src/monotype/trials.c, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/src/monotype/revenge.c, app/src/monotype/monotype.c, app/src/monotype/data/quests.h, app/src/monotype/data/places.h, tests/unit/monotype/trials.c, tests/unit/monotype/mentor.c, tests/unit/monotype/quests.c, tests/unit/monotype/boss_talk.c, tests/unit/monotype/wild.c
assignee: senior-coder-8
reviewer: bugs.reviewer-36
tests: make check -j4 TESTS="test/monotype/trials.c"; make check -j4 TESTS="test/monotype/mentor.c"; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Campaign piece 1, draft CAMP-4 (agents/work/ideas-1/campaign-piece-1.md). Many things in the game come "after Norman" or "before Juan" but are written as bare numbers of Badges. With a new Gym in the middle every later number would be wrong by one. Files in app/src/monotype/, today's lines: the trials at 3, 5 and 7 (trials.c 34), the mentor's visits (mentor.c 52 and 615 to 635), the wild level rule (monotype.c 343) and the rare Pokemon (monotype.c 958), the wild stretches (data/places.h) and Next Step (data/quests.h).

The mentor's memory of the Gyms is full too: 16 bits for eight Gyms (VAR_MONOTYPE_GYM_TIPS, app/include/constants/vars.h, line 187), and the "beaten by" records have eight places (lines 273 to 280).

Waits for: the ticket "Every count of Badges reads one list, in road order" of this same piece, which must have landed (it changes trials.c, mentor.c, monotype.c, places.h and the same tests). Also for the approved tickets that hold the same files: BAL-038 (trials.c), BAL-050 (app/src/monotype/, tests/unit/monotype/), BAL-039 to BAL-046 and TXT-046 (tests/unit/monotype/). It shares no file with "The players' tools and the play checks" and can be built beside it.

## Expected outcome
The trials stay after Wattson, Norman and Tate and Liza, the mentor's visits after their Leaders, the wild lists on their maps, whatever Gym is added between them. With today's eight Gyms nothing is different.

## Proposed change
- Ask for the same number of Badges as today, but read the number from the Leader's place on the road (Norman: 5 today). Do not ask for that Leader's own Badge: a player can beat Wattson before Brawly or leave Winona out, and would then notice a change.
- A Gym says which wild stretch it belongs to; each of the eight keeps its own. The rows of data/quests.h keep their form and, in the built game, their numbers: agents/mcp/play/story.py reads them there. The wording of sStretchPlaces stays readable for app/dev_scripts/monotype_gym_advice.py (line 140).
- The save keeps its layout. Today's eight Leaders keep their bits in VAR_MONOTYPE_GYM_TIPS and their places in VAR_MONOTYPE_BEATEN_BY_1 to _8. The six later Gyms get seven variables that are marked unused and named nowhere else: VAR_DEWFORD_TOWN_STATE, VAR_VERDANTURF_TOWN_STATE, VAR_PACIFIDLOG_TOWN_STATE, VAR_MAUVILLE_CITY_STATE, VAR_FORTREE_CITY_STATE, VAR_LILYCOVE_CITY_STATE, VAR_EVER_GRANDE_CITY_STATE (new names, same numbers). A place belongs to a Leader, never to a number on the road.
- The record shared by the rival, Maxie, Archie and the League (vars.h 281) counts its people from the rival, not from the number of Badges (revenge.c 68 and 77).
- Left alone, because a choice of the owner's or a later ticket decides it: the aura's stages, the Totem Den's levels, the simulator's own numbers, and the wild list of a new stretch.

## Accepted when
- Tests in tests/unit/monotype/trials.c and mentor.c hand in a made-up road with one more Gym between Flannery and Norman. The trials open and the mentor's visits come at the place of the same Leaders, one Badge later from Norman on. They fail with the bare numbers.
- A test for all 256 sets of today's eight Badges (so also out of order) finds the open trial, the mentor's visit, the wild level, the pool and Next Step the same as a copy of today's numbers written into the test gives.
- A test writes the variables as today's game does (both bits and the record of each of the eight Leaders, then the record of each of the eight others) and reads every one back. It then writes the places of six later Gyms and finds the first ones unchanged.
- An old save loads and shows no difference to a player: no variable in vars.h changes its number, the layout test above passes, and the smoke test and the whole story check pass unchanged.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from campaign-piece-1-first-four.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you [the owner's own words, Jan 1, 2027, about 18:00 UTC; which tickets those are was taken from the corrected table of agents/work/ideas-1/campaign-piece-1.md]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: depends_on set to 'BUG-025' (it was '-').
- 2027-01-02, the orchestrator: assignee set to 'senior-coder-8' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, senior-coder-8: Built in a worktree (87466b42, branch bug-026-build). Badge numbers: trials, mentor visits and their texts, the wild level rule and the pool read a Leader's place from sRoad (places.h). Stretches: each Gym names its stretch; quests.h uses place names; all 64 numbers in the ROM are unchanged. The save: the seven unused variables are renamed with the same numbers; bits, records and VAR_0x8004 mean the Leader. The shared record counts from the rival. Eight new tests, no existing assertion changed; with bare numbers put back all eight fail (two of them, the 256 sets and the road list, only because an earlier failure left the made-up road set); the 256-set test also passes on the old code. make passes; Monotype 200 of 200; smoke 55 of 55; docs check and config check clean. Not a pass: the evidence check says 17 missing (records on dev newer than the base, none of the ticket's files); monotype_gym_advice.py gives a diff of 21 lines, the same on the base commit (the stored gym_advice.h was stale before; restored). Not as written: sSceneBadges keeps its digits (now Leader numbers), because two scripts outside the paths parse them. Still to do when a Gym is added: exchange lines and the den's aura count bare Badges; gMonotypeSegmentMons is sized by NUM_BADGES; story.py reads advice bits by road place; Next Step needs rows for the Gym or reads past its table; a new Leader needs a revenge line. Documents outside the paths: app/README.md line 106 (35, of them 33 should be 28 and 26); docs/ARCHITECTURE.md, Badges, could name sRoad. Not done: the whole make check, the story check.
- 2027-01-02, the orchestrator: reviewer set to 'bugs.reviewer-36' (it was '-').
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, bugs.reviewer-36: verdict accept for commit 87466b42ce30558ed89f6e91707a890cee6ce8b1: Accept at 87466b42, no must-fix. Held: every changed expression gives the old value for Badge counts 0 to 8, out of order included; trials, visits, advice bits, loss records, the shared record (counted from the rival, same encoding) and VAR_0x8004 in the scripts are unchanged; sStorySteps in the builder's ROM matches the current ROM in all 64 rows and texts (the ROMs are not byte-identical; not every function's size change was explained); no save number moved and nothing uses the old names; trials 10, mentor 16, quests 9, boss_talk 18, wild 14 pass in the builder's worktree; no existing assertion changed; the made-up road is cleared when a test passes; the 21 stale lines of gym_advice.h are old. Not must-fix: app/README.md:106 is now untrue (35 and 33 should be 28 and 26) and docs/ARCHITECTURE.md:40 should name sRoad; sSceneBadges (mentor.c:50-54) is right today but monotype_gym_advice.py:282, story.py:187 and story_check.py:45 read it as Badge counts, and BUG-029's paths miss them; Common_EventScript_LossBack (monotype_mentor.inc) sends a later Leader (VAR_0x8004 of 16 or more) to the Rustboro warp, and its mentor_gym row is needed, outside BUG-029's paths; before a ninth Gym only: Next Step runs past its table (mentor.c:798, BUG-029 covers it), a new Leader without a revenge line gets a NULL entry with no guard, exchange Badge counts come from monotype_exchange.py outside BUG-029's paths; BUG-031 is partly out of date (this commit already fixes the advice-bit collision and the ninth revenge variable): refresh it before briefing; the new tests clear the made-up road only on success, and the mentor road test leaves FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS set; the 256-set test passes on the old code by design and guards that nothing is different today. Not checked: the new tests against the old code (by reading, the seven others need behaviour the old code lacks), the whole make check, smoke, the story check, the combined tree with UI-034.
- 2027-01-02, qa-release: verdict ready for commit 4913a0e3547a674918dac26b95a976e1e397e6bf: Ready. Bare numbers put back make its trials, mentor and wild road tests fail. QA (qa-release-19) at 4913a0e3 in a checkout of its own: make exit 0 (ROM feb8ff87); the whole make check exit 0 in 35 min (6320 total, 5882 passed, 0 failed, 18 known-failing, 18 assumption, 393 to-do, 9 expected; Monotype 203 of 203); check_harness and check_double_ko ok; check_play exit 0, 36 ok; smoke 55 of 55, 0 of 54 fled; tools_check 275; docs check clean; check_config 0 faults; tickets 0 faults; gfx_check in a full scratch clone: 88 files, 0 differ; old and new ROM's symbols differ only in the card's graphics (quests, trainers, wild tables the same); the evidence check exit 1 with 11 missing, all of them landing 18's records on origin/dev and not in that checkout (not this change's). Not run: the story check (the landing runs it for all 18 types: ready only if it passes), link play, pictures at 9 and 14 Badges. Note: TESTS="test/monotype/*" prints 'No tests found' and exits 0; TESTS="Monotype" runs them.
