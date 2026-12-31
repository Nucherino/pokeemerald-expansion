---
id: DOC-043
team: docs
owner_team: documentation
title: The guide of a proposal round says what the orchestrator does when a step did not finish
status: proposed
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups that reviewers passed on (the interviewer between two sessions, the team digest, a proposal round's guide, one sentence on the standing yes)
evidence: `agents/orchestrator/workflows/README.md`, the list of what each step returns (`done`, `not_known`, `not_reached`, `could_not_read`), against `agents/teams/README.md`, "A proposal round": neither says what the orchestrator does with a step that returns `done: false` or names something under `not_reached`; found when TLS-258 was reviewed on Dec 31
depends_on: -
paths: agents/orchestrator/workflows/README.md, agents/teams/README.md
assignee: -
reviewer: -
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


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bi.md.
