---
id: TLS-108
team: tools
owner_team: engineering
title: The spending approval says what it covers, and the scripts hold to it
status: review
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: scoped. The approval names what it covers (script-only check jobs, 5 machines at most, until Dec 31 19:00 UTC, marks at 150M/300M/450M) and the scripts refuse everything outside it. A small reviewed change to the settings and their check; players and simulator stay closed.
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/audit-dec30/ledger.md, section 4, O2 and O16; agents/config/resources.yaml, spending
depends_on: -
paths: agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py, agents/orchestrator/tests/lost-slot.json, agents/orchestrator/tests/test_locks.py
assignee: coder-2
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
`spending.approved` in `agents/config/resources.yaml` is one switch. Once it is true (with its day, the owner's
words, how the allowance was checked and the marks) it counts for every job that costs tokens: a check on a cloud
machine, a simulator share, a fleet of players. On Dec 30 the owner approved only script-only check jobs, on five
machines at most, until Dec 31 19:00 UTC, with marks at 150M, 300M and 450M weighted tokens.

## Expected outcome
The recorded approval names what it covers, and every script that reads it refuses what lies outside: a kind of
job it does not name, a sixth machine, a job after its last moment, and so every players job and simulator job.

## Proposed change
- `spending` gains `covers`: `kinds` (job kinds of `job_kinds`), `machines` (pool slots at once, a number) and
  `until` (a time like 2026-12-31T19:00:00Z). An approval without `covers` covers nothing.
- `job_auth.spending_fault` takes the kind and the moment asked about and says what is outside the approval; the
  queue (`held`, the plan) and `job_auth.spending_on_dev` use it. The plan gives no more than `machines` slots to
  jobs under the approval at once. A players job (`fleet.sh play`) is asked about as the kinds that start players
  (`targeted-play`, `fleet-share`): not covered, so refused, as today.
- The settings' own check (`scheduler.settings_fault`) refuses a `covers` that is not whole (an unknown kind, no
  number, no time).
- Then record the owner's approval, exactly: `approved: true`; `approved_on: "2026-12-30"`; `owner_words`: the two
  choices O2 and O16 of the ledger, word for word; `allowance_checked`: "not read by the session: the owner reads
  /usage at each mark; the session reports only that the weekly window is allowed and resets Dec 31 19:00 UTC";
  `marks: [150000000, 300000000, 450000000]`; `covers`: kinds `script-check`, `build`, `unit-tests`, `smoke`,
  `play-checks`, `story-check`; `machines: 5`; `until: "2026-12-31T19:00:00Z"`. `idle_simulator_allowed` stays false.
- The authorization of players itself (`job_auth.py`'s rules for a play job, `authorized_jobs.json`) does not change.

## Accepted when
- New tests: a covered kind on a pool slot before `until` is not held for spending; the same job after `until`,
  a sixth such job, a `sim-share`, an `idle-sim`, a `fleet-share` and a `targeted-play` job are held, each with a
  reason that names the limit; an approval without `covers` holds everything; a `covers` with an unknown kind is a
  settings fault; `job_auth.py play` still refuses every play job with the approval as recorded.
- Every job still needs its own dated yes: nothing starts by this ticket.
- Every test of `agents/orchestrator/tests` and `tests/tools_check.py` passes.
- The builder's report gives the text for docs/WORKFLOWS.md; the orchestrator puts it in with the merge.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: scoped. The approval names what it covers (script-only check jobs, 5 machines at most, until Dec 31 19:00 UTC, marks at 150M/300M/450M) and the scripts refuse everything outside it. A small reviewed change to the settings and their check; players and simulator stay closed."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-2' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: paths set to 'agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py, agents/orchestrator/tests/lost-slot.json, agents/orchestrator/tests/test_locks.py' (it was 'agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py').
- 2026-12-30, code-reviewer: built in its own worktree (commit e98a21c9): spending.covers (kinds, machines, until) recorded and enforced by the queue and by job_auth.py. Review of e98a21c9: FIX. The code holds (five breakages each turned a test red; odd inputs all hold the job); must fix, both in test files outside the ticket's first paths: the replay file lost-slot.json has a made-up approval without covers, so its jobs are all held now, and test_locks.py line 515 still asserts that nothing is approved. Should fix: three sentences of docs/WORKFLOWS.md and docs/HANDOFF.md. Note: the five-machine limit is counted within one queue file. The paths are widened by the two test files, and a coder that did not build the ticket makes the two edits
- 2026-12-30, code-reviewer: built in its own worktree (e98a21c9): spending.covers (kinds of job, pool slots at once, a last moment) in resources.yaml; job_auth.py and scheduler.py hold a job of another kind, a sixth slot and a job after the last moment, and the play line refuses unless both kinds that start players are covered; the approval of Dec 30 is recorded as the owner gave it (O2, O16). Review: FIX: the replay's made-up approval had no covers (its 35 lines became 49), one assertion of test_locks.py still said nothing is approved, and a comment said more than the code does. A first fixer was stopped by the orchestrator: both files were outside the ticket's paths; the paths were widened. Fixed by a second coder (54758bf2). Second review: ACCEPT: the replay prints the same 35 lines as before the ticket; the locks test fails when a players' or simulator kind is added to covers, when machines is 6 and when until is moved; switching off the machine count or the until check turns tests red. Notes kept: the five machines are counted within one queue file, and the play line counts none. Isolated folder run: 228 tests, 1 failure (the players-job timing test, which fails on the base commit too while the story check runs: TLS-127)
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
