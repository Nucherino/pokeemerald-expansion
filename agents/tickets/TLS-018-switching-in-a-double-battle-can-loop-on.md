---
id: TLS-018
team: tools
title: Switching in a double battle can loop on the party screen
status: building
needs_owner: no
size: normal
seen: 4
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/battles.py:66-75 (no check that the Pokemon is already out); notes of fire (Cave of Origin), ghost (Victory Road), poison, steel (Space Center)
tokens: 0
---

## What
In a double or tag battle `switch N` can leave 'Choose a POKeMON' coming back again and again. The tool refuses only fainted Pokemon, not the one already out beside you, which the game turns down. A steel player was asked for a replacement with nobody listed as able to fight. A poison player sent in the wrong Pokemon because the numbers did not match the screen.

## Proposed change
Refuse a Pokemon that is already out and say so; after a refused pick press B and report. Check the forced switch in a double and in Steven's tag battle on a save.

## Log

- Night 1 bugs round: the missing check read in the code; the loop, the empty list and the numbers not reproduced.
