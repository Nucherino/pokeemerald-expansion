---
id: TLS-017
team: tools
owner_team: engineering
title: heal and buy ignore the League hall's nurse and shop
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/maps.py:438 (only maps ending PokemonCenter_1F count); notes of poison (13:16) and steel
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 110238
---

## What
In the Pokemon League's hall (EverGrandeCity_PokemonLeague_1F), `heal` walks out through Victory Road, surfing and fighting wild Pokemon, to the Center in Ever Grande City, although the nurse is a few steps away. `buy` does not find the hall's shop either.

## Proposed change
Count the League hall as a Center for `heal` and its counter as a Mart for `buy`.

## Log

- Night 1 bugs round: read in the code, not run.
- Reproduced on a game in the hall: `buy` said "There is no shop clerk here" (only the people on screen were looked
  at), `heal` flew to Ever Grande's Center. Now the hall is a Center for `heal`, `go` and the worn-out heal (not while
  the rival stands before its door), `go(to="Mart")` counts its counter, and `buy` walks to any clerk in a building,
  including those that only their script makes a shop: Lavaridge's herb shop, Lilycove's Department Store (2F to 4F,
  two counters a floor, the one with the item), Slateport's energy stall. Each of the first two bought by hand.
  Not added to `heal`: the free rests with no nurse and no respawn (Mom at home, the old lady on Route 111, the bed in
  the Weather Institute). The hideouts have no healer.
- check_play.py (check_faults) three times all ok; its steps reproduce the old replies on the old tools. check_server
  ok, docs_check 0 missing.
