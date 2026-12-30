---
id: DOC-037
team: docs
owner_team: documentation
title: Two sentences of the commands document say more than the scripts do
status: approved
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: QA of batch K (three QA agents at `38e95653`, Dec 30), its notes on TLS-205 and TLS-193; `docs/WORKFLOWS.md`, the bullet on `builds_on` ("Of the job's own settings `run_job.py` checks only the ROM") and the row of a file in `.claude/` (YAML's reader "can read each of those heads"); `agents/orchestrator/run_job.py`, `builds_on_fault()`; `agents/orchestrator/check_config.py`, `head_of()`
depends_on: -
paths: docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Two sentences of `docs/WORKFLOWS.md` read wider than the code. The bullet on a job that builds on earlier
files says that of the job's own settings `run_job.py` checks only the ROM: since TLS-203 and TLS-205 it also
refuses a top-up whose mode is not the controlled one or that names a settings file. The row of the settings
check says that YAML's reader can read each head of a role, command or skill file: a head without its closing
`---` line is never given to that reader.

## Expected outcome
Both sentences say what the scripts do, no more.

## Proposed change
Reword the two sentences from the code as it is on the day (read `builds_on_fault()` and the refusals around
it; read `head_of()` and where the YAML reader is called). No other sentence changes.

## Accepted when
- Each reworded sentence names the function that shows it, and a reviewer that did not write it finds it true.
- `tests/docs_check.py` and `reference.py --check` pass.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-30, orchestrator: One more sentence for this ticket, from the review of TLS-132's documents (Dec 30): docs/WORKFLOWS.md, 'Players', first bullet: 'starts the type's games' follows an example with `--starters 0`, which starts only that starter's three games, not all nine.
