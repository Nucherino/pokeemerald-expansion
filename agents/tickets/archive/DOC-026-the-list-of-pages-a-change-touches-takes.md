---
id: DOC-026
team: docs
owner_team: documentation
title: The list of pages a change touches takes a path written from inside `app/`
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: a follow-up from QA of DOC-021 (the list of pages a change touches)
evidence: QA of DOC-021 (its Log, Dec 30, commit bf392aae): `named()` called with the changed file returns nothing for docs/DESIGN.md, lines 324 and 330; read again by the orchestrator on the audit's branch (the function reads a name from the repository's root and from the page's own folder only)
depends_on: DOC-021
paths: tests/docs_check.py, tests/tools_check.py, tests/README.md, agents/teams/docs.md
assignee: coder-132
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
`python3 tests/docs_check.py --since BASE` lists the pages that name a file changed since BASE, so that a writer
knows which pages to read again after a merge. A page that names a file of the game by its path inside `app/` is
not listed when that file changes: `docs/DESIGN.md` names `src/monotype/party_grid.c` and
`src/monotype/field_moves.c` (lines 324 and 330), and the list reads a name only from the repository's root and
from the page's own folder. Two smaller things in the same option: the list cut short by a pipe
(`... --since origin/dev | head -1`) ends in a BrokenPipeError traceback, and the docs team's brief, step 4,
does not say what the list cannot see.

## Expected outcome
A page that names a file of the game the way the game's own documents do is listed when that file changes. A list
that is cut short ends without a traceback. The brief says what the list still misses.

## Proposed change
- A name is also read from inside `app/`. The builder reads how the plain run finds such a path today (it
  reports no missing path for them) and uses the same rule, so that the plain run and the list agree.
- A closed pipe ends the command quietly; the script's opening text says with which exit code.
- `agents/teams/docs.md`, step 4, names what the list does not see (a file named only by a word in running
  text, a name put together from parts), in one or two sentences.
- QA's note that `.githooks/`, named alone, counts as a name: the builder says whether that is wanted and leaves
  it as it is unless a test shows a page listed for no reason.

## Accepted when
- A test in a made-up repository, failing without the change: a page that names `src/x.c` is listed when
  `app/src/x.c` changes, and a page that names another file is not.
- The plain run prints what it prints today on the repository, and the existing tests pass unchanged.
- `python3 tests/docs_check.py --since origin/dev | head -1` ends without a traceback.

