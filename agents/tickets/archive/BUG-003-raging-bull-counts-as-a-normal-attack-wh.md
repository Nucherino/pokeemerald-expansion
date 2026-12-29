---
id: BUG-003
team: bugs
owner_team: engineering
title: Raging Bull counts as a Normal attack where the hack asks for an attack of your type
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: the coder of BUG-002
evidence: app/src/monotype/trials.c, app/src/monotype/mentor.c
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 86046
---

## What
The trials and the mentor check whether a Pokémon has an attack of the player's type. For Paldean Tauros's Raging Bull they read the move's listed type (Normal), not the type it has for its user (Fighting, Fire or Water).

## Proposed change
Use MonotypeShownMoveType (app/src/monotype/monotype.c) in those checks.

## Log

Changed to MonotypeShownMoveType: the type quest's "attack of another type" (mentor.c), the guardian's attack of the player's type (trials.c), the Route 103 rival dropping super effective attacks (teams.c, DropSuperEffectiveMoves). Only the first can be reached today (no guardian is a Tauros; Raging Bull comes at level 35), so only it has a test, which fails without the fix.

Left: the Gym TM tip (mentor.c, about a move in general) and the move scoring that builds trainer teams (teams.c, ScoreMove and PickBestMove). Those still take Raging Bull as Normal, so a Paldean Tauros on a trainer's team gets no same-type bonus for it; changing that changes trainer movesets, the owner's call.

Checks: make; make check TESTS="test/monotype.c" 63/63; smoke 54/54. Full make check and story check not run.
