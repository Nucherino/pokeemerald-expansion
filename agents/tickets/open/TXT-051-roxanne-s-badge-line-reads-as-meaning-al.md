---
id: TXT-051
team: text
owner_team: player-experience
title: Roxanne's Badge line reads as meaning all Pokémon, not only traded ones
status: implementing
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
reviewer: -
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
