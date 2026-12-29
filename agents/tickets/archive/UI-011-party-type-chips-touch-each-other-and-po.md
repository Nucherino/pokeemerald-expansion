---
id: UI-011
team: ui
owner_team: art
title: Party type chips touch each other and POI reads as a status
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 2
found_by: players, night 1 (18 fresh games)
evidence: picture: party screen of an Ice game ('GRA' and 'ICE' run together, over the HP bar column); app/dev_scripts/monotype_type_chips.py; notes of ice (ui) and poison (bug-6)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 57051
---

## What
In the party menu the two 16x8 type chips of a dual-type Pokémon sit edge to edge and read as one word ('GRAICE', 'GRA' looks cut off). The POI chip of a Poison type, next to the HP bar where status badges go, was taken for poisoning: a Poison player filed 'all my Pokemon are poisoned' as a game bug.

## Proposed change
Before/after pictures for the owner: (a) one blank pixel between the two chips; (b) chips placed away from the status spot, or a chip shape unlike a status badge; (c) PSN-proof labels (POIS does not fit: a symbol or another three letters).

## Log

- Night 1 bugs round: filed from the notes and the picture. That the chip was what the Poison player meant is inferred (the game does no poison damage on the field: OW_POISON_DAMAGE is GEN_LATEST).
- The owner picked layout B for the party screen (UI-001) and no chip variant: the chips are placed as B's drawing has them, a gap between the two and the status at the far right.
- Built: 3 pixels between the chips, the status at the card's far right.
