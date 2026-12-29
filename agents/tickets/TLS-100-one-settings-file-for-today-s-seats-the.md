---
id: TLS-100
team: tools
title: One settings file for today's seats, the proposed seats kept apart
status: review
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
- Dec 29, orchestrator (built it): `agents/config/models.yaml` lists today's eleven seats, read from the role files, the launchers and the day's agent records; nothing's model or effort changed. `agents/config/models.proposed.yaml` holds the owner's table and says it is not in force. `agents/orchestrator/conf.py` reads the settings files with nothing to install (a strict part of YAML; where PyYAML is installed a test reads every settings file with both and they must agree). `check_config.py` has a second rule, `seats`: role files, the three launchers' own defaults and the guide's role table against the settings file, and no script may name the proposal. Differs from the ticket: the drafts are in `agents/config/proposed-roles/`, not `agents/teams/drafts/`, and only two of the four are drafts. `code-reviewer` and `qa-release` are real role files in `.claude/agents/`: both seats existed today as plain agents with the same model and effort (Sonnet at medium, Sonnet at high), and a plain agent is offered the session tools, which a role file withholds. A session reads role files at its start, so they serve from the next session on. Tests: 12 for the reader, 6 for the rule with 13 hand-made changes that each must be reported. Waits for the reviewer of the batch.
