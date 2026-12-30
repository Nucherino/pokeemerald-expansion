# The orchestrator, the audit of Dec 30: found by QA of nine merged tool fixes and by the reviewers of TLS-154 and TLS-129

## The evidence check: a stored file on disk that cannot be read, and the guides' line for an unreadable packed-refs
team: tools
owner_team: engineering
priority: normal
size: small
seen: 2
needs_owner: no
evidence: QA of TLS-183, Dec 30, at `0f5d5bf5`, in made-up clones: a stored file, a closed ticket or a folder of a saved run on disk with no read permission ends `tests/evidence_check.py` in a traceback with exit code 1 (`CalledProcessError ... git hash-object`, `PermissionError ... game.sav`), old script and new alike, while the script's opening text and `docs/WORKFLOWS.md` say a file the check has to compare and cannot read is "not run" (3); a `packed-refs` with no read permission prints the shallow-clone line (3), and `git fetch --unshallow`, which that line advises, fails in a complete clone, while guides 13 and 15 say the line says "Put that right"; a named pipe where a compared loose object or `.git/HEAD` stands still hangs the check
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, docs/ops/how-to/13-verify-a-rounds-evidence.md, docs/ops/how-to/15-verify-a-frozen-surface.md
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
TLS-183 made the evidence check end with "not run" (exit code 3) where git cannot give it a file to compare.
QA found three places where what is written is more than what the script does. A stored file on disk that the
check may not read ends in a traceback with 1, not in "not run": that fails closed, and it was so before, but
the opening text and the documents say otherwise. Two how-to guides name the wrong line for a `packed-refs`
that may not be read. And the limit on hanging names only a symbolic ref that leads to a pipe, while a pipe in
place of a compared loose object or of `.git/HEAD` hangs the check too.

### Expected outcome
Every sentence about the check's "not run" lines is true of the script: in its opening text, in
`tests/README.md`, in `docs/WORKFLOWS.md` and in the two guides. A file on disk that cannot be read ends the
check with one line that names the file, not with a traceback.

### Proposed change
- A stored file, a closed ticket or a folder on disk that the check has to read and may not: "not run" with 3
  and one line that names the first such path, or a failure with 1 and such a line; the builder says which and
  why, and nothing that fails today may pass.
- The opening text and `tests/README.md` name the pipes that still hang the check (a compared loose object,
  `.git/HEAD`), or the check no longer hangs on them.
- Guides 13 and 15: the sentence for a `packed-refs` that may not be read says what the script prints (the
  line that speaks of a shallow clone, whose advised fetch fails in a complete clone), and "Put that right" is
  named for the case that prints it (a folder of refs that may not be read).
- No case that ends with 1 today ends with 0.

### Accepted when
- New tests in `tests/tools_check.py`, in made-up clones as its class Evidence builds them, each failing
  without the change: a stored file, a closed ticket and a saved run's folder that may not be read (skipped
  with a reason where the test runs with rights that read everything).
- A reviewer runs each changed sentence of the documents against the script in a made-up clone.
- `python3 tests/tools_check.py` passes; `python3 tests/evidence_check.py` says 0 changed or missing.

## The ticket check names an archived ticket it cannot read, and goes on
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-138, Dec 30, at `0f5d5bf5`, in a made-up tickets folder: one byte 0xff added to an archived ticket; the check before TLS-138 printed `TLS-003-done.md: its fields are not ...` and `3 tickets, 1 faults`; the check now prints nothing on its output and `refused: 'utf-8' codec can't decode byte 0xff in position 1114`, names no file, gives no count, and does not report a wrong `BOARD.md` beside it; a folder named like a ticket does the same; exit code 1 in every case (`unread_builders` calls `body_of` on every archived file, `agents/tickets/ticket.py` line 799)
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets; python3 agents/tickets/ticket.py check

