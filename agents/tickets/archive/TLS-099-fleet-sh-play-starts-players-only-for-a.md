---
id: TLS-099
team: tools
owner_team: engineering
title: fleet.sh play starts players only for a validated, authorized job
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: 2026-12-29: Do not permit fleet.sh play to become an unrestricted way to start paid player sessions. Restrict execution to validated, authorized jobs.
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: `agents/players/fleet.sh`, `agents/players/batch.sh` (quoting only), `agents/orchestrator/job_auth.py`, `agents/orchestrator/tests/`, `tests/tools_check.py`, `agents/players/README.md`, `agents/teams/README.md`, `docs/WORKFLOWS.md`
assignee: orchestrator
reviewer: code-reviewer
tests: tests/tools_check.py (Fleet, Batch); the real play line run, starting nothing
tokens: 960821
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

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- Dec 29, orchestrator (built it): `fleet.sh play` takes one word, `JOB=ID`, and nothing from the environment. `agents/orchestrator/job_auth.py` fetches `dev` from GitHub and reads the job from `agents/orchestrator/authorized_jobs.json` there (this checkout's copy is not read): kind and state, the owner's dated yes with its words, a last day, the job's commit against the folders a game is made of, the ROM's sha1, every setting by name and form, the settings that decide cost all present, and the number of games. Anything else: one line `no players ...`, exit 2 or 3, nothing started. The list is empty. `batch.sh` refuses a setting that is not plain words (a value could add an option to the launcher). Tests in `tests/tools_check.py` with stand-ins for everything that would start: 7 forms of the line without a job, 18 jobs that may not start, 7 checkouts that are not the job's, one authorized job that reaches the launcher with exactly its settings, 7 values in `batch.sh`. 41 assertions fail on the old scripts. Tried on this repository: the old line and a job's name both start nothing. `.claude/settings.json` is not changed. Left open, said in the documents: `batch.sh` and `playthrough.py` run by hand; a session that points `origin` elsewhere. Waits for the reviewer of the batch.
- Dec 29, reviewer: accept with fixes. Must fix: a job could be started on any number of machines until its last day; the check's own folder was not compared and Python loaded a module planted beside it (tried: an untracked `datetime.py` or an edited `job_auth.py` started players through the approved line), so the sentence that a changed file authorizes nothing was untrue; the handoff still gave the old play lines. Should fix: a type or starter named twice; a yes with no words or an impossible date; `EVERY` and git's settings taken from the environment; a word of `scheduler.py` named that does not exist yet; a dead launcher cannot be resumed after the sources change. Held: no job, extra words, odd job names, a broken list, failing git or Python.
- Dec 29, orchestrator: fixed: a job names its machine's branch and starts only there (started again it resumes its games by name); dates are real dates, the yes is not after today, a yes is good for seven days at most, the words are a text; no type, temper or starter twice; Python runs isolated (`-I`), `job_auth.py` itself is compared with the job's commit, git's settings from the environment are dropped but three harmless ones, `EVERY` is unset; the documents say what resumes and what does not, and the handoff's old lines are marked. While fixing, my own comment cut the refusal's exit off its line: the tests caught it (37 failures) before it was committed. Not fixable inside a checkout, and now said plainly in `job_auth.py`, the documents and a test that shows it: the approved line runs the checkout's own `fleet.sh`, so a session that may change files unasked can change the script or the check. That is held only by the permission mode and by who may start sessions; closing it is the owner's decision on `.claude/settings.json` (D6).
- Dec 29, reviewer (second look): accept with fixes. Closed: the planted module, the dates, the words, duplicates, the handoff's lines, the named word of the scheduler, resuming. Should fix: the documents said a job is one machine's and starts no other games; a second clone on a branch of the same name started it again, and a replaced container without its games would play them again. Note: `games: 6.0` passed.
- Dec 29, orchestrator: the documents and `job_auth.py` now say what the branch ties a job to (a name, not a machine) and that a replaced machine restores its games first or plays them twice; `games` must be a whole number (two more refusals in the test). What is still open is said in `job_auth.py`: a session that changes the checkout, and the launchers run by hand.
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Do not permit fleet.sh play to become an unrestricted way to start paid player sessions. Restrict execution to validated, authorized jobs."
- 2026-12-29, the orchestrator: priority set to 'high' (it was 'unknown').
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, the orchestrator: tests set to 'tests/tools_check.py (Fleet, Batch); the real play line run, starting nothing' (it was 'unknown').
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, the orchestrator: Second review, fix: a job starts only if dev's own agents/config/resources.yaml records the owner's spending approval (approved, a day up to today, the owner's words, the allowance check, marks); this checkout's copy does not count. tools_check has the ten ways it can be missing.
- 2026-12-29, orchestrator: Second review (code-reviewer, a second pass on the fixes): accept. The play line reads the spending approval; taking that line out fails 11 tests.
- 2026-12-30, orchestrator: Third look: accept.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
