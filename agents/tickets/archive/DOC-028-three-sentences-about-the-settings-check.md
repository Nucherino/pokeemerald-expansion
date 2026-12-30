---
id: DOC-028
team: docs
owner_team: documentation
title: Three sentences about the settings check say what the check does
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from QA of TLS-167, TLS-135 and TLS-171
evidence: QA of TLS-135 at eebcf072 (its Log, Dec 30): in made-up folders a model set in a script under `agents/sim/tests` or `agents/sim/calibration/tests` is a fault, while `agents/teams/README.md` says the check leaves out "the two folders of tests"; `python3 agents/orchestrator/check_config.py` prints three lines, and two pages show two
depends_on: -
paths: agents/teams/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/ops/reference/teams.md
assignee: doc-keeper-49
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Three sentences written with TLS-135 are not exact:
- `agents/teams/README.md` says the settings check does not read "the two folders of tests". It leaves out
  `tests/` and `agents/orchestrator/tests/` only; the simulator's two test folders are read.
- The lesson "who may start and decide" and `docs/ops/reference/teams.md` show two of the lines the check
  prints. It prints three.

## Expected outcome
A reader who runs the check sees what the page shows, and knows which folders the check leaves out.

## Proposed change
- The guide names the two folders that are left out, as the script's own list has them.
- Both pages show the three lines as the command prints them on the repository, or say that a third line follows.

## Accepted when
- Each changed sentence is true of `agents/orchestrator/check_config.py` and of what the command prints.
- `python3 tests/docs_check.py` finds nothing.

## Decided
2026-12-30: complete. the reviewer accepted the text at 94d37a2b, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-w.md.
- 2026-12-30, orchestrator: proposed to approved. A document fix: three sentences are made true of the script. O27.
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-49' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: verdict accept for commit a08ca6d212841c65915d84aafd8e5707a73a4595: Review of the documents of DOC-028 at a08ca6d212841c65915d84aafd8e5707a73a4595: accept. The unread folders and the third output line match check_config.py, tried in a copy; its own docstring still says 'the two folders of tests'.
- 2026-12-30, code-reviewer: verdict accept for commit 94d37a2b8b2fc2f323e17227496a2b34c7e0d581: Second look at the documents of DOC-028 at 94d37a2b: accept; the three sentences match check_config.py and its three printed lines.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own. Written by doc-keeper-49 (`5e826cdd`): the teams' guide names what the settings check does not read, and the lesson and the reference page show the third line it prints. Merged onto the audit's branch as `d2571acd`, the three files as reviewed. The reviewer's note (the script's own opening text still says 'the two folders of tests') is code and goes to TLS-188, which changes that script.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit d2571acdd932e9f1cce217623fef8831e0040a72: QA of DOC-028 at d2571acd: ready; the two pages' second and third lines match the script's output exactly, and made-up model settings are missed only under the folders the guide names (`app/` except `dev_scripts`, `tests/`, the orchestrator's tests, the script itself).
- 2026-12-30, orchestrator: The line above is QA's own; its checkout was at 5398c3e1. Its note is passed to TLS-188, which changes the same sentence next: 'it does not read tests/' is true of the search for models and efforts only; the same script's search for the retired model table does read tests/.
- 2026-12-30, orchestrator: review to complete. the reviewer accepted the text at 94d37a2b, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own
