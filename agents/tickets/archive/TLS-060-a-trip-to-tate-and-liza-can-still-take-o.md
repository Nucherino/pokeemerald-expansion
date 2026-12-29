---
id: TLS-060
team: tools
owner_team: engineering
title: A trip to Tate and Liza can still take over two minutes (TLS-038 left over)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 13
found_by: tools lead
evidence: 32 go calls to TATE, TATE_AND_LIZA or LIZA passed 120 s after the 90 s deadline was in, 13 r2x54 games; all in MossdeepCity_Gym; travel.py, mossdeep() and the switch search
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 28752
---

## What
The 90-second handback is looked at between steps, and the Mossdeep Gym's warp-and-switch solving runs past it. On these machines the client still backgrounded the call (the players' launcher was already running and kept its old setting), which made the overrun visible; with backgrounding off it only costs wall time.

## Proposed change
Let mossdeep() and its search look at the deadline and hand back. Check the time of go(to="TATE") on a copy of a run in the Gym.

## Log
- tools lead, r2x54: counted over the 48 games' session replies (both rounds); code read, nothing run in the game.
- coder: `walking.search` (Mossdeep Gym's room search) stops at the call's deadline, after 10 s at least, and the next `go` carries it on. From grass-average-0 all54 bug-8, `go(to="TATE")` took 90 s, 90 s and 20 s, then stood beside them. The route planner itself is not cut inside one plan. A case in check_routes (search on its own, not a resumed trip).
- coder: checks on t/TLS-053: check_play.py, check_server.py, check_harness.py, docs_check.py all passed.
