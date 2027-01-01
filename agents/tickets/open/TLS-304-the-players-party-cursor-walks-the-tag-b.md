---
id: TLS-304
team: tools
owner_team: engineering
title: The players' party cursor walks the tag battle's new card screen
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: ui.reviewer
evidence: agents/mcp/play/menus.py, party_cursor; the Log of UI-033, the reviewer's line
depends_on: -
paths: agents/mcp/play/menus.py, agents/mcp/README.md, tests/play/check_play.py, tests/tools_check.py
assignee: coder-9
reviewer: -
tests: python3 tests/tools_check.py; uv run tests/play/check_play.py
tokens: 0
---

## What
UI-033 gives the tag battle's party screen the six cards in two columns. agents/mcp/play/menus.py (party_cursor, and the comment at TAG_ROWS) and agents/mcp/README.md (the line on menus.py) still say that a tag battle's screen is one line walked with DOWN. From where the screen opens DOWN still reaches your three (0, 2, 3, CANCEL in the reviewer's walk). From a partner's card DOWN goes 1, 4, 5, CANCEL and never reaches yours, so party_cursor returns False and party_pick presses A all the same. Found at the review of UI-033.

## Expected outcome


## Proposed change
In the tag layout party_cursor presses LEFT when the cursor stands on a partner's card, then walks DOWN as today; the comment and the README's line say what the screen is now. No rule of the players changes.

## Accepted when
The test that fails without the change: a case in the tools' own check (tests/play/check_play.py or tests/tools_check.py, whichever holds party_cursor's cases) in which the cursor starts on a partner's card of the tag layout and party_cursor reaches each of the player's three cards. check_play.py passes on the ROM built from the landing branch. The README's line and the comment match the screen.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'agents/mcp/play/menus.py, agents/mcp/README.md, tests/play/check_play.py, tests/tools_check.py' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'python3 tests/tools_check.py; uv run tests/play/check_play.py' (it was '-').
- 2027-01-01, the orchestrator: evidence set to 'agents/mcp/play/menus.py, party_cursor; the Log of UI-033, the reviewer's line' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: proposed to approved. a follow-up found at the review of UI-033; it changes no rule, so the orchestrator approves it
- 2027-01-01, the orchestrator: assignee set to 'coder-9' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
