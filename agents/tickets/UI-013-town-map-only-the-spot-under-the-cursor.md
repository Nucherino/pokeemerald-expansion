---
id: UI-013
team: ui
title: Town map: only the spot under the cursor has a name
status: open
needs_owner: yes
size: normal
seen: 3
found_by: players, night 1 (18 fresh games), second half
evidence: notes of grass, fairy, psychic (PokeNav HOENN MAP)
tokens: 95368
---

## What
The full map shows unnamed dots and small icons; to find a town, or what can be flown to, the player scrolls over each.

## Proposed change
Owner picks from pictures: a short legend, clearer marks for visited towns and the player, or leave as the base game has it.

## Log

- Night 1 bugs round: filed from the notes; the screen was not looked at.
- Sketch (branch t/LOOKS2): `LOOK_MAP_AID` in `app/include/monotype_looks2.h`; all real builds, no mock-ups. A (0)
  today. B (1) PokéNav full map: a line 'CITY / TOWN' with the two colours (it sits over the sea, just under Dewford);
  FLY map: 'FLY to where?' becomes 'can fly / not visited' with the two marks. C (2) PokéNav full map: places never
  visited get the FLY map's grey mark (zoomed view unchanged; grey does not say city or town). D (3) a yellow frame
  around the player's head on both maps (a still box, not blinking).
- Pick: C. Players asked what can be flown to, and it uses marks the FLY map already shows.
- The real change: keep one branch of the switch (`region_map.c`, `pokenav_region_map.c`, two prototypes in
  `region_map.h`), check zoom in and out and leaving the screen, take the pictures again. D's frame is drawn in code;
  a real one would be a small PNG (new art: the owner's yes).
