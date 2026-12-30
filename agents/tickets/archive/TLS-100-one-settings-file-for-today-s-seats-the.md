---
id: TLS-100
team: tools
owner_team: engineering
title: One settings file for today's seats, the proposed seats kept apart
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: 2026-12-29: Keep the current model configuration until I approve D4. Store the proposed configuration separately.
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: `agents/config/`, `agents/orchestrator/check_config.py`, `agents/orchestrator/tests/`, `agents/teams/drafts/`, `agents/teams/README.md`, `docs/WORKFLOWS.md`, `docs/README.md`
assignee: orchestrator
reviewer: code-reviewer
tests: agents/orchestrator/tests (test_conf, test_check_config); agents/orchestrator/check_config.py
tokens: 960821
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

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- Dec 29, orchestrator (built it): `agents/config/models.yaml` lists today's eleven seats, read from the role files, the launchers and the day's agent records; nothing's model or effort changed. `agents/config/models.proposed.yaml` holds the owner's table and says it is not in force. `agents/orchestrator/conf.py` reads the settings files with nothing to install (a strict part of YAML; where PyYAML is installed a test reads every settings file with both and they must agree). `check_config.py` has a second rule, `seats`: role files, the three launchers' own defaults and the guide's role table against the settings file, and no script may name the proposal. Differs from the ticket: the drafts are in `agents/config/proposed-roles/`, not `agents/teams/drafts/`, and only two of the four are drafts. `code-reviewer` and `qa-release` are real role files in `.claude/agents/`: both seats existed today as plain agents with the same model and effort (Sonnet at medium, Sonnet at high), and a plain agent is offered the session tools, which a role file withholds. A session reads role files at its start, so they serve from the next session on. Tests: 12 for the reader, 6 for the rule with 13 hand-made changes that each must be reported. Waits for the reviewer of the batch.
- Dec 29, orchestrator (built it): `agents/orchestrator/conf.py` reads a strict part of YAML with nothing installed; `agents/config/models.yaml` holds today's seats and `models.proposed.yaml` the owner's table, not in force; `check_config.py` has a second rule, `seats`; two role files for the reviewer and QA seats with the model and effort those seats already had. No seat's model or effort changed.
- Dec 29, reviewer (an agent that did not build it): accept with fixes. No existing seat changed. Must fix: the acceptance line on a settings file changed by hand was not met: the player's or the interviewer's seat set to another model gave 0 faults, as did the launcher and its entry changed together. Should fix, also 0 faults: a second `--model` in a launcher, a shell line that sets MODEL, `model:` twice in a role file, two seats for one role file, a second row in the guide; the scan for the proposal's name left out `agents/mcp/` and `.claude/*.json`; two sentences in `models.yaml` said more than is true; `conf.py` read eleven kinds of line differently from PyYAML without refusing, and raised three errors that are not its own.
- Dec 29, orchestrator: fixed: a seat is compared with its launcher's entry; each launcher's patterns are counted, so a second way of setting a model is a fault; shell lines that set MODEL or EFFORT, a field twice in a role file's header, two seats on one role file and a contradicting row are faults; the scan reads every file that is not a document. Each of the reviewer's changes is now a test (14 cases). `conf.py` refuses every plain value or key that is not a plain word, a whole number or a decimal; a test puts 100 awkward words in six positions each and requires that the reader refuses or agrees with PyYAML; its errors are its own. The two sentences are corrected. Not seen by a check that reads files, and said so: a model given on a command line or by a job, and a file name put together at run time.
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Keep the current model configuration until I approve D4. Store the proposed configuration separately."
- 2026-12-29, the orchestrator: priority set to 'high' (it was 'unknown').
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, the orchestrator: tests set to 'agents/orchestrator/tests (test_conf, test_check_config); agents/orchestrator/check_config.py' (it was 'unknown').
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, the orchestrator: Second review, fixes: check_config knows more ways a launcher could set a model or an effort itself (${MODEL:=x}, a quoted MODEL=x, read MODEL, declare, ANTHROPIC_MODEL, CLAUDE_CODE_EFFORT_LEVEL=, -m, args.model =, set_defaults, --model=), a guide row for a seat that is not one, and the proposal's name in the Makefiles, .github, root scripts and agents/config. conf.py refuses the characters YAML readers disagree on (no-break space, line marks, carriage return, other controls).
- 2026-12-29, orchestrator: Second review: accept, with two gaps, now closed: an effort put into the environment in another way in playthrough.py, and a second line about a seat in the guide that is worded another way, are faults.
- 2026-12-30, orchestrator: Third look: accept; the two gaps give one fault each.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
