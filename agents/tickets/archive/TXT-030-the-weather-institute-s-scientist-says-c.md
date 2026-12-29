---
id: TXT-030
team: text
owner_team: player-experience
title: The Weather Institute's scientist says Castform can be traded at the exchange aide
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator, round 4
evidence: 3 games (bug-average-1-r4f, ground-average-1-r4f): a gift the run cannot use; app/data/maps/Route119_WeatherInstitute_2F/scripts.inc:82
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 85742
---

## What
The scientist's Castform (Normal) is a gift 17 of the 18 types cannot use, and nothing says what to do with it. The exchange aide trades any Pokémon not of the player's type for one of the type.

## Proposed change
For a player whose type is not Normal, one added line from the scientist after the gift: that it will not fight beside their type, and that the exchange aide will trade it for a Pokémon that will. Normal players keep the base text.

## Log
- Dec 27: the owner said yes ("Build J and K, draw M for me").
- Dec 27: built. After the gift, a type other than Normal (and not TYPE_NONE) hears that the exchange aide takes CASTFORM with two more from the PC; story check `p` now plays the gift.
- Checks: story check qpr NORMAL (base text) and FIRE (new line) 2/2 clean, boxes looked at; Monotype tests 120/120.
