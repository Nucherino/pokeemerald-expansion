---
id: TLS-195
team: tools
owner_team: engineering
title: The evidence check: a stored file on disk that cannot be read, and the guides' line for an unreadable packed-refs
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by QA of nine merged tool fixes and by the reviewers of TLS-154 and TLS-129
evidence: QA of TLS-183, Dec 30, at `0f5d5bf5`, in made-up clones: a stored file, a closed ticket or a folder of a saved run on disk with no read permission ends `tests/evidence_check.py` in a traceback with exit code 1 (`CalledProcessError ... git hash-object`, `PermissionError ... game.sav`), old script and new alike, while the script's opening text and `docs/WORKFLOWS.md` say a file the check has to compare and cannot read is "not run" (3); a `packed-refs` with no read permission prints the shallow-clone line (3), and `git fetch --unshallow`, which that line advises, fails in a complete clone, while guides 13 and 15 say the line says "Put that right"; a named pipe where a compared loose object or `.git/HEAD` stands still hangs the check
depends_on: -
paths: tests/evidence_check.py, tests/tools_check.py
assignee: coder-146
reviewer: -
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
TLS-183 made the evidence check end with "not run" (exit code 3) where git cannot give it a file to compare.
QA found three places where what is written is more than what the script does. A stored file on disk that the
check may not read ends in a traceback with 1, not in "not run": that fails closed, and it was so before, but
the opening text and the documents say otherwise. Two how-to guides name the wrong line for a `packed-refs`
that may not be read. And the limit on hanging names only a symbolic ref that leads to a pipe, while a pipe in
place of a compared loose object or of `.git/HEAD` hangs the check too.

## Expected outcome
Every sentence about the check's "not run" lines is true of the script: in its opening text, in
`tests/README.md`, in `docs/WORKFLOWS.md` and in the two guides. A file on disk that cannot be read ends the
check with one line that names the file, not with a traceback.

## Proposed change
- A stored file, a closed ticket or a folder on disk that the check has to read and may not: "not run" with 3
  and one line that names the first such path, or a failure with 1 and such a line; the builder says which and
  why, and nothing that fails today may pass.
- The opening text and `tests/README.md` name the pipes that still hang the check (a compared loose object,
  `.git/HEAD`), or the check no longer hangs on them.
- Guides 13 and 15: the sentence for a `packed-refs` that may not be read says what the script prints (the
  line that speaks of a shallow clone, whose advised fetch fails in a complete clone), and "Put that right" is
  named for the case that prints it (a folder of refs that may not be read).
- No case that ends with 1 today ends with 0.

## Accepted when
- New tests in `tests/tools_check.py`, in made-up clones as its class Evidence builds them, each failing
  without the change: a stored file, a closed ticket and a saved run's folder that may not be read (skipped
  with a reason where the test runs with rights that read everything).
- A reviewer runs each changed sentence of the documents against the script in a made-up clone.
- `python3 tests/tools_check.py` passes; `python3 tests/evidence_check.py` says 0 changed or missing.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ab.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up of the kind the owner's answer O27 names (a tool fix or a document that needs no yes), found by QA of the merged batch on Dec 30 with runs in made-up folders; approved under CLAUDE.md (tool fixes and documents are built without asking) and reported to the owner in the questions page, point 26; its paths name no frozen surface of the audit; built under the three-party rule
- 2026-12-30, orchestrator: At the assignment: the documents leave the ticket's paths (tests/README.md, docs/WORKFLOWS.md and the two guides of docs/ops/how-to/, 13 and 15). Since Dec 30, 16:50 UTC the documents of a batch's code tickets are written by one writer at a time, after the code is accepted; the builder gives the old and the new sentence for each place in its report, and the merge's one commit still carries the documents. The builder is told one rule for a test or a file outside the paths that would have to change: stop and say so. A note from DOC-030's review for this line: the documents check takes a folder's path with a placeholder for missing where the same path with a file name passes; that is tests/docs_check.py, not this ticket's script: kept as a note only.
- 2026-12-30, the orchestrator: paths set to 'tests/evidence_check.py, tests/tools_check.py' (it was 'tests/evidence_check.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, docs/ops/how-to/13-verify-a-rounds-evidence.md, docs/ops/how-to/15-verify-a-frozen-surface.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-146' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