### What
Since TLS-138 `ticket.py check` reads the Log of every archived ticket. An archived ticket that is not UTF-8
(a file cut in the middle of a character, as the owner's PC with its faulty RAM can leave one), or a folder
named like a ticket, now ends the whole check in one line `refused:` that names no file; the other faults of
the same run are not printed. The exit code is still 1, so nothing passes, but the line no longer says what to
look at, and `agents/tickets/README.md` says the check names a header that cannot be read.

### Expected outcome
`check` names every ticket file it cannot read as one fault with the file's name, counts it, and still prints
the other faults and the count line.

### Proposed change
- The reading of an archived ticket's Log in `check` treats a file that cannot be read as text, or that is not
  a file, as a fault of that file, as the reading of the fields already does.
- The same for an open ticket's file, if a test shows the same end there.
- `agents/tickets/README.md`: the sentence on what `check` names is true of the script.
- Nothing that is a fault today passes.

### Accepted when
- New tests, each failing without the change: an archived ticket with a byte that is not UTF-8; a folder named
  like a ticket in the archive; each with a wrong `BOARD.md` beside it: both faults are printed, with the count
  line, exit code 1.
- The existing tests pass unchanged; `python3 agents/tickets/ticket.py check` on the repository: 0 faults.

## The interviewers' cost rows record the time in UTC
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the review of TLS-154, Dec 30, at `9dbe55eb`, and its second look at `c3d0b9d2`, read from the code and not run under another time zone: `agents/players/interview.py` writes `time.strftime("%Y-%m-%d %H:%M")`, the machine's local time, into `agents/results/interview_cost.csv`; `agents/orchestrator/aggregate.py` (`minute_of`, the bounds of `tokens_of`) compares those rows with the games' `started` and `ended`, which are UTC and end in `Z`; on a machine that is not set to UTC a round's own calls near its start or after its end are left out or let in wrongly, and the gap that counts them gives the wrong reason
paths: agents/players/interview.py, agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py, tests/tools_check.py
tests: cd agents/orchestrator/tests && python3 -m unittest test_aggregate; python3 tests/tools_check.py; python3 agents/orchestrator/aggregate.py r4 --check

### What
A round's manifest totals the interviewers' tokens from the rows whose time lies between the round's first
start and its machine's last end (TLS-154). The games record those times in UTC. The interviewers' script
writes its rows in the machine's local time, with nothing that says so. The cloud machines are set to UTC, so
today both agree; the owner's PC is not a cloud machine.

### Expected outcome
A new row of the interviewers' table carries a time that names its zone (UTC, ending in `Z`, as the games
write theirs), and the manifest compares like with like. A row in the old form is counted as before and a gap
says that its time names no zone.

### Proposed change
- `interview.py` writes the time of a new row in UTC, in the form the games use. No row that is already in a
  table is rewritten, and the script is not run for this ticket: its change is tried with a stand-in for the
  model's call, as `tests/tools_check.py` tries the players' other scripts.
- `aggregate.py` reads both forms; where a round's interviewer rows are in the old form, a gap says that
  their times name no zone.
- No stored table and no stored manifest changes; `aggregate.py r4 --check` prints what it prints today.

### Accepted when
- New tests, each failing without the change: a row in the new form on a made-up machine whose zone is not
  UTC is compared rightly with the games' times; a row in the old form is counted and named in a gap.
- A test with a stand-in shows the form of the row `interview.py` writes; nothing real is started.
- `python3 tests/evidence_check.py` says 0 changed or missing.

