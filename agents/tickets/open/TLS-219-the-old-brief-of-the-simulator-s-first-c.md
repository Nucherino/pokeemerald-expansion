---
id: TLS-219
team: tools
owner_team: engineering
title: The old brief of the simulator's first cloud pass no longer asks a machine for a message
status: implementing
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: Best practice: fix it now. The sentence is corrected with your yes for that one file, and the evidence check is told to allow it, as a reviewed change. [The option the owner chose, as it was put to them on Dec 30; answered at 20:00 UTC. The one file: agents/sim/calibration/MACHINE.md.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review
evidence: the ledger of the audit, section 4, rows O47 and O65 (the owner, Dec 30 19:35 to 20:00 UTC); `agents/sim/calibration/MACHINE.md`, step 4 ("Then send ONE message to session_id `@parent`") and its first line (the orchestrator starts 18 machines with this brief); each message a cloud machine sends to the orchestrator is held by the product for the owner's tap, one for each machine (on Dec 30 the owner approved the five machines' report messages one by one), so the two briefs in use, `agents/orchestrator/WORKER.md` and `agents/orchestrator/CHECKER.md`, tell a machine to send none since DOC-030 and DOC-033; `tests/evidence_check.py` holds every file of `agents/sim/calibration/` to its bytes, this brief with them
depends_on: -
paths: agents/sim/calibration/MACHINE.md, tests/evidence_check.py, tests/tools_check.py, tests/README.md
assignee: coder-213
reviewer: -
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
The brief of the simulator's first pass on cloud machines (Dec 29) still tells each machine to send the
orchestrator a message when it is done. Whoever starts machines with it again makes the owner approve one
message for each. The brief also reads as the way to start such machines, which since the queue was built
is a job of the queue with the brief `agents/orchestrator/WORKER.md`. The file lies in the calibration
folder, which the evidence check holds to its bytes, so it cannot be corrected without the owner's yes and a
change of that check.

## Expected outcome
The brief tells a machine to send no message (its pushed branch is its report) and says in one line at its
head what it is: the record of the first pass, replaced by the queue's brief. No other file of the
calibration folder changes, and the evidence check still faults a change of any other file there.

## Proposed change
`agents/sim/calibration/MACHINE.md`: the sentence of step 4 that asks for the message says instead that no
message is sent and that the commit's message holds what the sentence asked for; one line at the head names
`agents/orchestrator/WORKER.md` and the queue. `tests/evidence_check.py`: this one file joins the list of
stored files that may change, with a comment that gives the owner's yes and its day; a test in
`tests/tools_check.py` holds the list.
It changes a file of the frozen calibration folder and a check script: the owner's yes, for that one file.

## Accepted when
- The evidence check gives 0 changed or missing on the repository with the corrected brief, and still names
  a change of another file of the calibration folder (a test in a made-up clone).
- The list of files that may change gains exactly this one; a test fails when a second is added.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aq.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best practice: fix it now. The sentence is corrected with your yes for that one file, and the evidence check is told to allow it, as a reviewed change. [The option the owner chose, as it was put to them on Dec 30; answered at 20:00 UTC. The one file: agents/sim/calibration/MACHINE.md.]"
- 2026-12-30, orchestrator: proposed to approved. the owner's words of Dec 30 are recorded on it
- 2026-12-31, orchestrator: assignee set to 'coder-213' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-213) in a worktree of its own; no ticket that is being built shares a path with it
