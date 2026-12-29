---
id: SPR-012
team: sprites
owner_team: art
title: Alolan Dugtrio (Steel's) back picture is still two smooth yellow lumps
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 5
found_by: sprite-lead
evidence: "round 4 album: steel/front-09.png #10, steel/front-12.png #1 (player's side); app/graphics/pokemon/dugtrio/alola/back.png; seen = 4 Steel and 1 Ground games whose Gym tables field DUGTRIO_ALOLA"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 165000
---

## What
The Dugtrio that Steel (and Ground) players carry is the Alolan one. Its back picture is two smooth yellow lumps with no dark seams, no soil and no third head: the same complaint as the ordinary Dugtrio before SPR-004, which only redrew the ordinary one. In battle only the tops show above the text box, ringed by the aura. No player called it dull; this is from the picture.

## Proposed change
Give `dugtrio/alola/back.png` the touches the owner picked for Dugtrio (lit tops, dark seams between the heads, broken soil along the bottom), with the hair kept gold, through `app/dev_scripts/monotype_sprite_looks.py`, as a before and after picture for the owner first. Changes: one back picture (and shared palette if needed: check the front). Size: small. New art, so it needs the owner's yes.

## Log
- Round 4 (animation and sprite pass): filed. Not offered in SPR-004 to 011, so not refused before.
- Dec 27: the owner asked for it to be drawn for them to look at ("draw M for me"); not to go into the game before their pick.
- Dec 27: three looks drawn on a cloud machine (the script takes `--apply dugtrio_alola A|B|C`); the owner picked C ("C"): drawn again, three manes over a bank of rock. Applied; one palette colour changes with it (normal and shiny), so the front is to be looked at in a real battle with the back before this is done.
- Dec 27: looked at in a real battle on the build of dev, back and front, normal and shiny: fine; the front does not use the changed colour. Done.
