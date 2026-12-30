---
id: TLS-203
team: tools
owner_team: engineering
title: A top-up's earlier rows come with their settings, and the same rows are one work
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by the reviewers of TLS-151
evidence: the review of TLS-151 (`00f542df`) and the review of its documents (`d1a6f53a`), each by reading the code and by runs in made-up rounds: `run_job.py` (`put_earlier`) copies the rows of the earlier result files and not the `.json` that lies beside each (the settings the simulator wrote for them: the ROM, the simulator's version, the switches), so the simulator's own stop for 'had other settings' does not fire for the copied rows; in played mode a fight's key holds no `config`, so a hand-written played-mode job with `builds_on` counts rows of another ROM as fought and does not fight them (the planner `sim_jobs.py` writes controlled lines only, where such rows are fought again); the same rows stored packed and plain have two sha1 and count as two works (a made-up queue printed 'same rows packed and plain: both queued'); rows of two earlier files that both hold a fight are stored twice (counted once by the readers)
depends_on: -
paths: agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py
assignee: coder-134
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_run_job test_scheduler test_sim_jobs; python3 tests/evidence_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
Since TLS-151 a simulator job in the queue can name earlier result files of its round, and the job runner writes
their rows where the job writes, so that the simulator fights only what is missing. The rows travel without the
settings they were fought under. A job that tops up results of another ROM or of other switches is therefore not
stopped by the simulator's own check: in controlled mode it fights those cells again and stores both in one file,
which `agents/sim/README.md` says a file never holds ("A CSV takes one config only"); in played mode it takes the
other ROM's fights as its own. Nothing of this can happen without the owner's yes for a simulator job, and no such
job has run. It is a fault in how balance numbers would be put together, found before the first one.

## Expected outcome
A top-up whose earlier rows were fought under other settings than the job's does not start: one line says which
file and which setting differ, before anything is written. The same rows are the same work whether they are stored
packed or plain. The simulator's files are not changed.

## Proposed change
- `run_job.py`: each named earlier file must have its settings file beside it (the `.json` the simulator writes),
  held by the job's commit like the result itself; the settings of all named files must agree with each other in
  what the simulator compares (the builder reads `agents/sim/sim.py` for which keys those are and changes nothing
  there); the first one is written beside the job's `--out`, so that the simulator's own stop fires when the job's
  settings differ. A missing or differing settings file refuses the job before anything is written.
- `scheduler.py`, `same_work`: the sha1 of a named file is taken of its rows as unpacked, so that packed and
  plain are one work (or the builder shows why the stored bytes must stay, and the document says that two jobs
  can then fight the same new fights).
- Rows that two earlier files both hold: written once, or left and said: the builder says which and why.
- The opening text of `run_job.py` says what is true of controlled and of played mode.
- No file under `agents/sim/` and no stored result changes. No simulator is run: every try is a made-up round.

## Accepted when
- New tests, each failing without the change: earlier rows whose settings name another ROM refuse the job with
  nothing written; earlier files whose settings differ from each other refuse it; a job whose earlier files agree
  runs and its folder holds the settings beside the rows; the same rows packed and plain are refused as the same
  work (or the documented alternative).
- The tests of TLS-151 pass unchanged; `python3 tests/evidence_check.py`: 0 changed or missing.
- `git diff` over `agents/sim/`, `agents/config/` and `agents/orchestrator/job_auth.py` is empty.

## Decided
2026-12-30: complete. QA: ready at ec07588b, no must-fix; the merge reviewer accepted at the same commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ag.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that two reviews of TLS-151 found, of the kind the owner's answer O27 names (it only adds refusals to the job runner and changes no rule of the gate); filed after that answer and approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them (page 3 of the questions); its paths name no frozen surface of the audit: no file under agents/sim/ (the simulator is read, not changed), no calibration data, no saved game, no stored result, not .claude/settings.json; no simulator is run. It is built before the queue's other open tickets, because it concerns how balance numbers would be put together.
- 2026-12-30, the orchestrator: assignee set to 'coder-134' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-134: TLS-203 built (afd4da06): run_job.py asks for the settings file beside each earlier result, refuses another ROM or differing settings before writing and copies the first beside --out; scheduler.py counts packed and plain rows as one work; 7 new tests pass and fail on the base; the TLS-151 fixture now stores settings files. Three-file run: 151 tests, 2 known load failures (also on the base), to rerun quiet; settings, docs and evidence checks clean. Open: in played mode only the ROM of the job's own settings is checked.
- 2026-12-30, code-reviewer: verdict accept for commit afd4da0623a4547ff641b27f8a18951ba316a7da: Review of TLS-203 (afd4da06): accept. The new tests fail when the change is broken and only refusals were added; follow-ups are the played-mode settings gap, the documents, and a rerun of two load-dependent tests on a quiet machine.
- 2026-12-30, coder-135: Fix pass: the reviewer's one should-fix (a played-mode top-up with other skill, seed or levels still runs) is left open as a question, since closing it needs a refusal the ticket does not ask for; no file changed, still afd4da06; TopUp and TopUps 15 OK, docs and evidence checks clean; 151-test run has the 2 known load failures, not yet passed on a quiet machine.
- 2026-12-30, code-reviewer: verdict accept for commit afd4da0623a4547ff641b27f8a18951ba316a7da: TLS-203 re-review at afd4da06: accept. The played-mode should-fix is left open on purpose, with no new commit, and needs a follow-up decision. The new tests fail on the base and pass on the branch. Two known load-dependent tests did not pass here at load about 11.
- 2026-12-30, doc-keeper-80: Documents of TLS-203 (a6da8f32): docs/WORKFLOWS.md, 'Balance' (the settings files must be in the commit; run_job.py refuses the job without them, sim_jobs.py does not check them) and 'Jobs and locks' (the same work: by the sha1s as stored or unpacked; the builds_on bullet: the new refusals, the settings file beside --out, the controlled and the played mode); docs/ops/reference/lock-states.md: one row for the settings file. Left out on purpose: 'a later try of it is refused' for the played mode (it holds only while the earlier settings file is still there). Claims come from reading run_job.py, scheduler.py, sim.py and sim_jobs.py; no test, no made-up run and no simulator was run. Open: a played-mode job with another skill, seed or levels file still runs on the earlier rows.
- 2026-12-30, code-reviewer: verdict accept for commit a6da8f32fc240633fcc8d71941d412c5a6fff3ae: Review of the documents of TLS-203 at a6da8f32: accept; the changed sentences of WORKFLOWS.md and lock-states.md match the code, TopUp (12) and TopUps (3) tests and the document checks pass, notes only.
- 2026-12-30, orchestrator: The six lines above: the builder's own (coder-134), the reviewer's own (accept at afd4da06, one should-fix about the played mode), the second coder's own (coder-135: it left that finding open on purpose and changed nothing, because closing it takes a refusal this ticket does not ask for and the made-up top-ups of TLS-151's tests name no mode), the reviewer's own second look (accept at afd4da06; the finding still open, for a decision), a line the orchestrator put together from the document writer's report (the writer gave no line of its own; every clause is the report's), and the documents' reviewer's own (accept at a6da8f32; it tried the sentences in made-up repositories). The orchestrator's decision on the open finding: filed as TLS-206 (a top-up is refused unless it runs in the controlled mode) and approved under the owner's answer O29, since it adds one refusal and changes no rule; this ticket closes without it, as both reviews accept. Merged as ONE commit on the audit's branch, 4edf9a110d56688ac146c7d66a0f38fb50c03d65: both commits applied cleanly; run_job.py, scheduler.py, the two test files and the lock states' page are the same there as at a6da8f32 (git rev-parse of each); docs/WORKFLOWS.md, which is not among this ticket's paths, also holds what TLS-177 and TLS-202 changed since this ticket's base. The orchestrator read the whole change of run_job.py. On the merged state, by the orchestrator: test_run_job, test_scheduler and test_sim_jobs 'Ran 151 tests in 372.074s' 'FAILED (failures=1, errors=1)': the two tests of TLS-127's list that depend on the machine (the players' job's bound of 20 seconds; the simulator job that waits 120 seconds for a free emulator while the landing's four play), which fail the same way without this change; they are run alone when the landing's check has ended. reference 0 differ; docs_check clean; check_config three times 0 faults; evidence 0 changed or missing; scheduler.py status reads the real queue as before (5 jobs, 5 done). Notes passed on: the planner's own text (sim_jobs.py) to TLS-194; 'sim.py does not fight what it finds in the --out' is a little wide (a row that ended in a timeout is fought again) and the sentence that a row held by two named files is written twice was not taken into the page: both to DOC-031. Left as a note: only the first named file's settings file is copied; the key-list test guards the keys of settings_of only. The guards approvals and test-folders need a second party's word at the landing: QA of the next batch gives its sentences.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, code-reviewer: verdict accept for commit ec07588b2312fe181e1c6c413d3648307c3638d1: Merge review of TLS-203 at ec07588b: accept. Only change since a6da8f32 is TLS-198's added test in test_scheduler.py; run_job.py, scheduler.py and test_run_job.py are unchanged; 152 tests of the three files OK; docs, reference, config and evidence checks clean.
- 2026-12-30, orchestrator: The line above is a reviewer's own (the code-reviewer seat; an agent that built and wrote none of this batch; 106,060 tokens for both tickets): the merge review at the batch's tip, asked for because merges of later tickets changed files under this ticket's paths after its own reviewer's verdict. It read every changed line of those files between the reviewed commit and the tip and ran the ticket's own claims again there. QA reads the same commit.
- 2026-12-30, qa-release: verdict ready for commit ec07588b2312fe181e1c6c413d3648307c3638d1: QA of TLS-203 at 4edf9a11: ready; old against new in made-up repositories (30 cases): nothing refused before runs now, jobs without builds_on behave as before, packed and plain rows are one work; the 7 new tests fail on the old scripts (27 failures, 4 errors); notes only.
- 2026-12-30, orchestrator: The line above is QA's own (the QA seat; an agent that built and reviewed none of this batch, in a checkout of its own at `ec07588b`; the three QA agents of the batch used 743,452 tokens together): ready, no must-fix, no should-fix. Its three notes: the opening text of run_job.py says a later try of a played-mode top-up is refused, which holds only while the earlier try's settings file is there (TLS-206, accepted and being merged, refuses such a top-up altogether); where the second of two writes fails, the first file stays and the job is refused, which a later try accepts; and old against new in 30 cases only adds refusals. The first two go to the builder of TLS-143, whose paths hold run_job.py. The reviewer's word for this commit is the merge review above. Closed on these.
- 2026-12-30, the orchestrator: review to complete. QA: ready at ec07588b, no must-fix; the merge reviewer accepted at the same commit
