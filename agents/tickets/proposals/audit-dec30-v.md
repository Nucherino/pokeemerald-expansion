# The orchestrator, the audit of Dec 30: follow-ups from QA of DOC-022 and from the documents' pass of TLS-171

## A job's record names the commit whose files its command read
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: QA of DOC-022 at 625ec4aa (its Log, Dec 30): in made-up repositories, with `SOURCES` taken from the script, a branch ahead of the job's commit only in `docs/x.md`, `.claude/settings.json`, `.claude/agents/coder.md`, `CLAUDE.md` or `agents/tickets/open/X.md` passes the comparison (it returns 0); the orchestrator read `agents/config/resources.yaml` (the commands of the kind `script-check`) and `run_job.py` (the record's `commit` is the job's)
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/WORKER.md
depends_on: TLS-137
tests: python3 -m unittest agents/orchestrator/tests/test_run_job.py; python3 tests/docs_check.py

### What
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

### Expected outcome
The commit in a job's record is the commit whose files the job's command read, for every kind of job. A session's
branch that is ahead of it where the command reads is refused with one line that names the first such file, or
the command is run on the job's commit itself.

### Proposed change
One of these, the orchestrator decides which when the ticket is given to a builder (the choice changes what a
pool machine's brief has to say, and a slot's branch is used again and holds its earlier records):
- A kind of job names what its commands read beyond the list (a setting of the kind, read by `this_checkout`),
  and `everything` is one such word; or
- for a kind that starts no emulator and needs no built ROM, the command runs in a checkout of the job's commit
  that the job runner makes for it and removes afterwards.
Either way the brief's sentence in step 2 says what the comparison then covers, in the script's own words.
Nothing that is refused today runs afterwards.

### Accepted when
- A test in a made-up repository for each place named above: a branch ahead of the job's commit only there, a job
  of the kind `script-check` whose command reads it: refused, or run on the job's commit, and never recorded for
  a commit whose files it did not read. Each test fails on the script as it is.
- A job that plays the game, on a branch ahead only in a document under `docs/`, still runs (the existing tests
  pass unchanged).
- The brief's sentence is true of the script; `python3 tests/docs_check.py` finds nothing.

## The reviewer's role file names the verdicts the ticket tool takes
team: docs
owner_team: documentation
priority: low
size: small
seen: 2
needs_owner: no
evidence: the documents' pass of TLS-171 (its Log, Dec 30: the writer's note and the reviewer's note): `.claude/agents/code-reviewer.md` line 18 says "a verdict (accept, accept with fixes, reject)"; `python3 agents/tickets/ticket.py log --help` takes `--verdict` accept, fix, reject, ready or not-ready
paths: .claude/agents/code-reviewer.md, .claude/agents/qa-release.md
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py

### What
Since TLS-171 the ticket tool writes a reviewer's verdict in a fixed form with one of three words: `accept`,
`fix`, `reject`; QA's are `ready` and `not-ready`. The reviewer's role file still asks for "accept, accept with
fixes, reject". A reviewer that answers "accept with fixes" gives a verdict the tool has no word for, and the
orchestrator has to decide which of the two it meant.

### Expected outcome
A reviewer and QA answer in the tool's words, and a finding outside the ticket's paths (a document, a page that
a script writes) is named without making the verdict `fix`.

### Proposed change
- `.claude/agents/code-reviewer.md`: the verdict is `accept`, `fix` or `reject`, as the ticket tool names them;
  `fix` is for something inside the ticket's paths, and what lies outside them is named as a note for the merge.
- `.claude/agents/qa-release.md`: the verdict is `ready` or `not-ready`, if the file names other words today.
- Only sentences of the files' text change: no line of their heads (name, tools, model, effort).

### Accepted when
- Both files name the tool's words, and `python3 agents/tickets/ticket.py log --help` shows the same words.
- `python3 agents/orchestrator/check_config.py` prints three lines that end `0 faults`.
