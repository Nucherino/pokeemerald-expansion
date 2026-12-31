---
id: ANI-034
team: animation
owner_team: art
title: Three moves strike with a fist that does not read as one
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 4
found_by: The orchestrator, Dec 31, 2026: what the last tool reviews and the filming of every move's animation left behind
evidence: agents/work/ideas-1/audit/animation-3-every-other-move.md; app/graphics/battle_anims/sprites/horseshoe_fist.png (the grey block of Hammer Arm and Ice Hammer; also used by High Horsepower, Clangorous Soul and one Z-move) and app/graphics/battle_anims/sprites/feint_punch.png (Feint: a black outline filled with white); app/src/battle_anim_new.c, `gIceHammerPunchStompTemplate`; agents/results/moves_r4.md: Hammer Arm used 81 times in 14 of 126 games
depends_on: -
paths: app/src/battle_anim_new.c, app/data/battle_anim_scripts.s, app/graphics/battle_anims/sprites/
assignee: -
reviewer: -
tests: uv run tests/play/anim_sheet.py "Hammer Arm" "Ice Hammer" Feint --before DIR
tokens: 0
---

## What
Hammer Arm and Ice Hammer drop a grey block with three black stripes on the target, which then lies flat for more than a second. It is meant as
a fist seen from the side; on the screen it looks like a broken picture. Feint's fist is a white box with bars. Both pictures come with the
base project. The other punches use the fist from Emerald, which reads at once.

## Expected outcome
A player sees an arm or a fist strike.

## Proposed change
Three ways, for the owner to pick from short clips: *A (usual, and the smallest)*: the Emerald fist that the other punches use, larger and
falling from above. *B:* a new arm of 32 by 32 pixels, drawn for these moves in the style of the game's own hands. *C:* leave the pictures and
shorten the time the target lies flat. No damage, no accuracy, no timing of the battle itself changes.

## Accepted when
- The owner has picked from clips made in a trial build, before and after side by side.
- The three moves show the picked picture on both sides of the field, and High Horsepower's horseshoe still looks as before.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-k.md.
- 2026-12-31, orchestrator: Seen again in round ideas-1 (agents/results/ideas-1/audit/animation-3-every-other-move.md, 'Met most among the weak ones').
