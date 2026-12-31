---
id: TLS-277
team: tools
owner_team: engineering
title: A run of the push gate that is asked to stop ends, and starts no further check
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 31: the gate's run and a stop signal
evidence: Seen twice on Dec 31 while the audit's last landing was prepared. The orchestrator sent SIGTERM to the process group of a run of `python3 agents/orchestrator/pre_push.py --base ...`. The run's log then said "stopped: the job check-orchestrator-tests-85fe25cef9 was asked to stop (SIGTERM); its command is stopped with it" and "orchestrator-tests: failed in 315.8 s: exit code 143", and the same process went on: `python3 agents/orchestrator/locks.py status` showed it as the holder of `check-tools-85fe25cef9` (since 08:03:17 UTC) and then of `check-calibration-check-85fe25cef9` (since 08:04:24 UTC), until the orchestrator stopped the process by its number. The first time (07:57 UTC) the signalled check was the last one of the run, so the run ended by itself and nothing showed.
depends_on: -
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_pre_push
tokens: 0
---

## What
The gate's script runs each check through the lock script. When the run's process is asked to stop, the lock
script stops the check's command and returns 128 plus the signal's number. The gate's script records that check
as failed and goes on with the next check of the same tier (`tiers` in `agents/config/test-routing.yaml`: quick,
build, play); only the later tiers are left out, as after any failed check. So one signal ends one check, not the
run: whoever stops a run and starts another one right away has two runs in one checkout, and the first one records
what it runs under the commit it was started at, whatever the checkout holds by then. (Seen again on Dec 31 at 08:35
UTC, when the last check of a run was stopped: the run then ended by itself, with that check recorded as failed.)

## Expected outcome
A run that is asked to stop ends: it starts no further check, says which checks were not run, and ends with a
code that is not 0.

## Proposed change
After a check that ended because this process was asked to stop, the run ends. A test with a made-up table of
two checks in which the first run is signalled: the second check is not started. The commands' document says how a
run is stopped. No check, rule, guard or refusal of the gate changes; the script is under the guard `gate`, so the
push needs a second party's word.

## Accepted when
- The new test fails on today's script and passes on the changed one.
- The orchestrator's tests pass.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bp.md.
- 2026-12-31, orchestrator: section 'What' written.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: Marked for the owner's yes on Dec 31: the ticket changes the push gate's own script, and CLAUDE.md, 'Who decides', says a follow-up that changes the push gate waits for the owner; the orchestrator had filed it as a repair without that yes. It is put to the owner with the three others of the same kind (owner-questions-4.md, point 73).
- 2026-12-31, orchestrator: section 'What' written.
- 2026-12-31, orchestrator: The part 'What' is made exact after the reviewer of the owner's page read it against the script (Dec 31): the run goes on with the next check of the same tier, not with every later one. Point 73 says the same.
