---
id: UI-011
team: ui
title: Party type chips touch each other and POI reads as a status
status: open
needs_owner: yes
size: small
seen: 2
found_by: players, night 1 (18 fresh games)
evidence: picture: party screen of an Ice game ('GRA' and 'ICE' run together, over the HP bar column); app/dev_scripts/monotype_type_chips.py; notes of ice (ui) and poison (bug-6)
tokens: 91142
---

## What
In the party menu the two 16x8 type chips of a dual-type Pokémon sit edge to edge and read as one word ('GRAICE', 'GRA' looks cut off). The POI chip of a Poison type, next to the HP bar where status badges go, was taken for poisoning: a Poison player filed 'all my Pokemon are poisoned' as a game bug.

## Proposed change
Before/after pictures for the owner: (a) one blank pixel between the two chips; (b) chips placed away from the status spot, or a chip shape unlike a status badge; (c) PSN-proof labels (POIS does not fit: a symbol or another three letters).

## Log

- Night 1 bugs round: filed from the notes and the picture. That the chip was what the Poison player meant is inferred (the game does no poison damage on the field: OW_POISON_DAMAGE is GEN_LATEST).
- Variants for the owner, built and pictured, not merged (`LOOK_PARTY_CHIPS` in app/include/monotype_looks.h; 0 is
  today). Found while measuring: today's chips already have 2 blank pixels between them, not none. 1: 4 pixels (does
  nothing about POI next to PSN). 2: chips stacked at the row's right end, HP numbers small over the bar. 3: the
  game's 9x9 type symbols (graphics/bxpy/types.png) in the chips' colours, no letters
  (dev_scripts/monotype_type_chips.py writes the sheets).
- Pick: 2. The words stay, and POI is far from the status spot. Against it: smaller HP numbers, and two chips fill
  the card's height. 3 is the cheaper second: nothing moves, but the symbols have to be learnt.
- Cost for real: 1 is one line. 2 is the most: the HP numbers are printed by their own function; still to check are
  a Potion's HP animation, four-digit HP, the row switch, the open action menu and the TM view, plus DESIGN.md.
  3 is small: keep the script's symbol sheets, drop the lettered ones.
