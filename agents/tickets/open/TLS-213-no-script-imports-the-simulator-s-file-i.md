---
id: TLS-213
team: tools
owner_team: engineering
title: No script imports the simulator's file: importing it starts the simulator
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: `agents/sim/sim.py` ends with a bare `main()` (its last line) and has no `if __name__ == "__main__":`; the merge reviewer of Dec 30 (its report in the ledger of the audit, section 10, 19:01 UTC) imported the file in a try script and the simulator started, stopping at the missing ROM in a checkout without a build; `sim.py`'s options: without arguments it fights every boss and type and writes `agents/results/sim.csv` and `agents/results/summary.csv`; `sim.py`, `settings_of()`: a run's configuration hash holds the sha1 of `sim.py` itself, so one changed line of the file makes every later run another configuration; `tests/evidence_check.py`, `FILES`: the file must keep its bytes; `git grep` on Dec 30: no tracked Python file imports it (`agents/orchestrator/run_job.py` says of its own copy of the settings' names: "Not imported")
depends_on: -
paths: tests/tools_check.py, agents/sim/README.md
assignee: coder-181
reviewer: -
tests: python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
Importing `agents/sim/sim.py` runs the simulator. A test, a try script or a tool that imports it to read one
of its tables starts a run: in a checkout with a built ROM that is a full run with six emulators that writes
into two stored result files, beside whatever else the machine does (CLAUDE.md, rule 2), with no lock, no job
and no yes of the owner. On Dec 30 it happened in a checkout without a build and stopped at once. The usual
cure, a guard in the file's last line, is not free here: the file is frozen, and its own bytes are part of
every run's configuration hash, so the guard would make every later run a new configuration that cannot
continue or be compared with the stored ones. That cure is the owner's (the audit's questions, page 3).

## Expected outcome
No tracked script imports the simulator's file, a check says so on every push that touches a script, and the
simulator's guide says why. `agents/sim/sim.py` keeps its bytes.

## Proposed change
`tests/tools_check.py`: one check more: every tracked Python file outside `app/` is read for an import of the
module `sim` (`import sim`, `from sim import`, or loading `agents/sim/sim.py` by its path), and one that has
it is a fault with the file's name and line. `agents/sim/README.md`: two sentences where the scripts are
listed: the file runs when imported, so it is started as a command and never imported; what another script
needs from it, it copies with a comment (as `run_job.py` does). Nothing under `agents/sim/` but the guide
changes.

## Accepted when
- A made-up script that imports the module (each of the three ways) is a fault with its name and line; the
  repository gives no fault.
- `git diff` shows no change of `agents/sim/sim.py` or of any other fingerprinted file; the evidence check is
  clean.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed from the merge reviewer's own mistake of Dec 30, 19:01 UTC (the ledger's log). NOT approved by the orchestrator: it adds a rule to a check, so it is not a follow-up the owner's answer O29 lets the orchestrator approve alone. It goes to the owner with two other ways (the audit's questions, page 3): the guard in the simulator's own last line, which changes a frozen file and makes every later run another configuration; or nothing but the sentence in the agents' briefs, which they hold since 19:05 UTC.
- 2026-12-30, orchestrator: The owner's word of Dec 30 on this ticket, which did not wait for it by its head: Best for us: a check. The file stays as it is. One more check faults any tracked script that imports it, and the simulator's guide says why (ticket TLS-213, built now with reviewer and QA). [The option the owner chose, as it was put to them on Dec 30; answered at 19:31 UTC.]
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-181' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. built by coder-181 in a worktree of its own, read by a reviewer that did not build it; a fixer (coder-182) only if the review asks
