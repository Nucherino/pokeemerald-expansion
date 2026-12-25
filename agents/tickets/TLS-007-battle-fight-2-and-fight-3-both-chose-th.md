---
id: TLS-007
team: tools
title: battle: 'fight 2' and 'fight 3' both chose the same move
status: building
needs_owner: no
size: normal
seen: 1
found_by: a player (steel, night1)
evidence: agents/saved_runs/steel-average-0-night1/bugs.md, first line (branch claude/night1-m5)
tokens: 0
---

## What
On Route 103 against a wild Shroomish, with a Tinkatink that knew three moves (Astonish, Baby-Doll Eyes, Fairy Wind in some order), 'fight 1' used Astonish and both 'fight 2' and 'fight 3' used Baby-Doll Eyes. Fairy Wind could not be reached by number.

## Proposed change
Find out whether the tool numbers the moves in another order than it shows them, or moves the cursor wrongly with three moves (or after a move was just learned), and fix it. A step in tests/play/check_play.py that uses each of a three-move Pokémon's moves by number and reads back which one was used.

## Log
