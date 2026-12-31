---
id: TLS-292
team: tools
owner_team: engineering
title: A game that ends at its end Badge leaves the save of that Badge and its closing review
status: proposed
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, Dec 31, 2026: what the trial of three real games showed, and the push gate's question on working papers
evidence: agents/results/trial-dec31/README.md (three `badges.json` without a save for Badge 2; the Fairy game without a review); agents/mcp/play/books.py (the state turns to done as the Badge is won); agents/players/playthrough.py, keep_badge() and session()
depends_on: -
paths: agents/mcp/play/books.py, agents/players/playthrough.py, tests/tools_check.py, tests/play/check_play.py, agents/players/README.md
assignee: -
reviewer: -
tests: python3 tests/tools_check.py; uv run tests/play/check_play.py
tokens: 0
---

## What
A job can end its games at a Badge. The game then stops at the moment the Badge is won: the newest save is from before it, and a session
that has no turn left gives no closing review. The two things a short test is for, the state at its end and the player's opinion of it, can
both be missing.

## Expected outcome
A game that ended at its end Badge has a save that holds it, and a review.

## Proposed change
The closing note asks for `save` first and then for the review. Where a game is over and no review followed its last Badge, the launcher starts
one closing session of a few turns that saves, reviews and writes the last note, inside the game's token limit.

## Accepted when
- With stand-ins: a game whose session ends as it wins its end Badge gets one closing session and no second one; a game that has its review
  gets none; `badges.json` names a save for the end Badge.
- A game that reaches the Hall of Fame ends as before.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-h.md.
