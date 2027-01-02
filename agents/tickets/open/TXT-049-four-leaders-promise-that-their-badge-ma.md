---
id: TXT-049
team: text
owner_team: player-experience
title: Four Leaders promise that their Badge makes Pokémon stronger, and it does not
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: text.lead
evidence: agents/work/ideas-1/brandon-words.md
depends_on: -
paths: app/data/maps/RustboroCity_Gym/scripts.inc, app/data/maps/MauvilleCity_Gym/scripts.inc, app/data/maps/PetalburgCity_Gym/scripts.inc, app/data/maps/MossdeepCity_Gym/scripts.inc
assignee: coder-53
reviewer: -
tests: make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4
tokens: 0
---

## What
Roxanne says her Badge raises Attack, Wattson Speed, Norman Defense, Tate and Liza Sp. Atk and Sp. Def (app/data/maps/RustboroCity_Gym/scripts.inc line 205, MauvilleCity_Gym line 371, PetalburgCity_Gym line 1304, MossdeepCity_Gym line 586). The game has these boosts switched off (B_BADGE_BOOST is GEN_LATEST in app/include/config/battle.h; app/src/battle_util.c, about line 9180). The lines are left from Emerald and are wrong. Read in the code, not tried in a fight.

## Expected outcome


## Proposed change
Each of the four says only what the Badge really does: the field move it allows (and what this hack ties to it, if the line has room), in the Leader's voice. No number in a fight changes. Read each Gym's script for what else the Leader says of the Badge, and leave every other line as it is.

## Accepted when
None of the four texts speaks of a stat; every changed line fits the box (34 characters, 208 pixels; the repository's text check passes); a picture of each changed box was looked at by an inspector; the old and the new lines stand side by side in the report for the owner.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/data/maps/RustboroCity_Gym/scripts.inc, app/data/maps/MauvilleCity_Gym/scripts.inc, app/data/maps/PetalburgCity_Gym/scripts.inc, app/data/maps/MossdeepCity_Gym/scripts.inc' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4' (it was '-').
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: proposed to approved. A text fault: four lines promise a stat boost that the game does not give (CLAUDE.md: text faults are built without asking). The new lines are shown to the owner
- 2027-01-02, the orchestrator: assignee set to 'coder-53' (it was '-').
- 2027-01-02, the orchestrator: approved to implementing.
