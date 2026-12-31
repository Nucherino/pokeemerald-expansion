---
id: TLS-295
team: tools
owner_team: engineering
title: The animation sheets go on after a move whose turn never ends
status: proposed
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: two small tool faults met while the first idea round and the trial were read
evidence: tests/play/anim_sheet.py (`Battle.record`: a turn that has not ended after 2,400 frames returns every picture it took, and only each second frame has one, so the last entry is none; `write_sheet` then opens it: AttributeError, and the run ends there); the move Taunt on Dec 31, 2026, in a run over 76 moves: 23 were drawn, 47 after it were not played
depends_on: -
paths: tests/play/anim_sheet.py
assignee: -
reviewer: -
tests: uv run tests/play/anim_sheet.py Taunt "Hone Claws"
tokens: 0
---

## What
A move that leaves the other Pokémon without a move it may use (Taunt: the wild Pokémon only knows Splash) keeps the turn from
ending. The tool has a word for that ("the turn never ended"), but on its way there it tries to open a picture that was never taken,
stops with an error, and every move named after it is not played. A long list of moves is lost at the first such move.

## Expected outcome
The tool writes the sheet of such a move with its warning, or says in one line that there is none, and plays the moves after it.

## Proposed change
`record` ends its list at the last frame that has a picture. The move's line carries the warning, as for any other. An error in one
move's sheet names the move, and the run goes on with the next; its exit code stays 1.

## Accepted when
- `uv run tests/play/anim_sheet.py Taunt "Hone Claws"` writes Hone Claws' sheet and GIF, names Taunt with its reason, and ends with 1.
- The sheet of a move that worked before is the same picture, byte for byte.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-i.md.
