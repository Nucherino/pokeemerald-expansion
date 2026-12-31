---
id: TLS-258
team: tools
owner_team: engineering
title: A workflow script for the steps of a proposal round
status: approved
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31: what the owner's next round needs from the tools (the owner's message of Dec 31, 03:06 UTC, with the prompt for the next session)
evidence: the audit of Dec 30 and 31 ran its agents through workflow scripts the orchestrator wrote in its scratch folder (copies: `agents/results/audit-dec30/tools/`); none of them runs the steps of a proposal round (audit in parts, research, a lead's proposals, reviews, QA), and the next session starts with a scratch folder that is empty
depends_on: TLS-257
paths: agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/orchestrator/README.md
assignee: -
reviewer: -
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
The teams' guide says how a proposal round runs, step by step. The orchestrator of the next session would have
to write the script that starts those agents from nothing, as the audit's orchestrator did for its own work,
and would make the same first mistakes: an agent given too much for its limit of turns, a report without a
fixed form, a reviewer that reads a summary where it should read the evidence.

## Expected outcome
One script in the repository runs any one step of a proposal round for the teams it is given: every agent with
its seat's role file, its model and effort handed in by the orchestrator from `agents/config/models.yaml`, a
fixed form for its report, and the rules of the teams' and the research guide in its brief. Its guide says what
each step takes and returns, and what the orchestrator does between two steps.

## Proposed change
- `agents/orchestrator/workflows/proposal-round.js`: one step a run (`audit`, `research`, `proposals`,
  `review`, `qa`), named in its arguments with the teams, the seats and the files; no model's name and no
  effort is written in the script; a run with `dry: true` starts every agent with a brief that asks only for a
  made-up report in the fixed form, to try the script's plumbing for a few thousand tokens.
- `agents/orchestrator/workflows/README.md`: the arguments, what comes back, what the orchestrator does between
  steps, what was tried and what was not.
- `agents/orchestrator/README.md`: one row.

## Accepted when
- A run with `dry: true` of each of the five steps ends with every agent's report in the fixed form (the
  orchestrator's record of the run, with its count of agents and tokens).
- A reviewer that did not write it finds each step of "A proposal round" of `agents/teams/README.md` in the
  script, and no step that starts a player, a simulation, a build or a session.
- `check_config.py`: five lines, each "0 faults"; `tests/docs_check.py`: 0 missing paths, 0 stale commands.
- The guide says plainly that no real round was run with the script.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-be.md.
- 2026-12-31, orchestrator: proposed to approved.
