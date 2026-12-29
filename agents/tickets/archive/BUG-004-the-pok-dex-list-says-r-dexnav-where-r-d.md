---
id: BUG-004
team: bugs
owner_team: engineering
title: The Pokédex list says 'R DEXNAV' where R does nothing
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: a player (flying, night1)
evidence: agents/saved_runs/flying-average-0-night1/bugs.md, bug-2.png (branch claude/night1-m3); app/src/pokedex.c near line 1591
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 156895
---

## What
The Pokédex list's footer shows 'R DEXNAV', but with one Badge in Rustboro's Gym pressing R showed nothing. The code plays the R action only under some conditions (the DexNav flag, a map with wild Pokémon), and the footer does not follow them.

## Proposed change
Find when R opens the DexNav from the Pokédex and when it does not. Where it does not, the footer must not promise it: hide the hint, or (if cheap) show a one-line reason when R is pressed. A picture of both states.

## Log
- coder: R opens the DexNav from the full list once it is given (it comes with the Pokédex, so there is no earlier state in play) on a map with wild Pokémon. Elsewhere it buzzed, and in search results it did nothing, while the footer still offered it. The footer now drops R DEXNAV in both places (a second underlay map from `monotype_dex_gfx.py`), search results buzz too, and the rule is `MonotypeDexNavOpensHere` with a unit test.
- coder: checks: make clean; `make check` of test/monotype.c 66/66; smoke 54/54; docs_check 0 missing; before and after pictures of a route, a Gym and search results looked at. The buzz was not listened to.
- coder: seen, not changed: in search results B closes the whole Pokédex instead of returning to the list, because that page runs the main list's input handler (`TryOpenPokedexPage_HGSS`).
