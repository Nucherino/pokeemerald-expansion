---
id: DOC-008
team: docs
owner_team: documentation
title: The audit of Dec 30: its ledger, registers and reports
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/audit-dec30/ledger.md
depends_on: -
paths: agents/results/audit-dec30/ledger.md, agents/results/audit-dec30/plan.md, agents/results/audit-dec30/risks.md, agents/results/audit-dec30/registry.md, agents/results/audit-dec30/report.md, agents/results/audit-dec30/baseline/, agents/results/audit-dec30/audit/, docs/HANDOFF.md, agents/results/rounds.md
assignee: orchestrator
reviewer: -
tests: python3 tests/docs_check.py; python3 tests/evidence_check.py
tokens: 0
---

## What
The audit's own record: the state ledger, the register of the 15 unsafe paths, the registry of teams and seats,
the baseline and test records, the budget, the reports for the owner. None of it exists yet.

## Expected outcome
Everything the audit found, decided, tested and spent is in `agents/results/audit-dec30/`, each claim marked
verified, estimated or unverified, and `docs/HANDOFF.md` says where the work stands.

## Proposed change


## Accepted when
A reviewer that did not write them finds the registers complete (15 of 15 paths, every team and seat) and each
verified claim backed by a file or a command; QA runs the commands of a sample again and gets the same.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: paths set to 'agents/results/audit-dec30/ledger.md, agents/results/audit-dec30/plan.md, agents/results/audit-dec30/risks.md, agents/results/audit-dec30/registry.md, agents/results/audit-dec30/report.md, agents/results/audit-dec30/baseline/, agents/results/audit-dec30/audit/, docs/HANDOFF.md, agents/results/rounds.md' (it was 'agents/results/audit-dec30/, docs/HANDOFF.md, agents/results/rounds.md').
- 2026-12-30, code-reviewer: Review of ee0cb1bc (DOC-008: the ledger, the plan, the handoff): fix; `master` twice contradicts O1, the "22 approved tickets" sentence is false, and `plan.md` keeps a superseded allow rule and landing order.
- 2026-12-30, code-reviewer: Review of ee0cb1bc (DOC-008: the registers and the test log): fix; the seat probe and split check read as not run or unbuilt, a [V] claim is false, registry states run ahead of its own rule, and some ticket states are stale.
- 2026-12-30, qa-release: QA of ee0cb1bc (DOC-008): not ready; sample and checks match, but baseline/tests.md:123 says the seat probe was not run; stale lines in risks.md and ledger P3.
- 2026-12-30, orchestrator: The three lines above are the two reviewers' and QA's own, word for word, from their reports of 08:21 UTC on Dec 30 (three agents that wrote none of the records; a read-only checkout at ee0cb1bc). Together: 11 must-fix points and about 17 smaller ones. Corrected in 75a1a0a3: the handoff's landing rule (it pushed `master` at each landing; O1 says once, at the end), the sentence on the approved tickets (the board held 23 at the minute of the question, not 22, and three more were approved after it: the ledger's note on O22), the plan's changed steps (said where they changed), the test log (the seat probe's run of 06:42, the four group audits, TLS-120's runs with the nine failing subtests, the list of what was not run), the registry (states by its own rule, counts with their time, the probe's cloud session, the 50 lines of worktree.sh, the two team names), the risk register (four stale rows, its guide to reading a row, the Tickets rows), postcondition 3 (each branch's rules read again at 08:30 and stored), the definitions of the budget's two measures, and one student's page (which copy of the setup script a cloud machine runs). One note is not acted on here: a sentence of agent_cost.py's docstring on which ticket ranges are read leaves out three spellings; it goes with TLS-168's follow-up. QA's remark that the diff over `.claude` holds six files, not two, is right and was the orchestrator's mistake in the brief: the four role files are TLS-109's (the owner's O8) and are no frozen file; the registers name `.claude/settings.json` alone. The same commit records the owner's messages of about 08:27 and 08:37 UTC (O25 to O28). The corrections go back to the same three agents.
