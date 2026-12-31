---
id: TLS-280
team: tools
owner_team: engineering
title: Two role files forbid the one ticket command that their checks need
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 31: what the tracing of the audits' findings left over
evidence: agents/results/audit-dec30/audit/groups.json, G-QA, missed by the auditor (found by its verifier); the tracing of Dec 31. `.claude/agents/qa-release.md`, step 1, and `.claude/agents/code-reviewer.md`, step 2, say "run no `agents/tickets/ticket.py`"; the check `tickets`, which every change asks for (`agents/config/test-routing.yaml`, `always`), is `python3 agents/tickets/ticket.py check`, which only reads. In the audit some QA agents left that check out and said so, others ran it
depends_on: -
paths: .claude/agents/qa-release.md, .claude/agents/code-reviewer.md
assignee: -
reviewer: -
tests: python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
A QA agent is told to run the checks a change needs and is told not to run the script that one of them is. It
either leaves the check out or breaks a line of its role file.

## Expected outcome
The two role files say which ticket command an agent may run: `check`, which writes nothing.

## Proposed change
In both files "run no `agents/tickets/ticket.py`" becomes "run nothing of `agents/tickets/ticket.py` but `check`,
which only reads". Nothing else in them changes. The owner's yes comes first: the role files are the owner's.

## Accepted when
- The settings check passes with the two files.
- A reviewer reads the two sentences beside the script's `check` and finds no write in it.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-br.md.
