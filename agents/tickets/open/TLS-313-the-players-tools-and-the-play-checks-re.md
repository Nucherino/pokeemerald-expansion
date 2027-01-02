---
id: TLS-313
team: tools
owner_team: engineering
title: The players' tools and the play checks read the Badges from the built game
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you [the owner's own words, Jan 1, 2027, about 18:00 UTC; which tickets those are was taken from the corrected table of agents/work/ideas-1/campaign-piece-1.md]
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-5; agents/mcp/play/game.py, line 226
depends_on: BUG-025
paths: agents/mcp/play/common.py, agents/mcp/play/game.py, agents/mcp/play/books.py, agents/mcp/play/looking.py, agents/mcp/play/maps.py, agents/mcp/play/services.py, agents/mcp/play/story.py, agents/mcp/play/travel.py, tests/play/check_play.py, tests/play/story_check.py, tests/play/smoke.py, tests/play/screens.py, tests/README.md
assignee: coder-72
reviewer: tools.reviewer-38
tests: python3 tests/tools_check.py; uv run tests/play/smoke.py; uv run tests/play/check_server.py; uv run tests/play/check_play.py; uv run tests/play/check_harness.py; uv run tests/play/check_double_ko.py; python3 agents/sim/check_sets.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Campaign piece 1, draft CAMP-5 (agents/work/ideas-1/campaign-piece-1.md). The tools count the Badges as the first flag plus 0 to 7 (agents/mcp/play/game.py, line 226; also looking.py, services.py, story.py and the checks in tests/play/). They would not see a ninth Badge. They also write flags behind the trainers' as fixed numbers (0x864 for "the credits were seen", 0x871 to 0x87E for visited towns, 0x8AF to 0x8B2 for the ruins, 0x940 and on for daily rematches). Those numbers move as soon as the game gets room for more trainers, and the tools would then read a wrong flag without saying so.

Waits for: the ticket "Every count of Badges reads one list, in road order" of this same piece, which must have landed; and TLS-311, which is being built in tests/play/story_check.py and tests/play/check_harness.py and holds tests/README.md. It shares no file with "What follows a Leader today" and can be built beside it.

## Expected outcome
The tools and the play checks take the Badges, their order and the flags' places from the built game and its sources. Today they say exactly what they said before.

## Proposed change
- One helper reads the table gBadgeFlags from the built ROM. All users go through it: the count, the first missing one, each field move's Badge.
- Flag numbers from 0x860 up become names, worked out from app/include/constants/flags.h (common.py reads only plain hex values today). The trainers' range takes its start and its end from there too (tests/play/story_check.py, line 555, writes 0x500 to 0x860).
- "8" as "all Badges" becomes the table's length. The default end of a game (PLAY_UNTIL_BADGES, 9, common.py line 119) stays one past the last Badge.
- Nothing in what a run must show to pass is changed, and no step is skipped or softened.

## Accepted when
- tests/play/check_play.py has a case on a copy of the built game whose table's fifth row points at another, unused flag. With that flag set and Norman's own clear, the tools count the fifth Badge and name Winona's Gym next. It fails without the change.
- grep -nE "0x8[6-9A-F][0-9A-F]|0x9[0-9A-F]{2}" over the files in the paths finds no flag's number any more; the builder lists what is left and what it is.
- story_check.py's list of steps and what each step judges are the same before and after (the diff shows it), and it passes for all 18 types.
- An old save loads and shows no difference to a player: no file of the game under app/ changes, so the ROM is the same byte for byte.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from campaign-piece-1-first-four.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you [the owner's own words, Jan 1, 2027, about 18:00 UTC; which tickets those are was taken from the corrected table of agents/work/ideas-1/campaign-piece-1.md]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: depends_on set to 'BUG-025' (it was '-').
- 2027-01-02, the orchestrator: assignee set to 'coder-72' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-72: Built in a worktree (79b596fd). The Badge count, the first missing Badge and the field moves read gBadgeFlags from the ROM (one table); system and daily flags and the trainers' range come from flags.h (the acceptance grep finds nothing); 'all Badges' uses the table's length, the default end is one past it; the story check's steps the same: 924 fake-game runs of 14 changed story_check methods match the old. New case check_badge_table: old tools say Badges 4 and next Petalburg; with nine rows the count is 8, no first_missing, Surf stays on. Left as literals, on purpose: milestones (3/5/7, 4, >=5, >=6, ==7) including story_check's SCENE_BADGES ending in 8; prose (8th/3rd Badge); the eight Gym towns and Leaders in story.py; story_check's badge_flag (check_harness reads it); outside the paths: walking.py, real_teams.py, sim.c; the rematch still asks the Rain Badge, as the Gym scripts do. Pass: make, tools_check 275 (4 skipped), check_play, check_harness, check_double_ko, check_sets, smoke 55 of 55 twice, docs check; check_server failed once (the X display was lost) and then passed. Not a pass: the evidence check says 17 missing (files newer on dev than the base). Not done: the story check (only it runs story_check's changes for real); screens.py's changed lines ran nowhere. The builder wrote outside its worktree once (a scratch folder 'base' of an earlier agent: five tests/play files overwritten there, a link added; logs in the scratch root) and reported it itself.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-38' (it was '-').
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
