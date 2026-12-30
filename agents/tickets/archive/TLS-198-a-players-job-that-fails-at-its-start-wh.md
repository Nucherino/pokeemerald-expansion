---
id: TLS-198
team: tools
owner_team: engineering
title: A players job that fails at its start: whether the queue tries once more, and what the second try may meet
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. QA: ready at ec07588b, no must-fix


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
- 2026-12-30, coder-158: coder-158: retries 0 for targeted-play and fleet-share (a failed or lost players job stops and asks for a ticket), two tests that fail on the base, the reference page rewritten (a8b30780); check_config, reference, docs, tools, evidence and tickets checks pass; 294 unit tests with 3 known load failures (another run held 4 of 4 emulators, not rerun); open: whether the caretaker's second try of the other pool kinds counts as a paid one.
- 2026-12-30, code-reviewer: verdict accept for commit a8b3078079965df88fa3ed9e3e4c87df1b5ad493: Review of TLS-198 at a8b30780: accept. Both players kinds stop after one failure; the new assertions fail with either retries back at 1; unit run 294 with only the three known load failures, tools_check 140 OK. For the merge: docs/WORKFLOWS.md "Players" and fleet_machine.md still need the writer's sentences.
- 2026-12-30, orchestrator: The two lines above are the builder's own and the reviewer's own (2 agents, 207,738 tokens). Accepted with notes only: the settings' whole change is the two `retries` lines of the two players kinds, 1 to 0; the reviewer put each back to 1 in turn and both new assertions failed each time; in made-up queues a players job that failed, timed out, waited too long for a lock or lost its slot stops with one TICKET line. The unit run (294 tests) failed in the three load-dependent tests of TLS-127's list and no other; they are owed alone once the landing's emulators are free. The orchestrator's decisions on the notes: (1) a players entry that already waits with one try behind it would still be planned once: no such entry exists (the queue holds no players job, and none can be queued without the owner's dated yes); kept as a note. (2) The other kinds keep one second try (the script checks, the story check, the build, the simulator's kind); on a cloud machine each try is another session that costs tokens: whether 'no automatic second try for paid jobs' should hold for them is the owner's, and goes to the owner as a point of its own (page 3 of the questions, point 40); for the one simulator job the owner approved, the orchestrator withdraws a failed job by hand. (3) A play line typed by hand can still start an authorized job again: this ticket holds the queue only, as its text says. The documents (the commands document's bullet under 'Players', the machine's brief, and the risk register's sentence on path 14 with its generated page) are written on an integration branch before the merge; not merged yet. The push that carries it needs a second party's word for the guards `gate-inputs`, `approvals` and `test-folders`.
- 2026-12-30, code-reviewer: verdict accept for commit adfecac0a5f9e7a3534c574bfd17ec62dfa5b0fa: Review of the documents of TLS-198 at adfecac0: accept. The sentences in WORKFLOWS 'Players', fleet_machine.md step 2 and the register's path 14 row hold against scheduler.py and the settings (made-up queue, both players kinds: failed, timed-out, lock-timeout and slot-lost stop the job with one TICKET line); docs, reference, config and ticket checks show no fault. Notes only, for the merge: HANDOFF's plan still lists TLS-198 as to be built.
- 2026-12-30, orchestrator: The line above is the documents' reviewer's own (the documents' pass: 2 agents, 169,544 tokens; no finding to put right, so no second writer). The writer (doc-keeper-112) gave no line of its own; from its report: the bullet of docs/WORKFLOWS.md under 'Players' and step 2 of agents/players/fleet_machine.md say that the queue gives a failed players job no second try; tried first in a made-up queue with the real settings, both kinds (failed, timed out, slot lost while running or only assigned: each `stopped`, and the next recording `plan` prints the TICKET line); it changed four wordings of the builder's proposals and says why each. The sentence of the risk register on path 14 and the page written from it are the orchestrator's (read by the documents' reviewer: true of the settings and of the queue's script; its words 'on `dev` with the fourth landing' state a plan, which the orchestrator keeps true or corrects at that landing). Merged onto the audit's branch as ONE commit, code and documents (db5aa329): each of the eight files is the same as at the commit the documents' reviewer read (adfecac0), and the three code files and the queue's page are the same as at the commit the code's reviewer accepted (a8b30780) (compared). On the merged state: reference 0 differ, documents check clean, the settings check's four lines 0 faults. The handoff's plan still lists this ticket as to be built: the orchestrator's file, brought up to date with the third landing's record.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: On the merged state (db5aa329), the ticket's two test files, twice (17:52 to 17:55 and 17:56 to 17:59 UTC, the landing's story check beside them): 'Ran 116 tests', 'FAILED (failures=2, errors=1)': the three load-dependent tests of TLS-127's list (the simulator job's test at its limit of 120 seconds, the lock's command test, the players job's 20-second test) and no other; the ticket's new test alone: 'Ran 1 test', OK. The three are owed alone once the landing's emulators are gone.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit ec07588b2312fe181e1c6c413d3648307c3638d1: QA of TLS-198 at db5aa329: ready; real settings, made-up queue: both players kinds stop after one failed, timed-out, lock-timeout or slot-lost try and no second is planned; sim-share still gets one; retries 1 put back fails the two new assertions; notes only.
- 2026-12-30, orchestrator: The line above is QA's own (the QA seat, as in TLS-203's Log of the same minute): ready, no must-fix, no should-fix. Two notes, both about the orchestrator's records and not about the change: row 14 of the risk register carries a time in its `Since` line that is older than the facts the line now holds (put right by the orchestrator after this closing, in the register and its generated page); and the orchestrator's brief for QA said older expectations of two test files had changed, which is not so: one assertion and one test were added. Closed on QA's word.
- 2026-12-30, the orchestrator: review to complete. QA: ready at ec07588b, no must-fix
