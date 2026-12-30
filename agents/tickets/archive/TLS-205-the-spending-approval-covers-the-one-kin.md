---
id: TLS-205
team: tools
owner_team: engineering
title: The spending approval covers the one kind of simulator job the owner approved
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: B (best fit): this machine, then once on one cloud machine, about 0.2–0.5 million tokens; it needs the simulator job type added to your spending approval, as a reviewed change, until Dec 31 19:00 UTC. (The owner's "4) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "The first simulator job (step 3 of the paid runs you ordered: 60 fights, Fire against Roxanne; it changes nothing in the game)"; the audit's ledger, section 4, O32.)
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 16:25 UTC
evidence: the owner's answer of Dec 30, 16:25 UTC ("4) B") to the request of `agents/results/audit-dec30/phase7.md`, section 4, as put at 16:21 UTC (the ledger of the audit, section 4, O32); `agents/config/resources.yaml`, `spending.covers.kinds` (seven script-only kinds, no `sim-share`); `agents/orchestrator/tests/test_locks.py`, `test_what_the_owner_set_and_what_must_agree`, and `agents/orchestrator/tests/test_scheduler.py`, the class `AsRecorded`, which hold the settings file to the approval as the owner gave it ("A new approval changes these")
depends_on: -
paths: agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_sim_jobs.py, docs/ops/reference/approvals.md, docs/ops/reference/queue-and-locks.md, docs/ops/diagrams/3-who-may-start-what.md
assignee: coder-161
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_sim_jobs test_check_config test_reference; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The owner approved one simulator job as the third step of the paid runs: 60 fights, on the orchestrator's
machine, "then once on one cloud machine, about 0.2–0.5 million tokens; it needs the simulator job type added to
your spending approval, as a reviewed change, until Dec 31 19:00 UTC". A job on a cloud machine starts only when
the recorded spending approval covers its kind. The approval covers seven kinds of script-only check and not
`sim-share`, the kind the planner's lines become, so the queue holds the approved job for the pool. Two tests
hold the settings file to the approval as it was given on Dec 30, and say in words that a new approval changes
them.

## Expected outcome
The settings file records what the owner approved on Dec 30 at 16:25 UTC beside what was approved before: the
kind `sim-share` is among the kinds the spending approval covers, until the same last moment as before. Nothing
else of the approval changes, and every simulator job still needs the owner's dated yes of its own.

## Proposed change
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

## Accepted when
- `python3 agents/orchestrator/check_config.py` and the tests named above pass; the settings file read old
  against new differs in the list of covered kinds and the recorded words only.
