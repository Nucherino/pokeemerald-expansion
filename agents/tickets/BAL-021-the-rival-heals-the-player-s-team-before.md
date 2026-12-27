---
id: BAL-021
team: balance
title: The rival heals the player's team before her ambush on Route 119
status: approved
needs_owner: no
size: small
seen: 1
found_by: orchestrator, round 4
evidence: agents/results/bosses_r4.md: MAY_ROUTE_119 84/126 (66%) first try; interviews: 'Her ambush right after... was the harsh part'; app/data/maps/Route119/scripts.inc has no heal
tokens: 0
---

## What
On Route 119 the rival stops the player right after the Weather Institute's fights, with no Pokémon Center between. First tries were 66%, and several players lost worn out, not outplayed.

## Proposed change
She heals the player's team before the fight, with a line that fits her (a fair fight wanted). One `special HealPlayerParty` and a line in `app/data/maps/Route119/scripts.inc`, for May and Brendan.

## Log
- Dec 27: the owner said yes ("Ya build G H I").
