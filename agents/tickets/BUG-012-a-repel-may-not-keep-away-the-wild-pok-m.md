---
id: BUG-012
team: bugs
title: A Repel may not keep away the wild Pokémon that walk about, when their level was raised to the team's
status: approved
needs_owner: no
size: small
seen: 2
found_by: the orchestrator, from the tools check
evidence: tests/play/check_play.py check_long_text: with the Repel's steps set, a walking Lv35 Tyrunt met a Lv35 lead on Route 119 (twice on Dec 26)
tokens: 0
---

## What
In the tools check a wild Tyrunt (Lv35) walked up to the player on Route 119 although the Repel's step count was set and the lead was Lv35. In `app/src/wild_encounter_ow.c` the Repel is asked about the level the Pokémon has after the hack's rule raised it to the team's (`GetMonotypeWildLevel`), while in the grass the Repel is asked about the map's own level. So a Repel seems to fail against walking wild Pokémon whenever the lead is not well above the team's wild level. Not yet confirmed by play: check it first.

## Proposed change
Confirm in the game. If so, ask the Repel about the map's own level for walking wild Pokémon too, as the grass does, with a unit test that fails without it.

## Log
