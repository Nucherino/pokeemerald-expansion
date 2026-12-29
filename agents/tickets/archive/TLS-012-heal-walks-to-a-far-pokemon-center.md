---
id: TLS-012
team: tools
owner_team: engineering
title: heal walks to a far Pokemon Center
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/services.py:116 (heal); notes of grass and ghost (from Meteor Falls to Rustboro, Fallarbor nearer)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 275230
---

## What
`heal` from Meteor Falls 1F took the party to Rustboro City, far south-west, although Fallarbor's Center is nearer. The game then returns a lost battle to Rustboro too, because that is where the party last healed (ghost: after losing to Tabitha on Mt. Chimney), so the player walks the long way back twice.

## Proposed change
Check how `go("Pokemon Center")` picks the nearest one (travel.py find and the plan): choose by walking distance, and name the town in heal's reply. Falling back to the visited Centers (services.py, newest first) may be what chose Rustboro; not verified.

## Log

- Night 1 bugs round: filed from the players' notes. Not reproduced; whether Fallarbor was walkable from that spot is not checked.
- Reproduced on a player's save: from Meteor Falls 1F `heal` went to Rustboro. Cause: the Center was chosen by the
  steps there only. Rustboro is 139 steps down Route 115's ledges and about 830 back before Surf; Fallarbor is 181
  there and 183 back. The fall-back to visited Centers was not the cause (it is now tried nearest first).
- Changed: `heal` and `go` to "Pokemon Center" choose by the steps there and back (maps.centers), with `fly` when that
  is shorter, and `heal` names the town. A judgement to check: "shortest walk" is counted there and back, not one way.
- Checked with the planner: Meteor Falls, Mt. Chimney's top, Route 119, Route 123, Mt. Pyre, Route 124 (in
  tests/play/check_play.py, check_centers), and by hand Route 112, 115, 120, 126, 128, 134 and Shoal Cave.
  Where no Center has a way back to the spot, it is the nearest on foot, as before.
- A choice over surfing maps can take some seconds, the first one in a session up to about twenty.
- Checks: check_play 3 of 3 all ok, check_server all passed, docs_check 0 missing. check_blocked (an older step) failed
  in two of the first runs on a phone call that stopped its walk; it now turns the calls off first.
