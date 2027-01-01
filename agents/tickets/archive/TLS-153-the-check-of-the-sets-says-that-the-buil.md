---
id: TLS-153
team: tools
owner_team: balance
title: The check of the sets says that the build is missing
status: complete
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
reviewer: tools.reviewer-9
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
2027-01-01: complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json). `agents/sim/check_sets.py` is a check's script, not one of the two simulator files the stored results hold a fingerprint of; it is guarded and may only ask more.
- 2027-01-01, the orchestrator: assignee set to 'coder-23' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-23: Built on a machine of its own (branch claude/build-slot-5, c8aa3961, 19 minutes): without the build's teachable learnsets header, check_sets.py checks nothing, prints one 'not run:' line naming the file and ends with 3; with it nothing changes. The routing table marks the check with a new key, needs_build; nothing in the gate reads the key, and the gate counts exit 3 as a failure. Two new tests fail without the change. Not fixed: test_ci.py (outside the paths) still names sets by hand; the path is relative; docs/WORKFLOWS.md's row of the tools check lacks the routing table among the files read.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-9' (it was '-').
- 2027-01-01, tools.reviewer-9: verdict accept for commit c8aa3961926960762db4a829e9fbad92c3944713: The machine's reviewer: accept after 0 fix rounds.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit c4a0bdafc6187481db99e85b4256476ae548e1f9: QA of the tools batch at c4a0bdaf: ready. Without a build: one line, exit 3; removing the guard or needs_build fails its tests; the table gains only needs_build on sets, no file asks for less. Paper: agents/work/ideas-1/reviews/qa-tools14.md.
- 2027-01-01, the orchestrator: review to complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.
