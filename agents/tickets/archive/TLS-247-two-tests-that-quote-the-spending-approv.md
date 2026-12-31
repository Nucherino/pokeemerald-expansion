---
id: TLS-247
team: tools
owner_team: engineering
title: Two tests that quote the spending approval follow its new form
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: one follow-up from the build of TLS-216 (the spending approval's new form)
evidence: the build of TLS-216 (Dec 31, its Log; commit 08709b6a on its branch): with the repository's approval in the form the owner decided on Dec 30 (seven script-only kinds, five slots, `no end day`, no paid round), two tests in files outside that ticket's paths fail because they quote the approval as it stood before: `agents/orchestrator/tests/test_locks.py`, `Settings.test_what_the_owner_set_and_what_must_agree` (it expects `sim-share` among the kinds and `2026-12-31T19:00:00Z` as the end) and `agents/orchestrator/tests/test_sim_jobs.py`, `Stored.test_the_yes_is_the_callers_and_is_written_as_given` (it expects the real approval to cover `sim-share` on a cloud machine until its last moment); both failures as printed at that commit are stored in `agents/results/audit-dec30/evidence/tls-247-red-at-08709b6a.txt`; the owner's recorded yes holds TLS-216's list of files still, so the two files cannot join it
depends_on: -
paths: agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_sim_jobs.py
assignee: coder-203
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_sim_jobs
tokens: 0
---

## What
TLS-216 gives the owner's spending approval the form the owner decided on Dec 30. Two older tests hold the
approval as it stood before: one holds "what the owner set" in the settings file, the other shows the simulator's
planner against the real approval. Both are right to fail at TLS-216's commit, and both are in files that TLS-216
may not change: a recorded yes holds a ticket's list of files still.

## Expected outcome
Both tests hold the approval as the owner decided it, as strictly as before. The settings test names the seven
script-only kinds, five slots, `no end day` and no paid round, and that no players' kind and no simulator kind is
covered. The planner's test shows that under the real approval every such job is held on a cloud machine even
with a dated yes, and that with an entry for its round none is held up to that entry's last moment and all are
held after it.

## Proposed change
The lines TLS-216's builder gave in its report (that ticket's Log names them), in the two test files and nowhere
else, built on TLS-216's reviewed commit in a worktree of its own and merged right after it. No script and no
setting changes.

## Accepted when
- At TLS-216's reviewed commit both tests fail as stored; with this change `python3 -m unittest test_locks
  test_sim_jobs` passes, and the orchestrator's whole test folder passes with it.
- Each changed assertion is as strict as the one it replaces: with `sim-share` put back into the settings' kinds,
  or the end set back to a moment, the settings test fails; with the made-up entry taken out, the planner's test
  fails.
- A reviewer that built neither ticket says so, and QA reads both tickets on the merged state.

## Decided
2026-12-31: complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ba.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up that changes no rule: the tests' side of TLS-216, whose change the owner decided on Dec 30 (the ledger, O82, O83, O85); approved under the owner's O29
- 2026-12-31, the orchestrator: assignee set to 'coder-203' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. TLS-216 is built and accepted by its reviewer at 56032ed0; this ticket is built on the audit's tip with TLS-222's and TLS-216's reviewed code on top (integration commit c0679e09), where the two tests are red
- 2026-12-31, coder-203: 71cff317, the two tests now hold the approval of Dec 30 (seven script-only kinds, five slots, no end day, no paid round; the planner's jobs held without an entry for their round); 14 tests OK, orchestrator folder 819 OK, tools_check OK, mutations fail as they should; guard test-folders needs a second party's word.
- 2026-12-31, code-reviewer: verdict accept for commit 71cff317da07bf7b36cd128b0b13ec0c060aea9b: reviewer: TLS-247 at 71cff317 accepted; both tests fail in c0679e09 and pass with the change, the breaks fail them, 14 and 819 tests OK, only the two test files changed.
- 2026-12-31, orchestrator: The two lines above are the agents' own (builder and reviewer: two agents, 205,804 tokens by the workflow's own count). Accept at 71cff317, notes only, so no second coder ran. Each new assertion was shown to be as strict as the one it replaces: the builder's and the reviewer's mutations (the simulator's kind covered again, an end moment, a recorded round, six slots, the made-up entry taken out, scripts that ignore the round) each made a test fail. Merged as ONE commit right after TLS-216, whose settings and scripts these two tests quote.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged as one commit a31330d9, right after TLS-216; its tests run on the merged state
- 2026-12-31, orchestrator: Merged as ONE commit a31330d9a78b1b52f156ed0f4b90d76a8a3ec034, right after TLS-216's c442566b (Dec 31, 01:50 UTC): both test files are the blobs the reviewer accepted at 71cff317. Tests on the merged state, run by the orchestrator in the main checkout (0 of 4 emulators in use; 01:53:20 to 01:56:09 UTC): `cd agents/orchestrator/tests && python3 -m unittest test_locks test_sim_jobs`: Ran 72 tests in 169.487s, OK, exit 0.
- 2026-12-31, orchestrator: testing to review. its two test modules passed on the merged state; both files are the blobs the reviewer accepted at 71cff317; QA follows in the next batch
- 2026-12-31, qa-release: verdict ready for commit f59783a36cb4391777c0878019cecd6c127fae93: QA of TLS-247 at a31330d9: ready; both tests fail as of c442566b and pass now; each changed assertion is as strict; sim-share back, an end moment, a recorded round, six slots, a players' kind each fail the settings test; no entry or an ignored round fails the planner's.
- 2026-12-31, orchestrator: The line above is QA's own. QA N ran at f59783a3 in checkouts of its own: five QA agents for fourteen tickets and two reviewers' looks at nine of them, 1,435,122 tokens by the workflow's own count. No note on this ticket. Its two tests reach dev in the same push as TLS-216's scripts and settings.
- 2026-12-31, orchestrator: review to complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev
