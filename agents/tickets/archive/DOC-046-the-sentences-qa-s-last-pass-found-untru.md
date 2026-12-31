---
id: DOC-046
team: docs
owner_team: documentation
title: The sentences QA's last pass found untrue or unclear in the two guides and the teams' pages
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: what QA's last pass left (sentences in the guides, a proposal round's review form, the rounds picture)
evidence: QA of the audit's last batch at 7f5a8d94 on Dec 31 (seven QA agents and two reviewers; their findings are in the Logs of TLS-257, TLS-258, DOC-018, DOC-024, DOC-037 and DOC-040, and in full in the orchestrator's brief for this ticket)
depends_on: -
paths: docs/ops/reference/frozen-surfaces.md, docs/ops/how-to/15-verify-a-frozen-surface.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/approvals.md, docs/ops/diagrams/3-who-may-start-what.md, docs/ops/reference/lock-states.md, docs/ops/how-to/04-assign-a-builder.md, docs/WORKFLOWS.md, docs/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/learn/explanation/2-how-a-change-earns-trust.md, agents/work/README.md, agents/teams/README.md, agents/orchestrator/WORKER.md, agents/orchestrator/workflows/README.md, docs/ops/README.md, docs/learn/diagrams/1-the-parts.md, docs/learn/diagrams/4-locks-and-failures.md, agents/tickets/README.md, docs/ops/how-to/08-stage-a-zero-cost-change.md, docs/ops/how-to/02-create-a-ticket.md
assignee: doc-keeper-230
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
QA found every ticket of the last batch but one ready, and listed sentences that should be put right. The
ones that matter most for the next session: the page of frozen surfaces and the end of guide 15 present the
audit's freeze of the game as a standing rule, and guide 14 says that an item on the brief's list needs the
owner's approval even for a fix, so a reader would ask the owner before an ordinary bug fix in the game; the
commands document says that freeze was the audit's. The others: the page of approvals shows a look command
that misses a paid round whose entry starts with another key (guide 14 has the right pattern); the
settings-check row names no function for one of its sentences; the picture of who may start what says every
simulator job needs "its own dated yes" beside the standing yes; the HELD row leaves out one reason; guide 4
states a product's behaviour without a date; guide 14 has a line above the queue's output that does not fit
it; three glossary lines still say a round is one team's; two pages say every file under the results folder
may not change; the pool brief says something is not written that its step 5 holds; the workflows' guide says
the merged script was not tried by the tool, and it was.

## Expected outcome
Every one of these sentences says what the scripts and the owner's records say today. No rule is loosened.

## Proposed change
Each place is corrected in its own document, with the smallest change that makes it true. Nothing else in
these documents changes; no script changes.

## Accepted when
- Each place QA named is corrected or, where the writer finds QA's reading wrong, left with the reason in
  the writer's report.
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands; `python3
  agents/orchestrator/reference.py --check` finds 0 pages that differ; `python3
  agents/orchestrator/check_config.py` counts 0 faults.
- The two sets of guides still do not link into each other.

## Decided
2026-12-31: complete. QA's ready at 645e9a4e (Dec 31) after the reviewer's accept at 1ec95ec6; no must-fix; three should-fix points filed as DOC-048.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bj.md.
- 2026-12-31, orchestrator: proposed to approved. Documents only, no rule changes (the owner, O27): approved by the orchestrator; built now by one writer, read by a reviewer and QA with the audit's last documents.
- 2026-12-31, orchestrator: assignee set to 'doc-keeper-230' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, code-reviewer: verdict fix for commit 507b5b84b5524fffdcb42eaca92b53c317e572a8: Review of DOC-046 at 507b5b84: fix; diagram 3 says every players' job's yes is in its queue entry (the play line reads authorized_jobs.json); docs/README.md gives each owner team a lead (documentation and qa have none). 15 points addressed, 4 checks pass.
- 2026-12-31, orchestrator: paths set to 'docs/ops/reference/frozen-surfaces.md, docs/ops/how-to/15-verify-a-frozen-surface.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/approvals.md, docs/ops/diagrams/3-who-may-start-what.md, docs/ops/reference/lock-states.md, docs/ops/how-to/04-assign-a-builder.md, docs/WORKFLOWS.md, docs/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/learn/explanation/2-how-a-change-earns-trust.md, agents/work/README.md, agents/teams/README.md, agents/orchestrator/WORKER.md, agents/orchestrator/workflows/README.md, docs/ops/README.md, docs/learn/diagrams/1-the-parts.md, docs/learn/diagrams/4-locks-and-failures.md, agents/tickets/README.md, docs/ops/how-to/08-stage-a-zero-cost-change.md, docs/ops/how-to/02-create-a-ticket.md' (it was 'docs/ops/reference/frozen-surfaces.md, docs/ops/how-to/15-verify-a-frozen-surface.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/approvals.md, docs/ops/diagrams/3-who-may-start-what.md, docs/ops/reference/lock-states.md, docs/ops/how-to/04-assign-a-builder.md, docs/WORKFLOWS.md, docs/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/learn/explanation/2-how-a-change-earns-trust.md, agents/work/README.md, agents/teams/README.md, agents/orchestrator/WORKER.md, agents/orchestrator/workflows/README.md').
- 2026-12-31, orchestrator: The line above is the reviewer's own (a code-reviewer that wrote none of it). Its two must-fix points, its two should-fix points and its notes are put right in 1ec95ec61638ae2596d07dd3884356731bea94c9 by the orchestrator (not the writer, not the reviewer): a players' job's yes is in the authorized jobs file; a lead for each owner team that has one; who says yes for a stored file; guide 15's row in the index; two more glossary lines on a round; the gate's guard on app/Makefile. With them, found by this reviewer and by DOC-036's: six lists that repeat who decides now name new maps, as CLAUDE.md does since Dec 31; the commands document says what the fleet check typed by hand starts. Six files were added to the ticket's paths for it. A second look and QA follow.
- 2026-12-31, code-reviewer: verdict accept for commit 1ec95ec61638ae2596d07dd3884356731bea94c9: Second look at DOC-046 at 1ec95ec6: accept; the pass's points are put right and the checks pass. Left: diagram 3 omits a queued players job's own queue yes; the approvals row names only stored files; docs/ARCHITECTURE.md:58, outside the paths, still lacks new maps.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. the reviewer's second look accepts the corrections at 1ec95ec6 (Dec 31)
- 2026-12-31, qa-release: verdict ready for commit 645e9a4e00a38ddf987b563afdf37fc8027b5f7b: QA of DOC-046 at 645e9a4e: ready; 15 points and reviewer findings addressed, checks as claimed, no rule found looser. Should-fix: approvals.md:31 says nothing of the owner for hashed files; diagram 3:69 gives a queued players job's yes only one of its two places.
- 2026-12-31, orchestrator: The two lines above are the reviewer's and QA's own words (Dec 31). No must-fix. Their three should-fix points (the approvals row says nothing of the owner for the simulator's hashed files; diagram 3 gives a queued players' job's yes one of its two places; the picture in docs/ARCHITECTURE.md, outside this ticket's paths, leaves out new maps) go to a ticket of their own, DOC-048, so that this ticket's files stay as the reviewer and QA read them. QA's note on guide 08 (its first condition still reads as the audit's freeze) errs on the strict side and is not acted on.
- 2026-12-31, orchestrator: review to complete. QA's ready at 645e9a4e (Dec 31) after the reviewer's accept at 1ec95ec6; no must-fix; three should-fix points filed as DOC-048.
