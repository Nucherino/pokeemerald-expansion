---
id: TLS-306
team: tools
owner_team: engineering
title: The unit-test file of the hack is split by area, so that tickets stop sharing it
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: The owner, Jan 1, 2027, to three options for faster development: "Option 2 seems ideal, we can also increase the number of builders if we are creating new cloud machines. Make it a standing yes standard for option 2 moving forward." And to the question of the number: "Yes, set the number to five builders at once, sharing the pool of five machines with the check machines, make this the standard going forward with a standing yes approval from me"
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: tests/unit/, tests/README.md, docs/ARCHITECTURE.md, app/README.md, app/Makefile, tests/docs_check.py
assignee: coder-10
reviewer: merge.reviewer-3
tests: make -j4; make check -j4 with the list of test names before and after compared; python3 tests/docs_check.py; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Every gameplay ticket adds its test to tests/unit/monotype.c, so every such ticket names that file in its paths, and the rule lets builders work side by side only when paths do not overlap. On Jan 1, 2027 four tickets (BAL-037, ANI-036, ANI-037, UI-033) were built one after another for that reason and took 5 hours 40 minutes.

## Expected outcome


## Proposed change
tests/unit/monotype.c becomes several files by area (one each for teams and bosses, shops and items, text, battle feel and animation, screens, story and gates, or as the file's own sections suggest), with what they share in one header. No test is changed, added or dropped: the tests only move. The documents that name the file (CLAUDE.md rule 5, tests/README.md, docs/WORKFLOWS.md, app/README.md, the routing table and its guard for the unit tests) name the folder or the new files. A ticket then names the one file of its area, or a new file of its own.

## Accepted when
make check -j4 runs exactly the tests it ran before the split: the same count of tests with the same names, passed, known failing, assumptions failed and to do, compared by a list of the names before and after. The guard for the unit tests covers every new file. docs_check, tools_check and check_config are clean. A second party's word for the guard is recorded at the landing.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'tests/unit/, tests/README.md, docs/WORKFLOWS.md, docs/ARCHITECTURE.md, app/README.md, CLAUDE.md, agents/config/test-routing.yaml, app/Makefile, tests/tools_check.py, tests/docs_check.py' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'make -j4; make check -j4 with the list of test names before and after compared; python3 tests/docs_check.py; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, to three options for faster development: "Option 2 seems ideal, we can also increase the number of builders if we are creating new cloud machines. Make it a standing yes standard for option 2 moving forward." And to the question of the number: "Yes, set the number to five builders at once, sharing the pool of five machines with the check machines, make this the standard going forward with a standing yes approval from me""
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: paths set to 'tests/unit/, tests/README.md, docs/ARCHITECTURE.md, app/README.md, app/Makefile, tests/docs_check.py' (it was 'tests/unit/, tests/README.md, docs/WORKFLOWS.md, docs/ARCHITECTURE.md, app/README.md, CLAUDE.md, agents/config/test-routing.yaml, app/Makefile, tests/tools_check.py, tests/docs_check.py').
- 2027-01-01, orchestrator: paths made shorter so that TLS-307 can be built beside it: docs/WORKFLOWS.md, CLAUDE.md, the routing table and tests/tools_check.py are left out (the guard already names tests/unit/**). The lines in documents outside the paths that name the file are written by the orchestrator at the merge.
- 2027-01-01, the orchestrator: assignee set to 'coder-10' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-10: Built on branch t/TLS-306 (1ff08171): tests/unit/monotype.c (162 tests) is now 14 files by area and one shared header in tests/unit/monotype/. No test changed, added or dropped. make check -j4 before and after: 5844 passed, 0 failed, 18 known failing, 393 to do, 6282 total; the 6282 per-test result lines are the same. docs_check is not clean on the branch alone: 12 places outside the ticket's paths still name the old file, and the orchestrator writes them at the merge.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-3' (it was '-').
- 2027-01-01, tools.reviewer-3: verdict accept for commit 1ff0817107bd6e8d4eade01e9f35b82e791a6847: Review: accept, no must-fix. Own parser over both commits: 162 tests before and after, each old test present once with the same text, none new; the only other differences are 14 include lines, the header, 13 helpers made static inline and one table made global. All 14 files compile and link with no warning; the test runner, once per file, passed 162 of 162. One should-fix for the merge: the README's line on screens.c. The places that name the old file outside the ticket's paths are the merge's.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 35f603fc995751d628b1a0118b81248ebbfa0a42: QA of the batch (35f603fc): only tests moved, 162 before and after with the same names and bodies; make check -j4 5844 passed, 0 failed, 6282 total, as before the split; the one file wild.c 11 passed; smoke 55 of 55; the whole folder of the orchestrator's tests 1000 OK. Report: agents/work/ideas-1/reviews/qa-batch12.md
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer-2' (it was 'tools.reviewer-3').
- 2027-01-01, merge.reviewer-2: verdict accept for commit 43d8257825d906d256441af4d8f8cdb5a25e0c16: Merge review at 43d82578: accept. Only tests/README.md differs: TLS-309's clip.py lines and the screens.c description its reviewer asked for. tests/unit and its other paths are identical.
- 2027-01-01, orchestrator: Not closed at the fourteenth landing: QA's ready is for 35f603fc, and tests/README.md has since gained TLS-309's lines. The merge reviewer accepted the landed files; QA's word on them is asked with the next batch.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, merge.reviewer-3: verdict accept for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: Merge review at f8ba2de1: whole; no test removed; differences are accepted tickets and their merges.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-3' (it was 'merge.reviewer-2').
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)
