---
id: SPR-001
team: sprites
owner_team: art
title: A cooler look for the team's sprites: three samples, the owner picks
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the orchestrator
evidence: the morning report's sheet of the three looks
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 462905
---

## What
The owner wants the team's Pokémon to look cooler by small means (slight touch-ups or recolours, no overhaul). Three looks were drawn as samples on six WATER and six FIRE Pokémon; nothing is in the game.

## Proposed change
A. Type glow: a one-pixel rim in the team type's colour on the player's Pokémon in battle. Small C code in app/src/monotype/, no art; needs one free sprite palette (not checked) and may have to hide during busy move animations; weak where rim and body share a colour, and on grey types.
B. Richer colours: a script deepens shadows, brightens lights and tints the outline of every normal.pal and shiny.pal. No game code; safest, least noticed; it changes foes too; 38 of 1,407 palettes need a look.
C. Earned colours: a second palette per Pokémon tinted to the team's type, shown from a milestone. Generated palettes (about 90 KB) and palette hooks in battle, summary, box, Pokédex and evolution; 16 more types need their two colours chosen; a few Pokémon lose a signature colour and need a hand list.
The sample maker's pick: A thin and always on, C later as the late reward.

## Log
- The owner picked A (a thin rim in the type's colour, always on) and B (richer colours); B is SPR-002.
- A is built: a solid one-pixel rim in the team type's colour, around the player's own Pokémon only. It is drawn into
  the back picture as it loads (`app/src/monotype/rim.c`), in a colour the picture does not use, so it takes no
  sprite, no palette slot and nothing per frame, and follows every animation. The pictures that use all 15 colours
  (76 files of 1,865) give up the shade nearest to another. Where a picture reaches the left, right or top of its
  64x64 frame, the edge pixel turns into the rim. Colours: `app/src/monotype/data/rim_colors.h`; off with
  `MONOTYPE_TEAM_RIM`. Measured cost at load: about 0.7 of a frame, 1.3 for a full palette.
- The colours are light, saturated tones (cream and white-gold vanish on the grass and water backgrounds, which are
  nearly white). Judged on two Pokémon per type on grass, water and cave. Weakest at the game's size: Normal (soft
  gold, least on Zigzagoon), Rock on the pale backgrounds, and a rim on a body of its own colour (Pikachu, Charizard,
  Gengar). A transformed Ditto keeps the rim; a substitute doll has none. In the battle Frontier a rented
  team would wear it too.
- Checks: `make -j4` without warnings; `make check -j4 TESTS="test/monotype.c"` 68/68 (the new test fails without
  the hook); the Move Animations tests 9/9 with the rim forced on for the run; `tests/play/smoke.py` 55/55;
  `tests/docs_check.py` 0 missing. Story check and the full `make check` not run. Looked at: all 18 types on grass,
  water and cave backgrounds, doubles, big sprites, Earthquake, Thunderbolt, Surf, Explosion, Fly, Dig, Substitute,
  Transform, Double Team, Minimize, switching and fainting (the animation pictures were taken before the colours were
  brightened; only the colour table changed since). Not looked at: Wally's lesson and a partner battle (in
  the unit test only), and on real hardware.
