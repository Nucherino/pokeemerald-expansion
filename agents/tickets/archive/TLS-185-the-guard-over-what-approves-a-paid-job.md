---
id: TLS-185
team: tools
owner_team: engineering
title: The guard over what approves a paid job also names the scripts that start players
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-165, TLS-141 and TLS-182
evidence: the build and the review of TLS-141 (its Log, Dec 30, commit c8f0b1eb): `guarded()` returns nothing for `agents/players/batch.sh` and `agents/players/playthrough.py`; `agents/orchestrator/job_auth.py` says in its own opening text that these still start players for whoever runs them by hand; the orchestrator searched the tracked scripts on the audit's branch: only `agents/players/playthrough.py` and `agents/players/interview.py` start the paid program, and `agents/players/batch.sh` starts the first
depends_on: TLS-141
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
assignee: coder-164
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_routing.py agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/pre_push.py --list --base origin/dev
tokens: 0
---

## What
The guard `approvals` (TLS-141) asks a second party to read a change to the seven files that decide whether a
paid job may start. The play line of `fleet.sh` asks `job_auth.py` and then starts `batch.sh`, which starts
`playthrough.py`; `interview.py` is started beside them. Those three are what in the end starts a session that
costs tokens, and a change to them (a default that is no longer the job's, a start that no longer goes through
the play line) needs no second party's word today.

## Expected outcome
A push that changes a script which starts the paid program asks for the word `approvals`, like a push that
changes what approves the job.

## Proposed change
- The guard `approvals` also names `agents/players/batch.sh`, `agents/players/playthrough.py` and
  `agents/players/interview.py`. The table names them; none of the three is changed.
- A test with the repository's own table that each asks for the guard and that a file beside them (the players'
  README, `agents/players/album.py`) does not.
- The generated page `docs/ops/reference/push-gate-checks.md` is written again by its script at the merge.

## Accepted when
- The test above fails against the table before the change and passes after it; the existing tests pass
  unchanged.
- `python3 agents/orchestrator/pre_push.py --list --base origin/dev` reads the table as whole.

