---
id: TLS-113
team: tools
owner_team: engineering
title: A pool job's own record frees its slot, so one session can serve a slot's next job
status: review
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best for us: keep for the audit. The same 5 machines serve every gate run of this audit (each fetches the new commit and rebuilds), on 5 fixed branch names that are reused, and I archive them all when the audit ends. Less setup, fewer branches for you to delete.
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/audit-dec30/ledger.md, section 4, O15; agents/orchestrator/scheduler.py, event()
depends_on: TLS-108
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/WORKER.md
assignee: coder-15
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
The queue frees a pool job's slot only when the orchestrator says the job's session has been ended
(`--session-ended`), because a failed push looks the same as a dead machine. The owner's check machines are kept
for the whole audit: the same session serves its slot's next job, so its session is not ended between jobs.

## Expected outcome
A pool job that has demonstrably ended, shown by the record it wrote, frees its slot without its session being
ended. A job nobody has a record of still needs `--session-ended`.

## Proposed change
- `scheduler.py event done|failed --job ID --record FILE`: FILE is the job's own record as `run_job.py` writes it.
  It counts only when it names this job, this try (the entry's tries plus one), the entry's commit, ROM and command,
  and an end; for `done` its state is done with exit code 0, for `failed` it is one of the failed states. Then the
  slot is free and the history says the session was kept. `slot-lost` still needs `--session-ended`, and so does
  any event without a record.
- The first lines of `scheduler.py` and `agents/orchestrator/WORKER.md` say both ways.

## Accepted when
- New tests in `agents/orchestrator/tests/test_scheduler.py`: done with a fitting record frees the slot and the
  next plan can give that slot again; a record of another job, another try, another commit, another command, or
  without an end is refused; `failed` with a record puts the job back or stops it as today; `slot-lost` without
  `--session-ended` is refused as today.
- Every test of `agents/orchestrator/tests` passes; the replay of `lost-slot.json` prints what it printed before.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-108' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: keep for the audit. The same 5 machines serve every gate run of this audit (each fetches the new commit and rebuilds), on 5 fixed branch names that are reused, and I archive them all when the audit ends. Less setup, fewer branches for you to delete."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-15' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: review of d32675cf: ACCEPT. Only the ticket's three paths changed, no frozen file, no line of an existing test removed. Every 'Accepted when' line is met by a test that fails without the change: dropping the try comparison gave 38 failures, the exit-code check 8, letting slot-lost take a record 2, the end check 1; the base scheduler.py gave 8 failures and 59 errors. No record wrongly frees a slot among another job, try, commit, ROM or command, a missing end, a wrong state or exit code, an unreadable file or one that is no object. The replay of lost-slot.json is byte for byte as at 2e7cc913. Notes: the record's slot and its times are not compared (a try number is not reused on another slot with today's commands; TLS-122 keeps it so or compares the slot); the refusal without a record and the STOP order still name only --session-ended; WORKER.md does not say how a kept session pushes after its second job (for the validation round).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as a79ebc4b with the text of docs/WORKFLOWS.md, 'Jobs and locks' (the two ways a slot comes free). After the merge: test_scheduler.py 53 tests OK, the replay prints 35 lines, docs_check and check_config 0 faults.
