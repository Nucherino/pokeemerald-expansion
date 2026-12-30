---
id: TLS-206
team: tools
owner_team: engineering
title: A top-up is refused unless it runs in the simulator's controlled mode
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the review of TLS-203
evidence: the review of TLS-203 at `afd4da06` and its second look (both in that ticket's Log, Dec 30): a top-up in played mode whose skill, seed, levels file or healed setting differs from the earlier rows' starts and mixes them; `agents/sim/sim.py`, `save_run`, stops a run under other settings only `if others and args.mode == "controlled"`; `agents/orchestrator/run_job.py`, `earlier_rows`, compares of the job's own settings only the ROM; `agents/orchestrator/sim_jobs.py` writes controlled lines only
depends_on: -
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py
assignee: coder-169
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_run_job test_scheduler test_sim_jobs; python3 tests/evidence_check.py
tokens: 0
---

## What
A queue job may name earlier result files of its round (`builds_on`), so that the simulator fights only what
they lack (TLS-151). Since TLS-203 the job runner refuses such a job when the earlier rows are of another ROM or
of settings that differ among themselves, and it writes the earlier settings file beside the job's rows, so that
the simulator's own comparison stops a job whose settings are others. That comparison is made in the controlled
mode only. In the played mode, which is the simulator's default when a command names no mode, nothing compares
the job's own skill, seed, levels file or healed setting with the rows it builds on: the job starts, fights, and
stores its fights beside rows fought under other settings. The planner writes controlled lines only, so such a
job is written by hand. The job runner's opening text also says, without its condition, that a later try of such
a job is refused; that holds only while the earlier try's settings file is still in the job's folder.

## Expected outcome
A job that builds on earlier rows and would not run in the controlled mode is refused before anything is
written, with one line that names the field and the mode. A top-up in the controlled mode runs as today. The job
runner's opening text says what holds, and no sentence promises a refusal that depends on a file an earlier try
may not have left.

## Proposed change
- `agents/orchestrator/run_job.py`: where a top-up's other faults are refused (before the start, before any
  write), a job with `builds_on` whose command does not ask for the controlled mode is refused: the command's
  last `--mode` decides, as the simulator reads it, and a command without one is the played mode. The line says
  that a top-up runs in the controlled mode only, and why.
- The opening text: the paragraph on the played mode says the new refusal in place of what a played-mode job
  does today.
- Tests in `agents/orchestrator/tests/test_run_job.py`: the made-up top-up jobs of the class `TopUp` name the
  controlled mode in their command (their fixture; each changed line is named in the report), and new tests hold
  the refusal.
