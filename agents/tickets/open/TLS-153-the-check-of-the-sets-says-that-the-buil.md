---
id: TLS-153
team: tools
owner_team: balance
title: The check of the sets says that the build is missing
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F8 (confirmed); agents/results/audit-dec30/baseline/tests.md, section 5
depends_on: -
paths: agents/sim/check_sets.py, tests/tools_check.py, agents/config/test-routing.yaml
assignee: coder-23
reviewer: -
tests: python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
In a checkout without a build, `agents/sim/check_sets.py` ends with a traceback and exit code 1, the code of a
real fault, because a header the build writes is not there. The routing table lists it as a quick check that
needs nothing.

## Expected outcome
A machine without a build is told so in one line, with a code no reader takes for a fault of the sets, and the
table says what the check needs.

## Proposed change
The script ends as "not run" (the code the other checks use for it) with one line that names the missing file;
the table marks the check as one that needs the build. The check script is guarded: it may only ask more.

## Accepted when
- A test: without the header the script prints one line and ends as "not run", which the gate does not read as a
  pass; with it, every result is as today.
- The push that brings it carries a second party's word for the guarded script.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json). `agents/sim/check_sets.py` is a check's script, not one of the two simulator files the stored results hold a fingerprint of; it is guarded and may only ask more.
- 2027-01-01, the orchestrator: assignee set to 'coder-23' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
