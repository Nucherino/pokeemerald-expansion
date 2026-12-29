---
id: TLS-026
team: tools
owner_team: engineering
title: `train` says nothing when the team is lost: whiteout, money gone
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/wild.py (train: `_, last = auto_battle(name, g)`); fire-average-1 battles.csv: wild SIZZLIPEDE at 10066 'lost'; water-average-2 report on WINONA_1 'Drew'
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 179550
---

## What
During `train` on Route 110 the team lost a wild battle. The reply only showed the player back in Slateport's Center with ¥696 less. `train` throws away auto_battle's one-line result, so 'Lost against ...' is never said. Related: `settle` (battles.py) only says 'You lost and were taken to a Pokemon Center' when the line starts with 'Lost'; a battle that ends 'Drew' (both sides' last faint) also whites out and is not called a loss.

## Proposed change
Keep the summary in `train` and stop with 'You lost and were taken to a Pokemon Center (-¥N)'; treat 'Drew' as a loss in `settle`. Check: a check_play.py step that trains with one Pokemon at 1 HP against a stronger wild Pokemon and reads the reply.

## Log
- Cause read in the code, the fire-average-1 loss confirmed in battles.csv.
- "Drew" (read in the code, seen with a rigged Explosion): both last Pokémon faint, and the game treats it as a loss (lost battle script, whiteout, money taken, back to the Center). `IsPlayerDefeated` in `battle_setup.c` lists it with "lost".
- Fixed: `train` stops with auto_battle's line and "You lost and were taken to a Pokémon Center (-¥N)", also with `move`; `settle` takes "Drew" as a loss. Step `check_lost` in `check_play.py`; it fails without either change.
- Left as it was: `catch` says "NOT caught, drew", and `books.py` does not count a "drew" among the losses to a boss (status.json, journal, the five-loss rule).
