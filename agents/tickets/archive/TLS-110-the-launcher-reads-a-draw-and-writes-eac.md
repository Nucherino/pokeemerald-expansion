---
id: TLS-110
team: tools
owner_team: engineering
title: The launcher reads a draw and writes each game's facts
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/implementation-status.md, section 9, item 5; agents/orchestrator/draw.py and agents/orchestrator/aggregate.py, their first lines
depends_on: -
paths: agents/players/playthrough.py, agents/players/batch.sh, agents/players/README.md, agents/orchestrator/draw.py, agents/orchestrator/tests/test_draw.py, tests/tools_check.py, agents/orchestrator/aggregate.py
assignee: coder-10
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/docs_check.py
tokens: 0
---

## What
`agents/orchestrator/draw.py` draws a balanced fleet (who plays which type with which temper and way of travel),
but the launcher does not read a draw: `playthrough.py` still takes temper and travel from type and starter. And no
launcher writes a game's own facts, so `aggregate.py` reports commit, ROM, model, effort, temper, slot, session,
start and end of every game as unknown.

## Expected outcome
A launcher started with a draw gives each game the temper and travel the draw names, and every game's
`status.json` holds its facts under the names `aggregate.py` reads (`commit`, `rom_sha1`, `model`, `effort`,
`temper`, `slot`, `session_title`, `started`, `ended`), so a round's manifest shows them instead of unknown.

## Proposed change
- `playthrough.py --draw FILE` (a draw as `draw.py` writes it; `batch.sh` passes `DRAW=FILE` on as that option):
  temper and travel of a game come from the draw's line for its type and starter; a game the draw does not name is
  refused; without the option everything is as today.
- When a game starts, its `status.json` gets the facts; `ended` when it ends. `slot` and `session_title` are what
  the environment gives (`SLOT`, `SESSION_TITLE`), else the word unknown. A game that is resumed keeps its `started`.
- `agents/players/fleet.sh` and `agents/orchestrator/job_auth.py` are NOT changed: how an authorized job names a
  draw is the owner's decision and gets a ticket of its own.
- No test starts a player: the tests use stand-ins and never run the `claude` program.

## Accepted when
- New tests in `tests/tools_check.py`: with a draw, the games the launcher would start have the draw's temper and
  travel; a game missing from the draw is refused; a started game's `status.json` holds the nine facts; a resumed
  game keeps its start; `aggregate.py` reads them for a made-up game (no fact unknown except what the environment
  did not give).
- Every test of `tests/tools_check.py` and `agents/orchestrator/tests` passes; `draw.py`'s first lines no longer
  say that the launcher does not read a draw.
- The builder's report gives the text for docs/WORKFLOWS.md ("Players"); the orchestrator puts it in with the merge.

## Decided
2026-12-30: complete. built by a coder, accepted by a code-reviewer that did not build it after one fix by another coder (377cd381), found ready by QA in its own checkout with stand-ins only; merged as a3753b93. No game has been played from a draw: that needs the owner's word for a round


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'coder-10' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, the orchestrator: paths set to 'agents/players/playthrough.py, agents/players/batch.sh, agents/players/README.md, agents/orchestrator/draw.py, agents/orchestrator/tests/test_draw.py, tests/tools_check.py, agents/orchestrator/aggregate.py' (it was 'agents/players/playthrough.py, agents/players/batch.sh, agents/players/README.md, agents/orchestrator/draw.py, agents/orchestrator/tests/test_draw.py, tests/tools_check.py').
- 2026-12-30, code-reviewer: built by coder-10 (6c3da725): playthrough.py --draw, batch.sh passing a draw on, the nine facts of a game, tests with a stand-in for the players' program (no player or emulator started). First review: fix: a DRAW left in a machine's environment would have changed an authorized job (fleet.sh play runs batch.sh); some forms of a session's id passed the filter for slot and session title; three documents still said no launcher did this. Fixed by another coder (377cd381): batch.sh takes the draw only as a word of its line, so the environment's DRAW is not read and fleet.sh needs no change; more id forms become unknown; a new test runs the fleet's play line with the real batch.sh and stand-ins. Second review: accept; without a draw, temper and travel are as at the base for all 54 games; fleet.sh, job_auth.py, scheduler.py and the settings are untouched; tools_check.py only gained lines. Merged as a3753b93. At the merge the orchestrator put right the sentences the reviewers named: docs/WORKFLOWS.md (Players, A round's evidence), agents/README.md (draw.py), and two comment lines of agents/orchestrator/aggregate.py (its first lines and the comment on PER_GAME; no code line), which is why that file is added to the paths. After the merge: tools_check 85 OK, test_draw and test_aggregate 26 OK, docs_check, evidence_check and check_config 0 faults. Known limits, in the players' README: an id broken by spaces or a person's name typed into SLOT or SESSION_TITLE is not detected; commit is the checkout's when the launcher started. tests/tools_check.py is a guarded script: its change needs a second party's word at the landing. How an authorized job names a draw is the owner's decision and has no ticket yet
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of the merged commit a3753b93, read at 55f1ed44 in a checkout of its own: READY. No must-fix. tools_check 85 OK (1 skipped: it needs a built table), draw and aggregate 26 OK; with stand-ins only (no player, session, emulator or build): an empty, binary, duplicate or wrong draw stops before any player; a DRAW in the environment changes nothing; odd words to batch.sh run no injected command; paths, addresses and the usual id forms become 'unknown'; temper and travel are equal to the old rule for all 54 games under five settings; fleet.sh, job_auth.py, scheduler.py, the settings, app/, the simulator and the saved games are untouched. Should-fix, for a follow-up ticket: 'playthrough.py --draw ""' (an unset variable) plays by the old rule without a word, while batch.sh refuses 'DRAW='. Notes: batch.sh prints 'started' for a draw the launcher then refuses (the refusal is in batch.log only); an empty or binary draw is refused without naming the file; if the launcher dies as a game turns done, 'ended' is never written.
- 2026-12-30, orchestrator: review to complete. built by a coder, accepted by a code-reviewer that did not build it after one fix by another coder (377cd381), found ready by QA in its own checkout with stand-ins only; merged as a3753b93. No game has been played from a draw: that needs the owner's word for a round
