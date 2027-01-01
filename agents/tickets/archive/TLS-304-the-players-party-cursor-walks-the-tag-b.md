---
id: TLS-304
team: tools
owner_team: engineering
title: The players' party cursor walks the tag battle's new card screen
status: complete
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
reviewer: tools.reviewer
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
2027-01-01: complete. On dev with the tenth landing (Jan 1, 2027): accepted by its reviewer, found ready by QA, every check of the push gate passed at 07fefe21.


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
- 2027-01-01, coder-9: built, commit 753649e2 on t/TLS-304: in the tag layout party_cursor presses LEFT on a partner's card (places 1, 4, 5), then walks DOWN as before; with one or two Pokemon of your own, where LEFT stays put on a row without a card, it presses UP first. The comment, the docstring and the README's line are put right. The test is in tests/tools_check.py (TagScreen, a stand-in for the game, and PartyCursor), for 3, 2 and 1 Pokemon.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer' (it was '-').
- 2027-01-01, tools.reviewer: verdict accept for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: accept, for 753649e2. tools_check PartyCursor passes with the change and fails on the landing branch's menus.py (24 failures, for example: yours=3, start=1, target=0, the cursor stopped at 5); tools_check 257 OK (4 skipped); docs_check clean. No emulator was started by the reviewer.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: QA of the batch at its tip: on the real ROM the new cursor code reached its card in 24 of 24 walks where the old failed 10; the tools_check case fails on the old code; check_play passes. Report: agents/work/ideas-1/reviews/qa-batch11.md
- 2027-01-01, the orchestrator: review to complete. On dev with the tenth landing (Jan 1, 2027): accepted by its reviewer, found ready by QA, every check of the push gate passed at 07fefe21.
