---
id: TLS-055
team: tools
owner_team: engineering
title: `go` flies past whole routes: later Gyms are reached with 30 fewer trainers beaten and 2 levels lower
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 45
found_by: tools lead
evidence: r2x54 against all54, same 48 players: trips that flew 126 -> 1639; trainers beaten per game 404 -> 364 (lower in 45); Route123 trainers 9.8 -> 0.5 a game; at Tate & Liza 187 -> 158 trainers, team average 49.5 -> 47.4; Juan 56.1 -> 54.3; losses at Gyms 3 to 8 91 -> 163; maps.py FLY_SAVES = 100
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 28752
---

## What
Since TLS-038's batch `go` flies first whenever that saves over 100 steps, and `go` no longer walks past the trainers it would have cleared. Up to Wattson (Gym 3) both rounds arrive level; the gap opens with flying: Norman -9 trainers and -0.7 levels, Winona -18 and -1.1, Tate & Liza -29 and -2.1, Juan -33 and -1.8. Route 123 alone is 9 of about 27 fewer distinct trainers a game. Trainer losses went from 465 to 549, nearly all the rise at Gyms. A person can fly too, but chooses it, and sees what was skipped; so round 2's balance numbers for Gyms 5 to 8 are not comparable with round 1's.

## Proposed change
Fly only where nothing is left behind: walk when the walked way crosses a map with unbeaten trainers not yet visited (or never visited), fly otherwise. Or keep flying and say in the reply what the flight passed ("walking would pass N unbeaten trainers on Route 123") so the player chooses. Build before round 3, or the two rounds after it measure different games. Check: count flights and trainers on a lab trip Fortree to Mt. Pyre.

## Log
- tools lead, r2x54: counted over the 48 games' session replies (both rounds); code read, nothing run in the game.
- Open question for the orchestrator: should players play like someone who explores or someone who flies? The owner may want the balance read one way.
- Dec 26, the owner's word: half the games as explorers and half as flyers, and the mean of the two is the difficulty figure. Built as a setting, not a rule: `PLAY_TRAVEL=explorer` makes `go` walk (`travel.far_town`), the launcher's `TRAVEL=mixed` gives half the games each by type and starter (`playthrough.travel`), `status.json` records which a game is, and `check_play.py` (the TLS-038 part) checks both. An explorer here never flies by itself, like round 1's players; one that flies only where no unbeaten trainer is passed was not built.
