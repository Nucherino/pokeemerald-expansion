---
id: TLS-147
team: tools
owner_team: engineering
title: The gate does not write over a check's record that the branch already holds
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: the Log of TLS-125, the reviewer's first point (Dec 30); docs/WORKFLOWS.md, "Which checks for which change" (the run before master)
depends_on: TLS-125
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
assignee: coder-31
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/pre_push.py --list
tokens: 0
---

## What
A run of a check for a commit that already has that check's record writes the file again. Once `dev` holds the
record, the evidence check (since TLS-125) reports it as a stored result that changed, and the push is refused.
Two documented ways lead there: the run of every check before `master` (`--base origin/master`), and a real run
that follows a record of a skip.

## Expected outcome
A record that the branch's history holds is never written over, and both documented ways still work: a check that
already has a passing record is not run again unasked, and a real run after a skip is kept beside the skip.

## Proposed change
- Before a check runs, the gate looks for its record at the commit in the branch's history (not only in the
  folder). A passing record there: the check is not run, and one line says so with the record's time.
- A record of a skip or a failure there: the check runs, and the new record goes into a file of its own beside
  the old one; the gate reads the newest. The old file is not touched.
- The documents' sentence on the run before `master` says what is run and what is read.

## Accepted when
- New tests in a made-up repository: a second run at a commit whose passing record is committed changes no file;
  a real run after a committed skip leaves the skip's file byte for byte and the push counts the real record; a
  failed record followed by a passing run at the same commit counts as passed.
- Nothing the gate refuses today passes: the existing tests are unchanged and pass.
- `python3 tests/evidence_check.py` passes after each of the three cases in the made-up repository.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-125' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: From QA of TLS-125 (Dec 30), tried in a made-up repository with the real gate, hook and evidence check: (1) this ticket's What says 'and the push is refused': that holds only when the evidence check runs between the write and the push (a run of every check: refused); after a second --only docs, --only evidence or --only tickets the push went through, and after a fetch the evidence check reported nothing: a stored record was replaced and nothing says so. The fix must therefore be in the gate itself (it refuses to write over a record the branch's history holds), not in the evidence check finding it afterwards. (2) A second party's word is one file a commit (guard-NAME.json) and must name exactly the paths the push changes (unapproved() compares for equality): for master the list is everything since master, for the last push to dev only that push's files, so after several pushes to dev the word for master must replace the word dev holds for the same commit. The builder gives the word for another pushed branch a file of its own, or another way that keeps 'exactly these paths' and writes over nothing. (3) A play check needs the ROM the stored build.json names; on a machine whose build of that commit differs, build.json would be written again: the builder says what the gate does there (refuse, with the two hashes) and tests it. Accepted-when gains a test for each.
- 2026-12-30, the orchestrator: assignee set to 'coder-31' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
