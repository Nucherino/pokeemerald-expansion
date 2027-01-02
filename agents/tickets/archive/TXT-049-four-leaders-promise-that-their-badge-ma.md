---
id: TXT-049
team: text
owner_team: player-experience
title: Four Leaders promise that their Badge makes Pokémon stronger, and it does not
status: complete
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
reviewer: merge.reviewer-4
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
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.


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
- 2027-01-02, the orchestrator: reviewer set to 'text.reviewer-14' (it was '-').
- 2027-01-02, coder-53: Built on a builder machine (slot 3) in 24 minutes: the four sentences that promised a stat now say what the Badge does (traded Pokémon obey to Lv. 20, 60, 80; Wattson: no Pokémon has to learn the field moves). Monotype tests 186 of 186, smoke 55 of 55, a scratch story run as Fire through the four Leaders clean, the four boxes looked at. No test reads the four strings. Report: agents/results/builds/TXT-049.from-102687ff.json.
- 2027-01-02, text.reviewer-14: verdict accept for commit 33d2280af51e01cfb83208cfb8b10243a7023d5e: Accept, no fix round. Open notes: Roxanne's next box ('It also enables them to use CUT') can now read as the traded ones only; proposed wording 'With the STONE BADGE, POKéMON obey / you up to LV 20, even traded ones.'; Wattson gives no level; no text check exists for a map's script (TXT-036).
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, text.inspector: An inspector looked at Wattson's box from QA's run (the other three boxes were rewritten by TXT-052 since): it fits, no fault, in his voice.
- 2027-01-02, qa-release: verdict ready for commit 2d27e97b6c35a44ab8bf160eac2f5182f54d5941: QA: no stat promised, levels match the code, boxes fit. Inspector still to look. Superseded by TXT-052.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'text.reviewer-14').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept. TXT-052 removed only the obedience sentences; no stat is promised; Mauville is unchanged.
- 2027-01-02, qa-release: verdict ready for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: QA at landed commit: holds, with TXT-052's wording
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.
