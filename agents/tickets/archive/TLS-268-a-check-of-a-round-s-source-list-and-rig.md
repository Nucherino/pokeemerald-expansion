---
id: TLS-268
team: tools
owner_team: engineering
title: A check of a round's source list and rights list
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the picture of the rounds after the owner's answers of Dec 31, and follow-ups that reviewers and builders passed on
evidence: `agents/teams/research.md` (the columns of `sources.csv` and `rights.csv`; "No file of a piece enters the repository before its row says yes to all three"): the rule is held by nobody but the reader
depends_on: -
paths: agents/orchestrator/research_check.py, agents/orchestrator/tests/test_research_check.py, agents/teams/research.md
assignee: coder
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_research_check
tokens: 0
---

## What
A proposal round keeps a list of its sources and a list of rights for art from outside. Their columns and
their rule (no piece enters before its row says yes three times) are written in the research guide, and no
script checks either: a proposal can cite a source that has no row, and a row can lack its day or its link.

## Expected outcome
Before proposals are filed, one command says whether every source a proposal cites has a complete row and
whether any piece named for use lacks a yes.

## Proposed change
A script that reads a round's working folder: the two lists against the guide's columns and allowed words,
and every proposals file's citations against the source list. It only reads and ends with 1 on a fault.

## Accepted when
- On a made-up round: a missing column, a row without its day, a cited source without a row and a piece
  named for use whose row does not say yes three times are each named; a clean round ends with 0.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bh.md.
- 2026-12-31, orchestrator: Passed on from QA of TLS-257 at 7f5a8d94 (Dec 31): the research guide says 'checked' means read at the source on the day named, but the rights list has no column for a day and the workflow's form allows only yes or no, so the day a licence was read is not recorded. To be decided with this ticket.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2026-12-31, orchestrator: The owner's second answer on this rule (Dec 31, 12:28 UTC, point 63): Heavily recommended: list + script. Each piece gets a row: maker, source, licence, and whether we may change it and pass it on. A script checks the list before anything is proposed for the game. [The option the owner chose, as it was put to them on Dec 31; answered at 12:28 UTC.]
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built today on the owner's yes, in a worktree of its own
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 5bffbd48d125be210a40e60f1d94e8589d138b41: The last must-fix and should-fix are answered: joined addresses are all named, archive addresses stay whole, lettered and roman lists are read and a two-cell `uses` table row is refused. 19 tests pass. Only far-fetched forms and the merge's documents remain.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Three looks: the first (12:56 UTC) found that a `uses:` line in bold, a list or a quote was passed in silence, the second (13:00) that an address joined to a listed one by brackets was lost; both are put right and held by tests. The words for four documents were put in by the orchestrator at the merge.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 5bffbd48d125be210a40e60f1d94e8589d138b41: QA at 5bffbd48: a made-up round with right and wrong rows gives each fault by file, row and column; a clean one ends 0. The real ideas-1 folder passes read only (536 sources, 50 rights, no proposals yet). Guide and script agree.
- 2026-12-31, orchestrator: The line above: QA's own words. Closed on QA's word. Its notes stay as they are: a line with no colon after the word uses is not looked at, which the file's opening text says; the research form takes free words where the check wants yes or no, and the check names the row.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
