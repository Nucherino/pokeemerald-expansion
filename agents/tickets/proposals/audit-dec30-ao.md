# The orchestrator, the audit of Dec 30: from the writing and the review of DOC-030

## The pool machine's brief sends no message: its branch is the report
team: docs
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: DOC-030's Log (Dec 30): its first writer and its reviewer each named `agents/orchestrator/WORKER.md`, step 6 ("Report once to the session that created you (`send_message`, session_id `@parent`)"); the ledger of the audit, section 10, 11:37 to 12:52: the five check machines' reports by message did not arrive (each waited in its own session for a permission), and the orchestrator read their branches
paths: agents/orchestrator/WORKER.md, docs/WORKFLOWS.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_run_job

### What
A machine of the pool that runs one job follows `agents/orchestrator/WORKER.md`. Its step 6 tells the machine
to report by a message to the session that created it, and four earlier steps say "report" for a stop. On Dec
30 the same call from the five check machines did not arrive: it waited in each machine's own session for a
permission, and the session then showed as waiting for a person. The check machines' brief was corrected
(DOC-030); this brief still asks for the message. No job has been run by this brief on a real machine yet.

### Expected outcome
Read with only this file, a pool machine never calls a tool that sends a message. Each step that sent it to
the report says what to do instead: the pushed branch holds the job's record, and the machine says how the job
ended as the last words of its own session. The orchestrator's side says where it reads the result.

### Proposed change
`agents/orchestrator/WORKER.md`: step 6 and every step that says "report" are written as DOC-030 wrote the
check machines' brief (the branch is the report; the last words in the machine's own session; no message; the
session is not ended by the machine). The sentence that says what has been tried on a real machine says so:
nothing yet by this brief. `docs/WORKFLOWS.md`, "Jobs and locks": the sentences on how the orchestrator learns
that a pool job has ended say the branch, not a message. No script and no test changes.

### Accepted when
- Following the brief from its first line, by every "go to" and every stop: no path ends in a message being
  sent, in a step that does not exist, or in no instruction.
- Every command the brief names is in the repository and runs as written (`--help`, or a made-up repository).
- The tests that read the brief or name it pass unchanged; the documents check and the settings check are
  clean.
