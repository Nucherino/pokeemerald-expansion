---
id: SPR-009
team: sprites
owner_team: art
title: Alternatives for the looks of Golduck, Snover, Coalossal, Avalugg
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 3
found_by: sprites lead
evidence: album_r2/WATER/front-05 #7, ICE/back-01 #2 and #15, album54/rock/back-01 #5
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 46770
---

## What
Plain back pictures among the next most used. Trainer battles are both rounds together.
- Golduck (water; 849): a flat blue-violet silhouette; the red forehead gem and bill hardly show. `album_r2/WATER/front-05.png` #7 (the player's side).
- Snover (ice; 1046, the pre-evolution carried longest): a grey-green cone, dull beside the other Ice types. `album_r2/ICE/back-01.png` #2.
- Coalossal (rock; 634): a near-black heap with a few red dots; reads as a pile, not a creature. `album54/rock/back-01.png` #5.
- Avalugg (ice; 451): a pale wedge that almost vanishes on the light backgrounds. `album_r2/ICE/back-01.png` #15.


## Proposed change
- Golduck: richer blue with a highlight down the spines; the red gem glinting at the head's edge.
- Snover: whiter snow cap and a stronger green underneath.
- Coalossal: brighter ember seams glowing from inside; a lit edge on the coal.
- Avalugg: deeper blue ice shadows and a darker outline with sharp white facets.

Draw, for each Pokemon, the picture now and two or three alternatives, as for SPR-004 (`app/dev_scripts/monotype_sprite_looks.py`), for the owner to pick from. Recolours and small pixel touches of the existing art only; blue stays blue and no new poses. Nothing goes into the game before the pick. Sheet paths below are under `agents/results/`.


## Log

- 2026-12-26: sheets drawn, nothing in the game. Looks are data in `app/dev_scripts/monotype_sprite_looks.py`
  (entries for these twelve of SPR-007 to 009); the sheets are in the session's scratchpad (`r2/sprites2/`), not in
  git. Checks: `--sheet` runs for all 24 entries, the first twelve sheets come out pixel for pixel as before, `--apply`
  on copies reads back equal to the sheets for all 70 looks, `tests/docs_check.py` passes. Not built, not seen in the
  emulator, shiny colours not looked at, no second front frame looked at (no new touch is on a front). Recolours show
  on the front too. Waiting for the owner's pick.
- Golduck: A richer blue, lit spine; B (best) A and the red gem at the head's edge (only a few pixels, can read as a
  dot); C teal-blue with a shaded side.
- Snover: A (best) white snow cap, stronger green; B frosty blue coat; C pine fronds at the foot (weak). The female has
  her own back picture: `--apply` now writes the same touches into it (checked by picture).
- Coalossal: A ember seams; B (best) lit coal blocks and glowing seams; C slate-grey blocks, no glow.
- Avalugg: A deep blue ice; B white facets (subtle); C (best) both. Only a small wedge of it is in the back picture, so
  it gains less than the others.
- Round r3x54 (51 games, 17 types): used again, trainer battles: Golduck 487 (3 games), Snover 579 (3), Coalossal 145 (1), Avalugg none. None of the 457 reviews and no bug
  report calls any of them dull, plain or ugly, or comments on its looks. `seen` 3: the third round they were fielded.
- Dec 26, the owner's picks from the three-round report: Snover A, Avalugg A; Golduck and Coalossal stay as they are.
- Dec 26: written into the game with `monotype_sprite_looks.py --apply` (Snover A, Avalugg A). The new pictures were put beside the panels the owner picked from: back and front are the same, pixel for pixel. `make`, the colour check (0 failures) and the smoke test (55/55) pass. The script now lists them as in the game.
