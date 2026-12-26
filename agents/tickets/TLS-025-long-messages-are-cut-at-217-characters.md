---
id: TLS-025
team: tools
title: Long messages are cut at 217 characters in every tool reply
status: open
needs_owner: no
size: small
seen: 7
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/replies.py:38; fairy-average-1, poison-average-1, psychic-average-2, water-average-2, electric-average-2, flying-average-2 (Weather scientist and League official)
tokens: 0
---

## What
Players read a box that stops mid-sentence ('the drought stays until you…', 'So far…') and repeats on every talk, and filed it as a broken dialogue. The game's text is complete (Route119_WeatherInstitute_2F/scripts.inc:309-327, EverGrandeCity/scripts.inc:60-80). `report` cuts any message over 220 characters to 217 and adds '…', so the end (the instruction) is never seen.

## Proposed change
Do not cut what was just said: raise the limit to hold the longest box (the storm text is about 300 characters; game.py:45 and screen.py read 400 bytes of the buffer, check that is enough), or keep head and tail. A check_play.py step: `interact` with the upstairs scientist in a storm, the reply ends with 'what's inside.'

## Log
- Cause read in the code, not run.
