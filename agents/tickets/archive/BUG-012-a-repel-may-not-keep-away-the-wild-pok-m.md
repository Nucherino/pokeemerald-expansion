---
id: BUG-012
team: bugs
owner_team: engineering
title: A Repel may not keep away the wild Pokémon that walk about, when their level was raised to the team's
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: the orchestrator, from the tools check
evidence: tests/play/check_play.py check_long_text: with the Repel's steps set, a walking Lv35 Tyrunt met a Lv35 lead on Route 119 (twice on Dec 26)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 200000
---

## What
In the tools check a wild Tyrunt (Lv35) walked up to the player on Route 119 although the Repel's step count was set and the lead was Lv35. In `app/src/wild_encounter_ow.c` the Repel is asked about the level the Pokémon has after the hack's rule raised it to the team's (`GetMonotypeWildLevel`), while in the grass the Repel is asked about the map's own level. So a Repel seems to fail against walking wild Pokémon whenever the lead is not well above the team's wild level. Not yet confirmed by play: check it first.

## Proposed change
Confirm in the game. If so, ask the Repel about the map's own level for walking wild Pokémon too, as the grass does, with a unit test that fails without it.

## Log
- Dec 27, built on t/BUG-012. Cause confirmed in play, before the fix: on cable-car.sav with the Repel's steps set and a
  Lv35 lead, four Lv35 walking Pokémon (Tyrunt among them) spawned on Route 119. The reading above was right, and the
  step's send-away (`DespawnAllOverworldWildEncounters`) had the same fault.
  - Spawning and the send-away now ask about the map's own level (`app/src/wild_encounter_ow.c`; `gWildMapLevel` in
    `app/src/wild_encounter.c`). The map level of each spawn is not saved: after a load a Repel sends away those still
    standing at the next step.
  - The debug switch `sWildEncountersDisabled` now stops walking ones too, and removes those about.
  - Unit test in `tests/unit/monotype.c`: fails on the old code, and with either half of the fix taken out.
  - Not changed, the same kind of fault: Keen Eye and Intimidate (`IsAbilityAllowingEncounter`) still judge a walking
    Pokémon by the raised level, the grass by the map's.
- Checks (Dec 27): `make -j4`; `make check -j4` 5755 passed of 6193, none failed (18 known failing, 18 assumptions
  failed, 393 to do, 9 expected fails); `smoke.py` 55 of 55; `docs_check.py` no missing paths; `check_play.py` three
  passes in a row (with TLS-073). Not run: `story_check.py`. No document described the old behaviour.
- Dec 27, the owner: Keen Eye and Intimidate stay as they are for the walking wild Pokémon (they judge the raised level); only the Repel follows the map's level.
