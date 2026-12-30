---
id: TLS-165
team: tools
owner_team: engineering
title: The evidence check says "not run" for a dev commit whose tree is missing, and reads only a real branch as dev
status: implementing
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
assignee: coder-67
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-j.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: also, from the writer of guides 13 to 15 (Dec 30): with no origin/dev ref at all the evidence check says it compared with the audit's commit only and can end with 0, and the routing table's pass line (': 0 changed or missing') accepts that run, so the gate's record 'evidence: passed' can stand for a run that never compared with dev. Decide and build: either that run is 'not run' (exit 3), or the pass line asks for the words that name origin/dev; with a test.
- 2026-12-30, orchestrator: assignee set to 'coder-67' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-67: coder-67 (53da69d6): evidence_check.py says "not run" (exit 3) for a dev commit with a missing tree and for a link, loop, folder or ignored packed-refs line where origin/dev should be, and no longer takes a tag or branch of that name as dev; 5 new tests fail on the old script; tools_check 111 OK, evidence output unchanged, docs_check 0 faults, reference 0 differ; the Log's gate pass-line item is not built (test-routing.yaml is outside paths).
- 2026-12-30, code-reviewer: review of 53da69d6: fix. The three cases and their tests hold and the output on the repository is unchanged; a packed-refs line with damage after the name (e.g. a trailing NUL) still passes with exit 0; the Log's no-origin/dev item is not built and needs a decision or a follow-up.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `53da69d6`, verdict fix). Another coder (coder-68) is asked to put right the reviewer's point that must be fixed (a line of `packed-refs` with damage right after the name still passes) and one sentence of the script's opening text. The Log's second item is not built, and the builder is right that the orchestrator's notes for the build contradicted one of its two ways: the notes kept today's line and exit code for a clone that truly has no `origin/dev`, as the ticket's own "Expected outcome" does. Decided now, from the code: neither of the two ways as written. Exit code 3 for such a clone would undo what TLS-125 built on purpose, and a change of the check's passing line in the table of checks would ask a second party to skip the check for that push and for the push to `master`, which the owner's rule for `master` does not allow (all 19 checks with real passing records). The third way stays inside this ticket's paths: the script prints the words that the table's passing line holds (`: 0 changed or missing`) only when it has compared with `origin/dev`; in a clone that truly has none it still ends with 0 when nothing differs, and its last line says in other words that it compared with the audit's commit alone and that the push gate does not count the run. So the gate's record `evidence: passed` can no longer stand for a run that never compared with `dev`, and nothing that fails today passes. A further round builds it, with a test that holds the script's real last lines against the table's real pattern, once the present round is confirmed.
