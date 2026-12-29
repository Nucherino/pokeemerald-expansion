---
id: TLS-034
team: tools
owner_team: engineering
title: `go(to="MAY")` sailed to May's house instead of the rival who had just beaten the player
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: players, round all54 (first pass)
evidence: ghost-average-2 report (from Slateport's Center to LittlerootTown_MaysHouse_1F by boat)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
After losing to the rival on Route 110, `go` to "MAY" took the long way (Mr. Briney's boat) to May's house in Littleroot.

## Proposed change
When a rival battle is still to be fought, 'MAY'/'BRENDAN' should mean that spot (agents/mcp/play/travel.py find); or list the choices.

## Log
- From the report; not run.
- Not put right by the route-finder tickets: "MAY" matched the map name MaysHouse.
- Fix: the rival's name (and MAY_ROUTE_110 and the like) means where the story has them now (`story.rival_now`); where none waits, the reply says so and gives the house and the quest log's next step. Step in check_play.py `check_tools` (Route 110 and Route 119). Not walked to and fought.
