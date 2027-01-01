---
id: TLS-231
team: tools
owner_team: engineering
title: The `tools` check runs on every push that changes a tracked Python file outside `app/`
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the review of TLS-213 and from the comparison of round 4's players (Dec 30, 22:08 UTC)
evidence: the build and both code reviews of TLS-213 (Dec 30, at `5812461f` and `92176728`): `tests/tools_check.py` reads every tracked Python file outside `app/` for an import of `agents/sim/sim.py` (class `SimulatorImports`), but `agents/config/test-routing.yaml` runs the `tools` check only for some paths: a push that changes only a script under `agents/orchestrator/`, `agents/tickets/` or `showcase/`, or most of `tests/play/*.py`, does not run it; the builder's proposed rule (`**/*.py` except `app/**`) is untried and misses a Python file without the ending
depends_on: TLS-213, TLS-218
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
assignee: coder-34
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/pre_push.py --list
tokens: 0
---

## What
Since TLS-213 the `tools` check holds a rule about every tracked Python file outside `app/`: none imports the
simulator's file. The gate's table runs that check only when a push changes one of the paths it names for it.
A new import in a script outside those paths passes a push that changes only that script. It is caught at the
next landing, where all 19 checks run, and not before.

## Expected outcome
A push that changes a tracked Python file outside `app/` runs the `tools` check, so the rule speaks where the
change is made.

## Proposed change
`agents/config/test-routing.yaml`: one more rule that asks for `tools` when a `.py` file outside `app/`
changes, with its why. A test in `test_routing.py`: every tracked Python file the check reads asks for `tools`.
Say in the rule's why what it misses (a Python file without the ending, if that stays so). The generated page
follows from its script. It adds a check for more paths and takes none away.

## Accepted when
- A test that fails before: a changed script under `agents/orchestrator/`, `agents/tickets/` and `showcase/`
  each asks for `tools`.
- Over every tracked path, and over made-up ones, no path asks for fewer checks or guards than before.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-at.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report): the gate's table asks for one check on more paths and takes none away
- 2026-12-31, orchestrator: Seen again (Dec 31, a writer of DOC-037, with the gate's own function on made-up paths): `tools` is not asked for a new Python file under agents/orchestrator/, agents/tickets/, showcase/ or docs/ (it is asked under agents/sim/), so a new import of agents/sim/sim.py there would pass the gate without the check that names it. The same writer: of the rules for the game's folder only the one of unit-tests, smoke and story leaves out `app/**/*.md`; a new document under app/src/monotype/ still asks for the build and the double-KO check (under data/ also the sets check). The commands document says so since DOC-037; whether the table should leave documents out there too is for this ticket's builder to name in its report, not to change unasked.
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-01, the orchestrator: assignee set to 'coder-34' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
