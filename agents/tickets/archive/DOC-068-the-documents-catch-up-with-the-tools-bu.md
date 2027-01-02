---
id: DOC-068
team: docs
owner_team: documentation
title: The documents catch up with the tools built on Jan 1: the reviews' open notes
status: complete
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
reviewer: docs.reviewer-9
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check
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
2027-01-02: complete. QA's word ready at f8ba2de1; on dev with the fifteenth landing (374c69dc)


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
- 2027-01-01, docs.keeper-7: Built at dd02b6f1 (branch t/DOC-068, three commits; docs/WORKFLOWS.md, docs/ops/how-to/10-run-the-push-gate.md, tests/README.md, agents/teams/README.md). Taken: the gate table's row for generated screens and gfx_check.py; a row for the new .py tools rule; the builds_on bullet names add's refusal; the style kit's sentence about head and eyes boxes; 'Raising a stretch' wrapped; the records paragraph and guide 10's steps 3 and 4 and Rollback; docs_check --since; a resumed reviewer is held to its list; a count by words can be too high or too low. Not taken: guide 14's Rollback (checked, true); notes that ask for code (sim_jobs.py and scheduler.py texts, pre_push's 'commit your own' line, the '1 levels up' heading, docs_check's traceback, the routing rule for app/*.md, the shallow clone's exit 3, screens in the middle of a battle). Outside the paths, still open: agents/teams/docs.md step 4; docs/team-setup.html line 139; agents/orchestrator/BUILDER.md (four old test-file names). docs_check and reference.py --check clean.
- 2027-01-01, the orchestrator: reviewer set to 'docs.reviewer-9' (it was '-').
- 2027-01-01, docs.reviewer-9: verdict accept for commit dd02b6f1f52c4cf646746f946d04c7668a6c71e3: Review in three looks: fix at 5f341c46 (two untrue sentences: the boxes of the style kit; the dotless name of docs_check --since), fix at c9762e94 (a table row split over three lines), accept at dd02b6f1: every changed sentence read against the code, two tried (a moved head box leaves measure --check at 0; the root Makefile counts). Not checked: the redraw of gfx_check (shallow clone), a real scheduler.py add, seat_probe.py.
- 2027-01-01, the orchestrator: tests set to 'python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check' (it was '-').
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1; on dev with the fifteenth landing (374c69dc)
