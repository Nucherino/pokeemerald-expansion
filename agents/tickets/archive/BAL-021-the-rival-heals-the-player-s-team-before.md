---
id: BAL-021
team: balance
owner_team: balance
title: The rival heals the player's team before her ambush on Route 119
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator, round 4
evidence: agents/results/bosses_r4.md: MAY_ROUTE_119 84/126 (66%) first try; interviews: 'Her ambush right after... was the harsh part'; app/data/maps/Route119/scripts.inc has no heal
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 120000
---

## What
On Route 119 the rival stops the player right after the Weather Institute's fights, with no Pokémon Center between. First tries were 66%, and several players lost worn out, not outplayed.

## Proposed change
She heals the player's team before the fight, with a line that fits her (a fair fight wanted). One `special HealPlayerParty` and a line in `app/data/maps/Route119/scripts.inc`, for May and Brendan.

## Log
- Dec 27: the owner said yes ("Ya build G H I").
- Dec 27: built. May and Brendan heal the team (MUS_HEAL and `HealPlayerParty`, as at the League's door) after a new line, shared by both like their other lines there; story check `r` walks in at 1 HP.
- Checks: story check qpr NORMAL and FIRE 2/2 clean; the step fails with the heal cut out of a ROM copy; Monotype tests 120/120. Brendan's scene was not seen (the story check plays the boy).
