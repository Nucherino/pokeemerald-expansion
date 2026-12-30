---
id: TLS-125
team: tools
owner_team: engineering
title: The evidence check also watches what dev already holds
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. built by a coder (e6d7b5d3), one reviewer's point fixed by another coder (48aefc9d), accepted by a code-reviewer that built none of it, merged as e860f212; QA in a checkout of its own: the check READY (every change tried on stored files refused; an unreadable origin/dev gives 'not run', exit 3), one false sentence of the merged document corrected in 9474d250 and read again by QA: READY. Follow-ups: TLS-147 (the gate itself must not write over a stored record), TLS-165 (three edge cases of reading the ref).


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, the orchestrator: assignee set to 'coder-19' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: review of 2a24c20f: ACCEPT, with two should-fix points. (1) To another coder: when refs/remotes/origin/dev exists but names an object this clone does not have, or one that is no commit, the script says there is no origin/dev and ends with 0, so the comparison with dev is off without a word; it must end as 'not run'. (2) The orchestrator's: a run of a check for a commit whose record dev already holds writes over that record, and this check then fails; the documents say so at the merge, and a ticket is filed for the gate. On made-up repositories the new script refused everything the old one did, and also a renamed file only dev holds, a blank line lost in a later ticket and a rewritten check record. ALLOWED gained only the five named documents.
- 2026-12-30, orchestrator: coder-19 (2a24c20f): tests/evidence_check.py also compares with refs/remotes/origin/dev as last fetched; a new first line names the commits used; ALLOWED gained the five documents of the audit of Dec 30; 9 new Evidence tests. coder-20 (48aefc9d): an origin/dev that is there but cannot be read as a commit (missing object, blob, tree, broken or dangling ref) ends the check as 'not run', exit 3; 3 new tests (7 cases fail without the fix).
- 2026-12-30, code-reviewer: Review at 48aefc9d: ACCEPT. An unreadable origin/dev ends as 'not run' (exit 3), tried on a made-up repository (missing object, tag of a blob, dangling, spoilt and cut-short ref); no ref and a real commit behave as before; tools_check 97 OK, evidence 0 changed, docs 0 faults; the old script fails all 31 Evidence tests. Notes: a dev commit whose tree is missing ends with a traceback and exit 1 (not a pass); a ref path that is a link to nowhere or a folder counts as no ref, as git sees it; tried on git 2.43 only. The push needs --approve check-scripts.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as e860f212 with the two sentences of docs/WORKFLOWS.md (what the check compares with; a check is not run again for a commit whose record dev holds, TLS-147). After the merge, in the main checkout: tools_check 97 OK, evidence_check 0 changed or missing against both commits, docs_check 0 faults.
- 2026-12-30, qa-release: QA of the merged commit e860f212, read at d1646b1a in a checkout of its own: the check is READY (tools_check 97 OK; 0 changed; every change tried on stored files that only dev holds or only the audit's commit holds was refused: changed, deleted, linked, mode changed, also committed and put back; a branch behind dev; a ref that cannot be read as a commit gives 'not run', exit 3). NOT READY for one sentence of docs/WORKFLOWS.md merged with it: 'and the push is refused' is false: in a made-up repository with the real gate, hook and check, a second --only docs, --only evidence or --only tickets for a commit whose record dev holds was pushed, and after a fetch the evidence check reported 0 changed. Notes: three edge cases of reading the ref (TLS-165).
- 2026-12-30, orchestrator: The sentence is corrected in 9474d250 (docs/WORKFLOWS.md, 'Which checks for which change', and docs/HANDOFF.md): nothing keeps a second run from writing a stored record again; only a run of the evidence check between the write and the push reports it; the two cases that cannot be done by running only what is missing are named. QA reads it once more.
- 2026-12-30, qa-release: QA of the corrected sentence, read at 9474d250: READY. No clause of the bullet in docs/WORKFLOWS.md is false: the order is docs, evidence, then the rest, so a run of every check fails at the evidence check and is refused; records carry their start and end times, so a second run changes the file's bytes; the two cases that cannot be done by running only what is missing were read in unapproved() and run(). One overstatement in docs/HANDOFF.md (a run by hand only reports), corrected in the commit after.
- 2026-12-30, orchestrator: review to complete. built by a coder (e6d7b5d3), one reviewer's point fixed by another coder (48aefc9d), accepted by a code-reviewer that built none of it, merged as e860f212; QA in a checkout of its own: the check READY (every change tried on stored files refused; an unreadable origin/dev gives 'not run', exit 3), one false sentence of the merged document corrected in 9474d250 and read again by QA: READY. Follow-ups: TLS-147 (the gate itself must not write over a stored record), TLS-165 (three edge cases of reading the ref).
