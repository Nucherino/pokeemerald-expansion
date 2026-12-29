---
id: TLS-085
team: tools
owner_team: engineering
title: go says 'No way' from Jagged Pass to the Magma Hideout (21 games of round 4)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: coder, Dec 28 (TLS-077)
evidence: r4 replies: 'No way' from Jagged Pass to the hideout in 21 games; stale cached entrance tiles are one possible cause (an earlier part of check_play left Jagged Pass tiles cached and broke check_hideout until the check was fixed); not examined
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 258282
---

## What


## Proposed change


## Log
- Dec 28, coder. Cause: Jagged Pass was read live, so the hideout's door was rock until one of five triggers was
  stepped on (planned before any step, so "No way"), and the rock stayed cached for plans from other maps. Round 4's
  `stops.log`: 68 "noway" stops toward the hideout in 34 games, 53 on Jagged Pass (31 games), 15 elsewhere (13 games);
  the title's 21 was not reproduced. Fixed: the map is no longer read live, `maps.SHUT` bars the door without the
  emblem and says so, `go` steps onto a trigger before the door. `check_hideout` fails with the old tools and with the
  trigger step taken out. `check_play.py`, `check_server.py`, `check_harness.py`, `docs_check.py`: all pass. Not
  examined: whether other maps read live go stale the same way.
