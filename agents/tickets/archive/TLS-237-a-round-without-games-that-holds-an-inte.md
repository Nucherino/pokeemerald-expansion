---
id: TLS-237
team: tools
owner_team: engineering
title: A round without games that holds an interviewer's row ends in a traceback, and a caretaker's row may name a machine by an id-like word
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: the review of TLS-235 (Dec 30, its Log): `agents/orchestrator/aggregate.py`, the helper `last_end` in the part that reads `caretakers.json`: with no game in the round and a row for the interviewer's machine it reads the end of an empty list; the same review: a row's `machine` is checked for its form but a word that looks like a session's id is accepted
depends_on: -
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py, docs/WORKFLOWS.md
assignee: coder-205
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_aggregate
tokens: 0
---

## What
The collector of a round reads `caretakers.json` (TLS-235). For a round in which no game ran but the file
holds a row for an interviewer's machine it stops with a traceback instead of one true line. And the file's
`machine` field takes any short word, so a session's id could be written into a stored, public file by
mistake.

## Expected outcome
The collector ends such a round with one line that says what is missing, and with the exit code its opening
text names for a faulty input. A row whose `machine` looks like a session's id (or holds anything but a
machine's name as the round's jobs carry it) is refused with a line that names the row.

## Proposed change
`aggregate.py`: the helper returns nothing for a machine without games and the caller says so in one line;
the check of a row's `machine` accepts only a name that one of the round's jobs carries (or the form the
guide gives) and names the row otherwise. Tests in `test_aggregate.py` for both, in made-up rounds.

## Accepted when
- A made-up round with no games and an interviewer's row: one line, the named exit code, no traceback.
- A row whose machine is an id-like word is refused; every stored round still collects as before
  (`aggregate.py --check` on each stored round prints what it printed).

