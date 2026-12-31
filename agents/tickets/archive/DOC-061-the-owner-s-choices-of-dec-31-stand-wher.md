---
id: DOC-061
team: docs
owner_team: engineering
title: The owner's choices of Dec 31 stand where the next session reads the direction
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The owner's seven answers of Dec 31, 2026, 16:42 and 16:44 UTC, in the pages that hold the game's direction
evidence: rows O130 to O136 of the ledger's section 4 (agents/results/audit-dec30/ledger.md)
depends_on: -
paths: docs/DESIGN.md, agents/work/ideas-1/campaign-facts.md, agents/work/ideas-1/direction.md, agents/work/ideas-1/ledger.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The owner answered on Dec 31 what the campaign's writers had to assume: the next version starts as a new game, and level 100 before the
League is for the team of six a player uses. The design document, the facts page and the page of the owner's own words still said that both
are open.

## Expected outcome
Whoever reads one of these pages finds the choice beside the wish it settles, with its date.

## Proposed change
One dated sentence each in `docs/DESIGN.md`, "Where the game is going" (under the point on level 100, and one point on the new game), in the
facts page's list of what nobody knows (two rows go, a sentence comes), and under the owner's words on goals A and B. The owner's own words
stay as they were written.

## Accepted when
- Each sentence says no more than the row of the ledger it rests on.
- No page of `docs/` or `agents/work/ideas-1/` still calls one of the two an open question.

## Decided
2026-12-31: complete. a ticket of documents closes on the reviewer's word


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-o.md.
- 2026-12-31, orchestrator: proposed to approved. a ticket of documents that records the owner's own choices; it changes no rule
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the owner's answers go into the pages
- 2026-12-31, orchestrator: implementing to testing. documents check passed: 146 documents, 0 missing
- 2026-12-31, orchestrator: testing to review. the reader of the prompt reads it with DOC-058
- 2026-12-31, code-reviewer: verdict fix for commit cd03affc0c558ca41f037fe89f5f7a91f175cd43: The dated choices match rows O132 and O133, but the facts page still puts the old-saves question to the owner, against the ticket's own acceptance line.
- 2026-12-31, code-reviewer: verdict accept for commit 671d7674d007725d2bcae3778bf2b963c88afa01: My accept holds for commit 671d7674: the round ledger's added sentence widens nothing on the owner's choices. (Before, at 049b6c92: The old-saves question is closed on the facts page with O132, and direction.md, the round's ledger and open.md say no more than rows O132 and O133.)
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word
