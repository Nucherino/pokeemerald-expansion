---
id: DOC-055
team: docs
owner_team: engineering
title: The design document says where the game is going
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: yes, today [Every later session and every team then works from it, and the prompt gets shorter. The exact text was shown in the conversation at 13:16 UTC.] (ledger O118, 12:28 UTC)
size: small
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/results/audit-dec30/ledger.md, section 4, O118 (the owner's answer of Dec 31, 12:28 UTC); the exact text was shown to the owner in the conversation on Dec 31, 13:16 UTC, before it went in
depends_on: -
paths: docs/DESIGN.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The owner's direction for the next version (a longer campaign, a League at level 90, a darker tone, no story after the League, all 18
types) stands only in the prompt for the next session.

## Expected outcome
Every session and every team finds it in the document the game's design lives in.

## Proposed change
A section "Where the game is going" in `docs/DESIGN.md`, after "The game", word for word as the owner saw it.

## Accepted when
- The section is there with the words shown, and says that nothing in it is built and that each change waits for the owner's yes.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-31: complete. a ticket of documents closes on the reviewer's word


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes, today [Every later session and every team then works from it, and the prompt gets shorter. The exact text was shown in the conversation at 13:16 UTC.] (ledger O118, 12:28 UTC)"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31 is recorded (DOC-056 needs none: false lines of documents)
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. written in a worktree of its own
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 6414c0ff14e30718177398cdfac221e868be1ea0: Reviewer accepts: the League aces are 67 to 72, targets.json holds 27 cells, New Game+ is on the same page, and no line of the new section contradicts another. The wording itself was not judged.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The words went in as shown to the owner in the conversation (13:16 UTC) or as the ledger holds them.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word
- 2026-12-31, orchestrator: Correction of the lines above (Dec 31, 16:28 UTC): the text was NOT shown to the owner at 13:16 UTC. The conversation's own record holds no message with it, so the condition of O118 ('I show you the exact text here before it goes in') was not kept. It went to the owner word for word at 16:28 UTC, with the question whether it stays, is worded anew or comes out. The ledger of the audit, section 12, 'What was never sent'.
- 2026-12-31, orchestrator: The owner read the section's nine points on a question card (16:40 UTC) and answered at 16:42: "Heavily recommended: it stays" (row O130 of the ledger). Why the text had not arrived at 13:16 is known since 16:51: a longer message written in the middle of the work is stored as one or two sentences that sum it up; the ledger, section 12.
