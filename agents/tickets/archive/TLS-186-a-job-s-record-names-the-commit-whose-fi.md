---
id: TLS-186
team: tools
owner_team: engineering
title: A job's record names the commit whose files its command read
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from QA of DOC-022 and from the documents' pass of TLS-171
evidence: QA of DOC-022 at 625ec4aa (its Log, Dec 30): in made-up repositories, with `SOURCES` taken from the script, a branch ahead of the job's commit only in `docs/x.md`, `.claude/settings.json`, `.claude/agents/coder.md`, `CLAUDE.md` or `agents/tickets/open/X.md` passes the comparison (it returns 0); the orchestrator read `agents/config/resources.yaml` (the commands of the kind `script-check`) and `run_job.py` (the record's `commit` is the job's)
depends_on: TLS-137
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/WORKER.md, agents/config/resources.yaml
assignee: coder-103
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_run_job.py; python3 tests/docs_check.py
tokens: 0
---

## What
`run_job.py` runs a job only in a checkout whose sources are those of the job's commit. Its function
`this_checkout` compares the list `SOURCES` between the job's commit and the checkout's last commit, and the
job's record then names the job's commit. The list holds what a job that plays the game runs or reads. It does
not hold everything a job of the kind `script-check` reads:
- `tests/docs_check.py` reads `docs/` and the documents at the root.
- `agents/orchestrator/check_config.py` reads `.claude/`.
- `agents/tickets/ticket.py check` reads the tickets' files.
- `tests/evidence_check.py` reads `agents/results/` and `agents/saved_runs/`.
- The orchestrator's own tests read the pages under `docs/ops/reference/` and `.github/workflows/`.

So on a session's branch that is ahead of the job's commit in one of those places the job checks the branch's
files, and its record says it checked the job's commit. No such job has been given to a pool slot: the queue is
empty, and no pool machine has run. The pool machine's brief (`agents/orchestrator/WORKER.md`, step 2) says the
comparison covers what "the job's command can run or read", which is more than the list holds for this kind.

## Expected outcome
The commit in a job's record is the commit whose files the job's command read, for every kind of job. A session's
branch that is ahead of it where the command reads is refused with one line that names the first such file, or
the command is run on the job's commit itself.

## Proposed change
One of these, the orchestrator decides which when the ticket is given to a builder (the choice changes what a
pool machine's brief has to say, and a slot's branch is used again and holds its earlier records):
- A kind of job names what its commands read beyond the list (a setting of the kind, read by `this_checkout`),
  and `everything` is one such word; or
- for a kind that starts no emulator and needs no built ROM, the command runs in a checkout of the job's commit
  that the job runner makes for it and removes afterwards.
Either way the brief's sentence in step 2 says what the comparison then covers, in the script's own words.
Nothing that is refused today runs afterwards.

## Accepted when
- A test in a made-up repository for each place named above: a branch ahead of the job's commit only there, a job
  of the kind `script-check` whose command reads it: refused, or run on the job's commit, and never recorded for
  a commit whose files it did not read. Each test fails on the script as it is.
- A job that plays the game, on a branch ahead only in a document under `docs/`, still runs (the existing tests
  pass unchanged).
- The brief's sentence is true of the script; `python3 tests/docs_check.py` finds nothing.

