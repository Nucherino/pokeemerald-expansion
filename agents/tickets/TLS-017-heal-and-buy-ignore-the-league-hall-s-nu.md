---
id: TLS-017
team: tools
title: heal and buy ignore the League hall's nurse and shop
status: building
needs_owner: no
size: small
seen: 2
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/maps.py:438 (only maps ending PokemonCenter_1F count); notes of poison (13:16) and steel
tokens: 0
---

## What
In the Pokemon League's hall (EverGrandeCity_PokemonLeague_1F), `heal` walks out through Victory Road, surfing and fighting wild Pokemon, to the Center in Ever Grande City, although the nurse is a few steps away. `buy` does not find the hall's shop either.

## Proposed change
Count the League hall as a Center for `heal` and its counter as a Mart for `buy`.

## Log

- Night 1 bugs round: read in the code, not run.
