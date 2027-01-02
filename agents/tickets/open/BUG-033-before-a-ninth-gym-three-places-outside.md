---
id: BUG-033
team: bugs
owner_team: engineering
title: Before a ninth Gym: three places outside BUG-029's paths still read a Badge count for a Leader (the scene digits' readers, the way back after a loss, the exchange's counts)
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: bugs.reviewer-36
evidence: BUG-026's review at 87466b42: app/src/monotype/mentor.c:50-54 (sSceneBadges) is read as Badge counts by app/dev_scripts/monotype_gym_advice.py:282, agents/mcp/play/story.py:187 and tests/play/story_check.py:45; app/data/scripts/monotype_mentor.inc, Common_EventScript_LossBack, falls through to the Rustboro warp for VAR_0x8004 of 16 or more and has no mentor_gym row for a later Leader; exchange Badge counts come from app/dev_scripts/monotype_exchange.py. Right with eight Gyms, wrong with a ninth.
depends_on: BAL-052
paths: app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_exchange.py, app/src/monotype/mentor.c, app/src/monotype/monotype.c, app/src/monotype/data/exchange.h, app/data/scripts/monotype_mentor.inc, agents/mcp/play/story.py, tests/play/story_check.py, tests/unit/monotype/exchange.c
assignee: -
reviewer: -
tests: make check -j4 TESTS='Monotype'; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4 --types four
tokens: 0
---

## What
Three places take a stored number for a Badge count or for a known Leader. With Brandon as the fifth Gym: two scripts and the story check misread the mentor's visits (mentor.c:50-54 holds Leader numbers, which the game converts at 56-59; monotype_gym_advice.py:282-285, story.py:179-187 and story_check.py:45, 618 read them raw); a loss to Brandon offers a way back to Rustboro (monotype_mentor.inc:189-199 has cases 1 to 7 and sends all else there; no mentor_gym row, 47-53); 186 of the exchange's 827 lines (values 5 to 8, monotype_exchange.py:121-135, read at monotype.c:1191, 1229) would open a Leader early, out of step with the wild rares and late finals, which follow the Leader (monotype.c:1006, 1012).

## Expected outcome
The mentor's visits and the exchange's lines stay with their Leader wherever the Gym stands on the road. A lost fight never leads to the wrong town. With eight Gyms nothing is different for a player.

## Proposed change
The scripts turn the Leader numbers into Badge counts by the road (sRoad), in one function (the story check uses story.py's). The exchange's numbers become Leader numbers, which monotype.c converts as GetSceneBadges does; the rows themselves are unchanged. Common_EventScript_LossBack gives Roxanne a case of her own; a Leader without a case is not asked 'Straight back'. gym_advice.h is not generated again.

## Accepted when
A unit test on a made-up longer road: an exchange line of 5 opens at six Badges, one of 8 at nine. The story check: the mentor's counts on a nine-Gym road are 0, 1, 2, 6, 7, 9; every Leader of today has a case in LossBack and nothing warps by fall-through. Each fails today. The advice script's output and the exchange's generated rows are unchanged with eight Gyms. The whole unit suite, the smoke test and the story check for four types pass.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_exchange.py, app/src/monotype/mentor.c, app/src/monotype/monotype.c, app/src/monotype/data/exchange.h, app/data/scripts/monotype_mentor.inc, agents/mcp/play/story.py, tests/play/story_check.py, tests/unit/monotype/exchange.c' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4 TESTS='Monotype'; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4 --types four' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BAL-052' (it was '-').
- 2027-01-02, bugs.analyst: Order (bugs.analyst, Jan 2): after BAL-052 is landed; before BUG-029 and TXT-050; not beside BUG-031, MAP-002, MAP-003 or BAL-036 (shared files). Not verified: whether running the exchange script again reproduces today's rows (the builder shows it first). For the owner's paper: the exchange's lines then follow their Leader, as the wild rares and late finals already do; keeping them on a bare Badge count would be a balance choice.
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A bug fix found while building that changes no rule: with eight Gyms nothing differs, and with a ninth the numbers follow their Leader as the owner decided for everything that follows a Leader (BUG-026) and as the wild rares already do. The owner's blanket yes of Jan 2, 2027 for bugs found in these twelve hours.
