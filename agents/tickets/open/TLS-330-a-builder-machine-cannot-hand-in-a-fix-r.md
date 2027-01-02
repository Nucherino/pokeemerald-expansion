---
id: TLS-330
team: tools
owner_team: engineering
title: A builder machine cannot hand in a fix round after its first publication
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: TLS-317: the reviewer's first verdict was 'fix' with no must-fix, so the brief published; the orchestrator then asked for a fix round, and build_parts.py publish refused a second publication (the branch holds the first report); the accepted text had to be taken from the machine's reply
depends_on: TLS-329
paths: agents/orchestrator/BUILDER.md, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py; python3 -m unittest agents.orchestrator.tests.test_build_parts
tokens: 0
---

## What
TLS-317's reviewer said 'fix' with no must-fix, so the builder published as the brief says. The orchestrator then asked the machine for a fix round by message; build_parts.py publish rightly refused a second publication, the builder's auto mode stopped a note, and the accepted text had to be taken from the machine's reply and committed by hand.

## Expected outcome
Nobody asks a machine for what it cannot hand in: the brief and the workflow say what happens after a publication.

## Proposed change
agents/orchestrator/BUILDER.md: after the publication the machine's work is over; a message that asks for more is answered with one line ('published; a fix is a new job') and nothing is changed. docs/WORKFLOWS.md, in the order for builder machines: findings of a published build are the orchestrator's to decide; a fix is a new job on a slot from the session branch's head after the first is merged, or a local coder for a document; never a message to the machine that published. The same for check machines: a kept machine may refuse a job that comes by message (two of five did, in the sixteenth landing), so each job of a new candidate gets a new session. No code changes.

## Accepted when
Both documents say it; docs check clean; test_build_parts passes unchanged; a reviewer plays TLS-317's case against the text and finds the orchestrator's message forbidden by it.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/orchestrator/BUILDER.md, docs/WORKFLOWS.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 tests/docs_check.py; python3 -m unittest agents.orchestrator.tests.test_build_parts' (it was '-').
- 2027-01-02, the orchestrator: size set to 'small' (it was 'small').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A document ticket for the tools that changes no rule: it writes down what the tool already enforces.
- 2027-01-02, the orchestrator: depends_on set to 'TLS-329' (it was '-').
- 2027-01-02, orchestrator: From the seventeenth landing: after 'scheduler.py add' the orchestrator left out 'scheduler.py plan', so the five parts stayed waiting; all five check machines built, were refused by run_job.py ('not assigned to slot N (it is waiting)') and stopped; the assignment needed a new commit on dev, a new merge commit and the whole gate again (about 45 minutes lost). The landing's script must run add and plan together and refuse to go on while a part is not assigned.
