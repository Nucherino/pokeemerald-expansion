---
id: TLS-161
team: tools
owner_team: art
title: A check redraws each generated screen and compares it with the file in the game
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, art: ART-F3 and ART-O2 (confirmed); CLAUDE.md, rule 3
depends_on: -
paths: tests/gfx_check.py, tests/tools_check.py, agents/config/test-routing.yaml, tests/README.md
assignee: coder-26
reviewer: merge.reviewer-3
tests: python3 tests/gfx_check.py; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Generated files are changed in their script, never by hand (rule 3). Of the 19 generator scripts in
`app/dev_scripts/` one has a check. For the ten that draw screens nothing compares a picture in the game with what
its script draws, so a hand edit or a stale picture is found by nothing.

## Expected outcome
A generated screen that is not what its script draws fails a check, with the file's name.

## Proposed change
A check outside `app/` runs each screen generator into a scratch folder and compares the result with the committed
file; it writes nothing under `app/`. The routing table runs it for a change of a generator or of a generated
picture. If a generator does not draw today's file, that is a finding for the orchestrator: the check's first run
lists such files, and none is "repaired" by the ticket.

## Accepted when
- A test with a made-up generator: one changed pixel fails the check and names the file.
- The first run's result on the repository is in the report, file by file; nothing under `app/` changed.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2027-01-01, the orchestrator: assignee set to 'coder-26' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-26: Built on a machine of its own (branch claude/build-slot-3, 32fd2bb4, 29 minutes): the new tests/gfx_check.py runs each of the 12 picture generators on a scratch copy and names each file of the game that differs from what its script wrote; nothing under app/ is written; tools_check.py runs it on made-up generators and on the game; the routing table asks for the check tools for a generator or a drawn folder, with no new check name. First run on the repository: 85 files, none differs. At the landing: python3 agents/orchestrator/reference.py (one line of docs/ops/reference/push-gate-checks.md; test_reference fails until then). Not fixed: in a shallow clone the check ends as not run; without Pillow tools_check.py fails on this part; docs/WORKFLOWS.md does not list the script.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-12' (it was '-').
- 2027-01-01, tools.reviewer-12: verdict fix for commit 32fd2bb45542be9cb629785c097a0de65b66d4fe: The machine's reviewer: fix, with no must-fix: it asks for tests/gfx_check.py in the guard check-scripts and in the rule that lists tests/tools_check.py. Both change the push gate's table and are the owner's to allow; the builder ran no fix round.
- 2027-01-01, the orchestrator: testing to blocked. Built and read; its reviewer's verdict is fix with no must-fix, and what it asks for (the new script in the guard check-scripts and in a rule of the routing table) changes the push gate, which is the owner's to allow. Asked of the owner on Jan 1, 2027. The work stays on its machine's branch.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-20' (it was 'tools.reviewer-12').
- 2027-01-01, tools.reviewer-20: verdict accept for commit 32fd2bb45542be9cb629785c097a0de65b66d4fe: Second review at 32fd2bb4, with the gate entries set aside (they are TLS-312): accept, no must-fix. Ran: gfx_check in a full clone, 85 files, 0 differ, exit 0, 5 s; all 85 drawn files altered at once, all 85 named; GeneratedScreens 9 pass and all 9 fail on the start commit; tools_check in a shallow clone 273 tests, 5 skipped, 1 Fleet failure that also fails on the start commit; docs_check 0 missing; check_config 0 faults; test_routing 29 pass. Not must-fix: in a shallow clone (the session's own checkout is one) a changed picture gives exit 3, not a failure, and the tools_check test then skips, so the gate there checks no screens until the clone is made whole; docs/WORKFLOWS.md does not name gfx_check.py. Not run: make, emulator, the other orchestrator tests, a run without Pillow.
- 2027-01-01, the orchestrator: blocked to testing.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, merge.reviewer-3: verdict accept for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: Merge review at f8ba2de1: whole; differences are other accepted tickets.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-3' (it was 'tools.reviewer-20').
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)
