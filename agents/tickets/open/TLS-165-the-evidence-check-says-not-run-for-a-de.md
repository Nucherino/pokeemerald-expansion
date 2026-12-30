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
