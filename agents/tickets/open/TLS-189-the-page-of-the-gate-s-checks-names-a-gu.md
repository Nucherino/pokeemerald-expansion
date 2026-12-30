---
id: TLS-189
team: tools
owner_team: engineering
title: The page of the gate's checks names a guarded file that is not there without saying it exists
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-x.md.
- 2026-12-30, orchestrator: proposed to approved. A tool fix that adds no rule: the script that writes a reference page marks a guarded name that no file has, so that the page stays true and the documents check passes on it. Found by the orchestrator when TLS-141 was put on an integration branch; TLS-141 cannot land before it (the gate's check `docs` would fail). O27 (the owner, Dec 30).
- 2026-12-30, orchestrator: assignee set to 'coder-80' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
