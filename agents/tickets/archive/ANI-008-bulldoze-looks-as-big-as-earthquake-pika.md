---
id: ANI-008
team: animation
owner_team: art
title: Bulldoze looks as big as Earthquake; Pika Papow ends in a second of fading white
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 1
found_by: inspector
evidence: sheets of the three moves that share the reworked scripts: bulldoze 319 frames against Earthquake's 327 with the same rocks, dust and tint; Pika Papow frames 304 to 364 only fade back from white. Nothing broken; Max Phantasm ok
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 140944
---

## What


## Proposed change


## Log
- Dec 25, the owner: fix it.
- Dec 25, built. Bulldoze has its own script (it was a hop, then `goto` Earthquake): two hops, two short tremors
  (platform shake 2 and 4 against Earthquake's 5 and 8, a narrower, shorter side shake), pebbles and then three
  middle-sized rocks (Earthquake: three tremors, up to the largest rocks), half the dust, tint 4 against 9.
  Pika Papow at its middle friendship plays Shock Wave's strike, so the white tail was Shock Wave's own: Pika Papow
  now ends it with a 16-frame fade (was 64) and Shock Wave keeps its own. Other friendship levels are unchanged.
  Frames, user's side: Bulldoze 319 to 235, Pika Papow 411 to 379, Earthquake 327 and Shock Wave 407 as before
  (their sheets are identical). Other side: Bulldoze 355 to 271, Earthquake 361 as before.
  Checks: `make -j4` no compiler or assembler warnings; `make check -j4 TESTS="test/monotype.c"` 72/72;
  `uv run tests/play/smoke.py` 55/55; `python3 tests/docs_check.py` 0 missing. Looked at on still sheets only.
