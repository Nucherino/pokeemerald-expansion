---
id: TLS-046
team: tools
owner_team: engineering
title: Names the tools print or point to are unknown to `go`, and `todo` is named but hidden
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 47
found_by: tools lead
evidence: "Nothing is called ..." 140 times in 47 runs (Team Aqua 14, WALLY_VR_1 12, MagmaHideout_B1F 11, Team Magma 8, mentor 7, Captain Stern 7, SkyPillar_6F 6, Lavaridge City 10, MAY_EVER_GRANDE 4); 41 calls to the hidden `todo` in 29 runs; travel.py find() error text; playthrough.py HIDDEN
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The error tells the player to write names "as `look` and `todo` write it", but players have no `todo`. Some names the game or the tools themselves use are not accepted: WALLY_VR_1 (the tool's own boss line), MAY_EVER_GRANDE, "Captain Stern" (the trainer is CaptStern), "mentor" away from the mentor's map, "Lavaridge City".

## Proposed change
Drop `todo` from the replies (say `state` and `look`). Accept the common forms: ignore "Captain/City" words, resolve rival and Wally labels, send "mentor" to the next Gym town's Center, and offer the closest names in the error.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- Fix: `go` takes "Captain Stern", "Lavaridge City", WALLY_VR_1, the rival's labels, "elite four" and "mentor" from anywhere; an unknown name lists the closest ones; `todo` is gone from the replies and `go`'s help. "Team Aqua"/"Team Magma" still name nothing: the reply adds the quest log's next step. Step in check_play.py `check_tools`.
