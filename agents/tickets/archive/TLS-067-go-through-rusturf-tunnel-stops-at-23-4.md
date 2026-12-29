---
id: TLS-067
team: tools
owner_team: engineering
title: `go` through Rusturf Tunnel stops at (23, 4) by the breakable rocks again and again, or gives up after 60 legs
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 7
found_by: tools-lead
evidence: r3x54: 97 calls in 7 games ending at RusturfTunnel (23,4) after 8 Badges (psychic-average-2 session 24: 30 calls); r2x54 86 calls in 6 games; sessions 2-4: 'Gave up on the way to Verdanturf/Dewford after 60 legs'
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Trips from Route 116 through the tunnel end at (23,4), beside the Rock Smash rock at (24,4), with a wild battle or 'time is up', over and over; the player gets out only by going back and flying. Early in the game the same road answers 'Gave up after 60 legs' for Verdanturf or Dewford instead of saying the rocks shut it.


## Proposed change
Reproduce from psychic-average-2-r3x54 (or a lab copy with 8 Badges, from Rustboro to WATTSON). Smash the rock or plan round it; before the Badge, answer that the rocks shut the road. Test: check_routes.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
- coder, Dec 26: fixed. Reproduced from `psychic-average-2-r3x54` (fly Rustboro, `go` to RusturfTunnel 22,4, then
  `go(to="WATTSON")`): 28 legs inside the tunnel, ending at (23, 4). The cause: the tunnel's three triggers beside the
  rocks were taken for floor switches, your follower's steps made each one new again, and the switch step came before
  "first into the Gym". All three put right; `go` answers "You are beside WATTSON_1". A road shut by rocks or trees
  before their Badge now says which. Checks: a part in check_play `check_routes` (fails with the old switch code: 29
  legs in the tunnel).
