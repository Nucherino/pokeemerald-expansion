---
id: TLS-286
team: tools
owner_team: engineering
title: Three real games run as a trial, and the settings, the job list and their tests say so while it runs
status: implementing
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: 3 short games [Three types, only to the 2nd Badge. Shows that starting, saving, questions and collecting work before your next session relies on them.] (ledger O99, 12:16 UTC). Heavily recommended: Haiku, high [For the trial of three games, one cloud machine, to the 2nd Badge, each game limited to 2.5 million tokens, valid today only.] (ledger O126, 12:43 UTC).
size: normal
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/results/audit-dec30/ledger.md, section 4, O99 and O126 (the owner's answers of Dec 31, 12:16 and 12:43 UTC); agents/results/audit-dec30/player-round-request.md, section 3 ("Commits that write an approval": the tests that hold the approval's state change in the same commit, and back when the round is over)
depends_on: -
paths: agents/config/resources.yaml, agents/orchestrator/authorized_jobs.json, tests/tools_check.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_sim_jobs.py, docs/ops/reference/queue-and-locks.md, agents/results/trial-dec31/README.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
No real player has used the play-test tools since the audit changed them: the token bound, the end at a Badge, the saving first, the
interviewer's eight topics, the questions at a Badge and the authorized job were tried with stand-ins only. The owner said yes on Dec 31
to three real games on one cloud machine, today only.

## Expected outcome
The next session's first play test does not begin with a fault of the tools: what the trial showed is written down, with its cost, and
the approval is gone again when it is over.

## Proposed change
- An entry `trial-dec31` under `spending.rounds` (both kinds that start players, one machine, until Dec 31, 19:00 UTC, the owner's words)
  and one job, `trial-dec31`: three types, starter 0, Haiku at high effort, 2,500 thousand weighted tokens a game, the end at the 2nd
  Badge, a moment after which no session starts.
- The tests that hold the approval's state say the new state in the same commit; the reference page is written again.
- When the trial is over, the job and the entry leave, the tests go back to what they said, and `agents/results/trial-dec31/README.md`
  says how the games went, what of the tools worked, what did not, and what it cost.

## Accepted when
- `python3 agents/orchestrator/job_auth.py list` names the one job and, on its branch, that it could start; no other job can start.
- After the trial the settings, the list and the tests are byte for byte what they were before it.
- The trial's page names every fault it showed, each with its ticket.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: 3 short games [Three types, only to the 2nd Badge. Shows that starting, saving, questions and collecting work before your next session relies on them.] (ledger O99, 12:16 UTC). Heavily recommended: Haiku, high [For the trial of three games, one cloud machine, to the 2nd Badge, each game limited to 2.5 million tokens, valid today only.] (ledger O126, 12:43 UTC)."
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: proposed to approved. the owner's yes is recorded (O99 and O126, Dec 31)
- 2026-12-31, orchestrator: approved to implementing. TLS-130 and TLS-287, which share its paths, are merged and in review
