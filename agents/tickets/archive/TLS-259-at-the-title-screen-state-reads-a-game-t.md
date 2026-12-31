---
id: TLS-259
team: tools
owner_team: engineering
title: At the title screen `state` reads a game that is not loaded as no Badges and no money
status: complete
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
reviewer: code-reviewer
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
2026-12-31: complete. accepted by a reviewer and ready on QA's word, both at c8c1bd48


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bf.md.
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built after the audit's end, in the same session, before the week's allowance starts again; lands on dev only
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 81b5951cedfb74af51428ce5ebca6cca1036af2d: `state` now says no game is loaded after a reset and at the title screen; the new part passes and fails without the change. Only CB2_NewGame and CB2_ContinueSavedGame start the clock, and only a new game's data or a reset stops it.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. At the merge the orchestrator put the better words of the reviewer's one note on the reply into it (a new game's introduction is named too); QA reads them. For later: `look` and `todo` have no such guard (outside this ticket), and the comment in agents/mcp/play/books.py that the credits end at the title goes to TLS-263, which changes that file. The smoke test is QA's.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit c8c1bd4889469523584862574809bfa40130ec83: QA at c8c1bd48: both points are fixed. The reply now names `keys` with look=True, and the next reading lists the bag whole. check_title passes; the whole check and smoke ran one change earlier.
- 2026-12-31, orchestrator: The line above: QA's own words. At 81b5951c QA had run the whole players' check and the smoke test (both passed) and found one should-fix (the reply named a tool that players do not have) and a note on the bag; the orchestrator put both right in c8c1bd48 and QA read and ran that commit.
- 2026-12-31, code-reviewer: verdict accept for commit c8c1bd4889469523584862574809bfa40130ec83: I accept the change at c8c1bd48: the reply now names a tool players have, and clearing bag_shown makes the next reading list the bag whole. Read only, not run.
- 2026-12-31, orchestrator: A second reviewer (the one of TLS-263) read the two lines that changed after QA's first words. The commit ba68ed54 says that this ticket is closed; it was not: the ticket tool refused the step until this verdict was there. Notes for later: no part of the check holds the reply's words about the keys, nor that the bag is listed whole after it.
- 2026-12-31, orchestrator: review to complete. accepted by a reviewer and ready on QA's word, both at c8c1bd48
