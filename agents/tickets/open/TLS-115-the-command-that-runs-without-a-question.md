---
id: TLS-115
team: tools
owner_team: engineering
title: The command that runs without a question is the queue's (decision D6)
status: implementing
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best for us: one queue command. Replace it with the single command 'python3 agents/orchestrator/run_job.py ...', which starts only a job that the queue on dev holds, approved, on its own commit and ROM. Check VMs need it to run unattended.
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/implementation-status.md, section 5, items 1 and 2; agents/results/audit-dec30/ledger.md, section 4, O4
depends_on: TLS-108, TLS-109, TLS-121
paths: .claude/settings.json, agents/players/fleet.sh, agents/players/README.md, agents/players/fleet_machine.md, agents/orchestrator/job_auth.py, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md
assignee: coder-29
reviewer: -
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
`.claude/settings.json` lets `agents/players/fleet.sh play ...` run without a question in every session of the
project. The rule allows whatever `fleet.sh` a checkout holds, so a changed copy of that script would run unasked
too. The owner decided on Dec 30 to replace it with one command of the queue.

## Expected outcome
The only command a session runs without a question is `python3 agents/orchestrator/run_job.py ID --slot N`, which
starts only a job that the queue on `dev` holds, approved, on its own commit and ROM. `fleet.sh play` asks again
when a session types it; a players job reaches it only as the command of a queued job.

## Proposed change
- `.claude/settings.json`: the two `fleet.sh play` rules go; one rule allows the `--slot` form of `run_job.py` and
  nothing else (not `--here`, which reads the checkout's own queue). The exact form of the rule is checked against
  the product's documentation, and the report says how.
- `agents/orchestrator/check_config.py`: the settings allow exactly that one command; anything else is a fault.
- Comments and documents that say the play line runs unasked (`fleet.sh`, `job_auth.py`'s first lines,
  `agents/players/README.md`, `agents/players/fleet_machine.md`, `agents/teams/README.md`) say what is true now.
- The rules that decide whether a play job may start (`job_auth.py`'s code, `authorized_jobs.json`) do NOT change:
  comments and first lines only.

## Accepted when
- `check_config.py` ends with 0 faults and has tests for: the old rule back in, a second rule, a rule that would
  also allow `--here`.
- Every test of `agents/orchestrator/tests` and `tests/tools_check.py` passes; `tests/docs_check.py` passes.
- `git diff` of `agents/orchestrator/job_auth.py` and `agents/players/fleet.sh` shows comments and first lines only.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-108, TLS-109' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: one queue command. Replace it with the single command 'python3 agents/orchestrator/run_job.py ...', which starts only a job that the queue on dev holds, approved, on its own commit and ROM. Check VMs need it to run unattended."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-108, TLS-109, TLS-121' (it was 'TLS-108, TLS-109').
- 2026-12-30, the orchestrator: sequenced by the orchestrator: built after TLS-121, because the one command the settings will allow (run_job.py ID --slot N) must first read the approval, the pool's settings and the kinds from dev (QA of TLS-108 showed that today it reads them from the job's own checkout)
- 2026-12-30, the orchestrator: assignee set to 'coder-29' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
