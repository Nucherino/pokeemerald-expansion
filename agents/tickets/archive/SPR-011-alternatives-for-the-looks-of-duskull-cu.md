---
id: SPR-011
team: sprites
owner_team: art
title: Alternatives for the looks of Duskull, Cubchoo, Swellow, Perrserker
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 9
found_by: sprites-lead
evidence: agents/results/album_r3: GHOST/back-01 #1, ICE/back-01 #2, FLYING/back-01 #15, STEEL/back-01 #6
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 212767
---

## What
The next most used with a plain back picture, two of them for Steel and Ghost. No player called any of them dull. Trainer battles are the three rounds together; "games" is round 3.
- Duskull (ghost; 969 battles): a dull olive-grey mound with two cream stripes; the skull mask is not seen. `GHOST/back-01.png` #1.
- Cubchoo (ice; 1270): a small flat light-blue ball that fades into the white backgrounds. `ICE/back-01.png` #2.
- Swellow (flying; 1836, also normal): one navy mass with a red throat; the forked tail is out of the picture. `FLYING/back-01.png` #15.
- Perrserker (steel; 942): a grey ruff under a black cap and two horns; no steel shine, no face. `STEEL/back-01.png` #6.

## Proposed change
- Duskull: the edge of the white mask showing, a red eye glow, a cooler violet-grey body.
- Cubchoo: deeper blue shade and a darker outline; a brighter drip of ice.
- Swellow: blue highlights down the feathers, a brighter red.
- Perrserker: a metal glint on the horns and cap; a warmer, more contrasted ruff.

Draw, for each Pokemon, the picture now and two or three alternatives, as for SPR-004 (`app/dev_scripts/monotype_sprite_looks.py`), for the owner to pick from. Recolours and small pixel touches of the existing art only; blue stays blue and no new poses. Nothing goes into the game before the pick. Sheet paths are under `agents/results/album_r3/`.


## Log

- 2026-12-26: filed from round r3x54. The pictures were looked at in the album crops; nothing drawn yet. `seen` is the number of the 51 round-3 games that fielded one of the four.
- 2026-12-26: sheets drawn, nothing in the game, waiting for the owner's pick. Looks are data in
  `app/dev_scripts/monotype_sprite_looks.py`; the sheets are in the session's scratchpad (`r3/sprites3/`), not in git.
  Recolours show on the front too.
- Duskull: A violet-grey body, white bone; B (best) A and the skull mask with its red eye at the head's edge; C
  near-black body under violet light.
- Cubchoo: A (best) deeper blue and dark outline; B bright icicle and glints; C frosted head. It gains little: it is
  small in the back picture and stays so.
- Swellow: A (best) rows of lit feathers, brighter red; B glossy wing with deep shade; C royal blue and scarlet.
- Perrserker: A (best) steel glint on horns and cap, a bluer ruff (modest: little changes); B warm ruff with lit locks;
  C a riveted blue-steel helmet (its front turns blue too: the biggest change of identity of the eight).
- Checks: as in SPR-010.
- Dec 26, the owner's picks from the three-round report: Duskull A; Cubchoo, Swellow and Perrserker stay as they are.
- Dec 26: written into the game with `monotype_sprite_looks.py --apply` (Duskull A). The new pictures were put beside the panels the owner picked from: back and front are the same, pixel for pixel. `make`, the colour check (0 failures) and the smoke test (55/55) pass. The script now lists them as in the game.
