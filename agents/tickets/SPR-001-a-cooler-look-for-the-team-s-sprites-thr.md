---
id: SPR-001
team: sprites
title: A cooler look for the team's sprites: three samples, the owner picks
status: building
needs_owner: yes
size: normal
seen: 1
found_by: the orchestrator
evidence: the morning report's sheet of the three looks
tokens: 0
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
