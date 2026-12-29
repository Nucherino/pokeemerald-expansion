---
id: TLS-030
team: tools
owner_team: engineering
title: A Ball is used after the wild Pokemon has fainted ('Aaa used the Ultra Ball')
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 4
found_by: players, round all54 (first pass)
evidence: poison-average-1, rock-average-2, ground-average-2, dark-average-2 reports; agents/mcp/play/wild.py, battles.py
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 170131
---

## What
Players report that a wild Pokemon fainted (their own attack) and then the line 'Aaa used the Ultra Ball' (or Great/Premier) appeared, with that Ball gone from the bag. 'Aaa' is the player's name. The game's victory-catch feature is off (B_FLAG_VICTORY_CATCH_* are 0, include/config/battle.h:383), so this is either the tool choosing a Ball at the wrong moment or an old line read again.

## Proposed change
Reproduce first: from a save, `battle` 'ball X' then 'fight N' with repeat=3 on a wild Pokemon, then `catch` with a KO, counting the bag before and after. If the bag count is right, make the old line not be repeated.

## Log
- Cause not found. Not reproduced.
- Cause found and reproduced: the tool, not the game; no Ball is thrown. Picking a Ball in the battle's bag writes
  "{PLAYER} used the X." into the field's text buffer (`gStringVar4`, `RemoveUsedItem` in `app/src/item_use.c`), and no
  box shows it. `advance` (`play/screen.py`) read that buffer once the battle was over and told it as a new line. The
  Ball missing from the bag is the earlier throw's (in the dark-average-2 report the second Ball, a Premier, had been
  refused: none in the bag). The same line was reported after successful catches.
- Fix: during a battle `new_text` takes what is in that buffer as already read (the evolution scene still reads it).
  A step in `tests/play/check_play.py` (`check_bag`) fails without it. `check_play.py` and `check_server.py` pass.
- Seen while testing, not changed: an older `check_bag` step ("Cyndaquil used Tackle!") can fail by chance, when Tackle
  knocks out the rigged wild Pokemon, which keeps its own small HP (2 of 3 runs of `check_bag` alone, 0 of 1 full run).
