---
id: TLS-065
team: tools
title: The Mega hint is said once: a stone whose Pokémon joins later is never given, and nothing speaks of it at a boss
status: approved
needs_owner: no
size: normal
seen: 17
found_by: tools-lead
evidence: r3x54 mega table: 33 of 50 games with a Mega Ring Mega Evolved, 17 never; replies.py mega_hint sets status mega_told; dark-average-1 and steel-average-1 had the species in the team after the hint
tokens: 0
---

## What
The hint comes once, usually when the stone's species is not in the team ('not in your team now (`pc`)'). Of the 17 games that never Mega Evolved: 2 later had the species in the team (Sharpedo, Aggron), 2 had it in the PC (Chimecho, Aerodactyl), 2 had only a pre-evolution (Tynamo, Eelektrik), 11 never owned it. In boss fights where the holder was in party slot 1 it Mega Evolved every time (31 of 31); in slots 2 to 6 it did in 93 of 132, as `auto` does not send it out for that.


## Proposed change
Say the hint again when the species (or the stone held by nobody) shows up in the team; name the PC or the evolution needed when that is the case; at a boss challenge say which slot holds the Mega, or that nobody does. Test: check_mega with the species arriving after the first hint. Whether the stone's species should be easier to get is a balance question for the owner.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
