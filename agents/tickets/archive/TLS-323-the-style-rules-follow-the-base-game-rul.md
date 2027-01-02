---
id: TLS-323
team: tools
owner_team: engineering
title: The style rules follow the base game: rule 3 by its measures, and rules for Pokémon, tiles and maps, screens and animations
status: rejected
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Fix rule 3 to match the games pictures, also have the not covered portions be based stylistically off of what has already been implemented in the base game. We can make slightly adjustments to the overall theme later but to start we want all of the art to be the same style and thematically
size: normal
seen: 1
found_by: orchestrator
evidence: agents/results/builds/TLS-316.from-12433f12.json (the builder's note on rule 3 and the reviewer's open findings); agents/teams/art-measures.csv; the owner's words of Jan 2, 2027 in agents/work/ideas-1/ledger.md
depends_on: -
paths: agents/teams/art-style.md, agents/teams/sprites.md, agents/teams/maps.md, agents/teams/animation.md, agents/teams/ui.md, agents/work/ideas-1/style-rules/
assignee: coder-61
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What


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
2027-01-02: rejected. A clerical fault of the orchestrator, not a judgement of the idea: the yes was recorded before the section 'What' was written, and the tool then allows neither the text nor taking the yes back. The same change, with the same words of the owner, is the next ticket.


## Log
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/teams/art-style.md, agents/teams/sprites.md, agents/teams/maps.md, agents/teams/animation.md, agents/teams/ui.md, agents/work/ideas-1/style-rules/' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Fix rule 3 to match the games pictures, also have the not covered portions be based stylistically off of what has already been implemented in the base game. We can make slightly adjustments to the overall theme later but to start we want all of the art to be the same style and thematically"
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Fix rule 3 to match the games pictures, also have the not covered portions be based stylistically off of what has already been implemented in the base game. We can make slightly adjustments to the overall theme later but to start we want all of the art to be the same style and thematically"
- 2027-01-02, the orchestrator: assignee set to 'coder-61' (it was '-').
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Fix rule 3 to match the games pictures, also have the not covered portions be based stylistically off of what has already been implemented in the base game. We can make slightly adjustments to the overall theme later but to start we want all of the art to be the same style and thematically"
- 2027-01-02, the orchestrator: assignee set to 'coder-61' (it was 'coder-61').
- 2027-01-02, orchestrator: analyzed to rejected. A clerical fault of the orchestrator, not a judgement of the idea: the yes was recorded before the section 'What' was written, and the tool then allows neither the text nor taking the yes back. The same change, with the same words of the owner, is the next ticket.
