---
id: TXT-052
team: text
owner_team: player-experience
title: No Leader's Badge line speaks of obedience
status: complete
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
reviewer: merge.reviewer-4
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
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready; the merge reviewer's accept at the landed commit.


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
- 2027-01-02, the orchestrator: reviewer set to 'text.reviewer-16' (it was '-').
- 2027-01-02, coder-56: Built on a builder machine (slot 2) in 25 minutes: the obedience sentence is gone from the six Leaders' Badge text; where a box then opened on 'It also' or 'And', it names the Badge; Winona's obedience box was a whole box and is gone, so she says nothing of what her Badge does; Liza now speaks first. Monotype tests 188 of 188, smoke 55 of 55, the six boxes looked at as Fire and as Water. Found and not changed (outside the paths): Juan's line still promises 'the full obedience of all your POKéMON'; app/dev_scripts/monotype_boss_text.py still holds an older Norman text that its next run would write back; a person in Rustboro City speaks of traded Pokémon and Badges. Report: agents/results/builds/TXT-052.from-f9242020.json.
- 2027-01-02, text.reviewer-16: verdict accept for commit e8edbd9ebe32fec3b70bc30c390e0efa665e1b23: Accept after one fix round (Norman's line breaks now follow the script's wrapping). Merge notes, not to be dropped: Juan's line and the script's Norman entry need a follow-up (TXT-053); Winona names no field move; no test reads these strings.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit 714776401b2818053574364479414a91d94dfc1c: QA: no Gym script says obey; Badge boxes captured
- 2027-01-02, text.inspector: An inspector read all eight Badge scenes from QA's third look (37 boxes): no Leader speaks of obedience or promises a stat, nothing is cut off or repeated; Winona's new box is there, whole and inside the frame. Its one remark, Tate's 'You should also take this, too.', is the base game's own line.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'text.reviewer-16').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept. No Gym script holds 'obey'; TXT-054 added Winona's one sentence on the owner's choice.
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready; the merge reviewer's accept at the landed commit.