## Decided
2026-12-31: complete. QA ready at f59783a3 (QA N, Dec 31); a reviewer's look at the later changes under its paths: accept; closed on QA's word on the audit's branch (O71), not yet on dev


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: assignee set to 'coder-205' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-205) in a worktree of its own; its two paths are no other ticket's that is being built
- 2026-12-31, coder-205: 12c5a63a: a round with no stored game leaves an undatable interviewer's row out with one gap instead of a traceback; caretakers.json takes only a round's branch, a slot or a pool branch as `machine`; 2 tests added, both fail on BASE; test_aggregate 69 OK, tools check OK, five stored rounds unchanged under --check; docs/WORKFLOWS.md sentences still to write.
- 2026-12-31, code-reviewer: verdict accept for commit 12c5a63af2c958d26176648c9c495ca40cf59574: Reviewed TLS-237 at 12c5a63a: accept. Both acceptance points hold, the new tests fail on BASE and under five breaks, the five stored rounds check the same; notes only (a gap line for kept calls beside a left-out one, unguarded other fields, a WORKFLOWS sentence at the merge, the test-folders guard).
- 2026-12-31, orchestrator: The two lines above are the agents' own (builder and reviewer: two agents, 228,543 tokens by the workflow's own count). Accept at 12c5a63a, notes only, so no second coder ran. Two things differ from this ticket's text, and both are the builder's findings, confirmed by the reviewer: the traceback came from an interviewer's row among the round's token rows (tokens/*.json), not from caretakers.json; and the collector's opening text names no exit code for such an input, so no exit code changes (a round that plans nothing still fails its own check). Every stored round prints and exits the same under --check with the old script and the new one. The reviewer's notes (a suppressed line where one interviewer's row is left out beside one that is kept; only `machine` is checked in a row of caretakers.json) are kept here for a later ticket. The commands document's part 'A round's evidence' has three sentences that the change makes untrue or incomplete: this ticket's paths gain docs/WORKFLOWS.md (no recorded yes holds them still: it was approved by the orchestrator under O29), a writer writes the three sentences on the branch with the code, a reviewer reads them, and the ticket is merged as one commit.
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py, docs/WORKFLOWS.md' (it was 'agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py').
- 2026-12-31, doc-keeper-196: TLS-237's three sentences written in docs/WORKFLOWS.md 'A round's evidence' (8acf8937, 62c34a9f, fa896d0b, beb1780d), checked in made-up rounds; docs, reference, config, ticket checks and test_aggregate (69) pass.
- 2026-12-31, code-reviewer: verdict fix for commit beb1780d4f29923cc0f8a10832396efd9f8e9ea7: Review of TLS-237 at beb1780d: fix. Sentences 1 and 3 are true; sentence 2 names three prefixes that are taken off, but the script also takes `remotes/origin/`, `refs/`, `heads/`, `remotes/` (a `remotes/origin/slot-3` row is counted). Checks pass.
- 2026-12-31, doc-keeper-197: Fix pass of TLS-237: the commands document now names every prefix taken off a caretaker's `machine` (`refs/`, `heads/` or `remotes/`, and `origin/`), as the script has them (a0ffc3f1); checks passed.
- 2026-12-31, code-reviewer: verdict accept for commit a0ffc3f1044710afaafd0d9a7d43a22cd6fef329: Second look at TLS-237 at a0ffc3f1: accept. The prefixes sentence now matches the script (all 12 combinations taken, others refused); no other sentence broke; docs checks clean, test_aggregate 69 OK, only docs/WORKFLOWS.md changed.
- 2026-12-31, orchestrator: The four lines above are the agents' own: a writer wrote the three sentences of the commands document on the branch with the code (it narrowed the builder's proposals to the code: which rows are left out, which words a row's `machine` takes, what a refused row does to the sums), a reviewer that wrote none of it said `fix` (the script takes off more prefixes than the sentence named), another writer put that right, and a second look accepted at a0ffc3f1, the commit that holds the code as reviewed at 12c5a63a and the document (four agents, 312,044 tokens by the workflow's own count). One note of the writer's for a later ticket: where two branches of a round end in the same slot number, a row that names the bare number is counted under a machine of that number, with the gap for a machine the round's files do not name. Merged as ONE commit, code and document together.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged as one commit e69ab944 (code and document); its tests run on the merged state
- 2026-12-31, orchestrator: Merged as ONE commit e69ab944eac9ee9276861e35a78257a1a3bda990 (Dec 31, 02:06 UTC): the script, its tests and the commands document are the blobs the second look accepted at a0ffc3f1. Tests on the merged state, run by the orchestrator in the main checkout (02:06:58 to 02:07:01 UTC): `cd agents/orchestrator/tests && python3 -m unittest test_aggregate`: Ran 69 tests in 3.061s, OK; `aggregate.py ROUND --check` on the five stored rounds: exit codes 0, 0, 2, 2, 1 (audit-dec30-sim, audit-dec30-sim-pool, landing-dec30-2, landing-dec30-4, r4), as before the change. Reference pages 0 differ, documents 0 missing, settings five lines 0 faults, tickets 0 faults, evidence 0 changed or missing.
- 2026-12-31, orchestrator: testing to review. its tests passed on the merged state; the three files are the blobs accepted at a0ffc3f1; QA follows in the next batch
- 2026-12-31, code-reviewer: verdict accept for commit f59783a36cb4391777c0878019cecd6c127fae93: Look at the later changes under TLS-237's paths at f59783a3: accept; its sentences in docs/WORKFLOWS.md are untouched by TLS-218 and TLS-214; test_aggregate 69 OK; --check on the five stored rounds exits 0, 0, 2, 2, 1 as its Log says.
- 2026-12-31, qa-release: verdict ready for commit f59783a36cb4391777c0878019cecd6c127fae93: QA of TLS-237 at e69ab944: ready; gameless interviewer row is one gap, no traceback; only a branch, slot or pool branch is a machine, a refused word is printed nowhere; both tests fail on the script before; note: a done round that crashed (1) now ends 0.
- 2026-12-31, orchestrator: The two lines above are the look's and QA's own. QA N ran at f59783a3 in checkouts of its own: five QA agents for fourteen tickets and two reviewers' looks at nine of them, 1,435,122 tokens by the workflow's own count. QA's note corrects this Log: 'no exit code changes' is not true for one kind of round. A round that is done and comparable and holds a gameless interviewer's row ended in a traceback with exit code 1 before and ends 0 now, with and without --check. The old script named no fault there; it crashed. A round that plans nothing or misses games still ends 1 under --check.
- 2026-12-31, orchestrator: review to complete. QA ready at f59783a3 (QA N, Dec 31); a reviewer's look at the later changes under its paths: accept; closed on QA's word on the audit's branch (O71), not yet on dev