## Decided
2026-12-30: complete. QA: ready at ec07588b, no must-fix


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-u.md.
- 2026-12-30, orchestrator: Not approved by the orchestrator: this ticket widens a guard (a push that changes one of three more scripts needs a second party's word), so it changes what every later push is asked. The questions page, point 26, asks the owner whether a follow-up found in a review may be filed as approved only when it changes no rule; until that answer this ticket stays proposed. Nothing is built for it.
- 2026-12-30, the orchestrator: proposed to approved. The owner's answer of Dec 30, 16:25 UTC (O30, "2) B": "B (best fit): build all four now, with reviewer and QA as always.", of TLS-184, TLS-185, TLS-193 and TLS-199).
- 2026-12-30, orchestrator: For its builder, from the review of TLS-204's documents (Dec 30, asked of `pre_push.needed` and of the settings check on a made-up tree): a script named like agents/results/.x (a leading dot and no other) asks for no settings check from the gate's table, although the settings check would read it if it starts with `#!`. The table's exception `agents/results/**/*.*` passes it. See whether your change of the same table can close it without asking more of the stored records, and say what you did.
- 2026-12-30, orchestrator: The note above is not part of this ticket's change: the ticket changes only the list of the guard `approvals` (three scripts more) and no rule of the table. The builder reports what it sees of the gap and changes nothing for it; the orchestrator keeps the gap in the audit's record (no such file exists today).
- 2026-12-30, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py').
- 2026-12-30, the orchestrator: assignee set to 'coder-164' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-164: TLS-185 built (d6ceb9f8): the guard `approvals` also names batch.sh, playthrough.py and interview.py; new test in test_routing.py fails 3 times on the old table and passes now (135 tests of test_routing, test_pre_push, test_reference OK); page regenerated, reference.py 0 differ, check_config 0 faults, docs_check 0 missing. No fourth script starts the paid program; keep.sh, backup.py and mcp_server.py stay unguarded (finding). Needs guard words gate and test-folders.
- 2026-12-30, code-reviewer: verdict accept for commit d6ceb9f8782814f19a4150fadd8d7a9ea6a1c8a3: Review of TLS-185 at d6ceb9f8: accept. The new test fails on the old table and on a dropped or widened line; 135 tests OK; old against new table, only the three scripts ask for one guard more; no missed starter found. For the merge: docs/WORKFLOWS.md and docs/learn/explanation/2 still describe seven guarded files; guard words gate and test-folders (approvals too against origin/dev).
- 2026-12-30, orchestrator: The two lines above are the builder's own and the reviewer's own (2 agents, 212,524 tokens). Accepted; nothing to put right inside the ticket's paths. The reviewer compared the old table with the new over every tracked file and 43 made-up paths: the checks asked are the same, and exactly the three scripts ask for one guard more; the new test fails on the old table, on a dropped line and on a widened one. The two should-fix findings are documents (the commands document's list of the guard's files; the student's page 2, which says seven files): written by the batch's one writer before the merge. The orchestrator's decisions on the notes: (1) the guard names what starts the paid program today, not what those scripts import or start (`backup.py`, `keep.sh`, the players' tool server): outside this ticket, kept for the audit's cross-team findings and brought to the owner with the other open points; (2) `agents/players/keep.sh` writes a session link into the commits it makes: older than the audit; the same question as the session link in the orchestrator's own commit messages, which the tool that runs the session asks for: brought to the owner as one point; (3) the gap for a file named like agents/results/.x stays as recorded above. Not merged yet.
- 2026-12-30, code-reviewer: verdict accept for commit a677be53ba393affde7afb4555c2db680692fa1a: Review of the documents of TLS-185 at a677be53: accept. The four changed documents match the table (10 guarded files); in a made-up repository a change to each starting script asks for the word approvals and is refused without it; reference, docs, ticket and config checks show 0 faults. Note only: the learn pages' dated "guards not yet on dev" sentences need updating at the next landing.
- 2026-12-30, orchestrator: The line above is the documents' reviewer's own (the documents' pass: 2 agents, 159,675 tokens; nothing to put right, so no second writer). The writer (doc-keeper-115) gave no line of its own; from its report: the commands document's list of the guard's files, the opening of guide 16, and on the student's side the page on how a change earns trust (what a guarded file is; 'Limits': the guard asks for a second party's word and stops no run) and the picture of the layers now name the three scripts; it wrote 'paid sessions' where the builder proposed 'players', because `interview.py` starts a session that asks the players questions and not a player. Both pages of the student's set still say, dated Dec 30, that the guards are not yet on `dev`: older than this ticket and kept in DOC-018's Log for the last pass (what `dev` holds on that day). Merged onto the audit's branch as ONE commit, code and documents (5693749b): each of the seven files is the same as at the commit the documents' reviewer read (a677be53), and the three files under the ticket's paths are the same as at the commit the code's reviewer accepted (d6ceb9f8) (compared). On the merged state: reference 0 differ, documents check clean, the settings check's four lines 0 faults, the evidence check 0 changed or missing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: On the merged state (5693749b), run by the orchestrator in the main checkout, 18:20:22 to 18:23:16 UTC, while another checkout's four emulators played: `python3 -m unittest test_routing test_pre_push test_reference`: 'Ran 135 tests in 173.680s', OK.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit ec07588b2312fe181e1c6c413d3648307c3638d1: QA of TLS-185 at 5693749b: ready; the guard approvals gains exactly batch.sh, playthrough.py and interview.py, no check or other guard changes; its test fails 3 times on the old table and on a dropped or widened line.
- 2026-12-30, orchestrator: The line above is QA's own (the QA seat, as in TLS-184's Log of the same minute): ready, no must-fix, no should-fix: the guard gains exactly the three scripts, and its test fails on the old table and on a dropped or widened line. What the guard does not name (the three files those scripts load or start) is point 42 of the owner's page. Closed on QA's word.
- 2026-12-30, the orchestrator: review to complete. QA: ready at ec07588b, no must-fix
