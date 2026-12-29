---
id: TLS-099
team: tools
title: fleet.sh play starts players only for a validated, authorized job
status: open
needs_owner: no
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
tokens: 0
---

## What
`.claude/settings.json` lets every session of the project run `agents/players/fleet.sh play` without a question, and the line starts paid players. Its values are not checked, and `batch.sh` passes some unquoted, so a value can add an option. The owner: this must not be an unrestricted way to start paid player sessions; only a validated, authorized job may run.

## Proposed change
`fleet.sh play` takes `JOB=ID` and nothing else that decides spending: the job is read from the queue's file of authorized jobs (a file only the orchestrator writes, with the owner's dated yes, the commit, the ROM's sha1 and every setting). Without a job, with an unknown job, with a job whose yes, commit or ROM does not match, or with a setting that differs from the job's, it starts nothing and ends with a failure. Every value is checked against a strict pattern before use. `.claude/settings.json` is not widened.

## Accepted when
- `fleet.sh play` without a job, with an unknown job, with a job that has no dated owner's yes, with another commit or ROM, or with a value outside its pattern (a space, a dash at the start, a quote) starts nothing and exits non-zero, with one line that says why.
- A valid authorized job reaches the launcher with exactly the job's settings (proven with a stand-in launcher; no player is started).
- `fleet.sh check` and the other words are unchanged.
- Tests in `tests/tools_check.py` fail without the change.

## Paths
`agents/players/fleet.sh`, `agents/players/batch.sh` (quoting only), `agents/orchestrator/job_auth.py`, `agents/orchestrator/tests/`, `tests/tools_check.py`, `agents/players/README.md`, `agents/teams/README.md`, `docs/WORKFLOWS.md`

## Log
