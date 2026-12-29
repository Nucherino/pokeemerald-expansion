---
id: TLS-080
team: tools
owner_team: engineering
title: `go` fights a wild Pokemon of your type that you do not have, instead of handing it back
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 5
found_by: tools-lead
evidence: r4 (126 games), see What and below
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 38608
---

## What
`go` and `train` promise to stop at a wild Pokemon of the run's type that the player lacks. Five games report one fought by the automatic battler and lost as a catch: Stunky (dark), Rotom (ghost), Alolan Geodude (rock), Scizor (steel, 15 Iron Head PP spent on it), Raichu and Stunfisk (electric). Four of the five are Sonnet games, 4 of 18, so the true count is likely higher than the Haiku notes show.

## Proposed change
Reproduce first. `settle` (`play/battles.py`) hands back only if the species is not in the party, `owned` or `offered` and the bag holds Balls; find which of these failed, or which path fought without going through it. A species offered once and not caught is never offered again in that session, which may be the Raichu case. Check: a part in check_play with a trip that meets one.

## Log

- tools lead, round 4: filed. Evidence: Notes of dark-average-0-r4s (1:27), ghost-average-1-r4s (4:19), rock-average-0-r4s (1:45), steel-average-1-r4s (5:53), electric-average-2-r4f (8:06). In the replies of the first, second and fourth the species was never offered. Code read only (`battles.py` about line 427), not run.
- coder, Dec 28: reproduced from the replies of the five games and in the emulator. (1) Stunky, Rotom, Alolan Geodude: the notice "a wild X is in view" came out of a trip `go` makes itself to a map's trainer; `clear_map` drops that reply, the species was already marked `offered`, and `settle` fought it on contact. Same trace in the replies: the trainer listed "out of reach" and then beaten (MYLES, LENNY). (2) Scizor: `catch` for another one that walked in marked it `offered` and fought it. (3) Raichu and Stunfisk: the tools handed both back (replies in electric-average-2-r4f, session 24); the player's own attacks knocked them out. Now: no `offered`; `settle` and `train` hand a wanted wild one back every time it is met (`battles.wanted`, double battles too, not Wally's lesson); the in-view notice is the top call's only, once while you stay on its map, again after leaving it or with more Balls. `check_wanted` fails on the old code (BRICE "out of reach" and no notice; with that skipped, `catch`, `go`, `sweep` fight it). Unsure: a species you don't want now stops each encounter.
  The three notice cases are read from their replies and the code, not replayed from their states; a Voltorb that `train` fought (electric) was not looked into. Checks at the branch's head, all passed: check_play whole, check_server, check_harness, smoke (55/55), check_sets, docs_check.
