---
id: UI-030
team: ui
owner_team: art
title: Hyper Training stat list: mark the stats that are already at their best
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 6
found_by: ui lead
evidence: app/data/scripts/monotype_trials.inc:378-389; app/src/monotype/trials.c:300 MonotypeHyperTrain; notes of bug-2, dark-0, electric-1, fire-1 (r4s)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 110000
---

## What
The mentor's Hyper Training list shows six bare stat names. A player cannot tell which of them a Bottle Cap would raise. Picking one already at its best answers "nothing left to train" and ends the talk (the Cap is kept). 6 of 126 games remarked on the list; few games get this far, and 4 of the 6 are Sonnet games (of 18).

## Proposed change
Each line of the list says where the stat stands, for example "SP. ATK  MAX" for one already at its best or trained, and the current value otherwise. For the player: every Bottle Cap visibly buys strength, one look instead of guessing. Guess: small (build the six strings in C for the existing dynmultichoice), with a step or unit test.

## Log
- Round 4 (Dec 27): filed as an upgrade.
- Dec 27: the owner said yes ("Ya build G H I").
- Dec 27, built: the list says MAX (perfect or trained) or the IV as N/31 (trials.c `BuildMonotypeHyperTrainList`); a MAX pick goes back to the list; an Egg is turned down before it.
- Checks: make; make check TESTS=Monotype 122/122; smoke 55/55; docs_check; list looked at in game (MAX pick, training, list again). Not run: story check's Totem Den scene.
