---
id: TLS-071
team: tools
title: `state`'s Next line leaves out the quest log's where-it-stands and 'WATTSON has the key' sentences
status: open
needs_owner: no
size: small
seen: 14
found_by: tools-lead
evidence: passed on by another lead in round 3 (14 games); story.py next_step; not checked by the tools lead
tokens: 0
---

## What
Another lead found that the line `state` prints drops sentences the game's quest log shows.


## Proposed change
Compare story.py next_step with mentor.c and print every sentence the log shows. Test: check_tools.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
