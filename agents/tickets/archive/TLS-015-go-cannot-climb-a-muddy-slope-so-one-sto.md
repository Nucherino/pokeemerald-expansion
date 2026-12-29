---
id: TLS-015
team: tools
owner_team: engineering
title: go cannot climb a muddy slope, so one storm cave is out of its reach
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/maps.py:202 (no step up MB_MUDDY_SLOPE); agents/mcp/play/story.py:127-129 and travel.py:55,182 (storm hints); notes of dragon (stuck 11:50-13:58) and of an earlier normal game
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 312258
---

## What
The storm cave on the east of Route 115 (36,10) is only reached up a muddy slope with the Mach Bike. `go` never rides up it, so `go(to="storm")` answers 'No way'. The storm now stays until its legendary is met, so asking the scientist again gives the same route: the third legend, and with it Victory Road, is shut to that game. The dragon game was still asking at 13:58; a normal game spent about two hours on it. Also out of date: the hints still say a storm ends after about a thousand steps and that he names a new one each time.

## Proposed change
Let `go` climb muddy slopes when the Mach Bike is held (swap at Rydel's if the Acro Bike is), or at least name the bike in the answer. Correct the storm hints. For the owner, separately: the game itself does not say the bike is needed there.

## Log

- Night 1 bugs round: confirmed with the planner and the tool on a save with this storm up (16 storm spots checked: only this one has no way).
- Fix: the planner had no step up a muddy slope at all. It now rides up one (from the second tile below it) when the Mach
  Bike is in the bag, and `go` gets on and off the bike itself; without the bike `go` and `walk_to` say to get it at
  Rydel's (or swap the Acro Bike). The save of the blocked game had no bike: with it taken at Rydel's, `go(to="storm")`
  reached the mouth at (36, 11) and `go(to="TerraCave_End")` walked in. Storm hints now say a storm stays until its
  legendary is met.
- Checked on the maps: the slopes on Route 111 (two), Route 115, Route 119, Granite Cave B1F and the Safari Zone are
  climbed with the bike; all 16 storm sites are in reach with it, and only Route 115 east is out of reach without.
- Seen, not changed: `look` draws a muddy slope as plain floor; `go` to a far tile can stop short and answer
  "You can move" (seen on Route 115's south part).