- In a made-up queue with the real settings: a `sim-share` job for the pool with a dated yes is given a slot
  where it was held for want of coverage; the same job without a yes is still held ("no simulator work without
  the owner's approval"); a players job and an `idle-sim` job are held as before; after the approval's last
  moment the `sim-share` job is held again.
- `python3 agents/orchestrator/reference.py --check`: 0 differ.

## Decided
2026-12-30: complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ai.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "B (best fit): this machine, then once on one cloud machine, about 0.2–0.5 million tokens; it needs the simulator job type added to your spending approval, as a reviewed change, until Dec 31 19:00 UTC. (The owner's "4) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "The first simulator job (step 3 of the paid runs you ordered: 60 fights, Fire against Roxanne; it changes nothing in the game)"; the audit's ledger, section 4, O32.)"
- 2026-12-30, the orchestrator: proposed to approved. The owner's yes of Dec 30 (O32): the simulator job's kind joins what the spending approval covers, as a reviewed change, until Dec 31 19:00 UTC.
- 2026-12-30, orchestrator: The order the owner's yes covers (the ledger, section 4, after O34): the third landing on dev; the job queued with the owner's words and run once on the orchestrator's machine; only if that run passes, this change is merged and lands; then the same job once on one cloud machine. This ticket is built and reviewed beside the first run and merged after it.
- 2026-12-30, orchestrator: At the assignment: docs/WORKFLOWS.md leaves this ticket's paths. The commands document is written by the batch's one writer of documents after the code is accepted (the rule of one writer at a time, Dec 30), and another documents ticket holds it now; this ticket's builder changes no document but the generated page. The merge commit still carries this ticket's sentences of that document, written and reviewed on the integration branch.
- 2026-12-30, the orchestrator: paths set to 'agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, docs/ops/reference/approvals.md, docs/ops/reference/queue-and-locks.md, docs/ops/diagrams/3-who-may-start-what.md' (it was 'agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, docs/WORKFLOWS.md, docs/ops/reference/approvals.md, docs/ops/reference/queue-and-locks.md, docs/ops/diagrams/3-who-may-start-what.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-160' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-160: coder-160: `sim-share` added to spending.covers.kinds with the owner's words of Dec 30 16:25 UTC; two test files and the queue page follow (05bd3108). check_config, reference --check and docs_check clean; NOT DONE: test_sim_jobs.py line 160 (outside the paths) still expects the kind to be uncovered and fails until Dec 31 19:00 UTC; three known load failures in the queue and lock tests, also alone.
- 2026-12-30, orchestrator: The line above is the first builder's own (1 agent, 143,383 tokens). It stopped, rightly: the change makes one test outside the ticket's paths fail (agents/orchestrator/tests/test_sim_jobs.py, the line that expects the planner's print to speak of the approval, with the comment 'the real spending approval covers no simulator job on a cloud machine'). The orchestrator's slip, the second of its kind today: the launch brief said to stop when a test outside the two test files must change, and the notes file it points to said to change such a test's expectation; the builder named the contradiction and took the safer reading. Its commit 05bd3108 stays in the worktree (the settings' two changed values, two test files, the generated page; parsed, only `spending.owner_words` and `spending.covers.kinds` differ). The paths gain that test file, and a second coder continues from the commit; a reviewer then reads the whole change. No verdict line exists yet.
- 2026-12-30, the orchestrator: paths set to 'agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_sim_jobs.py, docs/ops/reference/approvals.md, docs/ops/reference/queue-and-locks.md, docs/ops/diagrams/3-who-may-start-what.md' (it was 'agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, docs/ops/reference/approvals.md, docs/ops/reference/queue-and-locks.md, docs/ops/diagrams/3-who-may-start-what.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-161' (it was 'coder-160').
- 2026-12-30, coder-161: coder-161 (after coder-160): the spending approval covers `sim-share` (owner, Dec 30 16:25 UTC; same end, 5 machines, each job its own dated yes); one more expectation in test_sim_jobs.py, O32 named in the settings' comment. 302 orchestrator tests: 3 known failures under another worktree's emulators (also alone); check_config, reference --check, docs, tools, evidence and ticket checks pass. Guards gate-inputs, approvals, test-folders. Documents' sentences still to be written; merge only after the run here has passed.
- 2026-12-30, code-reviewer: verdict accept for commit 0ea32f6f59eb2e2b4bff5a93f052896550153144: Review of 0ea32f6f: accept. The settings differ only in the covered kinds and the recorded words; sim-share gets a slot only with a dated yes until Dec 31 19:00 UTC, and players and idle-sim stay held; the tests fail without the change; 300 of 302 pass, the other 2 are known load failures that pass alone. Notes for the merge: outdated documents, and sim-share's retries: 1 (withdraw after any failure).
- 2026-12-30, orchestrator: The two lines above are the second coder's own and the reviewer's own (2 agents, 220,128 tokens; with the first builder 363,511). Accepted at 0ea32f6f, notes only. The settings, parsed: only `spending.covers.kinds` (one kind more, `sim-share`) and `spending.owner_words` (the old words kept, the owner's words of Dec 30, 16:25 UTC appended to the letter) differ; the comment of the section names O32. What it opens, tried by the builder and again by the reviewer in made-up queues with the real settings: a `sim-share` job WITH a dated yes of the owner gets a pool slot until 2026-12-31T19:00:00Z where it was held; held as before: the same job without a yes, idle simulator work, every players kind, research, a sixth machine, and everything after that moment. The one expectation of test_sim_jobs.py now holds both sides of the approval's last moment with the clock handed in, and fails on the settings before. The reviewer's two notes that matter for the run: (1) the kind says `retries: 1`: after a failure on a pool machine the queue puts the job back to waiting, and a later `plan` would give it a slot under the same yes: the orchestrator withdraws the job after ANY failure and runs no `plan` (the runbook's rule, kept); (2) the approval opens the whole kind until its end, not the one job: the limit to ONE job rests on the dated yes, which the orchestrator records for that one job only. NOT MERGED: by the owner's order the kind joins the approval only if the job's run on the orchestrator's machine has passed (the ledger, O32). Then the documents with the batch's one writer, the merge as one commit, QA, and the landing that carries it to `dev`.
- 2026-12-30, doc-keeper-119: TLS-205: the approval also covers `sim-share`. approvals.md and diagram 3 quoted `dev` from before the audit branch landed, so I re-ran their commands at 19:01 UTC (`dev` 27f8bf6a). How-to 14's `grep -A3` no longer reached `machines` and `until`; replaced the command. How-to 14 may be outside the ticket's paths.
- 2026-12-30, code-reviewer: verdict accept for commit 443a26d18d84856e9ed5fc2d27741e83e030c969: Review of the documents of TLS-205 at 443a26d1: accept. The changed sentences match the settings, the queue (tried on made-up jobs) and the quoted command outputs; two should-fix sentences in diagram 3 ("no spending approval and the two play rules" is ambiguous; "the queue: no file yet" predates the change and is false); HANDOFF.md is left for the merge.
- 2026-12-30, doc-keeper-120: Both TLS-205 findings are fixed, in one commit for the ticket, in docs/ops/diagrams/3-who-may-start-what.md. 1. Fixed. "Today" now says `dev` at d5928b57 "held the two play rules and no spending approval". Checked with git show: both rules present, `approved: false`. 2. Fixed. Node Q now reads "the queue: queue.json (guide 07)", and "no file yet" is gone from the list of Dec 30 states. I gave no job count or state in the node, so it does not go stale. Not checked: how the Mermaid picture renders (label text only changed).
- 2026-12-30, code-reviewer: verdict accept for commit 57b0066f0d4d265f211fd264c5eb471e8187c9d8: Second look at the documents of TLS-205 at 57b0066f: accept; both review findings in the diagram page are fixed and true of the files, and the docs, reference and ticket checks pass.
- 2026-12-30, orchestrator: The four lines above are the agents' own, about this ticket's DOCUMENTS (the code was accepted at 0ea32f6f, above): the writer of the batch's documents (its sentence on this ticket, from its report; its commit 9b949b00 on the integration branch), the reviewer (accept, with two should-fix sentences of the diagram page), a second writer that put both right (57b0066f) and the reviewer's second look (accept). The four agents of the pass used 428,619 tokens for the three tickets together. The writer also corrected the command of guide 14, which is not among this ticket's paths; the reviewer read it with the rest. Left for the last documents pass (DOC-018's Log): the diagram's sentence on what the approval covers does not repeat that each simulator job needs its own dated yes. MERGED onto the audit's branch as ONE commit, 16d7b2d7 (19:15 UTC, the code and its documents), only now that the one approved simulator job's run on this machine has passed (18:45 UTC) and an agent of the QA seat that ran nothing of it found the run ready (the ledger, section 9a). Each of the nine files is the same as on the reviewed branch at 57b0066f; on the merged state the reference pages, the documents' check, the settings check (four lines, 0 faults), the ticket check and the evidence check are clean.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: The tests on the merged state, run by the orchestrator in a checkout of its own at `6323d3d5` (the three merges of 19:15 UTC together; no emulator played, load 1.8): `cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_sim_jobs test_run_job test_routing test_pre_push test_reference`, 19:15:45 to 19:20:43 UTC: "Ran 323 tests in 297.939s", "OK". Before it, in the main checkout: `reference.py --check` 0 differ, the documents' check clean, the settings check four lines of 0 faults, the ticket check 0 faults, the evidence check 0 changed or missing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, code-reviewer: verdict accept for commit 9c9934738aff38d82091b58861f2b032e63ea4c6: Merge review of TLS-205 at 9c993473: accept. TLS-193 re-ran approvals.md's dated block (19:01 to 20:27 UTC); the sim-share coverage and its rows stand and match; the six commands print as quoted; test_sim_jobs 10 OK, settings check 0 faults x4, docs and reference clean.
- 2026-12-30, orchestrator: The line above is the merge reviewer's own (1 agent, 73,775 tokens, for this ticket and TLS-172): a reviewer that built none of it read, at the batch's tip, the one file under this ticket's paths that a later merge changed again (docs/ops/reference/approvals.md: three lines, by the documents of TLS-193). Its one note: the dated sentence and the quoted line of the settings check that this ticket wrote were replaced by TLS-193's re-run of the same block at 20:27 UTC; nothing to fix.
- 2026-12-30, qa-release: verdict ready for commit 38e9565384a641d023aa56335a3c2c71c2de5402: QA of TLS-205 at 16d7b2d7: ready; old/new made-up queues: sim-share gets a slot only with a dated yes until Dec 31 19:00 UTC, players, idle-sim, a 6th job held; only covers.kinds and owner_words differ; tests and documents hold (186 tests here OK).
- 2026-12-30, orchestrator: The line above is QA's own: one of three QA agents that built and reviewed none of the batch, each in a checkout of its own at 38e95653 (the commit its line names is this ticket's merge, which that tip holds). No must-fix and no should-fix. Its note on this ticket: the handoff's entry of 19:09 UTC still listed this ticket as accepted and not merged; the handoff is the orchestrator's and is brought up to date before the fourth landing. Its sentences for the guards `gate-inputs`, `approvals` and `test-folders` name the loosening this ticket is (the spending approval covers the kind `sim-share` until Dec 31 19:00 UTC, by the owner's answer O32) and are kept for the landing's second-party word. Not checked by it: no pool machine ran; whether the owner said the recorded words cannot be read from the repository (they are in the session's own record, ledger row O32). Closed on QA's word on the audit's branch; not yet on dev.
- 2026-12-30, the orchestrator: review to complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev
