---
id: TLS-327
team: tools
owner_team: engineering
title: The style page's open points after its first review: by-eye judgements marked, the hack's own pictures kept out of comparisons, sheets for Pokémon and base screens made by a script
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: tools.reviewer-29
evidence: agents/results/builds/TLS-324.from-46871c0c.json, the review's open findings
depends_on: -
paths: agents/teams/art-style.md, agents/work/ideas-1/style-rules/
assignee: coder-63
reviewer: tools.reviewer-31
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The style reviewer's page (TLS-324) was accepted by its reviewer with open points, and QA found it not ready: Animation 6 names two moves (Hydro Pump, Hyper Beam) that neither lunge nor slide; nothing records that three named pictures a rule set were opened and each rule seen; the kinds under 'Not covered yet' are to be judged beside the game's own, but the page no longer says that the reviewer is given pictures. The owner has since decided which look screens follow.

## Expected outcome
Every rule of the page can be judged from what the reviewer is given, every example shows its rule, and the page states the owner's decision on screens.

## Proposed change
In agents/teams/art-style.md (and the paper of a kind where the same fault is in it):
- Animation 6 names moves that do lunge or slide (Tackle is one, unchanged from the base), checked in app/data/battle_anim_scripts.s.
- A judgement the paper marks 'by eye' is worded as one ('by eye') and not as a measured fact; Pokémon 7's 'at most one new colour' is given as what holds for 95 in 100.
- Rule 3 says what the cape or hair is an exception to, now that 47 is inside the range.
- 'What you are given', for each kind: the hack's redrawn Pokémon (IN_GAME in app/dev_scripts/monotype_sprite_looks.py) and changed maps (TotemDen, Route118, MirageTower_2F, the object added on Route110) are kept out of the comparison pictures; the footprint is given where it is judged (Pokémon 1) or the rule no longer judges it; Pokémon 7's timing is given or the rule does not ask for it; Tiles 1's two layers are shown on a sheet that can show them or the rule says how they are checked; tileset pictures that open in greyscale and screen files that open as loose tiles are named as such, with what is given in their place.
- 'Not covered yet' lists map objects that are not people (overworld Pokémon, item balls, boulders) and says again that the reviewer is given pictures of the new work beside the game's own of the same kind.
- The sentence that the screens' rules wait for the owner is replaced by the decision of Jan 2, 2027 (docs/DESIGN.md, 'Look'): a new screen is judged by the base's rules beside the base's screens; an addition to a redrawn screen is judged beside that screen.
- Screens 9: 598 of 619 is the count of icons whose main edge is any dark neutral.
Not in this ticket: a script that makes the Pokémon sheets or draws the base screens (a ticket of its own when the first such picture is due).

## Accepted when
- The reviewer of this change opens at least three named pictures or scripts for each of the four rule sets, names them in the verdict, and says for each rule it looked at whether the file shows it; this is written in the report.
- Both moves Animation 6 names have a lunge or slide command in their script, quoted in the report.
- docs_check, check_config.py and reference.py --check stay clean; nothing under .claude/agents/ or agents/config/ changes.
- QA's three points on the brief (footprint, timing, layers) each have an answer in the page.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready.


## Log
- 2027-01-02, orchestrator: To add: the owner decided on Jan 2, 2027 which look screens follow (ledger; docs/DESIGN.md, 'Look'): the page's sentence that this waits for the owner is replaced by the decision, and the screens' 'What you are given' says which it is for a candidate (a new screen beside the base's; an addition beside the redrawn screen it joins).
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/teams/art-style.md, agents/work/ideas-1/style-rules/' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. a repair of a tool's page found by its reviewer and QA; it changes no rule of the game and lets nothing pass that fails today (the owner's standing yes of Jan 1, 2027 for such tool tickets); the decision on screens it writes down is the owner's of Jan 2, 2027
- 2027-01-02, the orchestrator: assignee set to 'coder-63' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-63: Built in a worktree of its own: Animation 6 names Tackle and Slam (a lunge and a slide command quoted from their scripts); 'by eye' marked where the papers mark it; Pokémon 7 says 95 of 100; rule 3's exception is for the gaps; the lists of what the reviewer is given keep the hack's redrawn Pokémon and changed maps out, give the footprint, give timing as text, and name greyscale and loose-tile files with what stands in for them; non-person map objects under 'Not covered yet'; the owner's decision on screens written in; Screens 9 corrected. docs check, check_config and reference.py clean. The builder's own readings to check: new screens are compared with base-style screens from the running game; for an addition, where a rule and that screen differ, the screen holds; sheets without a script are made by hand. Not run: anim_sheet.py, screens.py.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-31' (it was '-').
- 2027-01-02, tools.reviewer-31: verdict accept for commit f3d81a8bb292ec7a3e859df98fc7b0763920da74: First read at 9d37af1f: fix. Must-fix: Screens 12's named files did not show its count or its HP bar. Should-fix: 'addition' was undefined. Opened and found the rules visible, per rule set: Pokémon: Treecko front, icon and footprint, Ralts, Lucario, Aggron, Chandelure, Snorlax, Gardevoir, Gastly, Wooper, Machamp's and Lucario's backs; Tiles: General and Rustboro tiles.png (greyscale, as the page says), RustboroCity and its Gym drawn, tileset_anims.c; Animation: impact, embers, explosion, thin_ring, hands_and_feet_new, teeth_new, leaves, ice.png, the scripts of Pound, Crunch, Hydro Pump and Fissure; Screens: text_window/4 and std, latin_normal, text_pal1.pal, Frontier Pass, arrow_cursor, Potion, the Fire badge, status icons, ball_display, the health box. Animation 6: Tackle line 19457 (gHorizontalLungeSpriteTemplate), Slam lines 20330 and 20342 (gSlideMonToOffsetSpriteTemplate and back). Second read at f3d81a8b: accept; the five strings Screens 12 names read as stated, the two pictures show it, the definition of an addition is in; docs check, check_config and reference.py clean. Not checked: anim_sheet.py, screens.py, the emulator, the papers' medians.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit 33c4d37263b81c7161f9f1099038cb72e8c4e291: QA: six points answered, screens decision as DESIGN has it, checks clean
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready.
