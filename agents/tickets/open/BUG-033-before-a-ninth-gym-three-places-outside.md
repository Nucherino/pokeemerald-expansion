---
id: BUG-033
team: bugs
owner_team: engineering
title: Before a ninth Gym: three places outside BUG-029's paths still read a Badge count for a Leader (the scene digits' readers, the way back after a loss, the exchange's counts)
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: bugs.reviewer-36
evidence: BUG-026's review at 87466b42: app/src/monotype/mentor.c:50-54 (sSceneBadges) is read as Badge counts by app/dev_scripts/monotype_gym_advice.py:282, agents/mcp/play/story.py:187 and tests/play/story_check.py:45; app/data/scripts/monotype_mentor.inc, Common_EventScript_LossBack, falls through to the Rustboro warp for VAR_0x8004 of 16 or more and has no mentor_gym row for a later Leader; exchange Badge counts come from app/dev_scripts/monotype_exchange.py. Right with eight Gyms, wrong with a ninth.
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What


## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
