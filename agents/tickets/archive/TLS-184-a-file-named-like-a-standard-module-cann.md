---
id: TLS-184
team: tools
owner_team: engineering
title: A file named like a standard module cannot stand beside the gate's scripts unnoticed
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-165, TLS-141 and TLS-182
evidence: the review of TLS-141 (its Log, Dec 30, commit c8f0b1eb): with a made-up `agents/orchestrator/json.py` in a clone, `guarded()` asked for no guard and `pre_push.py` itself ended with "module 'json' has no attribute 'loads'"; the orchestrator listed the tracked Python files on the audit's branch and found none named like a module of the standard library outside `app/`
depends_on: TLS-174, TLS-175
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
assignee: coder-154
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
A Python script run by its path finds the modules beside it before the standard library's. A new file
`agents/orchestrator/json.py` therefore takes the place of `json` for the push gate, the queue, the job runner
and the check of a job's approval, and no guard asks a second party to read it: the guards name files, and the
table's own comment says that a guard does not cover what a guarded script imports. The reviewer's file made the
gate end with an error, which refuses the push. A file written with more care could change what one of those
scripts reads and leave it running.

## Expected outcome
A tracked Python file whose name is that of a module of the standard library is a fault of the settings check,
wherever a script is run from, so it cannot reach `dev` unnoticed.

