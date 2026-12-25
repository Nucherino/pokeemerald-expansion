---
id: BUG-003
team: bugs
title: Raging Bull counts as a Normal attack where the hack asks for an attack of your type
status: building
needs_owner: no
size: small
seen: 1
found_by: the coder of BUG-002
evidence: app/src/monotype/trials.c, app/src/monotype/mentor.c
tokens: 0
---

## What
The trials and the mentor check whether a Pokémon has an attack of the player's type. For Paldean Tauros's Raging Bull they read the move's listed type (Normal), not the type it has for its user (Fighting, Fire or Water).

## Proposed change
Use MonotypeShownMoveType (app/src/monotype/monotype.c) in those checks.

## Log