## Decided
2026-12-30: complete. QA ready at a02565ae with no must-fix; reviewer's accept at a02565ae; its should-fix goes on as TLS-209; not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-t.md.
- 2026-12-30, orchestrator: proposed to approved. a fix of the documents check's new option that QA of DOC-021 asks for; no decision about the game, the story or paid work; filed after the owner's answer O27 and approved under CLAUDE.md (bug fixes and tool fixes are built without asking); its paths name no frozen surface (it reads the game's files and changes none); it waits for the other tickets on the tools' tests, one after another
- 2026-12-30, the orchestrator: assignee set to 'coder-132' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-132: DOC-026: `docs_check.py --since` now reads a path of two parts or more from inside `app/` (docs/DESIGN.md:324 and :330 are listed) and ends with 0, no traceback, when cut short; docs team's brief says what it misses; 4 new tests fail on the old script; tools_check 135 OK, plain run byte for byte the same; whole orchestrator folder not run; one-part names such as `data/` left out on purpose.
- 2026-12-30, code-reviewer: verdict accept for commit 9c7fd9394310dd5fc5a831f0a6cbb998b5fd7d4d: Review of DOC-026 (9c7fd939): accept; the 4 new tests fail on the base script and pass on the branch, the plain run is byte for byte unchanged; should-fix: `--since` with stdout closed now ends in a traceback (the added sys.stdout.flush()).
- 2026-12-30, coder-133: DOC-026, review finding fixed (6a769fa8): `--since` with standard output closed ended in AttributeError (rc 1); it ends with 0 again (flush=True on the last print). tools_check 135 tests OK, docs_check 0 missing and 0 stale, plain run unchanged; orchestrator-tests folder not run; guard check-scripts still needs a second party's word.
- 2026-12-30, code-reviewer: verdict accept for commit 6a769fa8f949fc7e1dfd37825465472cf3647a99: Review of DOC-026 fixes (6a769fa8): accept. The closed-stdout fault is fixed (rc=0; no test covers it, a note), the four new tests fail on the base script, the plain run is unchanged, and the listed checks pass; the check-scripts guard still needs a second party's word.
- 2026-12-30, doc-keeper-78: Documents of DOC-026 (no commit; HEAD stays 6a769fa8): no document changed. docs/WORKFLOWS.md (the paragraph on --since) is still true: it does not say where names are read from, and 'ends with 0 whatever it lists' holds (rc 0 with `| head -1`, no traceback). docs/ops/ and docs/learn/ do not describe --since. tests/README.md and agents/teams/docs.md left as instructed; step 4's new sentence agrees with named(). docs_check 0 missing and 0 stale, reference.py --check 0 differ, ticket.py check 0 faults. Not checked: no tests run, and no test of the closed-stdout case.
- 2026-12-30, code-reviewer: verdict accept for commit 6a769fa8f949fc7e1dfd37825465472cf3647a99: Review of the documents of DOC-026 at 6a769fa8: accept. No document commit is needed; step 4 of agents/teams/docs.md and the script's opening text match the code (tried in a made-up repository); tests/README.md and docs/WORKFLOWS.md still hold; reference.py --check 0 differ, docs_check 0 missing and 0 stale, ticket.py check 0 faults, tools_check 135 tests OK. Not run: the orchestrator's tests.
- 2026-12-30, orchestrator: The six lines above: the builder's own (coder-132), the reviewer's own (accept at 9c7fd939, one should-fix: the list ended in a traceback with standard output closed), the second coder's own (coder-133, that finding put right in 6a769fa8), the reviewer's own second look (accept at 6a769fa8), a line the orchestrator put together from the document writer's report (the writer gave no line of its own; every clause is the report's), and the documents' reviewer's own (accept; no document commit was needed). Merged as ONE commit on the audit's branch, edb1c702a7603d9fa77ba479b96cf8739be4989b: the two commits applied cleanly, and tests/docs_check.py, tests/tools_check.py and agents/teams/docs.md are the same there as at 6a769fa8 (git rev-parse of each); tests/README.md, the ticket's fourth path, was not changed (builder, writer and both reviewers: it still holds). The orchestrator read the whole change. On the merged state, by the orchestrator: tools_check 'Ran 135 tests in 75.092s' 'OK'; docs_check '83 documents checked, 0 missing paths, 0 stale commands'; `--since origin/dev | head -1` with codes 0 0; with standard output closed 0; test_reference 'Ran 42 tests' 'OK'; reference.py --check 0 differ; check_config three times 0 faults; evidence check 0 changed or missing; ticket check 0 faults. NOT yet run on the merged state: the whole folder of the orchestrator's tests; it is run once for this batch (with TLS-177 and TLS-203) before QA reads it. Left open, as the reviewers' notes: no test covers the list with standard output closed (the fault could come back unseen); a name written through the link app/test (`test/...`) is still not matched to a change under tests/unit (it was so before). The guard check-scripts needs a second party's word at the landing (tests/docs_check.py, tests/tools_check.py): QA of this batch gives its sentence.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: To review on the checks named in the line above (the ticket's own tests and the reference tests on the merged state); the whole folder of the orchestrator's tests follows once for the batch, before QA. The next ticket that shares tests/tools_check.py (TLS-202) is built on top of this merge.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, code-reviewer: verdict accept for commit a02565ae2143ae41ee7d6ad5e89bee63a1dde49d: Review of DOC-026's files at a02565ae: accept. docs_check.py, docs.md (and tests/README.md) are as at 6a769fa8; tools_check.py differs only by TLS-202's 88 added lines (32f4175a), all in AnimSheet; DocumentsSince and its helpers are unchanged, nothing shared is affected, and its 13 tests pass from a scratch copy.
- 2026-12-30, orchestrator: The line above is a reviewer's own (an agent that built and reviewed none of this ticket before, read-only; 1 agent, 51,834 tokens), asked for before QA because one file under this ticket's paths, tests/tools_check.py, was changed again after this ticket's merge by TLS-202 (32f4175a, five tests added to the class AnimSheet): the earlier accept (at 6a769fa8, the same files as edb1c702) would not count for the commit QA reads. The reviewer compared the files (one hunk of 88 added lines inside AnimSheet, identical to TLS-202's commit; by the syntax tree AnimSheet is the only top-level item that differs), looked for what the two classes share (the module's Folder, write, REPO and imports; AnimSheet's change of folder is undone before its temporary folder goes, its patches are context-managed) and ran DocumentsSince from a scratch copy (13 tests, OK). It also read tests/README.md, the ticket's fourth path, which the orchestrator's brief had left out of its list: the same in both commits. Not run by it: the whole tools check (QA does, at the same commit).
- 2026-12-30, qa-release: verdict ready for commit a02565ae2143ae41ee7d6ad5e89bee63a1dde49d: QA of DOC-026 at edb1c702: ready; no old line lost, plain check unchanged, 4 new tests fail on the old script. Should-fix: with PYTHONUNBUFFERED=1 (set on this machine) the reader-stops test still passes with flush=True removed.
- 2026-12-30, orchestrator: The line above is QA's own (one QA agent new to the ticket, in a checkout of its own at a02565ae, where it ran; its line names the ticket's merge commit). No must-fix. Its one should-fix is about the ticket's own test, not its behaviour: on a machine that sets PYTHONUNBUFFERED the reader-stops test passes even with the final flush taken out, because the test hands the machine's environment on; the behaviour is right with and without the variable (QA tried both). It goes on as a ticket of its own, TLS-209 (a test made stronger; no expectation loosened). Notes kept and not acted on: the plain check with a stopped reader or a full disk still ends in a traceback, old and new alike (not this ticket's); the opening text's 'a path of two parts or more' is narrower than the code for three contrived spellings. Closed on QA's word; not yet on `dev`.
- 2026-12-30, the orchestrator: review to complete. QA ready at a02565ae with no must-fix; reviewer's accept at a02565ae; its should-fix goes on as TLS-209; not yet on dev
