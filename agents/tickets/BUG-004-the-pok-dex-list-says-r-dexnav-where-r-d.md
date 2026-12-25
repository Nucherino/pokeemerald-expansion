---
id: BUG-004
team: bugs
title: The Pokédex list says 'R DEXNAV' where R does nothing
status: building
needs_owner: no
size: small
seen: 1
found_by: a player (flying, night1)
evidence: agents/saved_runs/flying-average-0-night1/bugs.md, bug-2.png (branch claude/night1-m3); app/src/pokedex.c near line 1591
tokens: 0
---

## What
The Pokédex list's footer shows 'R DEXNAV', but with one Badge in Rustboro's Gym pressing R showed nothing. The code plays the R action only under some conditions (the DexNav flag, a map with wild Pokémon), and the footer does not follow them.

## Proposed change
Find when R opens the DexNav from the Pokédex and when it does not. Where it does not, the footer must not promise it: hide the hint, or (if cheap) show a one-line reason when R is pressed. A picture of both states.

## Log
