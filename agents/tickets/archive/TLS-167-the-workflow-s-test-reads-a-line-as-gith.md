---
id: TLS-167
team: tools
owner_team: engineering
title: The workflow's test reads a line as GitHub would, whatever spaces it starts with
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA left for follow-up tickets (the reference script, the workflow's test)
evidence: the Log of TLS-119, QA's second look of Dec 30 (one should-fix and two notes)
depends_on: TLS-119
paths: agents/orchestrator/tests/test_ci.py
assignee: coder-57
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_ci.py
tokens: 0
---

## What
QA of TLS-119 showed one way past the hardened test: where the Python package that reads YAML is missing, a line
under a check that starts with a space that is not ASCII (U+3000 or U+2003) and then `# || true` counts as a
comment in the test, while YAML makes it part of the command, and the shell would then end with 0 on a failed
check. With the package the test fails as it should. It takes a deliberate edit. Two notes beside it: a comment at
the indent of the script inside the job of all quick checks passes without the package, and the documents' word
"comments outside a step's script" holds for whole-line comments only.

## Expected outcome
The test judges the workflow's lines the same with and without the YAML package, and a line it cannot place fails.

## Proposed change
- The test's own reading refuses a line whose leading space holds anything but ASCII spaces, and treats as a
  comment only what YAML treats as one.
- One test shows that the result with and without the package is the same for the cases above (the package's
  import is made to fail inside the test).

## Accepted when
- New tests, each failing without the change: the two spaces followed by `# || true` under a check, with the
  package and without it; a comment at the script's indent inside a `run` block.
- The 15 existing tests pass unchanged, and the unedited workflow gives no fault.

## Decided
2026-12-30: complete. Reviewed (accept, by a reviewer that built none of it) and checked by QA (ready for 72fd07f1). On the audit's branch as 72fd07f1; not yet on `dev`. Follow-up: TLS-187.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-k.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, the orchestrator: depends_on set to 'TLS-119' (it was '-').
- 2026-12-30, orchestrator: assignee set to 'coder-57' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-57: coder-57 (8d9c4e44): test_ci.py takes for a space and a comment only what YAML does (other leading spaces refused, a line after a comment that ended a script refused, `4#` no comment); ci.yml unchanged; 19 tests OK with and without PyYAML (one skip without), the four new ones fail on the old reader; docs check 0 faults; the orchestrator's whole folder and GitHub not run.
- 2026-12-30, code-reviewer: Review of TLS-167 at 8d9c4e44: ACCEPT, no must-fix. Only test_ci.py changed, ci.yml unchanged, 19 tests OK, docs check 0/0; U+3000, U+2003, U+00A0 and tab lines fault with and without PyYAML; the old reader with the new tests fails 27 times. Notes: U+FFFE in a comment still differs without PyYAML (YAML rejects the file); the WORKFLOWS.md exception for comments holds for whole-line comments only; said()'s new rule has no test of its own.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `8d9c4e44`, verdict accept, nothing to fix). One file changed, `agents/orchestrator/tests/test_ci.py`; the workflow itself is unchanged, and nothing ran on GitHub. The reviewer's three notes are not put right here: a comment that holds the character U+FFFE still reads differently without the package (YAML refuses the whole file, so no shell text hides there); the new plain-space rule in `said()` has no test of its own; and the sentence of `docs/WORKFLOWS.md` on comments must say whole-line comments, which the writer does at the merge. The first two go to TLS-174's Log, the next ticket on the tests of the checks' table and workflow, if its paths hold this file; otherwise they stay here as notes.
- 2026-12-30, orchestrator: To the line above: TLS-174's paths do not hold `agents/orchestrator/tests/test_ci.py`, and no other open ticket's do, so the reviewer's first two notes stay here as notes; neither lets a shell text through.
- 2026-12-30, doc-keeper-46: TLS-167: WORKFLOWS "The checks on GitHub" now says which comments are excepted and which lines the test refuses (tried with and without PyYAML).
- 2026-12-30, code-reviewer: Review of the documents of TLS-167 at 75ad98dc: ACCEPT. The WORKFLOWS sentences match test_ci.py as probed; docs_check and reference --check pass; test_ci 19 OK. Not run: make, the push gate.
- 2026-12-30, orchestrator: The two lines above are the writer's (doc-keeper-46, from its report; its commit of this ticket's documents is `4cc1c935` on the integration branch `t/w3c`) and the documents' reviewer's own (verdict accept, with notes and no finding to fix). The code on that branch is `ddef7aa5`, byte for byte the commit its reviewer accepted. Code and documents go onto the audit's branch in one commit once the second landing's candidate is cut, so that the candidate holds only what QA has read; QA then reads the merged state.
- 2026-12-30, code-reviewer: verdict accept for commit 75ad98dc19a016b3a10fd18dc62e0f97a8c9a860: Review of the documents of TLS-167 at 75ad98dc: ACCEPT. The WORKFLOWS sentences match test_ci.py as probed; docs_check and reference --check pass; test_ci 19 OK. Not run: make, the push gate.
- 2026-12-30, orchestrator: The verdict line above holds the documents' reviewer's own words a second time, now in the tool's fixed form (the tool has it since this batch's own merge). The commit it names, `75ad98dc`, is the tip of the integration branch the reviewer read: it holds this ticket's code, byte for byte as its code reviewer accepted it, and its documents. Merged onto the audit's branch as `72fd07f1` (code, documents and the pages `reference.py` writes, in one commit); the files under this ticket's paths are the same there, which the tool checks at the move.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 72fd07f136341b965f11d162474ea2352dd5dc72: QA of 72fd07f1: both Accepted-when lines hold. 19 tests pass with PyYAML, 19 with it hidden (1 skip); the 4 new ones fail on the old reader (27 failures). Space, tab and comment cases behave as WORKFLOWS says. Two old, narrow cases still differ without PyYAML, neither lets a shell text through. ci.yml unchanged; GitHub not run.
- 2026-12-30, orchestrator: The verdict line above is QA's own: one agent that built and reviewed none of this batch read its three merged tickets in a checkout of its own at `c05b689b`, ran each ticket's tests on the old script and on the new one, and tried cases of its own in made-up folders. Its notes are filed as TLS-187 (the two shapes on which the test's two readers still differ: a `run: |` whose first line is only spaces, and U+FFFE in a comment). Its answer on the guarded test folder: no existing test line was removed, the 15 older tests pass, and every changed line of the reader is as strict or stricter.
- 2026-12-30, orchestrator: review to complete. Reviewed (accept, by a reviewer that built none of it) and checked by QA (ready for 72fd07f1). On the audit's branch as 72fd07f1; not yet on `dev`. Follow-up: TLS-187.
