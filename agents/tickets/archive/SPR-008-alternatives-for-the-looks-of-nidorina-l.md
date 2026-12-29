---
id: SPR-008
team: sprites
owner_team: art
title: Alternatives for the looks of Nidorina, Liepard, Grumpig, Machamp
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 3
found_by: sprites lead
evidence: album_r2/poison/back-01 #3, dark/back-01 #6, psychic/back-01 #6, fighting/back-01 #6 (folders are upper case)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 46770
---

## What
Much-used team members that look flat beside their team-mates. Trainer battles are both rounds together.
- Nidorina (poison; 1589): pale blue with little shading; fades into the light battle backgrounds. `POISON/back-01.png` #3.
- Liepard (dark; 1560): a plain purple head and neck; the body and its spots are mostly out of the picture. `DARK/back-01.png` #6.
- Grumpig (psychic; 1286): one large flat magenta back. `PSYCHIC/back-01.png` #6.
- Machamp (fighting; 998): grey all over, the least powerful-looking colour for the team's strongest-looking Pokemon. `FIGHTING/back-01.png` #6.


## Proposed change
- Nidorina: deeper blue shadows and darker spots and spikes.
- Liepard: brighter gold rosettes and a lit edge along the neck.
- Grumpig: deeper shade on one side; brighter black pearls and tail.
- Machamp: a bluer or warmer skin with strong muscle highlights and a gold belt accent.

Draw, for each Pokemon, the picture now and two or three alternatives, as for SPR-004 (`app/dev_scripts/monotype_sprite_looks.py`), for the owner to pick from. Recolours and small pixel touches of the existing art only; blue stays blue and no new poses. Nothing goes into the game before the pick. Sheet paths below are under `agents/results/`.


## Log

- 2026-12-26: sheets drawn, nothing in the game. Looks are data in `app/dev_scripts/monotype_sprite_looks.py`
  (entries for these twelve of SPR-007 to 009); the sheets are in the session's scratchpad (`r2/sprites2/`), not in
  git. Checks: `--sheet` runs for all 24 entries, the first twelve sheets come out pixel for pixel as before, `--apply`
  on copies reads back equal to the sheets for all 70 looks, `tests/docs_check.py` passes. Not built, not seen in the
  emulator, shiny colours not looked at, no second front frame looked at (no new touch is on a front). Recolours show
  on the front too. Waiting for the owner's pick.
- Nidorina: A (best) deeper blue, darker spots; B more poison spots and dark spike tips (the spots read as noise);
  C strong light and shade in today's teal.
- Liepard: A four gold rosettes (modest); B lit edge and brighter eye (gains little); C (best) deep plum, rosettes and
  lit edge (the front turns a brighter violet). Little of it is in the back picture.
- Grumpig: A (best: keeps its colour) deep shade and bright top; B plum, hot pink tail; C both. Shade and colour only.
- Machamp: A blue skin, muscles cut in; B warm tan-grey skin; C (best) A with a champion's belt across the back.
- Round r3x54 (51 games, 17 types): used again, trainer battles: Nidorina 778 (3 games), Liepard 524 (3), Grumpig 809 (3), Machamp 547 (3). None of the 457 reviews and no bug
  report calls any of them dull, plain or ugly, or comments on its looks. `seen` 3: the third round they were fielded.
- Dec 26, the owner's picks from the three-round report: all four stay as they are. Dropped; the variants stay in app/dev_scripts/monotype_sprite_looks.py.
