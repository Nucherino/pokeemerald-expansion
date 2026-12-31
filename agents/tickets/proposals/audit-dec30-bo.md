# The orchestrator, the audit of Dec 31: three notes of the last landing's second readers

## A run whose lock record could not be written does not end with the command's own 0
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: The second reader of the guard `gate` at the audit's last landing (Dec 31; QA, range 531e5929..d0984785), a note in its own words: "A run that was 127 or a traceback on dev can now exit 0 when the lock record fails after the command started and the command has already ended. The exit code is the command's real one, and it needs a disk or holders-file fault plus a command that ends first (possible while bind waits up to 30 s for the guard). No earlier QA sentence names it. It does not stop the push; a follow-up ticket could decide whether it should be 2." It tried the old script against the new in made-up lock folders with `bind` made to wait 1 s and fail and the command `true`: the old one raised or ended with 127, the new one ended with 0. The line is in `run()` of `agents/orchestrator/locks.py`: `code = own if by_itself and not leaves else 2` (since TLS-127).
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/WORKFLOWS.md, docs/ops/reference/lock-states.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job

### What
Since TLS-127, `run()` of the lock script starts the command and then writes the holder's record. When that
record cannot be written (a damaged holders file, a full disk) and the command has already ended by itself, the
run returns the command's own exit code, 0 included. Before TLS-127 such a run ended with 127 or with a
traceback. So a check or a job whose lock was never recorded can be recorded as passed (`pre_push.py`) or as done
(`run_job.py`). It needs a fault of the disk or of the holders file, and a command that ends before the writing
gives up.

### Expected outcome
A run whose lock record failed never ends with 0: its result is counted neither as a pass nor as done.

### Proposed change
In that branch the run returns 2 whatever the command returned, and its line says so. A test in a made-up lock
folder with the writing made to fail and a command that ends with 0. The pages that describe the lock script's
exit codes say it. This is a new refusal of a tool that people use, so it waits for the owner (the owner's rule
for follow-up tickets, Dec 30).

### Accepted when
- The new test fails on today's script and passes on the changed one.
- The orchestrator's tests pass, and a second party gives its word for the lock script at the push (guard `gate`).

## The lock script says what it cannot do where the system has no process handles
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: The second reader of the guard `gate` at the audit's last landing (Dec 31; QA, range 531e5929..d0984785), in its own words: "Where os.pidfd_open fails (a kernel before 5.3, says the file) nothing is signalled, so a kind's time limit, a players job's too, no longer stops the command there. The lock stays held. Read from the code, not tried." The function is `signalled()` of `agents/orchestrator/locks.py` (since TLS-127); its own comment says: "Without such handles (a kernel before 5.3) nothing is signalled at all."
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/WORKFLOWS.md, docs/ops/reference/lock-states.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job

### What
Since TLS-127 the lock script stops a program only through a process handle, so that a process number given out
again is never signalled. Where a system has no such handles, nothing is signalled at all: a kind's time limit, a
players' job's too, no longer stops the command there, and the lock stays held. The cloud machines of this audit
have such handles; a machine with an older system is not known to be in use.

### Expected outcome
The limit is not met by surprise: either a job is refused at its start where the handles are missing, or the
limit is written where the lock script is described. The owner chooses.

### Proposed change
One of two, as the owner answers. A refusal: `run()` starts no job when the system gives no process handle for
the script's own process, and says why in one line; a test with that call made to fail. Or a sentence: `docs/WORKFLOWS.md`,
"Jobs and locks", says that on such a system a time limit stops nothing. The refusal is a new refusal of a tool
that people use, so the ticket waits for the owner.

### Accepted when
- With the refusal: the new test fails on today's script and passes on the changed one; the orchestrator's tests
  pass; a second party gives its word for the lock script at the push.
- With the sentence: it is in the page, and `python3 tests/docs_check.py` passes.

## The digest's pairing test fails, and no longer skips, when the interviewer's table of topics is missing
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: The second reader of the guard `test-folders` at the audit's last landing (Dec 31; QA, range 531e5929..d0984785), in its own words: "The new test keeps a skip for a missing TOPICS table, which interview.py now has: if the table were renamed, this pairing would be skipped, not failed. tools_check.py's Interviewer tests would still fail then." The test is `test_every_opener_of_the_interviewer_has_a_row` in `agents/orchestrator/tests/test_team_digest.py`: it calls `skipTest` when `agents/players/interview.py` holds no line that begins with `TOPICS`; the table is there since TLS-261.
paths: agents/orchestrator/tests/test_team_digest.py
tests: cd agents/orchestrator/tests && python3 -m unittest test_team_digest

### What
The test that pairs each opener of the interviewer with a row of the team digest was written before the
interviewer had its table of topics, and skips when the table is missing. The table is there now. If it were
renamed or taken out, the pairing would be skipped where it should fail.

### Expected outcome
The test fails when the table is missing.

### Proposed change
The skip becomes a failure with the same sentence. A test that fails where it skipped is a new fault of a check,
so the ticket waits for the owner (the owner's rule for follow-up tickets, Dec 30).

### Accepted when
- On a made-up copy of the interviewer without the table the test fails; on the real file it passes.
- A second party gives its word for the test folder at the push (guard `test-folders`).
