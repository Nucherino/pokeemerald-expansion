---
id: TLS-226
team: tools
owner_team: player-experience
title: A game's carried total survives a cut-short state file and a restore without a save, and a held game keeps its row
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: yes, today. Tested with made-up files, no player. The limit then holds in those cases too. [The option the owner chose, as it was put to them on Dec 31; answered at 12:21 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: the code review of TLS-132 at `cc4f3af6` (Dec 30), its notes: `agents/players/playthrough.py`, `used_before()` (a cut-short `status.json` leaves only this machine's logs to count), `report()` (a launcher that skips a held game and plays another rewrites `agents/results/playthrough_runs.csv` without the held game's row), `WRITTEN_DOWN` (the launcher needs Linux's `/proc` and no line of the file's head says so); `agents/players/backup.py`, `restore()` (a game without `game.sav` is not restored and then counts from 0 although its saved `status.json` holds the total)
depends_on: TLS-133
paths: agents/players/playthrough.py, agents/players/backup.py, tests/tools_check.py
assignee: coder
reviewer: code-reviewer
tests: python3 tests/tools_check.py; cd agents/orchestrator/tests && python3 -m unittest test_scheduler
tokens: 0
---

## What
The bound for one game (TLS-132) rests on a total that is kept in the game's `status.json`. Three ways are
left in which a game can begin its bound again or lose its line in the table: a state file cut short, a game
that is restored on another machine without a saved game, and a second launcher that rewrites the table while
another holds the game. The file's head does not say that the launcher needs Linux.

## Expected outcome
A game's total is never lower after a restart, a restore or a cut-short file than what its sessions used, and
the table keeps a row for every game that has one.

## Proposed change
Write the total through a temporary file and a rename, and keep the last good value beside it. Let `restore()`
bring back the saved `status.json` total also for a game it starts anew. Let `report()` keep the rows of games
it did not play. Say in the file's head what the launcher needs.
It changes the players' launcher and the script that saves and restores games: the owner's yes for those two
scripts, as for TLS-133. Tests use stand-in files; no real saved game is read or written.

## Accepted when
- Tests with stand-ins for each of the three ways that fail before.
- No test reads or writes a file under `agents/saved_runs/` or `agents/mcp/saves/`.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: One more point for this ticket, from the documents' writer and reviewer of TLS-132 (Dec 30), read from the code and not tried: a tool server or an emulator that outlives its session does not count as a living player session, so the next launcher starts a new paid session, which is then refused the run folder while it is in use: a session paid for nothing.
- 2026-12-30, orchestrator: From QA of TLS-132 (Dec 30, at 56ca01e6): one more way a game's carried total falls short, beside the two this ticket names: on a lost and replaced machine the sessions since the last push are not in the restored total, so a game can end over its bound by more than its last session. It belongs to the owner's choice this ticket asks for.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes, today. Tested with made-up files, no player. The limit then holds in those cases too. [The option the owner chose, as it was put to them on Dec 31; answered at 12:21 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:21 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built now: TLS-281 is merged; the owner's yes of Dec 31
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit ce91904f19a8b4fdc46d04fe389b761fc367ee64: Both must-fixes hold under my probes: the stale-total case starts nothing, and following the new line starts the game. Held-folder line, emulator scan and whole-file table write are sound. 220 tests pass. The remaining lower-own-total case cannot come from one machine's launcher; say it in docs/WORKFLOWS.md at the merge.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Its first verdict was fix, with two must-fixes (a stale total beside a saved one started a session past the bound; the line about an unreadable state file named a place that did not work). The one departure from its words: a run's own total still wins over a higher saved one, because an older test sets just that and stays as it is; the page says so.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit ce91904f19a8b4fdc46d04fe389b761fc367ee64: Ready at e34db986: in made-up folders none of the three ways lowered the total; 6 new tests fail on the old launcher; no file under the real saved_runs or saves was opened. A stale lower own total still starts a session (documented).
- 2026-12-31, orchestrator: The line above: QA's own words. QA looked at e34db986, where this ticket's three files are as at the closing commit (`git diff` between the two: empty). Its four notes are no must-fix: a stale lower total still starts a session (docs/WORKFLOWS.md says so), a game at its bound with a cut-short state file keeps no copy of it, a launcher killed while it writes may leave one uncommitted file under agents/results, and backup.py needed no change.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
