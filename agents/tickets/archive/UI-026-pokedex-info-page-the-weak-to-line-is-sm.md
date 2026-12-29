---
id: UI-026
team: ui
owner_team: art
title: Pokedex info page: the 'Weak to' line is small and crowded into the lower left
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 5
found_by: ui-lead
evidence: reports of r3x54, 'Screens and menus' (electric-0, electric-2, ghost-0, water-0, water-1); app/src/pokedex_plus_hgss.c PrintMonWeaknesses
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 240670
---

## What
5 games of round 3. On the Pokedex INFO page the weakness line sits between the sprite and the description box, in the narrowest font, close to the screen's left edge. Nothing is clipped, but players find it cramped and hard to read. "the 'Weak to' line at the bottom-left is tiny and sits on the edge of the picture" (electric-0).


## Proposed change
Three options to draw: (A) a shorter description box (three lines, smaller gap) and a taller weakness row; (B) the weaknesses in the right column under HT and WT, which move up; (C) as now, with a larger font for 'Weak to' and a margin from the edge.


## Log

- Dec 26: filed (round 3).
- Dec 26: options drawn (sheet UI-026.png from app/dev_scripts/monotype_ui_options.py), on the INFO page of EXEGGUTOR
  (seven weaknesses, one x4). A: the description box starts 16 pixels lower with three lines in a narrower font, and the
  weaknesses get a full-width row in the normal font. B: HT and WT on one line, the weaknesses in two rows under them,
  the footprint to the left of them, the types 3 pixels up. C: as now with a larger "Weak to" 8 pixels in; the HT/WT
  box loses 15 pixels on its left to make room.
  Three lines in the normal font do not hold the descriptions, and in the narrow font only 837 of 1315 fit: A needs the
  narrower font for the rest (all 1315 fit in it), as EXEGGUTOR's does, and it reads worse than today's.
  Suggested: B. The line leaves the lower left and the description stays as it is; its chips are still small, and the
  right column gets full. A has by far the clearest row, if the narrower description is acceptable. C changes least and
  leaves the chips as small as now.
  Not checked: B and C with other Pokémon; B's one line needs a narrower font for the largest heights and weights.
  Build, roughly, all in app/src/pokedex_plus_hgss.c (PrintMonWeaknesses, PrintMonInfo) and
  app/graphics/pokedex/hgss/tilemap_info_screen.bin: C about 15 lines and a small tilemap edit; A about 40 (the
  description is rewrapped by code) and the box's top edge; B about 60, with footprint, type icons and HT/WT moved. The
  page shown right after a catch is the same one and changes with it.
- Dec 26, the owner's picks from the three-round report: U11: the owner keeps the screen as it is now. Dropped; the option sheet stays in app/dev_scripts/monotype_ui_options.py.
