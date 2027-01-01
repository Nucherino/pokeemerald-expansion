---
id: DOC-065
team: docs
owner_team: documentation
title: The design page says two things the code does not do: two TMs against the rival's type for Ground, and the one that beat you for Maxie's and Archie's cave fights
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: docs/DESIGN.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Found by the builder of DOC-062 on Dec 31, 2026 and left as found: docs/DESIGN.md says the mentor gives two TMs against the rival's type, but for Ground app/src/monotype/mentor.c gives Rock Slide and Swords Dance; and it says the one that beat you applies to Maxie and Archie, but app/src/monotype/revenge.c leaves out their Terra Cave and Marine Cave fights. Whether the page or the code is wrong was not decided: if the code is wrong it is a bug ticket.

## Expected outcome
The design page says what Ground's mentor gives and which of Maxie's and Archie's fights remember the one that beat the player.

## Proposed change
Both confirmed; the page is changed, not the code.

1. docs/DESIGN.md, lines 94 to 96 (Systems, Mentor). The code: app/src/monotype/mentor.c, lines 45 to 46 and 65 to 66, gives Ground Rock Slide and Swords Dance, and tests/unit/monotype/mentor.c leaves Ground out on purpose. Replace the words from "a strong same-type TM" to "lost the most before Badge 3)." with:
"a strong same-type TM (75 power or more; Dragon and Fairy get this one second, Dragon Claw or Dazzling Gleam, and the item third, because they lost the most before Badge 3), then two TMs against the rival's type (Ground gets Rock Slide and Swords Dance instead)."

2. docs/DESIGN.md, line 312 ("The one that beat you"). The code: sOthers in app/src/monotype/revenge.c, lines 28 to 39, has Maxie at the Magma Hideout, Mt. Chimney and Mossdeep and Archie in the Seafloor Cavern; TRAINER_MAXIE_TERRA_CAVE and TRAINER_ARCHIE_MARINE_CAVE are not in it. Replace "Maxie, Archie, the Elite Four or Wallace remembers" with:
"Maxie, Archie (not their Terra Cave and Marine Cave fights), the Elite Four or Wallace remembers"

Rewrap the paragraphs. Whether the two cave fights should get it is a change to the game and not part of this ticket.

## Accepted when
Each of the two sentences says what the code does. This fails without the fix and passes with it:
python3 -c "t=' '.join(open('docs/DESIGN.md').read().split()); assert 'Ground gets Rock Slide and Swords Dance instead' in t and 'not their Terra Cave and Marine Cave fights' in t"
python3 tests/docs_check.py is clean.

## Decided


## Log
- 2026-12-31, the orchestrator: section 'What' written.
- 2026-12-31, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'docs/DESIGN.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'python3 tests/docs_check.py' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: proposed to approved.
