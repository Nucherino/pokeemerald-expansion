---
id: TLS-185
team: tools
owner_team: engineering
title: The guard over what approves a paid job also names the scripts that start players
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-u.md.
- 2026-12-30, orchestrator: Not approved by the orchestrator: this ticket widens a guard (a push that changes one of three more scripts needs a second party's word), so it changes what every later push is asked. The questions page, point 26, asks the owner whether a follow-up found in a review may be filed as approved only when it changes no rule; until that answer this ticket stays proposed. Nothing is built for it.
- 2026-12-30, the orchestrator: proposed to approved. The owner's answer of Dec 30, 16:25 UTC (O30, "2) B": "B (best fit): build all four now, with reviewer and QA as always.", of TLS-184, TLS-185, TLS-193 and TLS-199).
- 2026-12-30, orchestrator: For its builder, from the review of TLS-204's documents (Dec 30, asked of `pre_push.needed` and of the settings check on a made-up tree): a script named like agents/results/.x (a leading dot and no other) asks for no settings check from the gate's table, although the settings check would read it if it starts with `#!`. The table's exception `agents/results/**/*.*` passes it. See whether your change of the same table can close it without asking more of the stored records, and say what you did.
- 2026-12-30, orchestrator: The note above is not part of this ticket's change: the ticket changes only the list of the guard `approvals` (three scripts more) and no rule of the table. The builder reports what it sees of the gap and changes nothing for it; the orchestrator keeps the gap in the audit's record (no such file exists today).
- 2026-12-30, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py').
- 2026-12-30, the orchestrator: assignee set to 'coder-164' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
