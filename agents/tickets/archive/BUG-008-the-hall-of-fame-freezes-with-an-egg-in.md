---
id: BUG-008
team: bugs
owner_team: engineering
title: The Hall of Fame freezes with an Egg in the party
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: story check
evidence: All 18 types: 'credits: never started (CB2_HallOfFame)' in the full story check on the build of BAL-008
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What


## Proposed change


## Log
- Cause: an Egg's picture has no animation frames (`gSpeciesInfo[SPECIES_EGG].frontAnimFrames` is empty). The Hall of Fame plays each Pokémon's entrance animation and waits for its end; without frames it never ends. A player who beat the Champion with an Egg in the party was stuck there, after the fight and before the save. In the game since the base; found now because the story check plays the Hall of Fame with a full party since `UI-015`.
- Fix: `app/src/trainer_pokemon_sprites.c` gives a picture without frames the placeholder's single frame, as `app/src/pokemon.c` already does for battle sprites.
- Checks: the story check's credits step (exchange and Wallace scenes; Bug, Fire, Normal, each with an Egg): 3 of 3 clean, it was 0 of 18 before; the hack's unit tests 72 of 72; smoke 55 of 55.
