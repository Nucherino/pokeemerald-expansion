---
id: TLS-168
team: tools
owner_team: engineering
title: The cost count takes each message once, also when an agent was asked again
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the documentation group's verifier, and the orchestrator group's findings 6 and 7: 14 agents with two transcripts); the orchestrator's count of Dec 30, 07:10 UTC: 137 of the agents' messages are in two transcript files, 3,466,765 weighted tokens counted twice of 69,857,692
depends_on: -
paths: agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py
assignee: coder-39
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_agent_cost.py; python3 tests/docs_check.py
tokens: 0
---

## What
An agent that is asked again after its first report gets a second transcript file, and that file repeats the
messages of the first. `agent_cost.py` counts a message once inside one file, not across the files of one folder,
so every re-asked agent's first turns are counted twice. On Dec 30 the count was 3.47M too high of 69.86M (5%), and
the share grows with every fix round. The marks at which the owner is told (`--marks`) and each ticket's cost
(`--by-ticket`) come from this count.

## Expected outcome
A message is counted once for the whole folder, whatever number of transcript files hold it, and the total says
how many repeated messages were left out.

## Proposed change
- `agent_cost.py` keeps the ids of the messages it has counted for the whole run (all transcript files of the
  folder and the session's own file) and leaves a repeated one out; a repeated message goes to the agent whose
  file is read first, in a fixed order.
- The total's line says how many messages in how many files were left out as repeated.
- `docs/WORKFLOWS.md`: the sentence on the cost command says so.

## Accepted when
- A new test, failing without the change: a made-up folder with one agent's two transcripts that share three
  messages gives the sum of the distinct messages, with and without `--by-ticket` and `--marks`.
- A test shows that a message without an id is still counted (as today), and that two agents' different
  messages are both counted.
- The existing tests pass unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. a fault of a tool shown by a run of Dec 30 (its evidence line); tool fixes are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work; not started under the audit's present scope
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py' (it was 'agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py, docs/WORKFLOWS.md').
- 2026-12-30, orchestrator: docs/WORKFLOWS.md is taken out of the paths so that this ticket can be built beside TLS-169, which named it too: the builder gives the sentence for the commands document in its report and the orchestrator applies it at the merge, where the reviewer reads it.
- 2026-12-30, orchestrator: assignee set to 'coder-39' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
