---
id: ANI-001
team: animation
owner_team: art
title: A tool that puts a move's animation on one sheet
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: the orchestrator
evidence: none
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 287374
---

## What
Animations are off in the players' games, so nobody has looked at them. A reviewer needs the frames of one move on one picture.

## Proposed change
tests/play/anim_sheet.py MOVE...: play the move in a test battle, keep every fourth frame, write one sheet per move.

## Log
- Built `tests/play/anim_sheet.py`: one sheet and one GIF per move from the game's first battle with animations on, both Pokémon
  written into memory; `--side foe`, `--user`, `--target`; `--list-shared` (8 moves on 4 scripts, Max and G-Max left out).
  Named in `tests/README.md`, `docs/WORKFLOWS.md` and `agents/teams/animation.md`.
- Checks: `python3 tests/docs_check.py`, 0 missing. The eight moves tried (Flamethrower, Surf, Earthquake, Close Combat,
  Moonblast, Dragon Pulse, Court Change, Decorate) give the same files on a second call in another order. The game was not
  changed or rebuilt, so `make check` and the smoke test were not run.
- Limits: Route 101's grass background only, singles only; a charging move's sheet includes the other side's turn; a move
  that needs a condition (Dream Eater, Last Resort, Recover at full HP) only prints that nothing played. The battle may
  depend on the PC's clock in ways not tried (only calls minutes apart were compared).
- Seen on the way: after the flames of Flamethrower, about 80 frames pass with nothing on screen before the health boxes
  return (the script waits for its sound); worth a look by the team.
