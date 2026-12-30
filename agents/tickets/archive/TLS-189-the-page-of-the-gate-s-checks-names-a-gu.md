---
id: TLS-189
team: tools
owner_team: engineering
title: The page of the gate's checks names a guarded file that is not there without saying it exists
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found when TLS-141 was put on an integration branch
evidence: the orchestrator, Dec 30, on the integration branch with TLS-141's table (c8f0b1eb) and the page written anew by `python3 agents/orchestrator/reference.py`: `python3 tests/docs_check.py` prints "docs/ops/reference/push-gate-checks.md: app/GNUmakefile" and "83 documents checked, 1 missing paths, 0 stale commands", exit code 1; without the table's change it prints 0 missing paths
depends_on: -
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py
assignee: coder-80
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_reference.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
`reference.py` writes the page `docs/ops/reference/push-gate-checks.md` from the gate's table and puts every
path of a guard in a code span. TLS-141 adds three names to the guard `gate-inputs` that no file has today
(`GNUmakefile`, `makefile`, `app/GNUmakefile`): `make` would read a file of such a name before the `Makefile`, so
adding one must need a second party's word. The page then names `app/GNUmakefile` as if it were a file, and the
documents check, which holds every path in a code span to exist, fails. With the table and the page as they are
after TLS-141 the gate's check `docs` would fail, so TLS-141 cannot land before this.

## Expected outcome
The page says of each guarded name whether a file of that name is in the repository, and the documents check
passes on the page as the script writes it, with TLS-141's table as with today's.

## Proposed change
- In the guards' table of the page, a path that names no file and no pattern of files in the repository is
  written so that a reader sees it is not there (for one: outside a code span, with "(no such file today)"),
  and the documents check does not read it as a path that must exist. A path that exists, and a pattern such as
  `.githooks/**`, are written as today.
- The same for a rule's paths if a rule can name a file that is not there (say whether one can).
- `tests/docs_check.py` is not changed.

## Accepted when
- A test with a made-up table whose guard names a file that is not there: the page marks it, and a page written
  from it passes `tests/docs_check.py`'s rule for paths (shown in the test or by a run in a made-up folder). The
  test fails on the script as it is.
- With today's table the page is byte for byte what it is today: `python3 agents/orchestrator/reference.py
  --check` says 0 differ before and after.
- With TLS-141's table (`git show c8f0b1eb:agents/config/test-routing.yaml`, in a made-up folder) the written
  page passes the documents check, and the three names are marked.

## Decided
2026-12-30: complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-x.md.
- 2026-12-30, orchestrator: proposed to approved. A tool fix that adds no rule: the script that writes a reference page marks a guarded name that no file has, so that the page stays true and the documents check passes on it. Found by the orchestrator when TLS-141 was put on an integration branch; TLS-141 cannot land before it (the gate's check `docs` would fail). O27 (the owner, Dec 30).
- 2026-12-30, orchestrator: assignee set to 'coder-80' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-80: coder-80: reference.py marks a guard's or rule's named file that git's index does not list, "(no such file today)"; three new tests in test_reference.py (27 OK, fail on the old script), --check 0 differ, docs_check 0 missing also with TLS-141's table; orchestrator folder 500 tests had 9 failures and 1 error (7 full disk, 3 TLS-127), all 10 pass alone.
- 2026-12-30, code-reviewer: verdict accept for commit 0af48f790d537e6cd15e215f5b90074599ace1c9: Review of 0af48f79: accept. All "Accepted when" lines met; today's page unchanged, TLS-141's table passes docs_check with three names marked, the new tests fail on the old script. Notes only (SHA-256 index misread; WORKFLOWS should say the page follows git's index). Orchestrator tests: 500 run, only the two known load failures (TLS-127).
- 2026-12-30, orchestrator: The two lines above are the builder's own (coder-80) and the reviewer's own (it did not build it). 'In the repository' is what git's index lists, read as bytes without starting a program, so two checkouts of one commit write the same page and an untracked file changes nothing; the reviewer showed it with two clones. The builder's 9 failures and 1 error in the whole folder of tests came from the disk that was full at about 11:50 UTC (7) and the known load tests (3); all ten passed alone, and the reviewer's own run of 500 tests had only the two known load failures. For the writer at the merge: docs/WORKFLOWS.md, 'Reference pages' (the page follows git's index; run the script again after `git add` or `git rm` of a guarded name; a split or sparse index is refused). The reviewer's three notes on reference.py (a SHA-256 checkout's index is misread without a refusal; an absent name with `|` is escaped twice; a tracked file deleted from disk keeps its code span) are passed to TLS-166, which changes the script next.
- 2026-12-30, code-reviewer: verdict accept for commit e8a10ce9198dc1bb400a045b6c34c385a39aae56: Review of the documents of TLS-189 at e8a10ce9198dc1bb400a045b6c34c385a39aae56: accept; the paragraph under "Reference pages" matches reference.py.
- 2026-12-30, code-reviewer: verdict accept for commit 8601cd6a05fdc5f62b8edf8beace657d83719de5: Second look at the documents of TLS-189 at 8601cd6a: accept; the diff was reread, docs_check, reference --check and ticket check passed.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own (it tried an untracked and an absent name, and a split index, in a made-up repository). The code (`0af48f79`, accepted by its reviewer) and its documents (doc-keeper-51, `b5112699`: docs/WORKFLOWS.md, 'Reference pages') are merged onto the audit's branch as one commit, `25b7b7cf`. The whole batch's tree at `16933118` equals the reviewed one at `8601cd6a` outside the records, and with TLS-141's table the documents check passes (0 missing paths), which is what this ticket was for. QA is next.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 25b7b7cfd01965c4d77701106028d98f5cc673c3: QA of TLS-189 at 25b7b7cf: ready; the page marks exactly the 3 names no tracked file has; deleted, untracked, other-case, split and sparse index cases as claimed; the index reader equals git ls-files; 3 of 3 new tests fail on the old script.
- 2026-12-30, orchestrator: The line above is QA's own (qa-release, a checkout of its own at 8f013533). Its notes: the rule pattern app/src/data/pokemon_graphics/** matches no tracked file and stays in a code span, as patterns are written as before (nothing to fix: the documents check reads paths, not patterns); a SHA-256 repository's index is misread without a refusal (already with TLS-166). Closing on the reviewer's accept, the documents' reviewer's accept and this ready.
- 2026-12-30, orchestrator: review to complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit
