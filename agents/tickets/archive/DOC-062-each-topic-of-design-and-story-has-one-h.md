---
id: DOC-062
team: docs
owner_team: documentation
title: Each topic of design and story has one home before the campaign is rewritten
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: normal
seen: 1
found_by: The engineering lead (bugs, docs), round ideas-1
evidence: agents/results/ideas-1/audit/docs-for-the-design-phase.md, 'Said in two places' and finding 10; agents/results/ideas-1/campaign-brief.md, 'What must be rewritten at the least'; docs/STORY.md, line 104; agents/results/ideas-1/review-engineering.md; agents/results/ideas-1/qa-balance-and-engineering.md
depends_on: -
paths: docs/DESIGN.md, docs/STORY.md, docs/README.md
assignee: doc-keeper-2
reviewer: merge.reviewer
tests: python3 tests/docs_check.py; a search for each of the twelve topics finds its numbers on one of the two pages only
tokens: 0
---

## What
About twelve topics are told in both docs/DESIGN.md and docs/STORY.md: the lost Gym fight, the advice before a Gym, no money lost, the one that beat you, the rival's heal, the exchange aides and the gift, the trials, the Totem Den, the quest log, the mentor's scenes, the early wild kinds, and the levels after Badge 8 and in the League. The auditor read both pages once and its checker confirmed the double telling. The one point where the audit found them apart (the guardian's lowest level in the trials) reads the same on both pages today: docs/STORY.md, line 104, names 25, 36 and 46. The project's rule is that a fact lives in one document. Every direction rewrites scenes: at the least 13 under A, 19 under B and 72 under C (campaign-brief.md), with new chapters on top. Those are counts of scenes, not of these twelve topics; that the topics are among what gets rewritten is my judgement, and nobody counted it. Each such change would be written twice, by writers who work side by side. Seven untrue lines of these pages were put right on Dec 31 (DOC-056); that double telling makes more of them is my reading, not a count.

## Expected outcome
A writer of a chapter changes a rule or a number in one place, and the other page points there.

## Proposed change
docs/README.md says which page owns what: DESIGN.md the rules and the numbers, STORY.md the order of the scenes and who says what. In each of the twelve topics the page that does not own it keeps one sentence and a link. Best done after the owner has picked the direction and before the first chapter's documents. Cost: one doc-keeper and a reviewer. Risk: a reader of STORY.md alone no longer sees a number; the link is the answer. The other way, to leave both and compare them after each change, costs a reviewer's time with every chapter. Not side by side with: the proposal on the base (docs/README.md).

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** The review accepted it. The twelve topics match the audit, STORY.md line 104 reads 25, 36 and 46, the scene counts 13, 19 and 72 match the brief, docs_check.py is clean (174 documents). Documents only, needs_owner no, testable. It shares docs/README.md with the base proposal; best after the direction is picked.

## Accepted when
- For each of the twelve topics a search finds its numbers and its rule on one of the two pages only. Today the search finds them on both, so the test fails without the change.
- `python3 tests/docs_check.py`: no missing path, no stale command.

## Decided
2027-01-01: complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-engineering.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'python3 tests/docs_check.py; a search for each of the twelve topics finds its numbers on one of the two pages only' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, the orchestrator: assignee set to 'doc-keeper-2' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, doc-keeper-2: built on t/DOC-062 as c0fa8145 (on top of DOC-064's line). DESIGN.md owns the rules and numbers of all twelve topics; STORY.md keeps the order, the spoken lines and a link. The pages did not contradict each other. Lines added and removed: DESIGN 46/28, STORY 44/70, README 2/2. The search found 49 patterns on both pages before, 5 after (pointers, spoken lines, mentions). docs_check and tools_check clean. Left as found, untrue against the code on DESIGN.md: 'two TMs against the rival's type' (Ground gets Rock Slide and Swords Dance), and 'the one that beat you' for Maxie and Archie (revenge.c leaves out their Terra and Marine Cave fights).
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer-2' (it was '-').
- 2026-12-31, code-reviewer-2: verdict fix for commit c0fa81457d3b263b368c411aa92bf4634a5c3dc1: fix. Must-fix, three facts gone from both pages: the Totem is of the player's type (DESIGN.md lines 158 to 160, old STORY step 13); the trials' guardians are of the player's type (DESIGN.md line 123, old step 14); each guardian waits in a place that fits it. Should-fix: DESIGN.md line 138 reads as if Next Step showed the League's two counts the whole game (mentor.c does it only with eight Badges); STORY.md step 14 no longer says what a trial is but names its stone; still told twice: Legends and the two counts, Field Moves, the Sky Pillar needing all trials; DESIGN.md line 95 links every mentor scene to Before Badge 1. Held: docs_check clean, anchors match, the 36 steps keep their numbers, the checked levels match the code.
- 2026-12-31, orchestrator: testing to implementing. the reviewer's three must-fix points
- 2026-12-31, doc-keeper-2: second commit 4e543e9d on t/DOC-062: the three lost facts are back on DESIGN.md (the Totem's type, the guardians' type and their fitting place); the eight Badges are named with the two counts; STORY step 14 says again what a trial is; Legends and the counts, Field Moves have their home on DESIGN.md, the Sky Pillar's gate on STORY.md; each mentor scene links to its own section. The whole diff read again: 'while it waits' and 'ace' for Maxie and Archie restored. docs_check and tools_check clean.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, code-reviewer-2: verdict accept for commit 4e543e9dbf99e182e3d90eb91e29e4678ae9a5d0: accept for 4e543e9d, no must-fix and no should-fix. The three facts are back and match the code (trials.c); the should-fix points are answered; a second pass over the removed STORY text found no fact gone from both pages; docs_check clean, anchors match, the 36 steps keep their numbers.
- 2026-12-31, orchestrator: testing to review. the reviewer accepted 4e543e9d
- 2027-01-01, qa-release: verdict ready for commit 5d3430c91a0303080e16f25e7802a43552a73856: ready, in a checkout of its own at the batch's commit 5d3430c9 (on dev d09b3cd7): build ok; make check 5835 passed, 0 failed, 18 known failing, 18 assumptions failed, 393 to do; docs_check and tools_check clean; smoke 55 of 55; the lab's scene of the story check for Fire and Water 2 of 2. Not run: the whole story check, which is the landing's. The report of the batch's QA holds each ticket's own points.
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer' (it was 'code-reviewer-2').
- 2027-01-01, merge.reviewer: verdict accept for commit 5d3430c91a0303080e16f25e7802a43552a73856: Review of the merged state QA checked (5d3430c91a): the change its first reviewer accepted is there whole and unaltered; every other hunk on the ticket's paths is another ticket's: docs/STORY.md, the first commit of TXT-038. No merge between the accepted commit and this one has a combined hunk. Read only; no test was run for this word.
- 2027-01-01, the orchestrator: review to complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.
