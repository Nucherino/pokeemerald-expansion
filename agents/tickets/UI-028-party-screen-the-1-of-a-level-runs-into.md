---
id: UI-028
team: ui
title: Party screen: the 1 of a level runs into the Lv label (Lv16 reads as Lv6)
status: open
needs_owner: no
size: small
seen: 3
found_by: ui lead
evidence: agents/runs/fire-average-1-r4s/shots/bug-4.png; agents/runs/grass-average-0-r4s/shots/bug-2.png; app/src/party_menu.c:2681 DisplayPartyPokemonLevel
tokens: 0
---

## What
On the party cards the level is printed under the icon as "Lv" and the number with no space, and the narrow 1 sits against the v. "Lv16" reads as "Lv6" or "Lvl6" at a glance. 3 of 126 games (all Sonnet) reported it; one of them first believed every level had lost its tens digit.

## Proposed change
Put 1 or 2 pixels between "Lv" and the number on the party cards (the grid layout only). Check with levels 11 and 100, a female and male card, and the battle party screen.

## Log
- Round 4 (Dec 27): filed. Picture looked at (fire-average-1-r4s bug-4).
