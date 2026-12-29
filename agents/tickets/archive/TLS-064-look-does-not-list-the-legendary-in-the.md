---
id: TLS-064
team: tools
owner_team: engineering
title: `look` does not list the legendary in the Cave of Origin until the player is near it
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 47
found_by: tools-lead
evidence: r3x54: 64 looks from the cave's mouth (radius covering y=13) listed nobody at (9,13), 45+ games; 16 'legend in the Cave of Origin' help requests in 16 games; looking.py look() lists g.objects() (spawned) only
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 304810
---

## What
`go` leaves the player at the mouth of CaveOfOrigin_B1F (9,3). The legendary stands at (9,13). `look` there shows the tile range but lists no one, so players decide there is no legend and search for a way down to B2F. `look` lists only objects the game has spawned near the camera. All 47 games that looked from the mouth met it later, a median 8 calls on (695 calls in all). The Sky Pillar summit may be the same; not checked.


## Proposed change
List the map file's objects inside the radius that no flag hides (as the doors and signs are listed for the whole map), or at least story legendaries and guardians. Test: check_play, a look from the cave's mouth names the legendary.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
- coder, Dec 26: fixed. Reproduced from `fairy-average-1-r3x54` (flags of the spot set back to not yet beaten): `look`
  in the Cave of Origin listed spawned objects only. The Sky Pillar's summit had the same fault (the legendary 8 rows
  up from the door). `look` now lists a legendary, guardian or totem of the map however far off: "(9, 13)
  ENAMORUS_INCARNATE, a legendary of your type (farther than you see: go(to=...) walks up to it)". Checks: a part in
  check_play `check_routes` (both places).