- Nothing under `agents/sim/` changes and no simulator is run. `scheduler.py` and `sim_jobs.py` are not changed
  here (the planner's own text goes with TLS-194, which changes that script).

## Accepted when
- New tests, each failing without the change: a top-up whose command names no mode, and one that names
  `--mode played`, are refused by the job runner with nothing written (no job folder, no file under `--out`, no
  settings file, no record of a start; the lock is free afterwards) and exit code 3, and the line names
  `builds_on` and the mode; a command that names two modes is judged by the last one; the same job with
  `--mode controlled` runs as before.
- Every older test of the three files named under `tests` passes; the only changed lines of older tests are in
  the fixture that makes the top-up's command, and the report names them.
- A job without `builds_on` in the played mode runs as before (a test says so).
- `git diff` against the base for `agents/sim/`, `agents/config/`, `agents/orchestrator/job_auth.py`,
  `agents/orchestrator/locks.py`, `agents/orchestrator/scheduler.py` and `agents/orchestrator/pre_push.py` is
  empty; `python3 tests/evidence_check.py` ends with 0 changed or missing.

## Decided
2026-12-30: complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aj.md.
- 2026-12-30, orchestrator: Filed from the two reviews of TLS-203 (both left one should-fix open on purpose: closing it takes a refusal that ticket did not ask for). Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the audit's ledger, O29: a follow-up is self-approved only when it changes no rule): it adds one refusal to the job runner for a job that only a hand-written command makes (the planner writes controlled lines only), changes no rule of the project, no setting, nothing under agents/sim/ and nothing of the game or its balance. Built after TLS-143, which changes the same script.
- 2026-12-30, the orchestrator: proposed to approved. a tool fix that needs no yes of the owner's (O27, O29): one more refusal before a simulator job starts, for a job the planner never writes
- 2026-12-30, the orchestrator: assignee set to 'coder-169' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, orchestrator: For its reviewer, its fixer or the next builder in run_job.py (TLS-143), from the writing of DOC-031 (Dec 30): the opening text of run_job.py says of a row that two named files hold that 'its readers count such a fight once'. That holds for the scripts of agents/sim/calibration/ only; bands.py, fit.py, floor.py, gym_level.py and rival_shift.py count both rows of a played fight they take, and read no controlled row (tried by a writer, the reviewer and the second look, each with made-up tables). Once a top-up is refused outside the controlled mode, the sentence can say so exactly.
- 2026-12-30, coder-169: TLS-206 built at ce873b80: run_job.py refuses a top-up (exit 3, nothing written) unless its last --mode is `--mode controlled` and it names no --config; two new tests fail on the base's script; only the TopUp fixture's command and pattern changed; 153 tests of the three files: 151 pass, the two known load-dependent RunJob tests also fail alone while four emulators run (rerun on a quiet machine); evidence 0 changed, docs, reference and config checks clean.
- 2026-12-30, code-reviewer: verdict accept for commit ce873b806d90f536ce1f5fdc561493e0f88eb139: Reviewer of TLS-206 at ce873b80: accept. One refusal added for a top-up not asking for --mode controlled; no earlier refusal changed; new tests fail on the base (15 failures); 153 tests with only the two known load tests failing, also alone. Should fix: the opening text's 'Another word ... refuses the job' is untrue for a mode word before the last --mode controlled. For the merge: WORKFLOWS 'Jobs and locks' and HANDOFF.
- 2026-12-30, coder-170: coder-170: the review's one should-fix fixed in 04b18526 (run_job.py's opening text: another spelling refuses a top-up as the last mode word, or anywhere for --config; no code changed). 153 tests: 1 failure and 1 error, the two known load-dependent RunJob tests, both failed again alone (emulators busy); the read-only checks of the brief pass. The simulator-job test needs one run with free emulators.
- 2026-12-30, code-reviewer: verdict accept for commit 04b18526de7bbc835642dea8bfbca68b09c27d5e: Re-review of TLS-206 at 04b18526: accept. The opening-text finding is fixed; the new tests fail on the base and with the refusal broken. 151 of 153 tests pass; the two known load-dependent ones do not, and the simulator job's test still needs a run with free emulators. docs/WORKFLOWS.md needs its `builds_on` bullet updated.
- 2026-12-30, orchestrator: The four lines above are the agents' own: the builder, its reviewer (accept, with one should-fix in the script's opening text), a second coder that put that sentence right, and the second look (4 agents, 374,257 tokens). Accepted at 04b18526. What the builder chose beyond the ticket's words, and the reviewer checked: a top-up that names `--config` (or a shortened spelling of it) is refused too, because a saved run's settings bring their own mode; and `--mode=controlled` or a shortened `--mo` is refused although the simulator's own reader would take it, because the runner reads the two words only. Both only refuse more. Not yet passed on this branch: the two load-dependent tests of the queue's test file (a players job's bound of 20 seconds; a made-up simulator job that waits for a free emulator of this machine, while the third landing's story check held all four): neither job has `builds_on`, so the new code returns before it; they are run alone when the landing's emulators are gone, on the merged state. The documents (the commands document's bullet 'For a job with `builds_on`') are written by the batch's one writer; then the merge as one commit.
- 2026-12-30, doc-keeper-119: TLS-206: the top-up bullet states the controlled-only refusal; the false played-mode sentence is gone.
- 2026-12-30, code-reviewer: verdict accept for commit 443a26d18d84856e9ed5fc2d27741e83e030c969: Review of the documents of TLS-206 at 443a26d1: accept. The top-up sentences match run_job.py and test_run_job's made-up runs (60 passed); HANDOFF.md still says "not built" (for the merge).
- 2026-12-30, code-reviewer: verdict accept for commit 57b0066f0d4d265f211fd264c5eb471e8187c9d8: Second look at the documents of TLS-206 at 57b0066f: accept; the top-up paragraph in docs/WORKFLOWS.md matches the refusal in run_job.py, and the docs, reference and ticket checks pass.
- 2026-12-30, orchestrator: The three lines above are the agents' own, about this ticket's DOCUMENTS (the code was accepted at 04b18526, above): the writer of the batch's documents (its sentence on this ticket; its commit f6d0dbfc on the integration branch), the reviewer (accept) and its second look after another ticket's fix (accept at 57b0066f). MERGED onto the audit's branch as ONE commit, edb1a389 (19:15 UTC, the code and its documents). Each of the three files is the same as on the reviewed branch at 57b0066f; the quick checks on the merged state are clean.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: The tests on the merged state, run by the orchestrator in a checkout of its own at `6323d3d5` (the three merges of 19:15 UTC together; no emulator played, load 1.8): `cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_sim_jobs test_run_job test_routing test_pre_push test_reference`, 19:15:45 to 19:20:43 UTC: "Ran 323 tests in 297.939s", "OK". Before it, in the main checkout: `reference.py --check` 0 differ, the documents' check clean, the settings check four lines of 0 faults, the ticket check 0 faults, the evidence check 0 changed or missing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 38e9565384a641d023aa56335a3c2c71c2de5402: QA of TLS-206 at edb1a389: ready; old/new runner in made-up repos: one refusal added (syntax tree), none earlier changed; sim_jobs.py writes only lines that pass it (read); new tests fail on the old runner (15) and on 3 broken forms; docs match.
- 2026-12-30, orchestrator: The line above is QA's own: one of three QA agents that built and reviewed none of the batch, each in a checkout of its own at 38e95653 (the commit its line names is this ticket's merge, which that tip holds). No must-fix and no should-fix. Its one note: the sentence in docs/WORKFLOWS.md that of a job's own settings the runner checks only the ROM reads loosely beside the new refusal (a job that adds fights must ask for the controlled mode); it goes into a documents follow-up. Its reading of two mode words on one line (the last one decides, as the ticket says) is kept. Closed on QA's word on the audit's branch; not yet on dev.
- 2026-12-30, the orchestrator: review to complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev
