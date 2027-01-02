---
id: TLS-337
team: tools
owner_team: engineering
title: Finished worktrees and scratch checkouts pile up until the disk is full, and nothing warns before a build or a landing
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: Jan 2, 2027, about 11:55 UTC: the session's disk allowance was spent (54 MB free): a landing's build failed, one builder's build stopped; six finished worktrees under /home/user/wt (qa15, qa16, qa17, batch11, batch12, variety: 28 GB) and seven scratch folders (8 GB) were the cause; removing them freed 37 GB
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
