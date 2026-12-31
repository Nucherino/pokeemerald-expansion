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
