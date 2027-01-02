---
id: TLS-241
team: tools
owner_team: engineering
title: The check that no script imports the simulator's file names two ways it cannot see
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: QA of TLS-213 (Dec 31, at 3674d175, its Log): `tests/tools_check.py`, the class `SimulatorImports`: a string target of `mock.patch("sim.x")` and an `exec` or `importlib` call built from pieces import `agents/sim/sim.py` and are neither faulted nor named among the check's limits; no tracked script does either
depends_on: -
paths: tests/tools_check.py, agents/sim/README.md
assignee: coder-88
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
Importing the simulator's file starts the simulator. The check of TLS-213 reads every tracked script for an
import of it. Two forms slip through: a patch target given as a string, and an import built at run time.

## Expected outcome
A string target of `mock.patch` (and `patch.object` with the module's name as a string) that names the
simulator's module is a fault. The form that cannot be seen by reading (a name built at run time) is named
as the check's limit where the check is described.

## Proposed change
`tests/tools_check.py`: the class also reads the first argument of the patch calls. One sentence in the
simulator's guide names the limit.

## Accepted when
- A made-up script with `mock.patch("sim.main")` is faulted; the repository's scripts give no fault.
- The guide names the limit.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-02, the orchestrator: assignee set to 'coder-88' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
