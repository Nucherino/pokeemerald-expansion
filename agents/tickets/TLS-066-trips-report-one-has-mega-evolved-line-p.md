---
id: TLS-066
team: tools
title: Trips report one 'has Mega Evolved' line per fight with no fight beside it, and players report a looping message
status: open
needs_owner: no
size: small
seen: 33
found_by: tools-lead
evidence: r3x54: 258 replies with 2 or more such lines, 33 games; dark-average-2 session 16: 14 trainers listed, 11 lines at the end; several 'repeats over and over' reports in Bugs
tokens: 0
---

## What
`go`, `train` and `sweep` beat many trainers in one call and `auto` Mega Evolves in each. The reply lists the fights first and then the Mega lines in a block, so players file it as the game replaying a message (the animation lead saw the game print it once). Not a game fault.


## Proposed change
Leave the player's own Mega line out of a trip's news, or fold it into one ('Sharpedo Mega Evolved in 11 of these fights'). Test: check_mega with two fights in one call.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
