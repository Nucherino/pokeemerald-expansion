---
id: TLS-259
team: tools
owner_team: engineering
title: At the title screen `state` reads a game that is not loaded as no Badges and no money
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31: two follow-ups from QA of the fourteen tickets closed at f59783a3 (QA N)
evidence: `agents/saved_runs/ground-average-2-r4f/bugs.md`, line 13 (round 4, picture bug-13.png): after the Hall of Fame and the credits the game is back at the title screen and the `state` reading shows "Badges 0, ¥0" with a Littleroot next step, while the save holds 8 Badges and 12:18 played; QA of TLS-232 (Dec 31, at f59783a3) read the wait that ticket added (`agents/mcp/play/game.py`, `wait_for_save`) and found that its condition does not cover that screen (read, not run)
depends_on: -
paths: agents/mcp/play/looking.py, agents/mcp/play/game.py, tests/play/check_play.py
assignee: coder
reviewer: -
tests: uv run tests/play/check_play.py
tokens: 0
---

## What
TLS-232 made the play tools wait until the saved game can be read after a lost fight. One more screen shows
the same kind of wrong reading: at the title screen, for example after the credits, no saved game is loaded,
and `state` reports what it finds there as the player's own: no Badges, no money, and the first step of the
story as the next one. A player that reads this believes its game is lost, and a launcher that asks whether
the run is over reads the same numbers.

## Expected outcome
At the title screen `state` says that no game is loaded yet and gives no Badges, money or next step of a
game. Every other reading is as before.

## Proposed change
- `agents/mcp/play/looking.py`, `state`, and where needed `agents/mcp/play/game.py`: tell the title screen (no
  saved game loaded) from a game in play, and say so in place of the numbers.
- `tests/play/check_play.py`: one part that reads `state` at the title screen after the credits, or after a
  restart, and fails on a reading of no Badges and no money.

## Accepted when
- The new part passes and fails without the change (shown by taking the change out for a moment).
- `uv run tests/play/check_play.py` passes whole; the smoke test passes.
- The reading in a game in play is byte for byte as before (the other parts of the check hold it).

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bf.md.
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built after the audit's end, in the same session, before the week's allowance starts again; lands on dev only
