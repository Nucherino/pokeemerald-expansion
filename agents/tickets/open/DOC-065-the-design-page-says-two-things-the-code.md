---
id: DOC-065
team: docs
owner_team: documentation
title: The design page says two things the code does not do: two TMs against the rival's type for Ground, and the one that beat you for Maxie's and Archie's cave fights
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
Found by the builder of DOC-062 on Dec 31, 2026 and left as found: docs/DESIGN.md says the mentor gives two TMs against the rival's type, but for Ground app/src/monotype/mentor.c gives Rock Slide and Swords Dance; and it says the one that beat you applies to Maxie and Archie, but app/src/monotype/revenge.c leaves out their Terra Cave and Marine Cave fights. Whether the page or the code is wrong was not decided: if the code is wrong it is a bug ticket.

## Expected outcome


## Proposed change


## Accepted when
Each of the two sentences says what the code does, or a bug ticket is filed for the code where the page states the intent; python3 tests/docs_check.py is clean.

## Decided


## Log
- 2026-12-31, the orchestrator: section 'What' written.
- 2026-12-31, the orchestrator: section 'Accepted when' written.
