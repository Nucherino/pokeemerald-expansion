---
id: TLS-149
team: tools
owner_team: engineering
title: The job runner says what happened when starts collide or a record cannot be written
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: the Log of TLS-121, the reviewer's notes (Dec 30)
depends_on: TLS-121
paths: agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py
assignee: coder-114
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_run_job.py
tokens: 0
---

## What
Four `run_job.py --slot` starts at once on one checkout: one runs, one is refused as running, and two print "could
not be fetched or has no queue.json", because the fetches race for one ref. And when writing the record fails
after the command ran, the line still says the job "does not run". Both refuse safely; both mislead the reader.
A limit on minutes or emulators that `dev` tightened does not reach a machine either: the locks read the
checkout's kinds.

## Expected outcome
Each refusal says what really happened, and it is decided and written down whether a pool machine takes a kind's
limits from `dev` or from the job's commit.

## Proposed change
The fetch is retried once after a short wait, or the line says that another start was fetching; a failed write of
the record says that the command ran and names what could not be written. The limits' source is decided in the
ticket (from `dev`, as the other three sections, unless a reason is found) and built with a test.

## Accepted when
- New tests: four starts at once give one run and three lines that say the job is taken; a record that cannot be
  written ends with a line that says the command ran.
- The decision about the limits is in the ticket's Log, with the test that shows it.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-121' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: From the second review of TLS-121 (Dec 30): also in this ticket's scope: scheduler.py's settings_fault() does not check the shape of retired_profiles, so --here, add and plan take a text or a mapping from the checkout and retire nothing (the pool path refuses it since TLS-121). The proposed line: a retired_profiles that is not a list of names is a fault of the settings. scheduler.py then joins this ticket's paths.
- 2026-12-30, the orchestrator: paths set to 'agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py' (it was 'agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py').
- 2026-12-30, orchestrator: From QA of TLS-121 (Dec 30), all tried with a made-up dev: (1) on_dev() reads the queue and the settings with two git show calls on the ref's name; with the ref moved between them (a stand-in git) the queue came from a dev without the approval and the settings from a later dev without the job, and the job ran. Read both by one commit id resolved once after the fetch. (2) A checkout whose git was changed on purpose still runs what dev does not allow, with git status clean: origin pointed at another repository; git replace of dev's settings blob; git replace from the job's commit to HEAD or update-index --assume-unchanged on resources.yaml (a raised time limit ran). The run's own git calls ignore replace refs (the environment variable GIT_NO_REPLACE_OBJECTS for the run's process: agents/orchestrator/job_auth.py is NOT changed by this ticket, it is the players' check), and the script's first lines and docs/WORKFLOWS.md say in one sentence what is not held: a checkout whose remote, index or refs were changed on purpose. (3) Two entries with the same id on dev's queue: the first one ran, while scheduler.py calls such a queue INVALID: the run refuses it. (4) Notes: --slot with --here, or --slot x, end with exit 2 and argparse's two lines; in 1 of 6 runs of starts at once the refused start said 'could not be fetched' instead of 'already runs' (it wrote nothing); a limit dev tightens later does not apply to a job whose commit holds the older limit: the documents say whose the limits are, the builder adds this case in a clause; a job whose commit is older than 5aca4fca runs that commit's script, which reads the approval from the checkout: only dev's queue can name such a commit.
- 2026-12-30, orchestrator: From QA of TLS-182 (Dec 30, at `07ff329a`), two notes on `agents/orchestrator/scheduler.py`, both behaviour from before that change: (1) `event failed --reason` with a line break is stored and printed by `status` over two lines (TLS-182 closed it for `withdrawn` only); (2) a history that is not a list ends `event started`, `done` and `failed` in an AttributeError traceback; nothing is written. Build both here if this ticket touches those lines, or say in the report why not.
- 2026-12-30, orchestrator: From the documents' writer and reviewer of TLS-190 (Dec 30, at `7ac0fdc5`), for this ticket's builder: (1) an annotated tag's object id written as a job's commit passes as a commit `dev` holds on BOTH sides: the queue plans it (TLS-190's hold) and `run_job.py --slot` ran it in a made-up repository (exit 0), because git peels the tag. A job's commit is a commit's id: an id that names another kind of object is held by the queue and refused by the machine, each with a line that says so and a test. (2) Text only: scheduler.py's opening text and `not_on_dev()` say nothing is fetched; in a partial clone git fetches a missing commit when asked. Say so.
- 2026-12-30, orchestrator: assignee set to 'coder-114' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: Decided (the ticket asks for it): on a slot, a kind's limits are `dev`'s, as the other three sections are. `run_job.py --slot` compares the job's kind as the checkout's settings give it with the same kind in `dev`'s settings, read by one commit id resolved once after the fetch: where `minutes`, `emulators`, the groups of run folders or `retries` differ, the job is refused before anything runs, with one line that names the setting and both values. Nothing is taken over from `dev` in silence, `locks.py` is not changed, and with `--here` nothing of this is asked. Why not the job's commit: a commit that `dev` held once can carry limits that `dev` has tightened since. What it costs: a landing whose candidate changes the limits of the kind its own checks run as cannot use the pool for that landing; its checks run on the orchestrator's machine.
