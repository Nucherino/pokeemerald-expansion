---
id: TLS-339
team: tools
owner_team: engineering
title: Before a ninth Gym: the players' tools still hold eight towns and Leaders, a seventh-Badge milestone and 'all Badges' by the eighth flag
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: tools.reviewer-38
evidence: TLS-313's review at 79b596fd: agents/mcp/play/story.py:147,172 (GYM_TOWNS, LEADER_NAMES: 8 rows, no guard; line 407 'again >= every'), travel.py:62-64 and story.py:300 (badges() == 7), common.py:80,93 (row count from source, table from the ROM: an older ROM is misread silently; a kept run without gBadgeFlags raises KeyError), maps.py wall texts and story.py:240 (all N Badges against FLAG_BADGE08_GET)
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
