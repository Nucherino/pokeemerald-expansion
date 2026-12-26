---
id: TLS-050
team: tools
title: Capt. Stern shows as "scientist 1: trainer GRUNT_MUSEUM_1" and the delivery scene's lines are dropped
status: open
needs_owner: no
size: small
seen: 15
found_by: tools lead
evidence: 15 runs saw the label (bug-0 1:38, dark-1 2:28, fairy-1 1:31); agents/mcp/play/maps.py Area.trainers takes the first trainerbattle in a script, and CaptStern's script fights the two grunts; agents/mcp/play/battles.py tell() keeps the last 3 quoted lines
tokens: 0
---

## What
The person the Devon goods go to is listed as an unbeaten grunt trainer, in the one room players come to looking for Capt. Stern. After `go` fights the grunt, the scene's lines (Stern taking the goods) are not in the reply.

## Proposed change
Do not take `trainerbattle_no_intro` against someone else as the speaker's own trainer name (or except this map), so `look` says Capt. Stern; keep the whole of a story scene's lines when a fight is inside it.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
