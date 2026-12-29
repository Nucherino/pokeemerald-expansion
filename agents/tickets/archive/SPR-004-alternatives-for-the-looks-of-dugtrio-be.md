---
id: SPR-004
team: sprites
owner_team: art
title: Alternatives for the looks of Dugtrio, Beartic, Dusclops, Mightyena
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 3
found_by: sprites lead
evidence: album54/ground/back-01 #3, ice/back-01 #4, ghost/back-01 #7, dark/back-01 #4
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 262556
---

## What
The player looks at the back picture all game; these four look dull there. All are top of their type's teams.
- Dugtrio (ground; 1070 trainer battles, 5 final teams): two smooth red-brown lumps, no noses, no third head, no soil. Reads as nothing.
- Beartic (ice; 766, 5): one flat pale blue shape that fades into the light backgrounds; the beard is the only detail.
- Dusclops (ghost; 731, 4): a flat olive-grey hump, no eye, nothing ghostly.
- Mightyena (dark; 852, 1): a near-black mass; the mane and body run together.

## Proposed change
- Dugtrio: (a) warmer, lighter brown with strong highlights and dark seams between the heads; (b) add a rim of broken soil and pebbles along the bottom; (c) add the third head and a tip of nose showing from behind.
- Beartic: (a) deeper blue shadow planes under the shoulder and neck, white highlights on the edge; (b) bright cyan ice beard and crest as the accent; (c) whiter fur with a darker blue outline.
- Dusclops: (a) violet-grey body with darker bands; (b) glowing red-pink or yellow seams between the wrappings; (c) a stronger light side and near-black gaps for depth.
- Mightyena: (a) blue-grey highlights on the back fur to separate it from the mane; (b) lighter silver-grey coat against the black mane; (c) a brighter red eye and muzzle detail.

Draw, for each Pokemon, the picture now and two or three alternatives at four times size (back in front of a battle background, and the front), with the type rim on, as one sheet for the owner to pick from. Recolours and small pixel touches of the existing art only; blue stays blue and no new poses. Nothing goes into the game before the pick.


## Log

- 2026-12-26: sheets drawn, nothing in the game. Looks are data in `app/dev_scripts/monotype_sprite_looks.py`
  (`--sheet OUT`, `--apply SPECIES VARIANT`; --apply was only run on copies, where all 34 looks read back equal to the
  sheets). The pictures are in the session's scratchpad (`all54/sprites/`), not in git. Not built, not seen in the
  emulator; shiny colours were not looked at; of the fronts' second animation frames only Granbull's was. `monotype_rich_palettes.py
  --check` passes on the unchanged tree. Waiting for the owner's pick.
- Dugtrio: A warm light brown, lit tops, dark seams; B (best) A plus soil; C B plus two nose tips (small, reads
  weakest). The third head is the lump already behind; a whole new head would be a redraw.
- Beartic: A (best) deep blue shadow planes and white edge; B cyan beard and ice crest; C whiter fur, blue outline.
- Dusclops: A violet-grey; B (best) glowing pink seams; C lit right side, near-black gaps.
- Mightyena: A blue-grey back fur; B (best) silver back coat under the black mane; C A plus red eye and muzzle.
- Round r2x54 (48 games, 16 types): used again, trainer battles (round 1 in brackets): Dugtrio 486 (1070), 1 final team; Beartic 585 (766), 3; Dusclops 704 (731), 2; Mightyena 627 (852), 2. No player review names any of them for their looks.
- Round r3x54 (51 games, 17 types): used again, trainer battles: Dugtrio 573 (3 games), Beartic 590 (3), Dusclops 323 (2), Mightyena 838 (3). None of the 457 reviews and no bug
  report calls any of them dull, plain or ugly, or comments on its looks. `seen` 3: the third round they were fielded.
- Dec 26, the owner's picks from the three-round report: Dugtrio C, Beartic B, Dusclops B; Mightyena stays as it is.
- Dec 26: written into the game with `monotype_sprite_looks.py --apply` (Dugtrio C, Beartic B, Dusclops B). The new pictures were put beside the panels the owner picked from: back and front are the same, pixel for pixel. `make`, the colour check (0 failures) and the smoke test (55/55) pass. The script now lists them as in the game.
