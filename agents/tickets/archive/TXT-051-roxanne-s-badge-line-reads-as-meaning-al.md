---
id: TXT-051
team: text
owner_team: player-experience
title: Roxanne's Badge line reads as meaning all Pokémon, not only traded ones
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: text.reviewer-14
evidence: agents/results/builds/TXT-049.from-102687ff.json, the review's first finding
depends_on: -
paths: app/data/maps/RustboroCity_Gym/scripts.inc
assignee: coder-55
reviewer: merge.reviewer-4
tests: make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4
tokens: 0
---

## What
After TXT-049 Roxanne says 'With the STONE BADGE, even traded / POKéMON will obey you up to LV 20.' Her next box, unchanged, says 'It also enables them to use the HM move / CUT outside of battle.' 'Them' can now be read as the traded Pokémon only.

## Expected outcome
The sentence names all Pokémon first, so that the next box's 'them' means all of them.

## Proposed change
In app/data/maps/RustboroCity_Gym/scripts.inc the sentence becomes the reviewer's wording: 'With the STONE BADGE, POKéMON obey / you up to LV 20, even traded ones.' If a line does not fit the box, keep the sense and the order (all Pokémon first, traded ones as the addition) and give old and new in the report.

## Accepted when
The box was looked at in the game, whole and inside its frame, with the box after it. The width of both lines was measured by the game's own text-width function. make and the Monotype tests pass.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/data/maps/RustboroCity_Gym/scripts.inc' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A text fault found by TXT-049's reviewer; the owner was told of the wording on Jan 2, 2027 and did not ask for another.
- 2027-01-02, the orchestrator: assignee set to 'coder-55' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'text.reviewer-15' (it was '-').
- 2027-01-02, coder-55: Built on a builder machine (slot 2) in 18 minutes: the sentence is the ticket's wording; both lines fit (184 and 176 of 208 pixels); the box and the one after it were looked at in the game (Water). Monotype tests 187 of 187; smoke 54 of 55 then 55 of 55 (the first battle's chance fault of BUG-030, which this commit did not hold yet). Report: agents/results/builds/TXT-051.from-f1a61fc7.json.
- 2027-01-02, text.reviewer-15: verdict accept for commit bbe09a7e023716829bab35f2ba64f46ea732ce5d: Accept, no fix round. Open, for the owner: 'POKéMON obey you up to LV 20, even traded ones' can be read as saying your own catches above Lv. 20 will not obey; in this build they always obey. No test reads the string.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit 2d27e97b6c35a44ab8bf160eac2f5182f54d5941: QA: lines 184 and 176 of 208 px, seen in game. Superseded by TXT-052.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'text.reviewer-15').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept, superseded: Roxanne's accepted sentence is gone because TXT-052 replaced it on the owner's 'Option 3'; QA's log says so.
- 2027-01-02, qa-release: verdict ready for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: QA at landed commit: sentence superseded by TXT-052
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.