## A players job that fails at its start: whether the queue tries once more, and what the second try may meet
team: tools
owner_team: engineering
priority: high
size: normal
seen: 2
needs_owner: yes
evidence: the review of TLS-129, Dec 30, at `5c6182cc`, read from the code and not reproduced (no players job may run): since TLS-129 `agents/players/fleet.sh play` ends with a failure when the batch refuses or its launcher is not running after the wait, and `run_job.py` then records the job as failed; `agents/config/resources.yaml` gives the kinds `targeted-play` and `fleet-share` `retries: 1`, so the queue gives such a job one more try, through the same check of the owner's approval (`agents/orchestrator/job_auth.py`); `agents/players/playthrough.py` starts its sessions without a session of their own (about line 310), so sessions of a launcher that died may outlive it, and the second try starts the games by their names again; `job_auth.py`'s own text says a job started again on a machine that has not put its games back plays them from the start, a second time
paths: agents/config/resources.yaml, agents/players/fleet.sh, agents/players/batch.sh, agents/players/fleet_machine.md, tests/tools_check.py, docs/WORKFLOWS.md
tests: python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest test_scheduler

### What
Before TLS-129 a players job whose games never started was recorded as done, and nothing was tried again.
Now it is recorded as failed, which is true, and the queue's rule for the two players kinds gives it one more
try. That try passes the same check of the owner's approval and may start the games' sessions again. In one
narrow case the first try's sessions are still running when it does: a launcher that died after it had started
them. Then one game could have two sessions, and each costs tokens. No players job can start today: none is
authorized and players are closed. The rule is the owner's to set before the first round, because it decides
whether a paid job may be started twice without a person looking.

### Expected outcome
The owner has decided what the queue does with a players job that failed at its start, and the scripts do
that: either no second try without a person's word, or a second try that first makes sure no session of the
job's games is still running.

### Proposed change
One of these, on the owner's word:
- The two players kinds get `retries: 0`: a failed players job stops, a ticket is opened, and the orchestrator
  looks before anything is started again.
- The kinds keep `retries: 1`, and the play line refuses to start while a session of one of the job's games is
  still running, with one line that names it.
- Nothing changes: the kinds keep `retries: 1` and the machine's brief tells whoever reads it to look for
  sessions left behind.

### Accepted when
- The owner's choice is recorded on this ticket with its date.
- For the first two: tests with stand-ins in `tests/tools_check.py` and a made-up queue, each failing without
  the change; nothing is started by the tests; no line that reads the owner's approval is loosened.
- `docs/WORKFLOWS.md`, "Players", and the machine's brief say what the queue does.

## Two sentences of `docs/WORKFLOWS.md` that QA found inexact
team: docs
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-178 and TLS-138, Dec 30, at `0f5d5bf5`: `docs/WORKFLOWS.md` line 785 ("The seat probe") says a stranger's object inside a larger one is not seen, but `gives_the_object` returns True for a larger object with one field (`{"result": obj}`) and a made-up stranger answering so gave `answers_naming_no_seat=1`, while a larger object of two or more fields is not seen; line 287 says any other file in `agents/tickets/` also asks for the settings check and the orchestrator's tests, but a `.md` file directly in `agents/tickets/open/` or the archive that is not a ticket asks for the always-run checks only (`ticket.py check` faults such a file, so no push passes with it)
paths: docs/WORKFLOWS.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check

### What
QA of the merged batch tried the documents' new sentences against the scripts and found two in
`docs/WORKFLOWS.md` that say a little more or less than the code does. Neither hides a way past a check: the
seat probe errs towards a fault, and the ticket check still faults a file in the tickets' folders that is not
a ticket.

### Expected outcome
Both sentences say what the scripts do.

### Proposed change
- "The seat probe": a stranger's object inside a larger object of two or more fields is not seen; inside a
  larger object of one field it is.
- "Which checks for which change": the row for the tickets' files says which files of `agents/tickets/` ask
  for the always-run checks only (every `.md` directly in the open folder and the archive, the board and the
  closed list) and that the ticket check faults one that is not a ticket.
- The writer reads the rule in `agents/config/test-routing.yaml` and `gives_the_object` in
  `agents/orchestrator/seat_probe.py` and tries each sentence before writing it.

### Accepted when
- A reviewer that did not write them tries both sentences against the scripts in made-up folders.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.
