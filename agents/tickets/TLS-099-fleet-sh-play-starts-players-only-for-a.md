---
id: TLS-099
team: tools
title: fleet.sh play starts players only for a validated, authorized job
status: review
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
- Dec 29, orchestrator (built it): `fleet.sh play` takes one word, `JOB=ID`, and nothing from the environment. `agents/orchestrator/job_auth.py` fetches `dev` from GitHub and reads the job from `agents/orchestrator/authorized_jobs.json` there (this checkout's copy is not read): kind and state, the owner's dated yes with its words, a last day, the job's commit against the folders a game is made of, the ROM's sha1, every setting by name and form, the settings that decide cost all present, and the number of games. Anything else: one line `no players ...`, exit 2 or 3, nothing started. The list is empty. `batch.sh` refuses a setting that is not plain words (a value could add an option to the launcher). Tests in `tests/tools_check.py` with stand-ins for everything that would start: 7 forms of the line without a job, 18 jobs that may not start, 7 checkouts that are not the job's, one authorized job that reaches the launcher with exactly its settings, 7 values in `batch.sh`. 41 assertions fail on the old scripts. Tried on this repository: the old line and a job's name both start nothing. `.claude/settings.json` is not changed. Left open, said in the documents: `batch.sh` and `playthrough.py` run by hand; a session that points `origin` elsewhere. Waits for the reviewer of the batch.
