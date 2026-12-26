---
id: SPR-011
team: sprites
title: Alternatives for the looks of Duskull, Cubchoo, Swellow, Perrserker
status: open
needs_owner: yes
size: normal
seen: 9
found_by: sprites-lead
evidence: agents/results/album_r3: GHOST/back-01 #1, ICE/back-01 #2, FLYING/back-01 #15, STEEL/back-01 #6
tokens: 0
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
