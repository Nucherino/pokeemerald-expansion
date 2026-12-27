---
id: TLS-080
team: tools
title: `go` fights a wild Pokemon of your type that you do not have, instead of handing it back
status: building
needs_owner: no
size: normal
seen: 5
found_by: tools-lead
evidence: r4 (126 games), see What and below
tokens: 0
---

## What
`go` and `train` promise to stop at a wild Pokemon of the run's type that the player lacks. Five games report one fought by the automatic battler and lost as a catch: Stunky (dark), Rotom (ghost), Alolan Geodude (rock), Scizor (steel, 15 Iron Head PP spent on it), Raichu and Stunfisk (electric). Four of the five are Sonnet games, 4 of 18, so the true count is likely higher than the Haiku notes show.

## Proposed change
Reproduce first. `settle` (`play/battles.py`) hands back only if the species is not in the party, `owned` or `offered` and the bag holds Balls; find which of these failed, or which path fought without going through it. A species offered once and not caught is never offered again in that session, which may be the Raichu case. Check: a part in check_play with a trip that meets one.

## Log

- tools lead, round 4: filed. Evidence: Notes of dark-average-0-r4s (1:27), ghost-average-1-r4s (4:19), rock-average-0-r4s (1:45), steel-average-1-r4s (5:53), electric-average-2-r4f (8:06). In the replies of the first, second and fourth the species was never offered. Code read only (`battles.py` about line 427), not run.
