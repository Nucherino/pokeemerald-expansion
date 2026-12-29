---
id: TLS-072
team: tools
owner_team: engineering
title: The move-forget question reaches players as text only, with no way to see which move goes
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 23
found_by: tools-lead
evidence: passed on by another lead in round 3 (23 games); not checked by the tools lead; dragon or water players' 'no clear confirm step' reports
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 31584
---

## What
Another lead found that at the game's forget-a-move prompt the players get the text alone.


## Proposed change
Name the four moves and the answer to give in the reply. Check a case first.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
- coder, Dec 27: the move screen's reply names the Pokémon, the new move and the four old ones with type, power and
  PP, and `answer(choice=1..4)` forgets that one, `answer(choice=5)` keeps the four; the cursor is read, so `keys` moves
  made before do no harm. There is still no "are you sure" (the game has none: P_ASK_MOVE_CONFIRMATION is off).
  Checks: check_bag.
- coder, Dec 27: on branch t/TLS-tools: check_play.py whole, twice in a row, both exit 0; check_server.py, check_harness.py, smoke.py (55/55) and docs_check.py passed.
