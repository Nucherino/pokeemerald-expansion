---
id: TLS-308
team: tools
owner_team: engineering
title: A check machine gave its job a ten-minute limit and the part was lost; the briefs give the limit as a number
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: agents/orchestrator/CHECKER.md, agents/orchestrator/WORKER.md, agents/orchestrator/BUILDER.md, agents/players/fleet_machine.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
At the tenth landing (Jan 1, 2027) the check machine of story part 2 started its job in a background command with a timeout of 600000 milliseconds. The brief said 'the longest timeout allowed' and named no number. The job was cut off after ten minutes, the part had no record, the session was ended and the part ran on the orchestrator's machine (the queue's job story-2-of-5-682ddbd1-d09b3cd7 is recorded as slot-lost). The machine had also piped the job into tail.

## Expected outcome
A machine that follows its brief cannot choose a short limit: no part is lost to a timeout the machine picked.

## Proposed change
The briefs of the check machine, the pool machine, the players' machine and the builder's machine say: timeout set to 7200000 milliseconds (two hours, the longest allowed). The check machine's brief says why and that the command is not piped. Written by the orchestrator on the owner's word of Jan 1 ('Fix the check machine's brief so the time limit is a number'): commits 8e0b0647 and 63a7c31d, and one line of agents/orchestrator/BUILDER.md on TLS-307's branch.

## Accepted when
Each of the four briefs names 7200000 milliseconds wherever it starts a long command; none says 'the longest timeout allowed' without the number; docs_check is clean. At the next landing with check machines every machine's job runs to its end.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'agents/orchestrator/CHECKER.md, agents/orchestrator/WORKER.md, agents/orchestrator/BUILDER.md, agents/players/fleet_machine.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'python3 tests/docs_check.py' (it was '-').
- 2027-01-01, tools.reviewer-4: verdict accept for commit 63a7c31d9cf299bae85950646af86fe47128337e: Review of the briefs (8e0b0647, 63a7c31d and BUILDER.md): accept. CHECKER (both places), WORKER, BUILDER and fleet_machine name 7200000 milliseconds; the sentence about Jan 1 matches what happened; nothing else changed in meaning. Left: agents/sim/calibration/MACHINE.md line 14 still says the longest timeout allowed without a number.
