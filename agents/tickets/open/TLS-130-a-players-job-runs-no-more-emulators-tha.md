---
id: TLS-130
team: tools
owner_team: engineering
title: A players job runs no more emulators than its kind counts, and starts only itself
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best for us: count four. The players' kinds count four emulators, so a job may still ask for four games and nothing else starts beside it. A queue entry starts only the job of its own name. [The option the owner chose, as it was put to them on Dec 30; answered at 19:47 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings appr-1 (partly) and queue-6 (confirmed) and the verifier's "missed" 2 of locks and queue
depends_on: -
paths: agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/scheduler.py, tests/tools_check.py, agents/orchestrator/tests/test_scheduler.py
assignee: -
reviewer: -
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
An authorized play job may ask for four games at once (`J=4`), but the queue's two kinds for players count three
emulators: beside it the queue may start a job with one more, five on a machine of four. And a queued players
job's command may name any authorized job (`JOB=other`), not only itself.

## Expected outcome
The number of games a job asks for and the emulators its kind counts are one number, and a queue entry starts
the job of its own name.

## Proposed change
`J` is held to the kind's emulators (or the two kinds count four: the owner chooses), and the queue's pattern
for a players job asks for `JOB=` and the entry's own id. This changes a rule of what a play job may ask for, so
it waits for the owner's yes.

## Accepted when
- A test for each: a job with `J` above its kind's count is refused; a queue entry that names another job is
  refused.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: count four. The players' kinds count four emulators, so a job may still ask for four games and nothing else starts beside it. A queue entry starts only the job of its own name. [The option the owner chose, as it was put to them on Dec 30; answered at 19:47 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: For this ticket's builder, from QA of TLS-131 (Dec 31, at 3674d175): the digest of an entry's yes (scheduler.py, NAMED and `digest_of`) does not name the entry's id, so a yes copied to a second entry is accepted where both entries name the same kind, place, command, commit, ROM, round and last day: QA showed it for two `targeted-play` entries with the same play line (p1 failed and stopped; p2 with p1's yes and digest was handed out). Once a players' entry's `JOB=` must be its own name (this ticket), two entries can no longer share a play line; show that with a test (a yes copied from one players' entry to another is held). A ticket of its own is filed for the id in the digest (research jobs have no command).
