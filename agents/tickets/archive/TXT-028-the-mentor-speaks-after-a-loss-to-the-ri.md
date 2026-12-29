---
id: TXT-028
team: text
owner_team: player-experience
title: The mentor speaks after a loss to the rival, as after a Gym
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: orchestrator, round 4
evidence: three researchers on 959 interview answers: about 106 of 126 games name a boss they could not answer, about 50 add 'with no warning'; app/src/monotype/loss.c
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 228869
---

## What
After a lost Gym fight the mentor tells the player what felled them and what would answer it (`app/src/monotype/loss.c`). After a loss to the rival he says nothing, and the rival is the boss the round-4 players most often called a wall "with no warning"; the moment they liked most was losing, changing a move or a Pokémon, and winning.

## Proposed change
The same talk after a lost fight against the rival (all her fights): her type against yours, the Pokémon of hers that felled the most of yours, and one answer the player can get (a TM the mentor or a Gym gives for that type, the exchange aide who trades for any Pokémon of the type, a level to train to). Where the player next meets him or by the call he already uses; no new screens. Lines fit their boxes for all 18 types.

## Log
- Dec 27: the owner said yes ("I want all of A to F implemented").
- Dec 27, coder: built in `app/src/monotype/loss.c` and `monotype_mentor.inc` for every rival fight (Route 103 too; not Wally or Steven); no way back offered.
- Checks: make ok, Monotype tests 120/120, smoke 55/55, docs_check ok, story_check scene d clean for BUG and ELECTRIC (pictures looked at: no overflow). Not seen in pictures: the TM, aide and PC answers, BRENDAN (measured by tests only).
