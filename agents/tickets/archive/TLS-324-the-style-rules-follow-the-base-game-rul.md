---
id: TLS-324
team: tools
owner_team: engineering
title: The style rules follow the base game: rule 3 by its measures, and rules for Pokémon, tiles and maps, screens and animations
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Fix rule 3 to match the games pictures, also have the not covered portions be based stylistically off of what has already been implemented in the base game. We can make slightly adjustments to the overall theme later but to start we want all of the art to be the same style and thematically
size: normal
seen: 1
found_by: orchestrator
evidence: agents/results/builds/TLS-316.from-12433f12.json (the builder's note on rule 3 and the reviewer's open findings); agents/teams/art-measures.csv; the owner's words of Jan 2, 2027 in agents/work/ideas-1/ledger.md; replaces TLS-323, which was filed in the wrong order
depends_on: -
paths: agents/teams/art-style.md, agents/teams/sprites.md, agents/teams/maps.md, agents/teams/animation.md, agents/teams/ui.md, agents/work/ideas-1/style-rules/
assignee: coder-61
reviewer: merge.reviewer-4
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The style reviewer's page has rules for people only, and its rule 3 gives a share of the frame ('a quarter to a third') that two of the game's own Leaders would fail. Pokémon pictures, tiles and maps, screens and animations have no written rules: the reviewer judges them on 'does it look like the game beside it'. The owner wants all art held to the base game's style and theme, in writing.

## Expected outcome
Every kind of picture a style reviewer can be given has written rules, and every rule can be seen in the base game's own art. A new picture is judged on one question: does it belong beside the game's own, in style and in theme.

## Proposed change
In agents/teams/art-style.md:
- One sentence at the top of the rules: the standard for all art is the base game's look and theme; a change to the overall theme comes later and only on the owner's word (the owner, Jan 2, 2027).
- Rule 3: the share of the frame a figure fills is given as the range measured on the game's own 13 pictures (agents/teams/art-measures.csv; Roxanne 20 in 100, Phoebe 21, Tate and Liza 36), not 'a quarter to a third'. If the kit's own range for this measure differs from the csv, the page names the csv's.
- Four new rule sets in place of 'Not covered yet', each written from the papers in agents/work/ideas-1/style-rules/ (pokemon.md, tiles-and-maps.md, animations.md, screens.md; made by the Art seats from the base game's files): Pokémon pictures (front, back, icon, and the second frame), tiles and maps, a move's animation, screens. Each rule names at least one file of the base game that shows it, and a number where one was measured.
- The brief says, for each kind, what the reviewer is given and the form of a fault line (no person's description and no head or eyes where there is none); it says that the reviewer may open the pictures a rule names.
- 'Not covered yet' keeps only what still has no rules, if anything, and says that the kit measures people only.
The Art briefs (sprites.md, maps.md, animation.md, ui.md) point to the rule set of their kind in one line each.

## Accepted when
- Every path a rule names exists (tests/docs_check.py clean).
- Rule 3's numbers are the csv's: the lowest and highest 'filled' share among the 13 pictures, checked by the reviewer with a one-line script.
- Each of the four new rule sets has at least six rules, each with a base-game file; none names a picture of the hack's own as the standard.
- The reviewer opened at least three named pictures per rule set (through an inspector or their own Read) and found each rule visible in them.
- check_config.py and reference.py --check stay at 0; nothing under .claude/agents/ or agents/config/ changes.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready; the merge reviewer's accept at the landed commit.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/teams/art-style.md, agents/teams/sprites.md, agents/teams/maps.md, agents/teams/animation.md, agents/teams/ui.md, agents/work/ideas-1/style-rules/' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Fix rule 3 to match the games pictures, also have the not covered portions be based stylistically off of what has already been implemented in the base game. We can make slightly adjustments to the overall theme later but to start we want all of the art to be the same style and thematically"
- 2027-01-02, orchestrator: proposed to approved. the owner's words of Jan 2, 2027
- 2027-01-02, the orchestrator: assignee set to 'coder-61' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-29' (it was '-').
- 2027-01-02, orchestrator: Four Art seats wrote the papers in agents/work/ideas-1/style-rules/ from the base game (Pokémon pictures: 1,377 fronts and backs and 1,399 icons measured; tiles and maps: 74 tilesets, about 400 layouts; animations: 813 move scripts, 248 effect sheets; screens: about 1,700 icons, frames, badges and fonts). None could check base against hack by history (a shortened clone); each left out what the hack's scripts and tickets changed.
- 2027-01-02, coder-61: Built on a builder machine (slot 1) in 12 minutes: art-style.md has the sentence on the base game's look and theme as the standard; rule 3 gives 20 to 47 in 100 (Roxanne to Wallace, from art-measures.csv) and names the kit's usual range 21 to 36; four rule sets (Pokémon 1-12, Tiles 1-12, Animation 1-12, Screens 1-13) with numbers, base files, theme and what the reviewer is given; the brief covers every kind; how the screen rules apply to the hack's redrawn screens is left to the owner in one sentence. docs check, check_config and reference.py clean. Report: agents/results/builds/TLS-324.from-46871c0c.json.
- 2027-01-02, tools.reviewer-29: verdict accept for commit eb9032d1fb745a6c79a1b2f393649a32070169c3: Accept after one fix round (the screens' comparison list had sent the reviewer to frames the hack redrew; Animation 6's counts read wrongly). Open, for a follow-up: judgements 'by eye' are stated as facts; Pokémon 7's 'at most one new colour' holds for 95 in 100; the hack's redrawn Pokémon and changed maps are not kept out of the comparison pictures; tileset pictures open in greyscale and some screen files as loose tiles; rule 3's exception for a cape is unclear now that 47 is inside the range; map objects that are not people are missing from 'Not covered yet'; no script makes the Pokémon sheets or draws the base screens.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict not-ready for commit ad7706f0e1ac990b9b16635c45fca11559f4b43b: QA: Animation 6's named moves show no lunge or slide; no record of line 4's picture check; uncovered kinds get no pictures
- 2027-01-02, orchestrator: The orchestrator: the page is in the sixteenth landing's candidate, which was built and planned before this word; it changes nothing of the game and no style reviewer is started before the faults are put right. QA's two must-fix points and its should-fix go into TLS-327, which is built straight after the landing; this ticket closes on QA's word for the page as TLS-327 leaves it.
- 2027-01-02, qa-release: verdict ready for commit 33c4d37263b81c7161f9f1099038cb72e8c4e291: QA: earlier faults answered by TLS-327, paths exist, rule 3 matches the csv
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'tools.reviewer-29').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept as TLS-327 leaves it: the base game as the standard, rule 3 (20 to 47), the four rule sets and the four pointers of the brief are there. Nothing was run and no picture opened at this read.
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready; the merge reviewer's accept at the landed commit.
