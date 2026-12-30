---
id: DOC-019
team: docs
owner_team: balance
title: The balance brief sends a simulation through the queue, as the teams' guide says
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F7 and BAL-O4 (confirmed), and the verifier's missed point on agents/teams/README.md
depends_on: -
paths: agents/teams/balance.md
assignee: doc-keeper-29
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
Step 3 of `agents/teams/balance.md` tells the lead to start `sim.py` by hand. Started so, a simulation takes no
lock and needs no yes, while the queue holds every simulator job until the owner's dated yes, and the teams' guide
forbids an analyst to start a simulator run at all.

## Expected outcome
A simulation has one way to start: the one that is recorded, locked and held for the owner's yes.

## Proposed change
Step 3 becomes: the lead names the fights and the `plan.py` call in its report, and the orchestrator queues them
(a simulator job starts on the owner's dated yes). The tools paragraph says the same.

## Accepted when
- The brief names no line that starts `sim.py`; it points to "Balance" and "Jobs and locks" in
  `docs/WORKFLOWS.md`.
- `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.

## Decided
2026-12-30: complete. written by doc-keeper-29 (`ac37408d`), put right by doc-keeper-33 (`552ff494`), each accepted by a reviewer that wrote none of it; merged on the audit's branch as `497ab682` (the same bytes as `552ff494`); QA in a checkout of its own: ready, both acceptance lines hold. Not yet on `dev`: the second landing brings it. Follow-ups: DOC-023 (the lead's guide and role file), DOC-024 (hand-run simulations, the owner's).


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-29' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-29: balance.md step 3 and the tools paragraph now queue simulations through the orchestrator, pointing to WORKFLOWS "Balance" and "Jobs and locks"; docs_check and tools_check pass (commit ac37408d on t/DOC-019).
- 2026-12-30, code-reviewer: DOC-019 accepted (ac37408d); docs_check and tools_check pass, only balance.md changed; should-fix: plan.py's lines need rewriting before the queue takes them, and the brief still names tune_loop.sh and overnight.sh, which run sim.py outside the queue.
- 2026-12-30, doc-keeper-33: balance brief step 3 and Tools now say the orchestrator queues plan.py lines in the sim-share form, and name tune_loop.sh and overnight.sh as history outside the queue; commit 552ff494; docs_check and tools_check pass.
- 2026-12-30, code-reviewer: DOC-019 accept at 552ff494; both should-fix findings fixed (printed plan.py line refused by the queue, rewritten one accepted); docs_check and tools_check pass; follow-up: WORKFLOWS.md "Balance" still offers tune_loop.sh and overnight.sh and hand-run sim.py lines.
- 2026-12-30, orchestrator: The four lines above are the two writers' and the two reviewers' own, in the order they were given (each without the date and name it began with, which the tool writes). The first reviewer accepted with two points that should be fixed; the orchestrator had a second writer fix both, and a second reviewer accepted that. Merged on the audit's branch as `497ab682`: the brief as the second reviewer read it at `552ff494` (the file is the same, byte for byte). QA has not looked yet. What the reviews found outside this ticket's one file is filed: DOC-023 (the teams' guide's row for a lead, and the lead's role file) and DOC-024 (the commands document's hand-run lines against the queue's rule, which needs the owner's yes). That the planner's lines must be rewritten before the queue takes them is what TLS-150 builds a script for.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of DOC-019 at 497ab682: ready; both acceptance lines hold, the named scripts and sections exist, and the queue accepts the rewritten plain, lever and profile lines while refusing the printed one.
- 2026-12-30, orchestrator: The line above is QA's own, from a checkout of its own at `d0e33b43` (the audit's branch; the brief there is the merged one, `497ab682`). QA ran the planner with `--first` and with `--lever` (it only prints lines and plays nothing) and gave the lines to the queue's check of a command. Its one note, from reading the code: a top-up line that is moved into a new job's folder fights that cell again from zero, which loses time and counts no fight twice; that is on TLS-151. Nobody started a simulation.
- 2026-12-30, orchestrator: review to complete. written by doc-keeper-29 (`ac37408d`), put right by doc-keeper-33 (`552ff494`), each accepted by a reviewer that wrote none of it; merged on the audit's branch as `497ab682` (the same bytes as `552ff494`); QA in a checkout of its own: ready, both acceptance lines hold. Not yet on `dev`: the second landing brings it. Follow-ups: DOC-023 (the lead's guide and role file), DOC-024 (hand-run simulations, the owner's).
