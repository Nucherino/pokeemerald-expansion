---
id: TXT-054
team: text
owner_team: player-experience
title: Winona says one true sentence about her Badge
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Option 2 / Option B
size: small
seen: 1
found_by: text.lead
evidence: agents/work/ideas-1/ledger.md, Jan 2, 2027: Winona's sentence
depends_on: -
paths: app/data/maps/FortreeCity_Gym/scripts.inc, app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h
assignee: coder-58
reviewer: text.reviewer-18
tests: make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4
tokens: 0
---

## What
Since TXT-052 Winona hands over the FEATHER BADGE and says nothing about it: her only sentence about it was the one on obedience.

## Expected outcome
Between handing over the Badge and 'And this… / This is a gift from me.' Winona says, in one box: 'This BADGE is proof that you soared / higher than my bird POKéMON.' (the owner's pick of Jan 2, 2027, from three candidates: 'Option B').

## Proposed change
Add that box to Winona's Badge-giving text (app/data/maps/FortreeCity_Gym/scripts.inc), in the script that writes it if a script does (TXT-053's report says which Gym texts app/dev_scripts/monotype_boss_text.py writes). The words are the owner's pick, letter for letter; if a line is too wide for the box, stop and report the widths instead of changing a word.

## Accepted when
The box was looked at in the game, whole and inside its frame, with the boxes before and after it; both lines' widths measured by the game's text-width function. A run of the boss text script changes no file. make and the Monotype tests pass; the smoke test passes.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/data/maps/FortreeCity_Gym/scripts.inc, app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'TXT-053' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Option 2 / Option B"
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 2, 2027: 'Option 2' to 'Should Winona say something about her Badge?' (one short sentence that is true in this game), then 'Option B' to the three candidates shown.
- 2027-01-02, the orchestrator: depends_on set to '-' (it was 'TXT-053').
- 2027-01-02, orchestrator: Built after TXT-053 is merged (both change the boss text script); kept in order by hand, not by depends_on, which would ask for TXT-053 to be complete.
- 2027-01-02, the orchestrator: assignee set to 'coder-58' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'text.reviewer-18' (it was '-').
- 2027-01-02, coder-58: Built on a builder machine (slot 2) in 14 minutes: one box added by hand to Winona's Badge text, the owner's words letter for letter; widths 186 and 147 pixels, both fit; the boss text script does not write this text and a run of it changes nothing. Monotype tests 188 of 188, smoke 55 of 55, the box looked at as Fire with the boxes beside it. Report: agents/results/builds/TXT-054.from-cca7a033.json.
- 2027-01-02, text.reviewer-18: verdict accept for commit 93a28929e89c959c50866536d9f7234a0263b4ae: Accept, no fix round. No test reads the text; the picture is the proof.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit 714776401b2818053574364479414a91d94dfc1c: QA: Winona's box seen in game, whole
- 2027-01-02, text.inspector: An inspector read all eight Badge scenes from QA's third look (37 boxes): no Leader speaks of obedience or promises a stat, nothing is cut off or repeated; Winona's new box is there, whole and inside the frame. Its one remark, Tate's 'You should also take this, too.', is the base game's own line.
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready.