## Decided
2026-12-30: complete. QA found it ready on the merged state (`b2cd1cca`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-v.md.
- 2026-12-30, orchestrator: proposed to approved. A tool fix that adds no rule: the job runner's own rule (a job runs only where the sources are those of its commit) does not hold for one kind of job, and its record can then name a commit whose files were not read. Found by QA of DOC-022; the orchestrator read the kind's commands and the list. O27 (the owner, Dec 30): tool fixes that need no yes are built under the three-party rule. Until this ticket is complete no `script-check` job is given to a pool slot.
- 2026-12-30, orchestrator: Decided, as the ticket asks, when it is given to its builder: the first way, in its strict form. The kind `script-check` gets one setting in `agents/config/resources.yaml`, `reads: everything` (the comment above the kinds says what it means; a kind without it is compared as today). For such a kind `this_checkout` compares every tracked file between the job's commit and the checkout's last commit, not only the list `SOURCES`, and holds the whole checkout to have nothing changed and not committed and nothing new. Left out, as today: the queue's file and the list of authorized jobs. Also left out: the two folders the job runner writes its own records to (`agents/results/rounds/ROUND/jobs/` and `agents/runs/jobs/`), and there only files that the job's commit does not have (a record added by an earlier job on the same branch): a file there that the job's commit has and the checkout changed or deleted is refused like any other. The refusal is one line that names the first file that differs. Why not the second way (a checkout of the job's commit made for the run): half of the kind's commands read files the build writes (the check of the sets, the palettes, one test of the tools' check), which a fresh checkout does not have, and the ROM the runner has already held to the job's commit is the session's. Nothing that is refused today runs afterwards; a job that plays the game is compared exactly as today.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/WORKER.md, agents/config/resources.yaml' (it was 'agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/WORKER.md').
- 2026-12-30, orchestrator: Paths: `agents/config/resources.yaml` added for the one setting the decision names (`reads: everything` under the kind `script-check`, and one comment line above the kinds). That file is under the push gate's guard `approvals`: QA is asked for a second party's sentence on it. No other line of the file is the builder's to change.
- 2026-12-30, orchestrator: assignee set to 'coder-103' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-103: coder-103: `script-check` has `reads: everything`; run_job.py then refuses a checkout that differs from the job's commit in any tracked file, or holds anything uncommitted or new, naming the first file (records added under the two jobs/ folders excepted); 672f73aa; test_run_job 29 OK (the 6 new tests fail on 3c077eda's script), test_scheduler 72 OK, check_config/routing 61 OK, config, reference and docs checks clean.
- 2026-12-30, code-reviewer: verdict accept for commit 672f73aa877cfe843d1fce6e4d2e2f2ca13f30a9: 2026-12-30, reviewer: TLS-186 at 672f73aa accepted; it only adds refusals (nothing refused before runs now, the guard `approvals` file gains one setting and one comment line), the new tests fail on 3c077eda's script (27 failures), test_run_job 29 OK; notes only.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-103, `672f73aa`) and its reviewer's own (accept: `whole_checkout` can only refuse; the comparison of the list, the status, the results file and the ROM after it are unchanged and still run for every kind; the settings file gains one comment line and `reads: everything` under `script-check`, nothing else). Decided on the notes: (1) a file hidden from git by the checkout's own exclude list, or an edit marked assume-unchanged, is not seen, as the list's comparison never saw it: a limit, named in the documents. (2) Any committed file added under a round's `jobs/` folder or `agents/runs/jobs/` passes, whatever it holds: that is the exception the decision ordered. (3) A slot's branch that holds an earlier job's committed output outside those two folders (a check's record, a saved run, a result table) is refused for `script-check`: such a job needs a slot whose branch holds none, and the documents say so. (4) On a slot the rule holds only once `reads: everything` is on `dev` (a slot reads the kinds from `dev`) and for a job whose commit holds this script: until then no `script-check` job is given to a pool slot, and the handoff says so.
- 2026-12-30, code-reviewer: verdict accept for commit 7ac0fdc59b28e9a9ff90e40ed2dfcdb6889957e5: Review of the documents of TLS-186 at 7ac0fdc5: accept; the WORKFLOWS text matches whole_checkout and this_checkout and was tried in made-up repositories; test_run_job.py 29 OK, document checks clean; notes only (HANDOFF's condition is the orchestrator's).
- 2026-12-30, orchestrator: The line above is the documents' reviewer's own, about what a writer (doc-keeper-61) wrote on the integration branch `t/w3i`. Merged as `7ed9a17e` on the audit's branch with every file as reviewed (`run_job.py`, its test, the worker's brief and the settings file as at `672f73aa`; docs/WORKFLOWS.md 'Jobs and locks' as at `7ac0fdc5`) and the handoff's sentence, which is the orchestrator's: no `script-check` job goes to a pool slot before `reads: everything` is on `dev`, and then only to a slot whose branch holds no earlier job's committed output outside the two record folders. On the merged state: test_run_job, test_scheduler, test_check_config and test_routing together 166 tests OK; the settings check 0 faults; reference pages 0 differ. Two small gaps of the document (an edit marked skip-worktree; 'which the job's commit lacks') go to DOC-031. Noted for a ticket: the generated page of the queue's kinds shows neither a kind's `commit` nor its `reads`.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit b2cd1ccaa0686d9e9fab9ab9f85fe9b2fb080331: QA of TLS-186 at 7ed9a17e: ready; only adds refusals, the 6 new tests fail on 883a601c's script; should-fix: HANDOFF omits that a job's commit must hold this run_job.py (older script ran exit 0 on a branch ahead in docs/ with the setting on dev).
- 2026-12-30, orchestrator: The line above is QA's own (in a checkout of its own at `b2cd1cca`): ready, no must-fix; one should-fix in the handoff, which is the orchestrator's sentence: it left out that the job's commit must itself hold the `run_job.py` that reads the setting (an older script at the job's commit compares the listed files only, even with the setting on `dev`). The orchestrator corrects the handoff in a commit of its own. QA's notes: three more things the comparison does not see (a new file hidden by the account's own excludes file, a mode change where the checkout ignores modes, a new empty folder) go to DOC-031; nothing checks the setting's key or word before a machine does (a misspelt key is the old comparison in silence; a wrong word is refused only on the machine) goes to TLS-194's builder.
- 2026-12-30, orchestrator: review to complete. QA found it ready on the merged state (`b2cd1cca`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change
