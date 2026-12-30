---
id: TLS-232
team: tools
owner_team: engineering
title: After a lost fight the play tools show 0 Badges and money far above the cap: find out why
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 7
found_by: The orchestrator, the audit of Dec 30: follow-ups from the review of TLS-213 and from the comparison of round 4's players (Dec 30, 22:08 UTC)
evidence: seven reports of round 4's players, found by the QA agent of the audit's comparison of the two players' lines (Dec 30; the reports are in round 4's stored files, `bugs.md` of the games `steel-average-2-r4f`, `ground-average-2-r4f`, `grass-average-0-r4f`, `ghost-average-2-r4e`, `electric-average-2-r4e`, `grass-average-1-r4e`, `normal-average-1-r4e`): right after a lost fight the state the tools show reads Badges 0 (or 2, or 5 of 8), money such as 1,176,941,710 (the game's cap is 999,999), the place as the lobby of Verdanturf's Battle Tent and the story line back at the game's start; in four reports it read right again a moment later ("looks like a transient memory read during the whiteout screen"); in three the player took it for lost progress; all seven games went on to 8 Badges; no ticket and no line of `agents/teams/known_not_faults.md` names it; `agents/mcp/play/game.py` reads the save blocks through `gSaveBlock1Ptr` and `gSaveBlock2Ptr`
depends_on: -
paths: agents/mcp/play/, tests/play/
assignee: coder-191
reviewer: -
tests: uv run tests/play/smoke.py; python3 tests/tools_check.py
tokens: 0
---

## What
Seven of round 4's 126 games reported that, right after a lost fight, the state the play tools show was
wrong: no Badges, money in the hundreds of millions, the wrong place, the story back at its start. Four say it
read right again a moment later. A player that believes its progress is lost spends sessions, and tokens, on
finding out, and may play on from a wrong idea of where it is.

## Expected outcome
The cause is known and written down: the tools reading the game's memory at a moment when it is not valid
(the screen after a lost fight), or a fault of the game. If it is the tools: the state they show is never the
wrong one, and a test shows it. If it is the game: a ticket of its own for the owner.

## Proposed change
Read the seven reports and the sessions around them in round 4's stored files. Read how the tools find the
save blocks and when the game moves or clears them around a lost fight. If the read is at fault: the tools
wait until the game's state is valid again before they show it, or say that it cannot be read now. A step in
a play check that loses a fight and reads the state on the screens that follow. No file of the game, no saved
game and no stored result changes; `agents/mcp/harness.lua` is held by the evidence check: if the fix needs it
or the game, stop and bring it to the owner.

## Accepted when
- The cause is written into this ticket's Log with the evidence that shows it.
- If the tools: a test or a play check's step that fails before and passes after; the seven games' reports
  are explained by it.
- If the game: a ticket for the owner, and a line in `agents/teams/known_not_faults.md` until it is fixed.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-at.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fault found in stored evidence (the orchestrator builds tool fixes without asking; O29): the cause is found first; nothing of the game, of a saved game or of a stored result changes, and if the fix needs the game or the harness the ticket stops for the owner. Not built in this audit unless a builder is free: it needs the emulator, which the landing's checks use; first ticket of the tools team before the next player round
- 2026-12-30, orchestrator: assignee set to 'coder-191' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
