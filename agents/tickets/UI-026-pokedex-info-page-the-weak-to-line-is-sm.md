---
id: UI-026
team: ui
title: Pokedex info page: the 'Weak to' line is small and crowded into the lower left
status: open
needs_owner: yes
size: normal
seen: 5
found_by: ui-lead
evidence: reports of r3x54, 'Screens and menus' (electric-0, electric-2, ghost-0, water-0, water-1); app/src/pokedex_plus_hgss.c PrintMonWeaknesses
tokens: 0
---

## What
5 games of round 3. On the Pokedex INFO page the weakness line sits between the sprite and the description box, in the narrowest font, close to the screen's left edge. Nothing is clipped, but players find it cramped and hard to read. "the 'Weak to' line at the bottom-left is tiny and sits on the edge of the picture" (electric-0).


## Proposed change
Three options to draw: (A) a shorter description box (three lines, smaller gap) and a taller weakness row; (B) the weaknesses in the right column under HT and WT, which move up; (C) as now, with a larger font for 'Weak to' and a margin from the edge.


## Log

- Dec 26: filed (round 3).
