---
id: TLS-025
team: tools
owner_team: engineering
title: Long messages are cut at 217 characters in every tool reply
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 7
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/replies.py:38; fairy-average-1, poison-average-1, psychic-average-2, water-average-2, electric-average-2, flying-average-2 (Weather scientist and League official)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 147494
---

## What
Players read a box that stops mid-sentence ('the drought stays until you…', 'So far…') and repeats on every talk, and filed it as a broken dialogue. The game's text is complete (Route119_WeatherInstitute_2F/scripts.inc:309-327, EverGrandeCity/scripts.inc:60-80). `report` cuts any message over 220 characters to 217 and adds '…', so the end (the instruction) is never seen.

## Proposed change
Do not cut what was just said: raise the limit to hold the longest box (the storm text is about 300 characters; game.py:45 and screen.py read 400 bytes of the buffer, check that is enough), or keep head and tail. A check_play.py step: `interact` with the upstairs scientist in a storm, the reply ends with 'what's inside.'

## Log
- Cause read in the code, not run.
- Built on t/TLS-025 (status and board left to the orchestrator). `report` (play/replies.py) no longer cuts a box; `tell`
  (play/battles.py, the lines of `go`, `train`, `sweep`) keeps what people said whole and still cuts its other lines
  at 150; the text buffers are read at 1000 bytes (gStringVar4's size) instead of 400: 90 field boxes are longer than
  400 letters, the longest about 850. Still limited: the last 6 boxes of a report, the last 3 sayings of a trip.
- New step check_long_text (tests/play/check_play.py): the storm scientist on Route 119, `tell`, and a 901-letter text.
  Without the play/ changes it fails at "the drought stays until you…". check_play.py all ok, check_server.py all
  checks passed. No ROM build (no game code). The replies of players already running change only after their restart.
- Not changed: a trip that stops on a menu after a talk still carries the last boxes twice (once from the trip's lines,
  once from the report), now whole both times.
