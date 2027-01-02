---
id: TXT-053
team: text
owner_team: player-experience
title: Juan's Badge line still speaks of obedience, and the boss text script would write Norman's old line back
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: text.reviewer-16
evidence: agents/results/builds/TXT-052.from-f9242020.json, the summary's first lines and the review's first two findings
depends_on: -
paths: app/data/maps/SootopolisCity_Gym_1F/scripts.inc, app/data/maps/PetalburgCity_Gym/scripts.inc, app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h
assignee: coder-57
reviewer: text.reviewer-17
tests: make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4
tokens: 0
---

## What
TXT-052 took obedience out of six Leaders' Badge text; its ticket wrongly said Juan's did not speak of it. Juan still says 'Having the RAIN BADGE shall assure you / the full obedience of all your POKéMON / to your every command.' (app/data/maps/SootopolisCity_Gym_1F/scripts.inc, SootopolisCity_Gym_1F_Text_ExplainRainBadgeTakeThis). And app/dev_scripts/monotype_boss_text.py (SCENES, PetalburgCity_Gym, ExplainBalanceBadgeTakeThis) still holds Norman's older text ('the DEFENSE of all your POKéMON will increase'): TXT-049 and TXT-052 changed the map's file by hand, and the script's next run would write the old line back.

## Expected outcome
Juan's Badge text does not speak of obedience (the owner, Jan 2, 2027: 'Option 3, do the same for all gyms as well.'). The script and the files it writes agree: a run of the script changes nothing.

## Proposed change
Juan: take out the obedience box; the next box opens 'The RAIN BADGE allows the use / of the HM move WATERFALL to scale / walls of cascading water.' (the word 'also' goes); the rest stays. If Juan's text is written by the script, change it there. The script's Norman entry becomes the text the map's file holds now: 'DAD: That BADGE lets your POKéMON carry you over water. The BADGE is all they need: they don't have to learn SURF.|This is my gift to you. {PLAYER}, I'm sure you can use it correctly.' Then run the script and show that it leaves every file as it is but for Juan's. Say in the report whether any other Gym's Badge text is written by this script and differs from the map's file.

## Accepted when
No Gym's script says 'obey' or 'obedience' in its Badge-giving text. A run of app/dev_scripts/monotype_boss_text.py on the finished commit changes no file (git diff is empty after it). Juan's changed box was looked at in the game, whole and inside its frame, with the boxes beside it. make and the Monotype tests pass; the smoke test passes.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/data/maps/SootopolisCity_Gym_1F/scripts.inc, app/data/maps/PetalburgCity_Gym/scripts.inc, app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. Juan's line falls under the owner's words of Jan 2, 2027 ('do the same for all gyms as well'), which TXT-052's ticket missed by my fault; the script's entry is a fault of a generated file changed by hand (rule 3).
- 2027-01-02, the orchestrator: assignee set to 'coder-57' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'text.reviewer-17' (it was '-').
- 2027-01-02, coder-57: Built on a builder machine (slot 2) in 17 minutes: Juan's obedience box is gone and 'also' is gone from the box after it; monotype_boss_text.py holds Norman's text as the map's file does, and a run of the script on the last commit changes nothing (on the start commit it wrote Norman's old line back). The script writes three Gym texts; only Norman's is a Badge text; Juan's is written by hand. Monotype tests 188 of 188, smoke 55 of 55, Juan's boxes looked at as Fire. Report: agents/results/builds/TXT-053.from-55d6639e.json.
- 2027-01-02, text.reviewer-17: verdict accept for commit 2c43b5a52b294b89726d9c809b3da6346e096d4a: Accept, no fix round. Open: a townsperson in Rustboro City still says a Pokémon may not obey without certain Badges (not a Gym's text).
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit 714776401b2818053574364479414a91d94dfc1c: QA: Juan's box gone; boss text script changes nothing
- 2027-01-02, text.inspector: An inspector read all eight Badge scenes from QA's third look (37 boxes): no Leader speaks of obedience or promises a stat, nothing is cut off or repeated; Winona's new box is there, whole and inside the frame. Its one remark, Tate's 'You should also take this, too.', is the base game's own line.
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready.
