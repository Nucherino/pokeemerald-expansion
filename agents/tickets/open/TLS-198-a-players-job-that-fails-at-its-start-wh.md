---
id: TLS-198
team: tools
owner_team: engineering
title: A players job that fails at its start: whether the queue tries once more, and what the second try may meet
status: implementing
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: A (heavily recommended): no automatic second try for paid jobs; a failed start comes back to me. (The owner's "6) A" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "A paid player job that fails at its start"; the audit's ledger, section 4, O34.)
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by QA of nine merged tool fixes and by the reviewers of TLS-154 and TLS-129
evidence: the review of TLS-129, Dec 30, at `5c6182cc`, read from the code and not reproduced (no players job may run): since TLS-129 `agents/players/fleet.sh play` ends with a failure when the batch refuses or its launcher is not running after the wait, and `run_job.py` then records the job as failed; `agents/config/resources.yaml` gives the kinds `targeted-play` and `fleet-share` `retries: 1`, so the queue gives such a job one more try, through the same check of the owner's approval (`agents/orchestrator/job_auth.py`); `agents/players/playthrough.py` starts its sessions without a session of their own (about line 310), so sessions of a launcher that died may outlive it, and the second try starts the games by their names again; `job_auth.py`'s own text says a job started again on a machine that has not put its games back plays them from the start, a second time
depends_on: -
paths: agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, agents/players/fleet_machine.md, docs/ops/reference/queue-and-locks.md
assignee: coder-158
reviewer: -
tests: python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest test_scheduler
tokens: 0
---

## What
Before TLS-129 a players job whose games never started was recorded as done, and nothing was tried again.
Now it is recorded as failed, which is true, and the queue's rule for the two players kinds gives it one more
try. That try passes the same check of the owner's approval and may start the games' sessions again. In one
narrow case the first try's sessions are still running when it does: a launcher that died after it had started
them. Then one game could have two sessions, and each costs tokens. No players job can start today: none is
authorized and players are closed. The rule is the owner's to set before the first round, because it decides
whether a paid job may be started twice without a person looking.

## Expected outcome
The owner has decided what the queue does with a players job that failed at its start, and the scripts do
that: either no second try without a person's word, or a second try that first makes sure no session of the
job's games is still running.

## Proposed change
One of these, on the owner's word:
- The two players kinds get `retries: 0`: a failed players job stops, a ticket is opened, and the orchestrator
  looks before anything is started again.
- The kinds keep `retries: 1`, and the play line refuses to start while a session of one of the job's games is
  still running, with one line that names it.
- Nothing changes: the kinds keep `retries: 1` and the machine's brief tells whoever reads it to look for
  sessions left behind.

## Accepted when
- The owner's choice is recorded on this ticket with its date.
- For the first two: tests with stand-ins in `tests/tools_check.py` and a made-up queue, each failing without
  the change; nothing is started by the tests; no line that reads the owner's approval is loosened.
- `docs/WORKFLOWS.md`, "Players", and the machine's brief say what the queue does.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ab.md.
- 2026-12-30, orchestrator: Stays `proposed`: it needs the owner's word (a rule on whether a paid job may be started a second time without a person looking). Put to the owner in the questions page with three options. No players job can start today.
- 2026-12-30, orchestrator: From the documents' review of TLS-129 (Dec 30, at `f2b81bdc`): the machine's brief (`agents/players/fleet_machine.md`, step 3) told a worker to run the start line again after a launcher dies, which can start a second session on a game whose session still runs; the same doubt as the queue's second try. The brief gets a warning in TLS-129's documents (look first, report instead of starting again while one runs); the queue's rule is this ticket and waits for the owner.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "A (heavily recommended): no automatic second try for paid jobs; a failed start comes back to me. (The owner's "6) A" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "A paid player job that fails at its start"; the audit's ledger, section 4, O34.)"
- 2026-12-30, the orchestrator: proposed to approved. The owner chose the form on Dec 30 (O34): the two players kinds get retries: 0; a failed start comes back to the orchestrator.
- 2026-12-30, orchestrator: What is built, by the owner's choice: the first form of 'Proposed change' (retries: 0 for the two players kinds; a failed players job stops and comes back to the orchestrator). The start line's own refusal (the second form) is not built. No players job may start: nothing is started to show it; the queue's rule is shown in a made-up queue with the real settings.
- 2026-12-30, the orchestrator: paths set to 'agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, agents/players/fleet_machine.md, docs/ops/reference/queue-and-locks.md' (it was 'agents/config/resources.yaml, agents/players/fleet.sh, agents/players/batch.sh, agents/players/fleet_machine.md, tests/tools_check.py, docs/WORKFLOWS.md').
- 2026-12-30, orchestrator: The paths above are those of the form the owner chose (the first form of 'Proposed change': the two players kinds get `retries: 0`); the launcher's scripts and the tools' tests, which only the second form would change, are out. docs/WORKFLOWS.md is out as well: its sentence is written by the batch's one writer of documents, with the builder's old and new sentence, and goes into this ticket's one commit.
- 2026-12-30, the orchestrator: assignee set to 'coder-158' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
