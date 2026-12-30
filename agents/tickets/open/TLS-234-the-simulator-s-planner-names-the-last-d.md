---
id: TLS-234
team: tools
owner_team: engineering
title: The simulator's planner names the last day of the owner's yes, and the stored replay follows
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review; filed Dec 30, 22:38 UTC)
evidence: the build and the review of TLS-131 (Dec 30, commit `558a5d99` of its branch, accepted inside its four files): with it, `scheduler.py add` holds a simulator job whose `owner_yes` names no last day (`until`) and no digest. `agents/orchestrator/sim_jobs.py` writes a yes from `--yes-date` and `--yes-words` only, so every plan it makes with a yes is refused, and five tests of `agents/orchestrator/tests/test_sim_jobs.py` fail on the merged state; the stored replay `agents/orchestrator/tests/lost-slot.json` holds three simulator jobs whose yes names no last day, so the documented replay refuses them (the tests add the day in memory)
depends_on: -
paths: agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_sim_jobs.py, agents/orchestrator/tests/lost-slot.json
assignee: coder-189
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_sim_jobs test_scheduler test_run_job; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
The owner decided on Dec 30 that a yes for paid work names its last day and the exact job (TLS-131). The
planner's script for simulator jobs is the one tool that writes such a yes into a plan, and it cannot name the
day. After TLS-131 every plan it writes with a yes is held by the queue, and its tests fail. The stored replay
of a lost slot has the same gap in its three simulator jobs.

## Expected outcome
`sim_jobs.py` takes the yes's last day and writes it where the queue reads it, so a plan made with the owner's
dated yes is added and planned as before TLS-131, and one made without the day is refused by the planner with
a line that says what is missing. The stored replay runs again and shows a failed simulator job stopped at its
first failure, as the owner decided.

## Proposed change
`sim_jobs.py`: an option `--yes-until DAY` beside `--yes-date` and `--yes-words`, all three or none; it goes
into each job's `owner_yes` as `until`, and the script asks the queue's own check whether the job would be held
before it writes the plan. The tests of `test_sim_jobs.py` give their yes a current date and a last day.
`lost-slot.json`: the three simulator jobs' yeses get a last day inside the replay's own dates. No rule changes:
this carries the rule of TLS-131 into the tool that writes the yes.

## Accepted when
- `test_sim_jobs`, `test_scheduler` and `test_run_job` pass on the state that holds TLS-131 and this change; a
  test fails without the new option.
- The stored replay runs to its end with the documented command, and a failed simulator job in it is stopped
  with no second try.
- A plan with `--yes-date` and `--yes-words` but no `--yes-until` is refused by the planner in one line, and
  writes no file.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-av.md.
- 2026-12-30, orchestrator: proposed to approved. approved by the orchestrator under the owner's rule of Dec 30, 16:25 UTC (a follow-up that changes no rule): it carries the owner's decision of Dec 30, 19:47 UTC (a yes names its end day and the exact job; TLS-131) into the one tool that writes such a yes, and into a stored replay; listed for the owner in the report
- 2026-12-30, orchestrator: assignee set to 'coder-189' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: found_by set to 'The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review; filed Dec 30, 22:38 UTC)' (it was 'The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review, Dec 30, 22:40 UTC)').
