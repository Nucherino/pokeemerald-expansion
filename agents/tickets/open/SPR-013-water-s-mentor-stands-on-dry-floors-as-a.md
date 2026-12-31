---
id: SPR-013
team: sprites
owner_team: art
title: Water's mentor stands on dry floors as a swimmer in the water
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: normal
seen: 3
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/work/ideas-1/audit/sprites-2-people-and-items.md; confirmed in the picture file by the round's third checker, not yet seen in the running game; app/src/monotype/mentor.c:77 (`OBJ_EVENT_GFX_SWIMMER_F`: head, shoulders and splashes in every frame)
depends_on: -
paths: app/src/monotype/mentor.c, app/graphics/object_events/pics/people, app/src/data/object_events, app/include/constants/event_objects.h, app/spritesheet_rules.mk
assignee: -
reviewer: -
tests: uv run tests/play/smoke.py WATER; a picture of the mentor in a Pokémon Center that was looked at
tokens: 0
---

## What
Misty, the mentor of the Water type, is drawn with the sprite of a swimmer who is in the water: a head and shoulders with splashes, in the
middle of a Pokémon Center's floor. A land version of the swimmer lies in the repository, but it belongs to the FireRed part and is not
in this game's build, so it is not a change of one word.

## Expected outcome
She stands on the floor like everybody else.

## Proposed change
Three ways for the owner to pick from, as pictures: a standing person the game already has; the land swimmer brought into the build with its
colours; or, with the other mentors, a sprite of her own (the round's paper on sprites: which leaders have map sprites in the repository or
from makers who allow it).

## Accepted when
- The owner has picked from pictures, and she is seen standing in a Center, on a route and in a Gym town.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: Seen again in round ideas-1 (the art lead's report, agents/results/ideas-1/report-art.md): the land swimmer is not built into this game.
