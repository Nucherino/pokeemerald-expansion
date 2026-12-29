---
id: SPR-002
team: sprites
owner_team: art
title: Richer colours for every Pokemon by one rule (the owner's pick B)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: owner
evidence: the owner picked looks A and B of SPR-001 in the night report
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 572851
---

## What


## Proposed change


## Log
- Built: `app/dev_scripts/monotype_rich_palettes.py` makes the game's copy of every battle palette (normal, shiny,
  female, Alcremie's creams) where the build ran gbagfx (`app/graphics_file_rules.mk`); nothing generated is
  committed. 2,880 palettes changed; 3 left (the Egg and the "?" placeholder). The palettes the trial skipped (short
  files, forms without their own picture) are handled. ROM use unchanged: 27,314,360 bytes before and after.
- Changes to the drawn look, from the guard rails: blues stay blue (Greninja, whose line is also black again, not
  maroon), browns and khakis stay warm (Blaziken, Arcanine), whites and pale greys are tinted less or not at all
  (Volcarona, Charizard).
- Checks of the first round: `make check -j2` on `test/event_object_movement.c` 1/1. The full `make check` was not run.
- Looked at: every front picture, six battles, summary, Pokédex. The water and pond battles had their background
  forced in a patched copy of the ROM.

Second round, after review:
- No colour ends paler: new guard rail, saturation (OKLab chroma over lightness, as the screen shows it) at least 96%
  of today's less 0.004. A shade takes less lightness change until it holds, else keeps today's colour. The drawn rule
  as first built failed it in 1,814 palettes (yellows, pinks, creams, pale fur). Deeper shadows may lose a little raw
  chroma, never saturation. Guard rails now put 636 colours in 385 palettes back.
- All palettes are made by one run in the `generated` step (a stamp file), so a redrawn picture or a changed `.pal`
  rebuilds them; `build/` need not be deleted. Palettes-only rebuild: 21 s with `gbagfx` before, 14 s now.
- The tinted outlines stay as built.
- Checks of this round: `make -j4` (no new warnings), `make check` on `test/monotype.c` 69/69, smoke 55/55,
  `--check` 0 failures (it is also a CI step, not yet run there), `docs_check.py` 0 missing. ROM use 27,314,480 bytes:
  no symbol changes size by this work; the 120 bytes over the first measurement are the credits change already on the
  branch.
