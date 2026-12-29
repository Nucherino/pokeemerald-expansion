---
id: TLS-011
team: tools
owner_team: engineering
title: catch throws every Ball without a stop
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 3
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/wild.py:87-118 (stops only at 15 throws); notes of fighting (10 Balls), flying (4), rock (7 and 15)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 303578
---

## What
One `catch` call keeps throwing until the Pokémon is caught, faints or flees, up to 15 Balls, the best first. Players lost their whole stock, Great and Ultra Balls included, on one wild Pokémon and could not decide to stop.

## Proposed change
Give `catch` a ball budget (default about 5, a `balls` argument for more). When it is used up, return with the battle still on, saying how many of each Ball are left. A step in tests/play/check_play.py. Separately unverified: fighting reported `catch BRELOOM` ending as 'won, 0 Balls thrown' after a wild Conkeldurr fight, rock 'lost, 0 Balls thrown'; try to reproduce both while there (wild.py:74-85, the 'wrong Pokémon' branch).

## Log

- Night 1 bugs round: filed from the players' notes. Code read, not reproduced.
- Reproduced on a player's saved game, foe made hard to catch: one call threw 15 Balls, the lead fainted and the next Pokémon
  threw on. Causes: no Ball limit and no look at the lead's HP; "weaken" took the weakest attack however little it did, turn
  after turn (the lead faints or the team is lost before a Ball); its knock-out estimate left out Attack and Defense. Also
  found: after a catch that brought a "forget a move?" screen, `battle` pressed B there, refused the move and answered
  "Nothing was used", so `catch` said 0 Balls, or failed with "No battle is going on" although the Pokémon was caught
  (reproduced). "fainted" listed every Pokémon already at 0 HP, not only those that fell in this catch.
- Changed: `catch` takes `balls` (5), stops with the battle on under a third HP (one Ball a call then) or on a faint,
  weakens only when safe, says caught or NOT caught with Balls thrown and left, and names other fights on the way;
  `battle` only says "Nothing was used" when the item is still in the bag.
- Checks: check_play.py all ok (its new steps fail without the change), check_server.py, docs_check.py 0 missing.
- Not reproduced as such: the "won" and "lost, 0 Balls thrown" reports (cause read from the code). A Ball out of reach
  (Fly, Dig) was not tried.
