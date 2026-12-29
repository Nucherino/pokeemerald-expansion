---
id: TLS-100
team: tools
title: One settings file for today's seats, the proposed seats kept apart
status: open
needs_owner: no
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
tokens: 0
---

## What
Models and efforts are written in role files, launchers and documents (the audit's K5). The owner: keep today's configuration until D4 is approved; store the proposed one separately.

## Proposed change
`agents/config/models.yaml` holds the seats as they are today, read from the role files and launchers. `agents/config/models.proposed.yaml` holds the owner's table of Dec 29 and is read by nothing that runs. The four proposed role files are kept as drafts outside `.claude/agents/`. `check_config.py` fails when a role file or a launcher's default disagrees with `models.yaml`, and when anything that runs reads the proposed file.

## Accepted when
- `check_config.py` passes on the repository and fails when one role file's model, a launcher's default, or the settings file is changed by hand (tests).
- No role file's model or effort changes in this ticket.
- The proposed file names every seat of the owner's table and says it is not in force.

## Paths
`agents/config/`, `agents/orchestrator/check_config.py`, `agents/orchestrator/tests/`, `agents/teams/drafts/`, `agents/teams/README.md`, `docs/WORKFLOWS.md`, `docs/README.md`

## Log
