---
id: TLS-023
team: tools
owner_team: engineering
title: screens.py battle: the wild battle never starts, the pictures show the field
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: retaking the showcase's screenshots: battle-0 to battle-2 show a phone call and the field on Route 101 (wild Pokémon walk on the map now, the old walk in the grass meets none); the battle picture was taken with anim_sheet's Battle instead
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 141209
---

## What


## Proposed change


## Log
Cause: wild Pokémon walk on the map, so the old pacing left and right in Route 101's grass met none; a phone call came
instead and `battle` saved pictures of the field. Its blind presses afterwards also upset the screens taken after it
(box, choose, double and credits showed other things, and `learn` found no TM).

Change (`tests/play/screens.py` only): `battle` warps to the grass, gives the lead Sweet Scent as its first move long
enough to use it from the party menu, restores the lead before the battle reads it, and takes battle-0 (the wild
Pokémon appears), battle-1 (actions), battle-2 (moves), battle-party. If no battle comes it reports that and saves no
picture. It loads the emulator state from before afterwards, so later screens start as if it had not run.

Checks: `screens.py OUT battle`: the 4 pictures looked at, all show the battle. All screens: 96 pictures; the 92 that
are not of this battle are pixel-identical to those of the old script run without `battle`. Forced failure (no Sweet
Scent): the message, no picture. `smoke.py` 55/55 passed; `docs_check.py` 0 missing paths. No game change.

Seen, not changed (old too): `status` leaves a Pokémon fainted in the party, so in a full run `choose` picks it, and
`choose-3` is black and `tag-showcase` shows its summary.
