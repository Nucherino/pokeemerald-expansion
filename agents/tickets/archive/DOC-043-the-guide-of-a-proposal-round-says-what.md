---
id: DOC-043
team: docs
owner_team: documentation
title: The guide of a proposal round says what the orchestrator does when a step did not finish
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups that reviewers passed on (the interviewer between two sessions, the team digest, a proposal round's guide, one sentence on the standing yes)
evidence: `agents/orchestrator/workflows/README.md`, the list of what each step returns (`done`, `not_known`, `not_reached`, `could_not_read`), against `agents/teams/README.md`, "A proposal round": neither says what the orchestrator does with a step that returns `done: false` or names something under `not_reached`; found when TLS-258 was reviewed on Dec 31
depends_on: -
paths: agents/orchestrator/workflows/README.md, agents/teams/README.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Each step of a proposal round reports whether it finished and what it did not reach. The guide lists those
fields and stops there. An orchestrator that starts its first round has no rule for a step that did not
finish: run it again, run only the part not reached, or go on and say so.

## Expected outcome
The guide says, for each of the three steps (audit, research, proposals), what the orchestrator does with
`done: false`, with a list under `not_reached` or `not_known`, and with a source under `could_not_read`,
and where it is recorded.

## Proposed change
One short table in `agents/orchestrator/workflows/README.md`, and one sentence in "A proposal round" of the
teams' guide that points to it. The rule follows what the repository already asks elsewhere: a part not
reached is named in the round's report and never counted as covered; a second run of a step is the
orchestrator's choice and its cost goes into the round's row.

## Accepted when
- The table names every field of the three steps that can say "not finished" (`grep -n "not_reached\|not_known\|could_not_read\|done" agents/orchestrator/workflows/proposal-round.js` lists them).
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-31: complete. a ticket of documents closes on the reviewer's word


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bi.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. written in a worktree of its own with DOC-055 and DOC-057
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 6414c0ff14e30718177398cdfac221e868be1ea0: Reviewer accepts after the second reading: the table names every field that can say 'not finished', the could_not_read row now agrees with research.md, and the run figures hold. The round's ledger.md is still to be written before landing.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. First look: fix; second look: accept, after its corrections went in.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word
