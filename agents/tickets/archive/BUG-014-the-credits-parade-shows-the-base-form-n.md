---
id: BUG-014
team: bugs
owner_team: engineering
title: The credits parade shows the base form, not your regional form
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: bug team lead, round 4
evidence: fighting-average-0-r4s bug-17 note; app/src/credits.c DeterminePokemonToShow
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 81231
---

## What
A Fighting run with Galarian Zapdos saw the yellow Kanto Zapdos (Electric) in the credits. The parade keeps national dex numbers (`monToShow`, `app/src/credits.c`, `DeterminePokemonToShow`), so every regional form shows as its base form, often of another type. Base behaviour, but it stands out in a monotype hack. Not seen on screen by the lead: read in the code.
Reproduce: watch the credits with a regional form in the Pokedex (run fighting-average-0-r4s, Hall of Fame).

## Proposed change
Draw each number's form of the player's type where there is one (`GetMonotype`, the species' forms), else the base form.

## Log
- Dec 27: the owner said yes ("Ya build G H I").
- Dec 27, built: `GetMonotypeDexSpecies` (monotype.c) draws the base form if it is of the type, else a form that is (no Mega, Gmax or battle-only one); credits.c uses it.
- Checks: make; unit tests 122/122; story check's credits scene, Fighting (watched and skipped) clean, run from a script that also took pictures: Galarian Zapdos loads cleanly.
