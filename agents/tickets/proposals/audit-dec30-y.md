# The orchestrator, the audit of Dec 30: found by QA of TLS-137 and of DOC-027

## The queue gives no START to a job whose kind is held to `dev` and whose commit `dev` does not hold
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: QA of TLS-137, Dec 30, at `3ea38f80`, in made-up repositories: with the `commit:` settings on `dev` and a job commit that carries the `run_job.py` from before TLS-137, a `targeted-play` job at a commit that no remote branch held ended "done" on a slot; by reading `agents/orchestrator/scheduler.py`, neither `add` nor `plan` looks at whether `dev` holds a job's commit, so such a job gets a START and a session is paid for before the machine refuses
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/lost-slot.json
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json; python3 agents/orchestrator/reference.py --check

### What
Since TLS-137 a pool slot runs a job only on a commit that `dev` holds, unless the job's kind says `commit: any`.
The rule lives in `run_job.py`, and a pool machine runs the `run_job.py` of the job's own commit (the script
holds the checkout's sources to that commit). So the rule is applied by the very commit it is meant to judge: a
commit cut before the rule carries a script without it, and a slot would run a players job or a simulator job at
such a commit. The queue itself, which only the orchestrator writes and which always runs from the `dev`
checkout, does not look: it gives the job a slot, a session is started and paid for, and only then does the
machine refuse (a new commit) or run the job (an old one).

### Expected outcome
A job of a kind that says `commit: on dev` (or says nothing) whose commit `dev` does not hold never gets a slot:
the queue says why, in one line, before any session is started. The machine's own refusal stays as the second
line of defence.

### Proposed change
- `plan` holds such a job, as it holds a job without the owner's yes, with a line that names the commit and the
  kind; `add` refuses it or takes it as held (the builder says which, and why).
- "`dev` holds it" is asked of this repository only, without a network: the commit is an ancestor of `dev` as
  the checkout that runs the queue has it. A commit the repository does not have is not held.
- `replay`, which plays a made-up queue with no repository, keeps working: say what it does for such a job.
- A job of a kind that says `commit: any` is planned as today, whatever its commit.
- Nothing that is held or refused today is planned afterwards.

### Accepted when
- New tests with made-up repositories and queues, failing without the change: a `sim-share` job at a commit off
  `dev` gets no START and the line names why; the same job at a commit on `dev` is planned as before; a
  `gate-part` job at a merge commit off `dev` is planned as before; a kind that names no `commit` is held like
  `on dev`.
- The existing tests pass unchanged, and the replay of `lost-slot.json` prints what it prints today.
- The orchestrator's five live jobs are not touched: every run is on a made-up queue.
- `docs/WORKFLOWS.md`, "Jobs and locks", says where the rule is applied (the queue first, the machine second)
  and names the limit that is left, if one is (the writer's, at the merge).

## The reviewer's role file says which verdict a change outside the ticket's paths gets
team: docs
owner_team: documentation
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of DOC-027, Dec 30, at `96c06d89`: the new sentence on `fix` in `.claude/agents/code-reviewer.md` covers what is to be put right inside the ticket's paths and what lies outside them as a note for the merge; step 3 of the same file calls a change the builder made outside the ticket's paths "a finding" and names no verdict for it
paths: .claude/agents/code-reviewer.md
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py; python3 agents/tickets/ticket.py log --help

### What
DOC-027 made the reviewer's file name the three verdict words the ticket tool takes. Two cases look alike and
get different answers in practice: a document or a generated page outside the ticket's paths that the change
makes untrue (a note for the merge, never `fix`), and a change the builder itself made to a file outside the
ticket's paths (the builder takes it out: `fix`). The file says the first and not the second.

### Expected outcome
A reviewer that finds a changed file outside the ticket's paths knows from its own role file which verdict to
give, without a brief having to say it.

### Proposed change
- One sentence in step 3 or step 6 of `.claude/agents/code-reviewer.md`: a file the builder changed outside the
  ticket's paths, which the ticket does not ask for, is `fix` (the builder takes the change out), unless the
  ticket's Log shows that the orchestrator allowed it.
- The head of the file (between the `---` lines) is not changed.

### Accepted when
- The sentence is there, in the file's own short words, and agrees with what `agents/tickets/README.md` says
  about `paths`.
- `python3 agents/orchestrator/check_config.py` prints three lines, each ending "0 faults"; the head of the role
  file is byte for byte what it was.
