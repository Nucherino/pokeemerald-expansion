---
id: TLS-165
team: tools
owner_team: engineering
title: The evidence check says "not run" for a dev commit whose tree is missing, and reads only a real branch as dev
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA found in the seat probe and the evidence check
evidence: the Log of TLS-125, the reviewer's and QA's notes of Dec 30 (three edge cases, none of them a pass that hides a change)
depends_on: -
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md
assignee: coder-79
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
Three edge cases of the comparison with `origin/dev`. A `dev` commit whose tree is missing ends in a traceback
with exit code 1 where one "not run" line and exit code 3 is meant. A ref that is a link to nowhere, a link
loop or a folder, or a bad line in `packed-refs`, reads as "no origin/dev" and the check passes on the audit's
commit alone. With no such ref, a tag named `refs/remotes/origin/dev` is taken as `dev`.

## Expected outcome
Whatever stands where `origin/dev` should be and cannot be read as that branch's commit with its files gives
"not run", exit code 3; only a clone that truly has no such ref is compared with the audit's commit alone.

## Proposed change
The three cases get the "not run" line; the reading of the ref says which of them it met. Nothing that fails
today passes.

## Accepted when
- New tests in a made-up clone for each of the three cases; each fails on today's script.
- The existing tests are unchanged and pass; `python3 tests/evidence_check.py` gives the same line on the
  repository as before.

