# The orchestrator, the audit of Dec 30: from the owner's answers of 16:25 UTC

## The spending approval covers the one kind of simulator job the owner approved
team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: yes
evidence: the owner's answer of Dec 30, 16:25 UTC ("4) B") to the request of `agents/results/audit-dec30/phase7.md`, section 4, as put at 16:21 UTC (the ledger of the audit, section 4, O32); `agents/config/resources.yaml`, `spending.covers.kinds` (seven script-only kinds, no `sim-share`); `agents/orchestrator/tests/test_locks.py`, `test_what_the_owner_set_and_what_must_agree`, and `agents/orchestrator/tests/test_scheduler.py`, the class `AsRecorded`, which hold the settings file to the approval as the owner gave it ("A new approval changes these")
paths: agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, docs/WORKFLOWS.md, docs/ops/reference/approvals.md, docs/ops/reference/queue-and-locks.md, docs/ops/diagrams/3-who-may-start-what.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_sim_jobs test_check_config test_reference; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check

### What
The owner approved one simulator job as the third step of the paid runs: 60 fights, on the orchestrator's
machine, "then once on one cloud machine, about 0.2–0.5 million tokens; it needs the simulator job type added to
your spending approval, as a reviewed change, until Dec 31 19:00 UTC". A job on a cloud machine starts only when
the recorded spending approval covers its kind. The approval covers seven kinds of script-only check and not
`sim-share`, the kind the planner's lines become, so the queue holds the approved job for the pool. Two tests
hold the settings file to the approval as it was given on Dec 30, and say in words that a new approval changes
them.

### Expected outcome
The settings file records what the owner approved on Dec 30 at 16:25 UTC beside what was approved before: the
kind `sim-share` is among the kinds the spending approval covers, until the same last moment as before. Nothing
else of the approval changes, and every simulator job still needs the owner's dated yes of its own.

### Proposed change
- `agents/config/resources.yaml`: `sim-share` joins `spending.covers.kinds`; the comment beside the list says
  what is covered now; the owner's words for it are recorded word for word with their day and time, beside the
  words that are there, which stay as they are. `machines`, `until`, `marks`, `approved`, `approved_on`, the
  pool, the priorities and every kind of job stay as they are. No other kind joins the list: no players kind,
  not `idle-sim`.
- The two tests that hold the file to the owner's approval say the new approval: the list of covered kinds, and
  that no players kind and no idle simulator work is covered. No other expectation changes; where a test of the
  real settings expected a `sim-share` job to be held for want of coverage, it now expects what the scripts do
  with a covered kind, and still expects the hold of a simulator job without the owner's dated yes.
- No script changes: `job_auth.py`, `scheduler.py`, `run_job.py` and `sim_jobs.py` read the list as they do.
- The documents that say what the approval covers say the new list; the generated page is written by
  `python3 agents/orchestrator/reference.py`.
- This changes a file under the guards `approvals` and `gate-inputs` and two test files: the push that carries it
  needs a second party's word for each.
- It is merged only after the job's first run, on the orchestrator's machine, has passed by the request's own
  lines; if that run fails, this ticket is set aside and the owner is asked.

### Accepted when
- `python3 agents/orchestrator/check_config.py` and the tests named above pass; the settings file read old
  against new differs in the list of covered kinds and the recorded words only.
- In a made-up queue with the real settings: a `sim-share` job for the pool with a dated yes is given a slot
  where it was held for want of coverage; the same job without a yes is still held ("no simulator work without
  the owner's approval"); a players job and an `idle-sim` job are held as before; after the approval's last
  moment the `sim-share` job is held again.
- `python3 agents/orchestrator/reference.py --check`: 0 differ.

## The teams' guide says who counts toward the three that build at once
team: docs
owner_team: documentation
priority: low
size: small
seen: 1
needs_owner: yes
evidence: the owner's answer of Dec 30, 16:25 UTC ("3) B") to point 27 of `agents/results/audit-dec30/owner-questions-2.md` (the ledger of the audit, section 4, O31); `agents/teams/README.md`, "A round's steps", step 5 ("three at most on one machine"); `CLAUDE.md`, "Rules for the teams" ("at most three at once, and side by side only when their tickets' paths do not overlap"); in the audit three coders worked at times beside one to three writers of documents, each in a worktree of its own on files no other touched (the ledger's log)
paths: agents/teams/README.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py

### What
`CLAUDE.md` and the teams' guide say that at most three coders work at once. Neither says whether a coder that
puts a review's findings right counts, nor whether a writer of documents does. In the audit of Dec 30 three
coders worked at times beside one to three writers, and the orchestrator counted a fixer as a coder and a writer
not. The owner was asked and chose: "three coders, plus document writers beside them when their files don't
overlap."

### Expected outcome
The teams' guide says who counts toward the three, in the owner's sense, so that the next orchestrator does not
have to decide it again.

### Proposed change
- `agents/teams/README.md`, where it gives the limit of three: a coder that puts a review's findings right is one
  of the three; writers of documents work beside the coders while no file of theirs is a coder's or another
  writer's; reviewers and QA change nothing and are not counted.
- `CLAUDE.md` is not changed by this ticket: its sentence holds as it stands.

### Accepted when
- The guide says the three points, and no other page says otherwise (the pages that give the limit are named in
  the ticket's Log with what each says).
- `python3 tests/docs_check.py` ends with 0 missing paths and 0 stale commands.
