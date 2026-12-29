---
id: TLS-041
team: tools
owner_team: engineering
title: "The game seems to wait for you" at "Use next Pokemon?" and during story scenes
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 52
found_by: tools lead
evidence: "Use next Pokemon?" left unanswered 183 times in 46 runs (bug-average-1 talk lines 1770-1780); about 108 more after interact with Maxie and Steven in 52 runs; agents/mcp/play/battles.py prompt() is used only by auto; replies.py "waiting"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
After your Pokemon faints to a wild one in a battle played by hand, the reply says "The game seems to wait for you, with no text asking". `battle(switch)` gets the same, `answer` says "No box to answer with 1 (busy)", and only `keys A` moves on (160 of 186 cases; about 4 calls each). Separately, in the Maxie and Steven scenes `interact` returns the same line while the scene is only pausing.

## Proposed change
After `battle`, answer "Use next Pokemon?" with Yes as `prompt` does for auto, so the reply asks who comes in; make `battle(switch N)` work from that box. Let `advance` wait longer through a scripted scene before saying the game waits for you.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder: cause. The wild battle's "Use next Pokémon?" box is the battle script's `yesnobox` (no task asks for it), and field scenes longer than 900 silent frames (Maxie waking Groudon, Steven's walk) counted as waiting.
- coder: done. `advance` reports the box as a Yes/No; the report says `battle` "switch N" sends one in and "run" flees, and both now work from it. A running field script gets 2700 frames. check_play.py: check_faint and check_replies.
