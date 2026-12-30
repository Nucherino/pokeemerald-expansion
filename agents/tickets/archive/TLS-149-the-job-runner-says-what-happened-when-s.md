---
id: TLS-149
team: tools
owner_team: engineering
title: The job runner says what happened when starts collide or a record cannot be written
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. QA of batch G: ready, no must-fix (the reviewer's accept and QA's word both count for the merged commit)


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
- 2026-12-30, coder-114: TLS-149 (coder-114; 8fa8619b, 7ad20e9a): starts at once take turns to fetch and give one run and three "taken" lines; an unwritten record says the command ran; a slot refuses a kind whose limits differ from dev's; the Log's four lines built, except two entries on one slot (an existing test). test_run_job 44 OK, test_scheduler 80 OK, sim_jobs+gate_parts+check_config 71 OK, reference and docs checks clean; unsure: locks.py's own write errors can still read "does not run"; WORKFLOWS.md and WORKER.md text still to be written.
- 2026-12-30, code-reviewer: verdict accept for commit 7ad20e9a95b7ead6aeab58bfd859425de8dc28bb: Review of TLS-149 at 7ad20e9a: accept. test_run_job 44 OK, test_scheduler 80 OK, four starts 10 of 10, new tests fail on the old scripts; the guard `approvals` only gains refusals apart from the intended retry, single-commit read and ignored replace refs. docs/WORKFLOWS.md 'Jobs and locks' needs new text at the merge.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-114, `8fa8619b` and `7ad20e9a`) and its reviewer's own (accept: both 'Accepted when' lines met; it broke the limit comparison, the fetch lock, the unwritten-record line and the tag check, and the matching tests failed each time; no line of `authorize`, of the owner's yes or of the spending approval is touched). What the guard `approvals` must know, in both agents' words: three cases can now run where they might have been refused, each intended: a fetch that succeeds on its one second try (the try comes before every check); a `dev` that moved between the two older reads (both now come from one commit); a local replace ref, which is now ignored. Decided on the notes: a kind's `detached` list is compared on a slot too (it belongs to what a job's end means), built with TLS-151; an error while the locks are freed that reads as 'does not run' after the command ran goes to TLS-127; a job for this machine whose commit is a tag's id is planned and then refused by the run: to TLS-194. Left as built: two entries on one slot (an existing test puts them there), and `--slot` with `--here` printing argparse's two lines. The documents (docs/WORKFLOWS.md 'Jobs and locks', the machine's brief) are a writer's at the merge.
- 2026-12-30, code-reviewer: verdict accept for commit db2c0d49d021b931f7c0b0ab406a5d0d958c4128: Review of the documents of TLS-149 at db2c0d49: accept; the changed sentences in WORKFLOWS, WORKER.md and lock-states match the code (tried in made-up repositories; test_run_job 44 OK, test_scheduler 80 OK); should-fix: CHECKER.md step 6 has no step for the line that says a record could not be written.
- 2026-12-30, code-reviewer: verdict accept for commit 1687a255a8aaa33fa637ec9ab7d966c34af0de57: Second look at the documents of TLS-149 at 1687a255: accept; CHECKER.md step 6 now covers the unwritten-record line as run_job.py prints it, the other changed passages agree with the code by reading, and docs_check, reference --check and ticket check pass.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own (an agent that wrote none of them and built none of the code): the first read of what a writer (doc-keeper-70) wrote on the integration branch `t/w3k` (`0c8d694d`: docs/WORKFLOWS.md 'Jobs and locks' and the pool's step in 'Which checks', the machine's brief steps 3, 5 and 6, two rows of the page of lock states): accept, with one should-fix (the check machine's brief had no step for the line that says a record could not be written); and the second look after a second writer (doc-keeper-71, `1687a255`) added it to step 6 of agents/orchestrator/CHECKER.md: accept. Where the writer differs from the builder's proposed sentences, each by a try in a made-up repository: the queue holds a tag's id only when its own repository has that object; only a file that `run_job.py` compares is refused when marked, not any file; a fetch that ends with an error is tried once more, one that times out is not.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: Merged as `4cb823fe` on the audit's branch: the builder's two commits and the documents (the writer's and the second writer's) as one commit; the four files under the paths and the three documents of its own are the same as in the reviewed `1687a255`, and docs/WORKFLOWS.md holds the writer's lines for this ticket and no others. There: test_run_job and test_scheduler 'Ran 124 tests', 'OK'; the page check 0 differ; the documents' check clean; the real queue's status unchanged (5 jobs, all done). The whole folder of the orchestrator's tests on the merged state, run by the orchestrator, after all five merges of this batch, in a checkout of its own (the landing's worktree at `08cf4d21`, Dec 30, 14:59:36 to 15:05:29 UTC, `python3 -m unittest discover -s agents/orchestrator/tests`): 'Ran 626 tests in 352.341s', 'OK', exit 0.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit e496477dc445aba5fa49cad9ea069f320ff6315a: QA of TLS-149 at 4cb823fe: ready; no must-fix. 124 and 626 tests pass, claims hold in made-up repos. Should-fix: a lock-timeout with an unwritable record says the job ran. Notes: unknown id of a commit-any kind is planned; 19 old-script failures, not 18.
- 2026-12-30, orchestrator: The line above is QA's own (one of two QA agents of batch G, in a checkout of its own at `e496477d`; it built and reviewed none of this). No must-fix. Its should-fix: when the locks are not had, so that the command never starts, and the record cannot be written either, the runner's line says the job 'ran'; it did not. It takes two faults at once, and nothing runs twice or without its approval. It goes to TLS-143, the next ticket that holds `run_job.py`, with two notes on the same script: a tree's or a file's id gets the line for a commit that is not here, where this ticket's Log asked for a line of its own; and with a record that cannot be written, the same line run again runs the command again, with the old script and the new alike (only the briefs forbid it). The note on the plan (an id git does not know, for a kind with `commit: any`, gets a slot and is refused on the machine) belongs to TLS-194. What newly runs since this ticket (a fetch tried again, a read of one commit, a replace ref that is ignored, a plan that a damaged history used to crash) is in QA's sentence for the guard `approvals`, which the landing's record carries. The orchestrator's brief said 18 failures of the new tests on the old scripts; QA measured 19, twice: the substance holds.
- 2026-12-30, the orchestrator: review to complete. QA of batch G: ready, no must-fix (the reviewer's accept and QA's word both count for the merged commit)
