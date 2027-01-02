---
id: TLS-338
team: tools
owner_team: engineering
title: The new road tests clear the made-up road only when they pass, and one leaves a flag set: a failure spills into later tests
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: bugs.reviewer-36
evidence: BUG-026's review at 87466b42: tests/unit/monotype (boss_talk.c, mentor.c, quests.c, trials.c, wild.c) set gMonotypeTestRoad and clear it at the end of a passing test; the mentor road test leaves FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS set; the builder saw two tests fail only because an earlier failure left the road set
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
