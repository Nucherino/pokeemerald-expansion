---
id: TLS-254
team: tools
owner_team: engineering
title: The documents check with `--since`: a file name without a dot, and a path part too long for the disk
status: complete
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups, from the reviews of TLS-218, TLS-219 and TLS-230, the writers and reviewers of DOC-018, and the audit's own way of working
evidence: read and tried by the orchestrator (Dec 31) after notes of the reviews of the `--since` listing: in `tests/docs_check.py`, `since()` builds its table of bare file names only from names that hold a dot (`"." in short`), so a unique name without one (a script without an ending, a make file) is not followed; `look()` asks `(ROOT / name).exists()` for each word in backticks, and that call raises `[Errno 36] File name too long` for a path part over 255 characters (tried on this machine with Python 3.13: the call alone, not the whole check), which nothing catches. Neither was seen on a tracked document
depends_on: -
paths: tests/docs_check.py, tests/tools_check.py
assignee: coder-32
reviewer: merge.reviewer-3
tests: python3 tests/tools_check.py DocumentsSince; python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
The documents check can list what a change since a commit left stale. Two narrow inputs are read wrongly:
a file known by a name without a dot is never matched, and an over-long path part stops the check with
Python's own error. Neither is a fault of today's documents.

## Expected outcome
A unique tracked file name is followed with or without a dot. An over-long path part is one line that names
the document, and the check goes on.

## Proposed change
`tests/docs_check.py`: the name matcher takes unique tracked names without a dot (never a common word: only
names that are a tracked file's whole name and appear in backticks); the path test catches the system's
"name too long" error. Two tests in the class DocumentsSince.

## Accepted when
- The two new tests fail on the script before and pass after; on the repository: 0 missing paths, 0 stale
  commands, and no new line for a common word.
- A second party's word is recorded for the guard over check scripts at the push.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bd.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). For this ticket the readers did not agree (a repair of a script that the push gate uses); the stricter reading is taken. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2027-01-01, the orchestrator: assignee set to 'coder-32' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-32: Built on a machine (slot 6, from 62c5bd18, 7 minutes; published 17:53 UTC, taken in at 19:15 because the orchestrator misread its branch as not yet published). tests/docs_check.py --since follows a unique tracked name without a dot, and a name too long for the disk is one line on stderr naming the document and line, after which the list goes on. Narrower than the ticket's words on purpose: a dotless name counts only when it is all its code span or fenced line holds. Two tests added; the new tests fail on the old script; tools_check 266 OK, 3 skipped; docs_check clean.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-22' (it was '-').
- 2027-01-01, tools.reviewer-22: verdict accept for commit a5d17bd8cf92dc15a16c56f43b32a54216c874d3: Review on the machine at ae41c63b: accept, no fix round. Open, none must-fix: a dotless name beside other words is not followed (asserted by the new test and said in the script's description); agents/teams/docs.md step 4 does not name this limit; the plain check without --since still stops with a traceback on an over-long name, as before; the stderr line does not say which word was too long.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, merge.reviewer-3: verdict accept for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: Merge review at f8ba2de1: whole; the only difference is TLS-161's tests.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-3' (it was 'tools.reviewer-22').
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)