## Proposed change
- The settings check gains one rule: no tracked `.py` file outside `app/` is named like a module of the
  standard library (Python's own list, `sys.stdlib_module_names`), and no folder that holds scripts has a
  package of such a name. A fault is one line that names the file. The builder says what it does about `app/`
  (the game's build scripts run from there) and why.
- The rule's own script cannot be fooled by the file it looks for: the builder says how (the standard modules it
  needs are loaded before its own folder is put on the path, or the names are compared without importing
  anything from that folder), with a test in a made-up folder that holds such a file.
- TLS-174 makes a change to any scanned script ask for the settings check, so the rule runs at the push that
  adds such a file; this ticket waits for it.

## Accepted when
- Tests in made-up folders, failing without the change: `json.py` beside the scripts, a package folder
  `subprocess/`, and a file beside the rule's own script are each one fault that names the file; a file named
  like no standard module is none.
- On the repository the check ends with 0 faults, and no existing test changes.

## Decided
2026-12-30: complete. QA: ready at ec07588b, no must-fix


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-u.md.
- 2026-12-30, orchestrator: Not approved by the orchestrator: this ticket adds a rule to the settings check (a file's name alone becomes a fault), so it changes what every later push is asked. The questions page, point 26, asks the owner whether a follow-up found in a review may be filed as approved only when it changes no rule; until that answer this ticket stays proposed. Nothing is built for it.
- 2026-12-30, the orchestrator: proposed to approved. The owner's answer of Dec 30, 16:25 UTC (O30, "2) B": "B (best fit): build all four now, with reviewer and QA as always.", of TLS-184, TLS-185, TLS-193 and TLS-199).
- 2026-12-30, the orchestrator: assignee set to 'coder-154' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-154: Dec 30, coder-154: built (aa0d50db). check_config.py has the rule `module_names` (tracked .py or package outside app/ named like a standard module) and cannot be fooled by such a file beside it; 8 new tests, 61 OK; 0 faults on the repository; whole folder 658 tests with 3 known load failures. Open: app/dev_scripts is not covered, and pre_push.py still imports from its own folder.
- 2026-12-30, code-reviewer: verdict accept for commit aa0d50db6d87f9ca520e1016ea09fba0a1a2fcc4: Review of TLS-184 at aa0d50db: accept; the 8 new tests fail on the base script, old and new scripts agree on the older tests (252 paired runs), only the three known load-dependent failures in the folder; notes: the gate's own imports, app/dev_scripts and .pyc/.so are not covered, and two documents need the new rule.
- 2026-12-30, orchestrator: The two lines above are the builder's own and the reviewer's own (2 agents, 216,252 tokens). Accepted with notes only; the reviewer broke the change four ways in a made-up copy (the base script: all 8 new tests fail; without the first removal from the import path, without the lowercasing, without the link branch, without the exception for app/: the matching tests fail) and ran old against new over the 53 older tests (252 paired runs: no difference but the new line). Both ran the whole folder: 658 tests, the three load-dependent ones of TLS-127's list failed and no other. The orchestrator's decisions on the notes: the gate's and the queue's own scripts still put their folder first on the import path, and app/dev_scripts is not looked at by the new rule: both are TLS-207, filed from these two reports and approved as a tool fix that changes no rule (the owner's O29). A sourceless .pyc or .so beside a script is not looked at: left, and the script's opening text says so. The documents (two rows of docs/WORKFLOWS.md, the two READMEs' rows, the lesson's and the reference pages' sample output) are written by the batch's one writer with the builder's old and new sentences. Not merged yet: it goes onto the audit's branch as one commit with its documents. The push that carries it needs a second party's word for the guards `check-scripts` and `test-folders`.
- 2026-12-30, code-reviewer: verdict accept for commit 195496efb636c9ef7f5d41c262cf3d6034cbccf2: Review of the documents of TLS-184 at 195496ef: accept. The changed sentences match module_names and set_elsewhere on made-up trees; the sample output matches the script; DOC-031's three leftovers are applied; note for the merge: docs/HANDOFF.md still describes TLS-184 wrongly.
- 2026-12-30, code-reviewer: verdict accept for commit 030277831b4372e19ffbb5b73a6725982fbb785d: Second look at the documents of TLS-184 at 030277831b4372e19ffbb5b73a6725982fbb785d: accept; the handoff now names the ticket rightly, the rule's sentences match module_names() and its printed line, docs_check, reference --check and ticket check pass.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own (its first look, and its second after another writer put right the one finding: the handoff, the orchestrator's own file, described this ticket with TLS-193's words; corrected in a commit of its own, `6486c779`). The writer (doc-keeper-110) gave no line of its own; from its report: both rows of docs/WORKFLOWS.md, the two READMEs' rows, the student's page (the check's four lines as the script prints them, and Python, module and standard library explained before use) and docs/ops/reference/teams.md say what the settings check looks for now; DOC-031's three leftovers are done ('no other tracked script it reads', 'the orchestrator's tests', the check does not read itself), and docs/ops/reference/approvals.md had the same too-wide wording and is corrected. Merged onto the audit's branch as ONE commit, code and documents (c52e2ec9): the two files under the ticket's paths are the same as in the commit the code's reviewer accepted (aa0d50db) (compared). On the merged state: the four test files, 195 tests OK; the settings check prints four lines, each 0 faults. The push that carries it needs a second party's word for the guards `check-scripts` and `test-folders`.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit ec07588b2312fe181e1c6c413d3648307c3638d1: QA of TLS-184 at c52e2ec9: ready; old and new settings check differ only by the fourth line (252 paired runs and own cases); all 8 new tests fail on the old script; no must-fix, notes only.
- 2026-12-30, orchestrator: The line above is QA's own (the QA seat; an agent that built and reviewed none of this batch, in a checkout of its own at `ec07588b`; the three QA agents of the batch used 743,452 tokens together): ready, no must-fix, no should-fix. Three notes: one changed sentence of a student's page uses the word Python seven lines before the page explains it (to DOC-018's Log); a folder `agents/orchestrator/conf/` with an `__init__.py` would be loaded in place of conf.py by the settings check and by the gate, with no fault and no second party's word asked, as before this change (to TLS-207's Log: the same family as its own subject); and the table reads a file's ending without regard to case where the gate does not, with no practical effect (recorded here only). Closed on QA's word.
- 2026-12-30, the orchestrator: review to complete. QA: ready at ec07588b, no must-fix
