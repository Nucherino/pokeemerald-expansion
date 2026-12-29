---
id: TLS-007
team: tools
owner_team: engineering
title: battle: 'fight 2' and 'fight 3' both chose the same move
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: a player (steel, night1)
evidence: agents/saved_runs/steel-average-0-night1/bugs.md, first line (branch claude/night1-m5)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 116941
---

## What
On Route 103 against a wild Shroomish, with a Tinkatink that knew three moves (Astonish, Baby-Doll Eyes, Fairy Wind in some order), 'fight 1' used Astonish and both 'fight 2' and 'fight 3' used Baby-Doll Eyes. Fairy Wind could not be reached by number.

## Proposed change
Find out whether the tool numbers the moves in another order than it shows them, or moves the cursor wrongly with three moves (or after a move was just learned), and fix it. A step in tests/play/check_play.py that uses each of a three-move Pokémon's moves by number and reads back which one was used.

## Log
Reproduced, and the session log shows the same: after "fight 3", "fight 2" used move 3 again. The player was right.
Cause: the cursor helper pressed left/right first. From box 3 to box 2 it pressed RIGHT onto the empty fourth box, which
the game refuses, then confirmed the move it was still on. `auto` uses the same path, so it was affected too.
Changed: `move_cursor` (agents/mcp/play/menus.py) goes left and up first, then right and down. New step in
tests/play/check_play.py (each move of a three-move Pokémon by number); it failed before the fix.
The replies already name the move used and number the move list, so their wording and the descriptions are unchanged.
Checks: check_play.py all ok; docs_check.py 0 missing.
