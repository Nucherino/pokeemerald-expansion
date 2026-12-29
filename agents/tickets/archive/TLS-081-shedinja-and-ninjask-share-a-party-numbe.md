---
id: TLS-081
team: tools
owner_team: engineering
title: Shedinja and Ninjask share a party number, so switching and the PC pick the wrong Pokemon
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: tools-lead
evidence: r4 (126 games), see What and below
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 80000
---

## What
With Shedinja in the team, `state` lists two members as number 1 or 3 and skips one. 'switch 2' (listed as Heracross) sent in Ninjask, and `put_in` by number swapped out the wrong Pokemon. Shedinja has its Ninjask's personality value, which the tools likely use to tell party members apart. One game in round 4, but any Bug run with Nincada can meet it.

## Proposed change
Key party members by personality and species (or slot) wherever numbers are given. Check: a unit part with two members of one personality.

## Log

- tools lead, round 4: filed. Evidence: bug-average-2-r4s, `state` replies from session 3 on (17 replies) and its bug notes at 1:44, 1:57, 2:46, 3:06. `agents/mcp/play/pokemon.py` builds `id` from `(personality, ot_id)`.
- Dec 27, coder: a member's `id` is (personality, OT id, is it Shedinja) in `agents/mcp/play/pokemon.py`; every place
  that gives or matches numbers uses it. Not the species itself: a Mega Evolution changes it mid-battle. Check:
  `check_play.py`, check_numbers (no emulator); it lists 1, 2, 2 without the change. Also tried on bug-average-2-r4s's save, both taken from the PC:
  `pc`, `lead` and the list name the right one.
