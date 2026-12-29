---
id: SPR-005
team: sprites
owner_team: art
title: Alternatives for the looks of Abomasnow, Cyclizar, Goodra, Granbull
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 3
found_by: sprites lead
evidence: album54/ice/back-01 #6, dragon/back-01 #2, dragon/back-01 #6, fairy/back-01 #5
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
These four look washed-out or muddy in the back picture.
- Abomasnow (ice; 407, 3 final teams): the front is white and vivid green, the back is flat grey with a few dark green spots. It is the drawn art, not a wrong palette, but it reads as another Pokemon.
- Cyclizar (dragon; 693, 3): dark, muddy olive green; only the orange spot stands out.
- Goodra (dragon; 435, 4): pale lavender-pink all over, little shading.
- Granbull (fairy; 719, 3): one flat dusty mauve, a grey collar.

## Proposed change
- Abomasnow: (a) white snow coat with blue shading; (b) stronger, brighter green on the back spikes and tips; (c) both.
- Cyclizar: (a) brighter emerald green; (b) black-green with a vivid orange and yellow accent on the crest and spine; (c) more contrast between back plate and neck.
- Goodra: (a) deeper violet shadows and white-pink highlights; (b) a richer purple belly and horn tips with bright green spots; (c) a glossy, slimy highlight line.
- Granbull: (a) a brighter pink-magenta; (b) a gold or blue studded collar as the accent; (c) darker shadow side and dark ear insides.

Draw, for each Pokemon, the picture now and two or three alternatives at four times size (back in front of a battle background, and the front), with the type rim on, as one sheet for the owner to pick from. Recolours and small pixel touches of the existing art only; blue stays blue and no new poses. Nothing goes into the game before the pick.


## Log

- 2026-12-26: sheets drawn, nothing in the game. Looks are data in `app/dev_scripts/monotype_sprite_looks.py`
  (`--sheet OUT`, `--apply SPECIES VARIANT`; --apply was only run on copies, where all 34 looks read back equal to the
  sheets). The pictures are in the session's scratchpad (`all54/sprites/`), not in git. Not built, not seen in the
  emulator; shiny colours were not looked at; of the fronts' second animation frames only Granbull's was. `monotype_rich_palettes.py
  --check` passes on the unchanged tree. Waiting for the owner's pick.
- Abomasnow: A white coat; B bright green spikes; C (best) both.
- Cyclizar: A emerald; B (best) black-green with orange and gold crest and spine; C light back plate, dark neck.
- Goodra: A (best) deep violet shadows, pink-white lights; B purple belly and horn tips, three green marks; C gloss.
- Granbull: A pink-magenta; B (best) magenta with gold collar (studs on the back only, the front is recoloured gold);
  C darker shadow side and ear insides.
- Round r2x54: used again, trainer battles (round 1 in brackets): Abomasnow 489 (407), 3 final teams; Cyclizar 517 (693), 1; Goodra 214 (435), 2; Granbull 466 (719), 2. No player review names any of them for their looks.
- Round r3x54 (51 games, 17 types): used again, trainer battles: Abomasnow 357 (3 games), Cyclizar 602 (3), Goodra 331 (3), Granbull 678 (3); Mega Abomasnow was also used (ICE album). None of the 457 reviews and no bug
  report calls any of them dull, plain or ugly, or comments on its looks. `seen` 3: the third round they were fielded.
- Dec 26, the owner's picks from the three-round report: Abomasnow A; Cyclizar, Goodra and Granbull stay as they are.
- Dec 26: written into the game with `monotype_sprite_looks.py --apply` (Abomasnow A). The new pictures were put beside the panels the owner picked from: back and front are the same, pixel for pixel. `make`, the colour check (0 failures) and the smoke test (55/55) pass. The script now lists them as in the game.
