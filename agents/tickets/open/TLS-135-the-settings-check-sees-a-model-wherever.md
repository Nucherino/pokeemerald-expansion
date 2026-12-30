---
id: TLS-135
team: tools
owner_team: engineering
title: The settings check sees a model wherever one can be set
status: proposed
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe item 10 and findings cost-3 (partly), cost-2 (partly)
depends_on: TLS-115
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, .claude/agents/
assignee: -
reviewer: -
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
`check_config.py` compares three named launchers, the role files and the guide's table. A model or an effort in
`.claude/settings.json` or `settings.local.json` (also under `env`), or in a script it does not list that passes
`--model` to the `claude` program, gives 0 faults. And no role file says which tools its seat needs: each
withholds the same six, so "changes nothing" is a sentence for every seat that keeps the tools to edit, publish
and message.

## Expected outcome
The check fails for a model or effort set anywhere it does not know, and the seats that only read (the
inspector, the reviewers, QA, the analysts) are given a list of tools, proven by starting each once.

## Proposed change
The check reads the two settings files and every tracked script for a model or an effort given to the `claude`
program; the reading seats get a `tools` line after the seat probe of phase 7 has shown what each is offered.

## Accepted when
- The four probes of the audit each give a fault; the probe of the seats is run again after the `tools` lines.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
