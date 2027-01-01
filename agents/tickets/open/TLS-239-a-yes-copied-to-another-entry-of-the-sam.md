---
id: TLS-239
team: tools
owner_team: engineering
title: A yes copied to another entry of the same work is held: the digest of a yes names the entry's id
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: QA of TLS-131 (Dec 31, at 3674d175, its Log): `agents/orchestrator/scheduler.py`, NAMED and `digest_of`: the digest covers kind, place, command, commit, ROM, round, what it builds on and the last day, not the entry's id; QA showed a failed `targeted-play` entry p1 and a new entry p2 with p1's yes and digest and the same play line: p2 was handed out; the same for two research entries without a command
depends_on: TLS-216
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/lost-slot.json
assignee: coder-31
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_sim_jobs test_run_job test_gate_parts
tokens: 0
---

## What
A yes is tied to "the exact job" by a digest (TLS-131). The digest does not hold the entry's id, so the yes
of one entry stands for a second entry that names the same work. For a failed job that is the second try the
owner ruled out: "a failed paid job waits for you".

## Expected outcome
A yes stands for the one entry it was given for. An entry that carries another entry's yes and digest is
held with a reason that says so. Every yes the planners write still fits its own entry.

## Proposed change
`scheduler.py`: the id joins what `digest_of` covers; `add` writes it so; `yes_fault` names the case. The
stored example `lost-slot.json` and the made-up queues of the tests are written again with the new digest by
the script's own function, never by hand. A queue written before the change: the script says in one line
that its yes must be given again (the real queue holds no waiting job with a yes).

## Accepted when
- Two entries of the same work, the second with the first's yes: the second is held; each with its own: both
  fit.
- The planners' output (`gate_parts.py plan`, `sim_jobs.py`) is taken by `add` and planned as before.
- The replay of the stored example passes.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-01, the orchestrator: assignee set to 'coder-31' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
