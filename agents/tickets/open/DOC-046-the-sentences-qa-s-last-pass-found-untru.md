---
id: DOC-046
team: docs
owner_team: documentation
title: The sentences QA's last pass found untrue or unclear in the two guides and the teams' pages
status: testing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: what QA's last pass left (sentences in the guides, a proposal round's review form, the rounds picture)
evidence: QA of the audit's last batch at 7f5a8d94 on Dec 31 (seven QA agents and two reviewers; their findings are in the Logs of TLS-257, TLS-258, DOC-018, DOC-024, DOC-037 and DOC-040, and in full in the orchestrator's brief for this ticket)
depends_on: -
paths: docs/ops/reference/frozen-surfaces.md, docs/ops/how-to/15-verify-a-frozen-surface.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/approvals.md, docs/ops/diagrams/3-who-may-start-what.md, docs/ops/reference/lock-states.md, docs/ops/how-to/04-assign-a-builder.md, docs/WORKFLOWS.md, docs/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/learn/explanation/2-how-a-change-earns-trust.md, agents/work/README.md, agents/teams/README.md, agents/orchestrator/WORKER.md, agents/orchestrator/workflows/README.md
assignee: doc-keeper-230
reviewer: -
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


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bj.md.
- 2026-12-31, orchestrator: proposed to approved. Documents only, no rule changes (the owner, O27): approved by the orchestrator; built now by one writer, read by a reviewer and QA with the audit's last documents.
- 2026-12-31, orchestrator: assignee set to 'doc-keeper-230' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, orchestrator: implementing to testing.
