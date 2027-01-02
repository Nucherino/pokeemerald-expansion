---
id: TLS-312
team: tools
owner_team: engineering
title: The push gate's table knows tests/gfx_check.py and tests/play/clip.py
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes the two new scripts, tests/gfx_check.py (TLS-161) and tests/play/clip.py (TLS-309), get their entries in the push gate's table [the owner's own words, Jan 1, 2027, about 18:00 UTC]. Then, asked how to go on when a test of the gate outside the paths failed: 'TLS-312 option 2' [the owner's own words, about 18:50 UTC; option 2 as put to them: keep the two scripts guarded and let the ticket change that one test, which keeps its rule for every other script, names these two as exceptions and asserts both are guarded; this adds agents/orchestrator/tests/test_pre_push.py to the paths]
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_pre_push.py, docs/ops/reference/push-gate-checks.md
assignee: coder-40
reviewer: tools.reviewer-21
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The owner's yes of Jan 1, 2027: 'Yes the two new scripts, tests/gfx_check.py (TLS-161) and tests/play/clip.py (TLS-309), get their entries in the push gate's table'. Today no rule knows either script, so a change to one asks for every check, and neither stands under the guard that asks a second party's word for a change to a check's script.

## Expected outcome


## Proposed change
In agents/config/test-routing.yaml: each script joins the guard check-scripts, and each the rule beside its sibling script (gfx_check.py beside the other scripts of the screen checks; clip.py beside anim_sheet.py). No rule, check or guard is taken out or loosened; no file may ask for fewer checks than before except these two, for which the owner's yes stands: the floor test (test_no_file_asks_for_fewer_checks_than_before) gets exactly these two files named as the allowed exception, with the date and the owner's words, and nothing wider. docs/ops/reference/push-gate-checks.md is made again with agents/orchestrator/reference.py.

## Accepted when
pre_push.py --list for a change of tests/gfx_check.py alone, and of tests/play/clip.py alone, names the guard check-scripts and the checks of the sibling's rule, not all twenty. test_routing passes; its floor test fails if any third file asks for fewer checks. reference.py --check: 0 differ.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1; on dev with the fifteenth landing (374c69dc)


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'cd agents/orchestrator/tests && python3 -m unittest test_routing; python3 agents/orchestrator/reference.py --check' (it was '-').
- 2027-01-01, the orchestrator: needs_owner set to 'yes' (it was 'no').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes the two new scripts, tests/gfx_check.py (TLS-161) and tests/play/clip.py (TLS-309), get their entries in the push gate's table [the owner's own words, Jan 1, 2027, about 18:00 UTC]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-38' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-38: The builder stopped (slot 3, from 5b2c11d4, 11 minutes; work on claude/build-slot-3 at 70aef8f2, not reviewed, NOT to be merged as it is). Built: both scripts stand in the guard check-scripts and in the three rules their sibling scripts stand in (tools, the settings check, the orchestrator's tests); each asks 6 of 20 checks, as anim_sheet.py and screens.py do; the floor test excepts these two only; a new test pins what they ask; the reference page remade; test_routing 32 OK. What stops it: test_pre_push.Routing.test_the_gate_the_check_scripts_and_the_test_folders_are_guarded, outside the paths, requires every file of check-scripts to be named by a check's command, and no command names these two (tools_check.py runs one and loads the other); it fails twice with the change. The builder's proposal: leave exactly these two names out of that test's loop and assert that both are in the guard (tried in a scratch copy: the 15 tests of test_pre_push.Routing pass). That changes a test of the gate and the ticket's paths: the owner's to allow. Asked of the owner on Jan 1, 2027.
- 2027-01-01, the orchestrator: implementing to blocked. A test of the gate outside the paths fails with the change; changing it or the ticket's paths is the owner's to allow
- 2027-01-01, the orchestrator: assignee set to 'coder-40' (it was 'coder-38').
- 2027-01-01, the orchestrator: blocked to implementing.
- 2027-01-01, the orchestrator: implementing to approved.
- 2027-01-01, the orchestrator: the owner's yes taken back, approved to proposed: "2027-01-01: Yes the two new scripts, tests/gfx_check.py (TLS-161) and tests/play/clip.py (TLS-309), get their entries in the push gate's table [the owner's own words, Jan 1, 2027, about 18:00 UTC]". Reason: The owner chose option 2 on Jan 1, 2027: the two scripts stay guarded and the ticket changes the one gate test; agents/orchestrator/tests/test_pre_push.py joins the paths
- 2027-01-01, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_pre_push.py, docs/ops/reference/push-gate-checks.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md').
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes the two new scripts, tests/gfx_check.py (TLS-161) and tests/play/clip.py (TLS-309), get their entries in the push gate's table [the owner's own words, Jan 1, 2027, about 18:00 UTC]. Then, asked how to go on when a test of the gate outside the paths failed: 'TLS-312 option 2' [the owner's own words, about 18:50 UTC; option 2 as put to them: keep the two scripts guarded and let the ticket change that one test, which keeps its rule for every other script, names these two as exceptions and asserts both are guarded; this adds agents/orchestrator/tests/test_pre_push.py to the paths]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-40: Finished by the second builder at db4fd0be (branch t/TLS-312, on the first builder's 70aef8f2): in test_pre_push.py, lines 207 to 214, a named list run_from_tools_check holds the two files with the reason, an assertIn for each, and the loop leaves out only them. test_pre_push, test_routing, test_reference 160 OK; reference.py --check 0 differ; check_config 0 faults; docs_check clean. In a scratch copy a third script added to check-scripts without a command still fails the test. Outside the paths: docs/WORKFLOWS.md, 'Which checks for which change', does not name tests/gfx_check.py in the tools_check.py row.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-21' (it was '-').
- 2027-01-01, tools.reviewer-21: verdict accept for commit db4fd0be457c5285bd6437ed95377c8e5fa81dcf: Review at db4fd0be: accept, no must-fix. Old against new table over all tracked files and lookalike paths: only the two scripts changed; each goes from 20 checks to 6 (the owner's yes) and gains the guard check-scripts; no other path lost a check or guard; an unknown path still asks 20. A third guarded script with no command fails the gate test; a third file losing checks fails the floor test; taking one exception out of the guard fails both. The exceptions are named lists. No clash with TLS-231. Ran: four test modules 254 OK, check_config 0 faults, docs_check clean, reference.py --check 0 differ. Not must-fix: docs/WORKFLOWS.md line 430 names clip.py for tools_check.py but not gfx_check.py.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1; on dev with the fifteenth landing (374c69dc)
