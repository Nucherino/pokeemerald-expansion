---
id: TLS-040
team: tools
owner_team: engineering
title: `go(to="Pokemon League")` loops in Ever Grande: the rival at the League door is never met
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 49
found_by: tools lead
evidence: "going round in a loop" for a League target 106 times in 49 runs, 103 of them "Pokemon League"; bug-average-0 talk lines 3060-3073; agents/mcp/play/travel.py, `far` is "" when the target has two maps (PokemonLeague_1F and 2F)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The rival stands before the League door and must be spoken to. `go` handles that only when its target is a single League map; "Pokemon League" matches two maps, so the step is skipped, the plan walks to the shut door and back into Victory Road, and the reply says "going round in a loop". Players took about 13 calls (median) from the first loop to the lobby. 48 games asked about or looped here; several filed it as a broken road.

## Proposed change
When all of the target's maps are League maps, treat it as far = EverGrandeCity_PokemonLeague_1F (or make the name resolve to 1F only). Add the case to check_play.py from a snapshot at Ever Grande with 8 Badges.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder, Dec 26: cause: "Pokemon League" matched 1F and 2F, so the step that meets the rival was skipped. Fix
  (travel.py): that name is the lobby (1F); 2F only when asked by its whole name. Test: check_routes, from Victory Road's
  way out; reproduced the loop first on the old code.
