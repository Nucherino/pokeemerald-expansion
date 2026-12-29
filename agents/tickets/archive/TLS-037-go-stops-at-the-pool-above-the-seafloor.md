---
id: TLS-037
team: tools
owner_team: engineering
title: `go` stops at the pool above the Seafloor Cavern and calls it arrived
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 50
found_by: tools lead
evidence: go(to="Seafloor Cavern") answered "You are on Underwater_SeafloorCavern" 70 times in 50 runs (e.g. grass-average-1 talk lines 2067-2092); agents/mcp/play/travel.py find(); app/data/maps/Underwater_SeafloorCavern/map.json
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 350581
---

## What
The underwater pocket over the cave is a map whose name matches "Seafloor Cavern", so `go` ends there and reports success. The quest log still says "DIVE on ROUTE 128 to reach the SEAFLOOR CAVERN", and nothing says that you surface here (a person would press B). `look` shows the stolen submarine's four invisible objects as "rival brendan normal" (49 runs), so players talk to it and hunt for a way past. Seen in the hints: 42 games asked for help at this spot. go(to="SeafloorCavern_Room9"), which the hint gives, does surface and walk on.

## Proposed change
A place name that matches the cave ("Seafloor Cavern") goes on to the cave itself (the entrance or deeper), never stops in Underwater_SeafloorCavern unless that exact name is asked; arriving there says the cave is above and how `go` gets in. `look` names objects whose movement is invisible by what they are (the submarine's hull), not by their picture.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder, Dec 26: cause: a name matched every map with its words, the underwater pocket included, and `go` stops at the
  first of them. Fix (travel.py): an Underwater_ map is left out unless "underwater" is asked or nothing else matches;
  arriving in a pocket over a cave says to surface with go(to="the cave"); `look` names the unseen "people" by what they
  are (story.py PROPS: the submarine's hull, the two notes). Test: check_routes in check_play.py; it fails without the fix.
