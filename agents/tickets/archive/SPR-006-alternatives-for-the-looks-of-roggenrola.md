---
id: SPR-006
team: sprites
owner_team: art
title: Alternatives for the looks of Roggenrola, Arbok, Poliwhirl, Dubwool
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 3
found_by: sprites lead
evidence: album54/rock/back-01 #2, poison/back-01 #4, app/graphics/pokemon/poliwhirl/back.png, normal/back-01 #6
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Four much-used Pokemon whose back picture is a plain blob of one colour.
- Roggenrola (rock; 822 trainer battles, 3 final teams): a small dark navy ball with a brown stub; its yellow eye is not seen from behind.
- Arbok (poison; 710, 2): a flat purple hood with no markings, although the front has a bright face pattern.
- Poliwhirl (water; 673, 3): a dark blue lump and one white glove.
- Dubwool (normal; 677, 2): grey, white and black patches that look dirty rather than fluffy.

## Proposed change
- Roggenrola: (a) a lighter blue-grey rock with sharp facet highlights; (b) a warm glow at the rim of the body, as light from the ear hole; (c) a brighter stone on top.
- Arbok: (a) add the hood pattern (red, yellow, black) faintly showing on the back; (b) dark bands across the hood; (c) deeper shadow and a gloss stripe.
- Poliwhirl: (a) brighter blue with a glossy highlight; (b) stronger dark-to-light shading; (c) show part of the white belly edge.
- Dubwool: (a) clean white wool with blue-grey shading; (b) deeper black patches and red-brown horns as the accent; (c) a warm cream wool.

Draw, for each Pokemon, the picture now and two or three alternatives at four times size (back in front of a battle background, and the front), with the type rim on, as one sheet for the owner to pick from. Recolours and small pixel touches of the existing art only; blue stays blue and no new poses. Nothing goes into the game before the pick.


## Log

- 2026-12-26: sheets drawn, nothing in the game. Looks are data in `app/dev_scripts/monotype_sprite_looks.py`
  (`--sheet OUT`, `--apply SPECIES VARIANT`; --apply was only run on copies, where all 34 looks read back equal to the
  sheets). The pictures are in the session's scratchpad (`all54/sprites/`), not in git. Not built, not seen in the
  emulator; shiny colours were not looked at; of the fronts' second animation frames only Granbull's was. `monotype_rich_palettes.py
  --check` passes on the unchanged tree. Waiting for the owner's pick.
- Roggenrola: A (best) light blue-grey facets; B brighter stone on top. The warm glow was drawn and dropped: beside
  the yellow rock rim it read as a painted belt.
- Arbok: A (best) the hood pattern, faint; B dark bands; C deeper shadow and gloss.
- Poliwhirl: A (best) brighter blue with gloss; B stronger shading. The white belly edge was drawn and dropped: from
  behind it read as a third glove.
- Dubwool: A (best) clean white fleece (the back's dark patches become shade; the front keeps its own); B black
  patches, red-brown horns; C warm cream.
- Round r2x54: used again, trainer battles (round 1 in brackets): Arbok 961 (710), 3 final teams; Roggenrola 523 (822), 0; Poliwhirl 269 (673), 0; Dubwool not yet seen (Normal is not collected). No player review names any of them for their looks.
- Round r3x54 (51 games, 17 types): used again, trainer battles: Roggenrola 443 (2 games), Arbok 629 (3), Poliwhirl 570 (3), Dubwool none (no Normal games). None of the 457 reviews and no bug
  report calls any of them dull, plain or ugly, or comments on its looks. `seen` 3: the third round they were fielded.
- Dec 26, the owner's picks from the three-round report: all four stay as they are. Dropped; the variants stay in app/dev_scripts/monotype_sprite_looks.py.
