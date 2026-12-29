---
id: TLS-087
team: tools
owner_team: engineering
title: Story check: the credits step fails by chance when the game's clock passes midnight
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: Dec 28 whole check on 75438dd7f4: GROUND alone, 'credits: skipping them leaves a different flags and variables', in a six-type run at -j 4; two reruns of GROUND alone on the same ROM clean. The only flags and variables the game changes with the clock are the daily ones (clock.c, UpdatePerDay); systems() already holds the day still for this. Cause likely, not proven: the failing run's values were not kept. The guard is in commit f5762e5acd (its message lacks this id).
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What


## Proposed change


## Log
