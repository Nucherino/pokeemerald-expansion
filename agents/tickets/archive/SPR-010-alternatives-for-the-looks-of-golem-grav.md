---
id: SPR-010
team: sprites
owner_team: art
title: Alternatives for the looks of Golem, Graveler, Noibat, Shuppet
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 12
found_by: sprites-lead
evidence: agents/results/album_r3: GROUND/back-02 #5, GROUND/back-01 #20, DRAGON/back-01 #1, GHOST/back-01 #2
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 160376
---

## What
Much-used team members whose back picture is plain next to their team-mates. No player called any of them dull (no round-3 review calls any Pokemon dull); they are picked on use and on the picture. Trainer battles are the three rounds together; "games" is round 3.
- Golem (rock and ground; 2571 battles, 13 final teams, the most used not yet listed): an olive-green dome of shell plates with one arm and no head or face. `GROUND/back-02.png` #5.
- Graveler (rock and ground; 1324): one grey-olive lump and a hand. `GROUND/back-01.png` #20.
- Noibat (dragon and flying; 1756): a flat purple cut-out of two ears and a neck; no eye, no wings. `DRAGON/back-01.png` #1.
- Shuppet (ghost; 1195): a flat violet shape, the face turned away. `GHOST/back-01.png` #2.

## Proposed change
- Golem: stronger light and dark seams between the plates; a warmer or greyer rock that stands off the grass backgrounds.
- Graveler: lit facets and darker cracks; a warmer brown-grey.
- Noibat: a lit edge on the ears, the pink of the inner ear showing, lighter neck fur.
- Shuppet: a glow at the eye and horn tip; deeper shade with a lit rim on the head.

Draw, for each Pokemon, the picture now and two or three alternatives, as for SPR-004 (`app/dev_scripts/monotype_sprite_looks.py`), for the owner to pick from. Recolours and small pixel touches of the existing art only; blue stays blue and no new poses. Nothing goes into the game before the pick. Sheet paths are under `agents/results/album_r3/`.


## Log

- 2026-12-26: filed from round r3x54. The pictures were looked at in the album crops; nothing drawn yet. `seen` is the number of the 51 round-3 games that fielded one of the four.
- 2026-12-26: sheets drawn, nothing in the game, waiting for the owner's pick. Looks are data in
  `app/dev_scripts/monotype_sprite_looks.py`; the sheets are in the session's scratchpad (`r3/sprites3/`), not in git.
  All four backs gain clearly. Recolours show on the front too.
- Golem: A (best: keeps its colour) lit plate edges, deeper olive; B the same in grey stone; C in earth brown.
- Graveler: A rock faces and cracks, today's colour; B (best) A in a warm brown-grey; C slate, lit from the left.
- Noibat: A brighter violet, lit ear edges; B (best) the inner ears its front wears (strictly, a back view would not
  show them); C deep violet, pink edge light, paler neck fur (the fur is faint).
- Shuppet: A deep shade and a lit rim; B (best) glowing eye and horn tip (the front barely changes its eye); C wisps
  rising from the hem (the weakest of the three).
- Checks: `--sheet` runs for all 32 entries, the 24 earlier sheets come out pixel for pixel as before, `--apply` on
  copies reads back equal to the sheets for the 24 new looks and leaves `shiny.pal` alone, `tests/docs_check.py`
  passes. Shiny backs with the touches were looked at (nothing broken). Not built, not seen in the emulator, no second
  front frame looked at (no new touch is on a front). Golem and Graveler's Alolan forms have their own files and are
  not touched.
- Dec 26, the owner's picks from the three-round report: Graveler A; Golem, Noibat and Shuppet stay as they are.
- Dec 26: written into the game with `monotype_sprite_looks.py --apply` (Graveler A). The new pictures were put beside the panels the owner picked from: back and front are the same, pixel for pixel. `make`, the colour check (0 failures) and the smoke test (55/55) pass. The script now lists them as in the game.
