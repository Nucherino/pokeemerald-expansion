---
id: DOC-064
team: docs
owner_team: documentation
title: The design page says "a few types" meet a League member above the next; it is 15 of 18
status: review
resume: -
priority: low
needs_owner: no
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: small
seen: 1
found_by: The orchestrator, round ideas-1: follow-ups found by the reviewers of Dec 31
evidence: docs/DESIGN.md, line 236; agents/tickets/open/BUG-020-the-league-s-rising-order-does-not-hold-f.md, the reviewer's notes in its Log; app/src/monotype/data/bosses.h, the League's shifts
depends_on: -
paths: docs/DESIGN.md, agents/sim/gym_round.py, app/src/monotype/monotype.c
assignee: doc-keeper
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 tests/tools_check.py; make -j4 with the ROM's sha1 the same before and after
tokens: 0
---

## What
Three sentences are out of date, found by BUG-020's reviewer. docs/DESIGN.md says a few types meet one or two League members that stand above the next one; counted from the shifts it is 15 of the 18 types. The head of agents/sim/gym_round.py says a boss has up to three pairs. A comment at app/src/monotype/monotype.c near line 310 says "not the aces" where "not always the aces" is exact.

## Expected outcome
The three sentences say what the tables hold.

## Proposed change


## Accepted when
Each sentence is checked against the table it describes; the ROM is the same before and after (a comment and two documents).

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-follow-ups.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, the orchestrator: assignee set to 'doc-keeper' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, doc-keeper: built on t/DOC-064 as 36edba25: three lines, one a file. DESIGN.md says 15 of the 18 types (counted from sLeagueLevelShifts and the aces 67, 68, 71, 70, 72: Normal, Bug and Fairy have none); gym_round.py says up to four pairs (pairTypes[4], Juan uses four); monotype.c says not always the aces. ROM sha1 92c70bdd before and after. docs_check and tools_check clean. Outside the ticket: DESIGN line 236 still says the shifts were put in order so that no Elite Four member stood above the next one.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, code-reviewer: verdict accept for commit 36edba2592c899a339996e0159739ba18b23a457: accept, no must-fix and no should-fix. Own counts: 15 of 18 types have one or two League members above the next (none: Normal, Bug, Fairy; two: Rock, Water, Ice); pairTypes[4] and Juan uses four; sNextAces differs from the aces at four places. The diff is those three lines only. Did not rebuild.
- 2026-12-31, orchestrator: implementing to approved. back for a moment to name its tests; the builder's work stands
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'python3 tests/docs_check.py; python3 tests/tools_check.py; make -j4 with the ROM's sha1 the same before and after' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. the reviewer accepted 36edba25; it waits for QA with its batch
- 2027-01-01, qa-release: verdict ready for commit 5d3430c91a0303080e16f25e7802a43552a73856: ready, in a checkout of its own at the batch's commit 5d3430c9 (on dev d09b3cd7): build ok; make check 5835 passed, 0 failed, 18 known failing, 18 assumptions failed, 393 to do; docs_check and tools_check clean; smoke 55 of 55; the lab's scene of the story check for Fire and Water 2 of 2. Not run: the whole story check, which is the landing's. The report of the batch's QA holds each ticket's own points.
