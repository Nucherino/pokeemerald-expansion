---
id: TLS-242
team: tools
owner_team: engineering
title: The push gate's script has a word that asks for every check
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: the review of DOC-035 (Dec 31, its Log): the owner's rule "a release needs all 19 checks passed" (Dec 30, 20:01 UTC) is written in `docs/WORKFLOWS.md`, "Release"; `agents/orchestrator/pre_push.py` runs the checks the changed paths ask for, and every check only when a path no rule knows is among them or the base is older than the gate's table; no word of the script asks for all of them
depends_on: -
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_pre_push test_routing
tokens: 0
---

## What
The owner ruled that `master` gets a push only when all 19 checks passed at its commit. The script can be
asked for one check or for those the change needs, not for all. Whoever releases must run 19 commands or
trust that the table asks for all.

## Expected outcome
One word of the script (for example `--all`) runs or lists every check of the table for the commit, in the
table's order, with the same records as now, and the gate for a push to `master` asks for all of them
whatever the changed paths are. Nothing that is asked today is asked less.

## Proposed change
`pre_push.py`: the word, for the run and for `--list`; `--gate` with the ref of `master` asks for every
check. Tests in made-up repositories. `docs/WORKFLOWS.md`, "Release", names the word. It is a change of the
gate's script: a second party's word at the landing (the guard `gate`).

## Accepted when
- Made-up repository, a change of one document: `--list` names the few checks, `--all --list` all of them,
  and `--gate` for `master` refuses the push while one check has no passed record.
- For `dev` every case of the existing tests gives the same result.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
