# The orchestrator, the audit of Dec 31: two follow-ups from the reviews of TLS-222 (the lock script) and TLS-216 (the spending approval)

## The lock script: four small points its two reviewers left as notes
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the two reviews of TLS-222 (Dec 31; its Log, and the reviewers' findings as the orchestrator stored them with the audit's records): in `agents/orchestrator/locks.py`, `run()` calls `leave(job, child.pid if rest else None, ...)`, so a holder kept only for detached or outlived programs has the session that `bind()` recorded written over with nothing, where the script before TLS-222 kept it (read from the diff, the race not reproduced); `of_this_folder()` lets an outer `MONOTYPE_JOB_LOCKS` outrank a job's own `MONOTYPE_LOCKS`, so an older `run` started inside a new job has its starting shells judged to be of the outer folder (shown with one made-up shell: counted before, not counted now); the opening text's sentence that begins "Without such a program, a session whose first" says more than the code if read alone (the command's own session is still counted by its number without a mark); `living()` prints "could not stop all that was left of the job" for a holder held only by what outlived a session, where nothing is tried (the second reviewer's probe printed it for two such states)
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job

### What
TLS-222 was accepted with four notes that change no verdict of today's jobs. Two are about what the script
remembers or counts in a narrow case, two about its own words. Left as they are, a later reader of a lock's
record or of the script's lines can be told something that is not so.

### Expected outcome
A holder's recorded session is written over only when a session is given. A job's own lock folder decides
which starting shells are its own, also when it runs inside another job. The opening text says which sessions
its sentence means. The line for a holder that is only outlived says that nothing was tried, and why.

### Proposed change
`agents/orchestrator/locks.py`: `leave()` keeps the recorded session when it is given none; `of_this_folder()`
reads the job's own folder first; one sentence of the opening text; the wording of the one line of `living()`.
One test for each of the first two points in `test_locks.py`. No signal is sent that is not sent today, and no
holder that is held today is read as gone.

### Accepted when
- The two new tests fail on the script before and pass after; the script before against the script after over
  made-up holders (as TLS-222's builder and reviewers did): no state changes its verdict but the two named.
- No new signal: a try with a shell and a program left behind by a killed `run` ends as it does today.
- The documents that quote the changed line (`docs/ops/how-to/11-triage-a-failed-lock.md`,
  `docs/ops/reference/lock-states.md`) are named for the writer, with the old and the new words.

## A kind that starts the simulator another way cannot stand beside a spending approval with no end day
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the review of TLS-216 (Dec 31; its Log): in `agents/orchestrator/job_auth.py`, `simulates()` knows a simulator's kind by its group or by a word of its `start` that is the simulator's path, and `endless()` rests on it; the reviewer's made-up kinds that start `python3 -m agents.sim.sim`, or `bash -c` with an open `rest`, were taken as script-only checks beside `no end day` (`endless` returned True for both). No kind of `agents/config/resources.yaml` does this, and adding one is a change of a guarded file that needs a second party's word
paths: agents/orchestrator/job_auth.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_sim_jobs test_run_job; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py

### What
Since TLS-216 the spending approval may carry no end day when every kind it names is a script-only check. The
script that decides what a script-only check is reads the simulator's path as a word of the kind's command. A
kind written later that reaches the simulator as a module, or through a shell that takes its command from the
job, would not be seen as a simulator's kind.

### Expected outcome
A kind whose command can start the simulator in any spelling the settings allow, or that hands a shell an open
command, is not a script-only check: it cannot stand beside `no end day`, and a job of it needs the owner's
own yes like every simulator job.

### Proposed change
`agents/orchestrator/job_auth.py`: `simulates()` also knows the module's spelling of the simulator, and
`endless()` refuses a kind whose `start` is a shell that reads its command from `rest`. Tests with made-up
kinds for both. Every kind of today's settings keeps its verdict. It makes a refusal stricter and changes no
rule the owner set.

### Accepted when
- The made-up kinds of the review are refused beside `no end day`, each by a test that fails on the script
  before.
- Every kind of `agents/config/resources.yaml` gets the same verdict from the script before and after, and the
  settings check prints 0 faults.
