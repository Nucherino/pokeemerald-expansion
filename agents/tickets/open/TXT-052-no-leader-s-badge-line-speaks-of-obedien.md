---
id: TXT-052
team: text
owner_team: player-experience
title: No Leader's Badge line speaks of obedience
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Option 3, do the same for all gyms as well.
size: small
seen: 1
found_by: orchestrator
evidence: agents/work/ideas-1/ledger.md, Jan 2, 2027: no Leader speaks of obedience; agents/results/builds/TXT-051.from-f1a61fc7.json, the review's second finding
depends_on: -
paths: app/data/maps/RustboroCity_Gym/scripts.inc, app/data/maps/DewfordTown_Gym/scripts.inc, app/data/maps/LavaridgeTown_Gym_1F/scripts.inc, app/data/maps/PetalburgCity_Gym/scripts.inc, app/data/maps/FortreeCity_Gym/scripts.inc, app/data/maps/MossdeepCity_Gym/scripts.inc
assignee: coder-56
reviewer: -
tests: make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4
tokens: 0
---

## What
Six Leaders say, when they hand over the Badge, up to which level traded Pokémon obey: Roxanne (Lv. 20, since TXT-049 and TXT-051), Brawly (30), Flannery (50), Norman (60, since TXT-049), Winona (70), Tate (80, since TXT-049). The player's own catches always obey in this game, and the hack has exchanges, not trades with other players: the sentence helps nobody and Roxanne's can be read as a limit on the player's own Pokémon.

## Expected outcome
No Leader's Badge line speaks of obedience. Each says only what the Badge does for its field move (CUT, FLASH, ROCK SMASH, STRENGTH, SURF, FLY, DIVE, WATERFALL), as the owner asked on Jan 2, 2027: 'Option 3, do the same for all gyms as well.'

## Proposed change
In the Badge-giving text of the six Gyms' scripts, take out the sentence about obedience and nothing else. Where a box is then left with a stray half, join what remains so that every box reads whole; add no new fact and no new promise (no stat either: no Badge raises a stat). Wattson's and Juan's lines, which do not speak of obedience, stay as they are. Search the game's other text for the same promise tied to a Badge (rematch lines, Gym guides, Match Call, signs) and list what you find; change only the Leaders' Badge-giving lines. The report gives, Leader by Leader, old beside new, box by box, for the owner.

## Accepted when
No Gym's script says 'obey' in its Badge-giving text. Each changed box was looked at in the game, whole and inside its frame, with the box before and after it; line widths measured by the game's text-width function. make and the Monotype tests pass; the smoke test passes.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/data/maps/RustboroCity_Gym/scripts.inc, app/data/maps/DewfordTown_Gym/scripts.inc, app/data/maps/LavaridgeTown_Gym_1F/scripts.inc, app/data/maps/PetalburgCity_Gym/scripts.inc, app/data/maps/FortreeCity_Gym/scripts.inc, app/data/maps/MossdeepCity_Gym/scripts.inc' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Option 3, do the same for all gyms as well."
- 2027-01-02, orchestrator: proposed to approved. The owner's answer of Jan 2, 2027 to 'Which wording for Roxanne's Badge line?', option 3: drop obedience from her line and say only what CUT does; 'do the same for all gyms as well'.
- 2027-01-02, the orchestrator: assignee set to 'coder-56' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
