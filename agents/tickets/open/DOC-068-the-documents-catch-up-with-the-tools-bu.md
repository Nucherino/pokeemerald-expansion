---
id: DOC-068
team: docs
owner_team: documentation
title: The documents catch up with the tools built on Jan 1: the reviews' open notes
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: docs/WORKFLOWS.md, docs/ops/, tests/README.md, agents/orchestrator/README.md, agents/teams/README.md
assignee: docs.keeper-7
reviewer: -
tests: -
tokens: 0
---

## What
The reviews of the tools built on Jan 1, 2027 (TLS-161, TLS-181, TLS-225, TLS-231, TLS-238, TLS-253, TLS-254, TLS-311, TLS-312, TLS-314, TLS-315) left notes that are not must-fix and name a document that says too little or something untrue. Each is in its ticket's Log.

## Expected outcome


## Proposed change
A doc-keeper reads those Logs and the merged code, and puts right each note about a document: docs/WORKFLOWS.md, docs/ops/, tests/README.md, agents/orchestrator/README.md, agents/teams/README.md. No code, no test, no table of the push gate, no game document (docs/DESIGN.md and docs/STORY.md stay as they are). A note it does not take is named with the reason.

## Accepted when
tests/docs_check.py and agents/orchestrator/reference.py --check are clean; a reviewer finds each changed sentence true of the code on the session branch.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'docs/WORKFLOWS.md, docs/ops/, tests/README.md, agents/orchestrator/README.md, agents/teams/README.md' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'docs.keeper-7' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
