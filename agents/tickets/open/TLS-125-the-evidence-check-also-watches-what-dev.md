---
id: TLS-125
team: tools
owner_team: engineering
title: The evidence check also watches what dev already holds
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings ev-1 (confirmed), ev-5 (partly)
depends_on: TLS-107
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md
assignee: coder-19
reviewer: -
tests: python3 tests/evidence_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
`tests/evidence_check.py` compares the stored games, results, calibration and closed tickets with the audit's
commit of Dec 28 and one pinned record. Whatever was stored after that commit (a round's manifest, the checks'
records, the reports of Dec 29 and 30, the tickets closed since: 23 of them) can change or vanish without the
check noticing.

## Expected outcome
A stored file that `dev` already holds is as fixed as one from the audit's commit: the check fails when one is
changed or missing, unless the list of allowed changes names it.

## Proposed change
- Beside the audit's commit, the check compares with `origin/dev` as this machine last fetched it (when the ref
  exists; a first line says which commit it used, or that it found none): every file under the watched folders
  and the tickets' archive that `dev` holds must be there unchanged, closed tickets may gain lines, and `ALLOWED`
  holds for both.
- `ALLOWED` gets the files that are still being written, each with its date and reason: the documents of the
  audit of Dec 30 under `agents/results/audit-dec30/` until that audit ends.
- The first lines of the script and `tests/README.md` say what is watched and what is not.

## Accepted when
- Tests in `tests/tools_check.py` with a made-up repository: a file that only `dev` holds is changed, is deleted,
  a ticket closed after the audit's commit loses a line: each fails; a new file, a grown ticket and an allowed
  file pass; a clone without `origin/dev` says so and checks against the audit's commit as today.
- On this repository the check passes and reports how many files each of the two commits gave it.
- This ticket changes a check's own script: the push needs a second party's word (TLS-107), and the report says
  so.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, the orchestrator: assignee set to 'coder-19' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: review of 2a24c20f: ACCEPT, with two should-fix points. (1) To another coder: when refs/remotes/origin/dev exists but names an object this clone does not have, or one that is no commit, the script says there is no origin/dev and ends with 0, so the comparison with dev is off without a word; it must end as 'not run'. (2) The orchestrator's: a run of a check for a commit whose record dev already holds writes over that record, and this check then fails; the documents say so at the merge, and a ticket is filed for the gate. On made-up repositories the new script refused everything the old one did, and also a renamed file only dev holds, a blank line lost in a later ticket and a rewritten check record. ALLOWED gained only the five named documents.
