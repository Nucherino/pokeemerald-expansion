---
id: DOC-034
team: docs
owner_team: engineering
title: The players' machine brief sends no message, and the pool brief says what to do when a push is refused
status: approved
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: DOC-033's Log (Dec 30): its writer, its reviewer and the orchestrator's decisions (1) and (2); `agents/players/fleet_machine.md` tells a machine to report with `send_message` to `@parent` at the end of its games and when something is broken; `agents/orchestrator/WORKER.md`, since DOC-033: "It never calls a tool that sends a message", and its step 4 pushes `still-running.json` without saying what follows a refused push
depends_on: -
paths: agents/players/fleet_machine.md, agents/orchestrator/WORKER.md, agents/orchestrator/CHECKER.md, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 tests/tools_check.py
tokens: 0
---

## What
A pool machine given a players job is sent by `WORKER.md` to `agents/players/fleet_machine.md`, which asks for
a message to the orchestrator; `WORKER.md` forbids one, because such a message waits in the machine's own
session for a permission and does not arrive (Dec 30, the five check machines). No players job is given to a
slot today, so the two texts have not met. And `WORKER.md`'s step 4 does not say what the machine does when
the push of `still-running.json` is refused.

## Expected outcome
The two briefs agree: the branch is the report, and the machine says how its games ended as the last words of
its own session. Step 4 names what follows a refused push. Nothing about how players are started changes.

## Proposed change
`agents/players/fleet_machine.md`: its reporting steps written as DOC-033 wrote the pool brief's.
`agents/orchestrator/WORKER.md`, step 4: one sentence for a refused push (as step 5 has for the record's).
`docs/WORKFLOWS.md`: only if a sentence there says a players' machine reports by message. Sentences only.

## Accepted when
- Following `fleet_machine.md` from its first line: no path ends in a message being sent.
- No script, test or setting changes; the tools' tests that read the brief pass unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed from DOC-033's writer and reviewer (Dec 30). Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the ledger, O29): sentences only, in two briefs, so that the players' machine brief agrees with the rule the pool brief holds since DOC-033 (no message; the branch is the report); no script, test, setting or rule changes, and nothing is started. No players job is given to a machine today (O12, O16), so the text is read by no machine before the owner opens that. Written after TLS-205's documents are merged (both hold docs/WORKFLOWS.md) and while no documents pass runs.
- 2026-12-30, orchestrator: proposed to approved. a document's correction that changes no rule (O27, O29): the players' machine brief no longer asks for a message the pool brief forbids
- 2026-12-30, orchestrator: paths set to 'agents/players/fleet_machine.md, agents/orchestrator/WORKER.md, agents/orchestrator/CHECKER.md, docs/WORKFLOWS.md' (it was 'agents/players/fleet_machine.md, agents/orchestrator/WORKER.md, docs/WORKFLOWS.md').
- 2026-12-30, orchestrator: Its paths gain agents/orchestrator/CHECKER.md, for three wording points QA left on Dec 30 (19:13 UTC), all sentences only: CHECKER.md, lines 83-84, says test_gate_parts.py plays the brief's commands, and the test plays four of them (the build, run_job.py, the publishing and the checkout; not step 1's hooks path and lock status, step 3's git settings, setup.sh or sha1sum); WORKER.md, lines 17-18, names one of the two test files of run_job.py (test_run_job.py holds 58 tests of it); and WORKER.md says nothing for a traceback of run_job.py outside the errors it catches, beyond step 5's 'Otherwise' (QA: unsure, not tried). NOT in this ticket: `agents/sim/calibration/MACHINE.md`, step 4, also asks a machine for a message, and it lies in the frozen calibration folder: the owner's page.
