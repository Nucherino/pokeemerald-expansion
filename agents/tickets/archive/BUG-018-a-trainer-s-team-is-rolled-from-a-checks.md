---
id: BUG-018
team: bugs
owner_team: engineering
title: A trainer's team is rolled from a checksum that holds the team's address: every build re-rolls the bosses' genders
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder
evidence: BAL-029: 7 of 378 first-pass fights went otherwise on a later build; with the old checksums put in, all 378 the same
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The game rolls a trainer's Pokémon (their personality, so their gender where the list does not give one) from a
checksum of the whole `struct Trainer` and the player's trainer id (`GeneratePartySeed`, `app/src/trainer_util.c`,
the base's code). The struct holds the address of the team in the ROM, so every build that moves data gives the
Leaders', admins' and League's Pokémon other genders. In the real game it only means a boss differs a little from one
release to the next (it already differs from save to save). For the balance simulator it means a fight cannot be had
again on a later build: BAL-029 found 7 of 378 first-pass fights otherwise on a build where only aura pictures had
changed, and all 378 the same once the old checksums were put in.

## Proposed change
The checksum is taken of a byte-for-byte copy of the struct with the team's address set to nothing. A small change
in the base's code, with its reason beside it. It re-rolls each such trainer once, as every build did before.

## Log
- Dec 29 (orchestrator): built as proposed. Test "a trainer's team is rolled the same wherever the team lies in the ROM"
  (fails without the change, line 5685). Build, 152 of 152 Monotype unit tests, smoke 55 of 55. Not shown: two builds
  fighting the same rows (the lever builds to come will show it); the whole check set before `master`.
