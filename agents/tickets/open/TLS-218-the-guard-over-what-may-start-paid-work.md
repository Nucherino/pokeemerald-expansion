---
id: TLS-218
team: tools
owner_team: engineering
title: The guard over what may start paid work also names what the players' starters load, and the queue's file
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best for us: the three files. The guard gains the three named files, with a test that holds the list. [The option the owner chose on Dec 30 at 19:47 UTC; the three files as the question named them: agents/players/backup.py, agents/players/keep.sh and the players' tool server under agents/mcp/.] Best for us: gate guards both. The push gate also asks a second party's word for a change of the queue's file (a small ticket). GitHub stays as it is. [The option the owner chose at 20:01 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review
evidence: the ledger of the audit, section 4, rows O52 and O67 (the owner, Dec 30 19:47 and 20:01 UTC); `agents/config/test-routing.yaml`, the guard `approvals`: ten files since TLS-185, among them the three scripts that start a paid session, and neither `agents/players/backup.py` (loaded by both starters), `agents/players/keep.sh` (started by the play line of `agents/players/fleet.sh`; it commits and pushes), `agents/mcp/mcp_server.py` (the tool server that `agents/players/playthrough.py` starts inside every player's session) nor `agents/orchestrator/queue.json` (the queue: a job in it with a dated yes is what the planner gives a machine)
depends_on: TLS-215
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md, docs/ops/how-to/16-investigate-a-check-script-change.md
assignee: coder-211
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
A push that changes a file of the guard `approvals` needs a second party's word. The guard names the scripts
that start a paid session, not three files those scripts load or start, and not the queue's own file. A
change of one of the four could start or spend something without that word.

## Expected outcome
The guard names fourteen files: the ten of today, the three the players' starters load or start, and the
queue's file. A test holds the list, as TLS-185's does. No path asks for fewer checks or guards than before.

## Proposed change
`agents/config/test-routing.yaml`, the guard `approvals`: four more paths, `agents/players/backup.py`,
`agents/players/keep.sh`, `agents/mcp/mcp_server.py` and `agents/orchestrator/queue.json`, and the guard's
comment says what each is. One test in `test_routing.py` that fails on a dropped or widened line. The
documents say what the guard covers and two limits: what the tool server itself imports is not named, and a
landing that used check machines changes the queue's file, so each such landing needs that word (whoever
gives it reads the queue's changed lines: script-only checks and nothing paid).
It changes a rule of the push gate: the owner's yes.

## Accepted when
- Old table against new over every tracked file and made-up paths: the same checks everywhere, the guard
  `approvals` more for exactly the four files, nothing less anywhere.
- The new test fails on the table before and on a dropped or widened line; the generated page follows.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aq.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: the three files. The guard gains the three named files, with a test that holds the list. [The option the owner chose on Dec 30 at 19:47 UTC; the three files as the question named them: agents/players/backup.py, agents/players/keep.sh and the players' tool server under agents/mcp/.] Best for us: gate guards both. The push gate also asks a second party's word for a change of the queue's file (a small ticket). GitHub stays as it is. [The option the owner chose at 20:01 UTC.]"
- 2026-12-30, orchestrator: proposed to approved. the owner's words of Dec 30 are recorded on it
- 2026-12-31, orchestrator: assignee set to 'coder-211' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-211) in a worktree of its own; TLS-237, which changed the commands document last, is in review; no other ticket that is being built shares a path with it
- 2026-12-31, coder-211: the guard `approvals` names fourteen files (backup.py, keep.sh, mcp_server.py, queue.json added) with a test that holds the list; page regenerated (1210cd30, 1f3cbb3d). test_routing, test_pre_push, test_reference 143 OK; reference, docs, config, evidence and ticket checks 0 faults; old against new table: same checks, only those four more guarded. Not run: build, emulators, the whole orchestrator-tests folder. Documents still to be written (docs_text).
- 2026-12-31, code-reviewer: verdict accept for commit 1f3cbb3d67b24d3bf922c11261e483050f3d39d7: Review of TLS-218 at 1f3cbb3d: accept. The guard approvals goes from 10 to 14 files with no other check or guard changed (33785 tracked and 36 made-up paths); the new test fails on the old table and on every dropped or widened line tried; 143 tests and the listed checks pass. For the merge: docs/WORKFLOWS.md and docs/learn/explanation/2-how-a-change-earns-trust.md still list the older files.
- 2026-12-31, orchestrator: The two lines above are the agents' own (two agents, 223,869 tokens by the workflow's own count; no fix round). The guard `approvals` names fourteen files, with a test that holds the list; builder and reviewer each compared the table before with the table after over every tracked file (33,785) and made-up paths: the same checks everywhere, and no guard changed but this one, by exactly the four files. Next: one writer writes the builder's six sentences into the commands document and guide 16 (with the two limits: what the tool server imports is not named; every push that changes the queue's file needs this guard's word), on a branch that holds this code, and a reviewer that wrote none of them reads them; then code and documents are merged as one commit. The page docs/learn/explanation/2-how-a-change-earns-trust.md also lists the guard's files: this ticket is under a recorded yes and its paths may not gain a file, so that sentence is written by DOC-018, which holds that page and lands with this change. The reviewer's note that two more things the starters can load are under no guard (agents/mcp/play/common.py, which interview.py imports itself; a package agents/players/backup/ would be loaded in place of backup.py) is beyond the four files the owner named (O52, O67): a proposed ticket for the owner's list.
