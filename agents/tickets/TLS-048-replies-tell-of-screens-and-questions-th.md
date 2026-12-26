---
id: TLS-048
team: tools
title: Replies tell of screens and questions that are not there: a "move screen" after the credits, "Do what with this PKMN?" after `fly`
status: open
needs_owner: no
size: small
seen: 22
found_by: tools lead
evidence: 30 of 79 `fly` replies carry "Do what with this PKMN?" (22 runs: water-1 11:03, rock-1 9:25, water-2 8:32); "The move screen: a new move wants a slot" at the intro or title screen in 6 games (poison-0 12:57, water-1 14:54, ground-2 12:07, ice-0 15:26, fire-0 14:37, grass-1 at the end); agents/mcp/play/replies.py, `why == "screen: MainCB2"`
tokens: 0
---

## What
Two false reports. After a flight the party menu's own line is passed on as if something were asked. After the credits, any screen whose callback is MainCB2 (intro, title) is taken for the move-replacing screen, and the player is told to pick a move to forget. Players filed both as game bugs.

## Proposed change
Treat MainCB2 as the move screen only when Task_HandleReplaceMoveInput is running (as battles.learn checks); drop the party menu's "Do what with this PKMN?" from what `fly` reports as said.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
