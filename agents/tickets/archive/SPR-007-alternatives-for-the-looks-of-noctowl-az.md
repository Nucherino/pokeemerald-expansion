---
id: SPR-007
team: sprites
owner_team: art
title: Alternatives for the looks of Noctowl, Azumarill, Banette, Emolga
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 3
found_by: sprites lead
evidence: album_r2/ghost/back-01 #6 and #7, water/back-01 #5, electric/back-01 #3 (folders are upper case)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 241904
---

## What
Much-used team members whose back picture is one flat shape. Trainer battles are both rounds together (round 2 has 16 types).
- Noctowl (flying and ghost; 1963): a round brown back with two yellow tufts; no face, wings or pattern. `GHOST/back-01.png` #6.
- Azumarill (water and fairy; 1618): a solid blue ball with ears; only a few pale spots. `WATER/back-01.png` #5.
- Banette (ghost; 1277): a dark grey hump; the zipper and eye barely show. `GHOST/back-01.png` #7.
- Emolga (electric and flying; 1082): a small black mound with one yellow ear patch; the white face and yellow wings are not seen. `ELECTRIC/back-01.png` #3.


## Proposed change
- Noctowl: stronger feather bands and light edges on the back; a warmer, richer brown.
- Azumarill: a glossy highlight and deeper shadow side; a water-bubble sheen.
- Banette: a violet-blue rim light on the hood; a brighter zipper and eye.
- Emolga: a blue-black fur with a light edge; more yellow showing along the membrane.

Draw, for each Pokemon, the picture now and two or three alternatives, as for SPR-004 (`app/dev_scripts/monotype_sprite_looks.py`), for the owner to pick from. Recolours and small pixel touches of the existing art only; blue stays blue and no new poses. Nothing goes into the game before the pick. Sheet paths below are under `agents/results/`.


## Log

- 2026-12-26: sheets drawn, nothing in the game. Looks are data in `app/dev_scripts/monotype_sprite_looks.py`
  (entries for these twelve of SPR-007 to 009); the sheets are in the session's scratchpad (`r2/sprites2/`), not in
  git. Checks: `--sheet` runs for all 24 entries, the first twelve sheets come out pixel for pixel as before, `--apply`
  on copies reads back equal to the sheets for all 70 looks, `tests/docs_check.py` passes. Not built, not seen in the
  emulator, shiny colours not looked at, no second front frame looked at (no new touch is on a front). Recolours show
  on the front too. Waiting for the owner's pick.
- Noctowl: A (best) rows of feathers, warmer brown; B dark speckled cap, barred tail; C mahogany with a lit edge.
- Azumarill: A (best) wet gloss and deep shadow side; B bubbles and white spots; C aqua-blue with a light edge.
- Banette: A violet body, lit hood edge (the front turns half violet); B (best: the front stays grey) glowing eye and
  the gold zipper carried round the back of the head, which can read as a chain; C near-black with a sewn seam.
- Emolga: A blue-black fur, light edge (front ears and tail turn blue); B (best: the front is unchanged) the yellow
  membrane along both sides; C both, and yellow in both ears.
- Round r3x54 (51 games, 17 types): used again, trainer battles: Noctowl 950 (5 games), Azumarill 713 (4), Banette 468 (3), Emolga 503 (3). None of the 457 reviews and no bug
  report calls any of them dull, plain or ugly, or comments on its looks. `seen` 3: the third round they were fielded.
- Dec 26, the owner's picks from the three-round report: all four stay as they are. Dropped; the variants stay in app/dev_scripts/monotype_sprite_looks.py.
