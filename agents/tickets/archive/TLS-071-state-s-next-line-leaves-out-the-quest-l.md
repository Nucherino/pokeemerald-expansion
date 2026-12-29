---
id: TLS-071
team: tools
owner_team: engineering
title: `state`'s Next line leaves out the quest log's where-it-stands and 'WATTSON has the key' sentences
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 14
found_by: tools-lead
evidence: passed on by another lead in round 3 (14 games); story.py next_step; not checked by the tools lead
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 196232
---

## What
Another lead found that the line `state` prints drops sentences the game's quest log shows.


## Proposed change
Compare story.py next_step with mentor.c and print every sentence the log shows. Test: check_tools.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
- coder, Dec 26: fixed. Reproduced from the stuck game `electric-average-2-r3x54` (its save on
  origin/claude/r3x54-electric): `state` said "Next: EELEKTROSS, waiting in NewMauville_Inside." and stopped. Its `hint`
  did name the key and the player walked to Wattson, but its session ended before `interact`, and the next one read
  only `state`. `state` now says both sentences the log adds (the guardian's spot, "WATTSON in MAUVILLE CITY has the
  key to that place."), read from mentor.c. `go` to New Mauville without the key now says "New Mauville's door is
  locked at (4, 1) ... WATTSON in Mauville City has the key: go(to=\"MauvilleCity\"), then go(to=\"Wattson\") and
  `interact`" (it walked up to the door again and again). On the same save: `go`, `go(to="Wattson")`, `interact`
  (Basement Key), `go(to="NewMauville_Inside")`, Yes: inside. Checks: a part in check_play `check_tools`.
