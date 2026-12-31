---
id: BUG-019
team: bugs
owner_team: player-experience
title: `catch` names the Pokémon it caught when it is asked during the evolution after a catch
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 31: two small faults that QA found beside TLS-246
evidence: QA and the reviewer of TLS-246, Dec 31, each in a run of its own: called while the evolution after a catch is still on the screen, `catch` answers "NONE Lv0: caught. Balls: 0 thrown, left 3 POKE_BALL. Party: QUILAVA:20 NUMEL:3." The Pokémon caught was the Numel. `agents/mcp/play/wild.py` reads the foe's name and level (`target = g.battler(1)`) when the call begins, and by then the game has emptied the foe's place.
depends_on: -
paths: agents/mcp/play/wild.py, tests/play/check_play.py
assignee: -
reviewer: -
tests: uv run tests/play/check_play.py --only check_bag
tokens: 0
---

## What
A player that throws the Ball, decides on a new move and then calls `catch` again, as the tools' texts tell it to,
reads that "NONE Lv0" was caught. The outcome is right, the name and the level are not.

## Expected outcome
The reply names the Pokémon that was caught, or, where the game no longer holds it, says "caught" without a name.

## Proposed change
`catch` takes the name and the level from the enemy party's own record, or from the party's or the PC's newest
Pokémon, when the foe's place is empty. The part `check_bag` asserts the name in that reply (today it asserts only
what follows it).

## Accepted when
- The part fails on the tool as it is and passes on the changed one.
- A normal catch, a knock-out and a lost fight answer as before.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bq.md.