## Decided
2026-12-30: complete. the reviewer accepted the code at 96f2765b and the documents at 94d37a2b, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-j.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: also, from the writer of guides 13 to 15 (Dec 30): with no origin/dev ref at all the evidence check says it compared with the audit's commit only and can end with 0, and the routing table's pass line (': 0 changed or missing') accepts that run, so the gate's record 'evidence: passed' can stand for a run that never compared with dev. Decide and build: either that run is 'not run' (exit 3), or the pass line asks for the words that name origin/dev; with a test.
- 2026-12-30, orchestrator: assignee set to 'coder-67' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-67: coder-67 (53da69d6): evidence_check.py says "not run" (exit 3) for a dev commit with a missing tree and for a link, loop, folder or ignored packed-refs line where origin/dev should be, and no longer takes a tag or branch of that name as dev; 5 new tests fail on the old script; tools_check 111 OK, evidence output unchanged, docs_check 0 faults, reference 0 differ; the Log's gate pass-line item is not built (test-routing.yaml is outside paths).
- 2026-12-30, code-reviewer: review of 53da69d6: fix. The three cases and their tests hold and the output on the repository is unchanged; a packed-refs line with damage after the name (e.g. a trailing NUL) still passes with exit 0; the Log's no-origin/dev item is not built and needs a decision or a follow-up.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `53da69d6`, verdict fix). Another coder (coder-68) is asked to put right the reviewer's point that must be fixed (a line of `packed-refs` with damage right after the name still passes) and one sentence of the script's opening text. The Log's second item is not built, and the builder is right that the orchestrator's notes for the build contradicted one of its two ways: the notes kept today's line and exit code for a clone that truly has no `origin/dev`, as the ticket's own "Expected outcome" does. Decided now, from the code: neither of the two ways as written. Exit code 3 for such a clone would undo what TLS-125 built on purpose, and a change of the check's passing line in the table of checks would ask a second party to skip the check for that push and for the push to `master`, which the owner's rule for `master` does not allow (all 19 checks with real passing records). The third way stays inside this ticket's paths: the script prints the words that the table's passing line holds (`: 0 changed or missing`) only when it has compared with `origin/dev`; in a clone that truly has none it still ends with 0 when nothing differs, and its last line says in other words that it compared with the audit's commit alone and that the push gate does not count the run. So the gate's record `evidence: passed` can no longer stand for a run that never compared with `dev`, and nothing that fails today passes. A further round builds it, with a test that holds the script's real last lines against the table's real pattern, once the present round is confirmed.
- 2026-12-30, coder-68: TLS-165 fix: a packed-refs line for origin/dev damaged beside the name is now "not run" (14 new cases fail on the previous script); opening text says trees. Evidence tests 36 OK, tools_check 111 OK, evidence_check output unchanged, docs_check and reference.py --check clean. Open: a run with no origin/dev still passes the gate (needs agents/config/test-routing.yaml); a missing dev blob still gives a traceback; damage inside the name is not detected.
- 2026-12-30, code-reviewer: Review of TLS-165 at 6cd4320f: accept. The packed-refs must-fix is fixed and tested; tools_check 111 OK; evidence_check gives the same line as before. Still open: a run without origin/dev passes the gate (second Log item), which needs a follow-up or an extension.
- 2026-12-30, orchestrator: The two lines above are the fixer's and the reviewer's own: the three named cases and the damaged line are accepted at `6cd4320f`. The ticket is not moved on: its Log's second item is built first, in the way decided above (the words of the gate's passing line are printed only after a comparison with `origin/dev`), by a further round with a reviewer of its own. The reviewer's notes that stay open go to a follow-up ticket: a missing blob of `dev` still ends in a traceback (exit code 1, so it fails closed), a line of `packed-refs` damaged into another valid name still reads as no `origin/dev`, a named pipe where the ref should be makes the check hang, and a loose branch `origin/dev/x` reads as a folder in the ref's place.
- 2026-12-30, coder-77: 2026-12-30, coder-77: in a clone without origin/dev a faultless run of the evidence check still ends with 0 but no longer prints ': 0 changed or missing', so the gate judges it failed (48085289); tools_check 112 OK, pre_push and routing tests 70 OK, real repository's output unchanged; open: `git fetch origin dev` does not create origin/dev in a single-branch clone.
- 2026-12-30, code-reviewer: Review of 48085289 (TLS-165): accept; a run without origin/dev no longer prints the words the gate reads a pass from, and tests show it; one note: `git fetch origin dev` does not create origin/dev in a single-branch clone.
- 2026-12-30, orchestrator: The two lines above are the third round's builder's and its reviewer's own (the review at `48085289`, verdict accept). The open note is the orchestrator's own wording, which the builder built as asked and then showed to be wrong: `git fetch origin dev` creates no `origin/dev` in a clone made with one branch only, the likeliest clone to lack it. The orchestrator tried it in made-up repositories (git 2.43): there `git fetch origin dev` leaves the ref missing, and `git fetch origin dev:refs/remotes/origin/dev` creates it, in such a clone and in an ordinary one. One more small round is asked to put that command into the script's last line, the test's expectation and the row of `tests/README.md`; the guides' sentences come with the documents at the merge.
- 2026-12-30, orchestrator: assignee set to 'coder-79' (it was 'coder-67').
- 2026-12-30, orchestrator: A coder (coder-79) is asked to put `git fetch origin dev:refs/remotes/origin/dev` into both lines of advice (the last line of a run that was not compared, and the 'not run' line's 'Delete the ref, then ...'), into the two expectations that hold them and into the row of `tests/README.md`, with a test that takes the command out of the printed line and shows that it works in a clone made with one branch. No logic and no exit code changes. The fourth point of TLS-183 (the 'not run' line's advice) is the same change and is done with it if the round is accepted.
- 2026-12-30, coder-79: coder-79: the evidence check's two lines now name `git fetch origin dev:refs/remotes/origin/dev`, which creates origin/dev in a clone of one branch too (20740309; one new test that runs the printed command, failing with the old ones; tools_check 113 OK, pre_push and routing 70 OK, docs_check and reference clean, evidence_check output unchanged); how-to 13 and 15 still name `git fetch origin`; a one-branch clone must run the command again to refresh origin/dev.
- 2026-12-30, orchestrator: The line above is the last round's coder's own (coder-79, `20740309`). Its report says which existing expectations changed and why: `test_without_origin_dev` and the helper that six 'not run' tests share now hold the new command, and nothing else of them changed. Its open remark (a clone of one branch must run the command again to refresh `origin/dev`) goes to TLS-183. A reviewer reads the round now.
- 2026-12-30, code-reviewer: - 2026-12-30, reviewer: accept 20740309; the advised fetch command works in one-branch, damaged-ref and shallow clones (a bad packed-refs line must be removed by hand first); tools_check 113 OK; guides 13 and 15 to be updated at the merge.
- 2026-12-30, orchestrator: The line above is the last round's reviewer's own (at `20740309`, verdict accept). Its should-fix is outside the ticket's paths and is the writer's at the merge: the guides 13 and 15 still quote the old command. Its two notes go to TLS-183 (a damaged line of `packed-refs` must be taken out by hand before the command works; in a clone of one branch a plain fetch does not refresh `origin/dev`, and the command has no leading `+`).
- 2026-12-30, code-reviewer: verdict accept for commit a08ca6d212841c65915d84aafd8e5707a73a4595: Review of the documents of TLS-165 at a08ca6d212841c65915d84aafd8e5707a73a4595: accept. The three 'not run' lines, the no-origin/dev behaviour and the fetch command match evidence_check.py, tried in made-up clones; 'Delete the ref' in the script's line does not work for a bad packed-refs line.
- 2026-12-30, code-reviewer: verdict accept for commit 94d37a2b8b2fc2f323e17227496a2b34c7e0d581: Second look at the documents of TLS-165 at 94d37a2b: accept; the three 'not run' messages and the fetch advice match tests/evidence_check.py.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own. The code (`20740309`, accepted by its reviewer) and its documents (doc-keeper-49, `b0062373`: docs/WORKFLOWS.md and the guides 13 and 15, each quoted line run in a made-up clone) are merged onto the audit's branch as one commit, `0a81a9fc`; every file as reviewed. After the merge: the tools check 113 tests OK, the evidence check 0 changed or missing, the documents check and the reference pages clean. The reviewer's note (the script's advice 'Delete the ref' does not work for a bad line of packed-refs) goes to TLS-183.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0a81a9fc39d674db030c96ad270b11791ce57cc7: QA of TLS-165 at 0a81a9fc: ready; in made-up clones the advised fetch works in a one-branch clone once a bad ref file is deleted, seven new tests fail on the old script, tools check 113 OK, evidence check 0 changed or missing; a bad packed-refs line still needs a hand edit (TLS-183).
- 2026-12-30, orchestrator: The line above is QA's own; its checkout was at 5398c3e1. Its notes on the advice lines are passed to TLS-183: a one-branch clone after `git fetch --refetch origin` still says 'not run'; `git update-ref -d` refuses a broken loose ref, so the file is deleted by hand; and a tag or branch that is only named like origin/dev now ends 0 (the gate still judges such a run failed, GitHub's check reads the exit code alone). QA's sentence for the guard check-scripts names that one loosening; it is kept for the third landing's reader.
- 2026-12-30, orchestrator: review to complete. the reviewer accepted the code at 96f2765b and the documents at 94d37a2b, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own
