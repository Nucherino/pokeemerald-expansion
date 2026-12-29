---
id: TLS-045
team: tools
owner_team: engineering
title: `buy` away from a counter only says "There is no shop clerk here"
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 50
found_by: tools lead
evidence: "There is no shop clerk here" 153 times in 50 runs; fairy-average-0 talk lines 109-116; agents/mcp/play/services.py buy
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 141799
---

## What
Players heal, then buy, from inside the Pokemon Center: an error, a `go(Mart)`, then `buy` again. In Dewford, which has no Mart, the advised go(to="Mart") answers that the road needs a field move, which reads as a blocked road.

## Proposed change
As `heal` does, `buy` walks to the town's Mart itself; where the town has none, say "Dewford has no shop" and name the nearest one.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- Cause: `buy` only looked for a clerk on this map.
- Fix: it walks to the town's shop that sells the thing, then buys; where the town has none (or none sells it) it names the nearest and the `go` to call. Step in check_play.py `check_tools` (Oldale walk, Dewford refusal). Not exercised: the department store's upper floors, an outdoor stall, the League's hall.
