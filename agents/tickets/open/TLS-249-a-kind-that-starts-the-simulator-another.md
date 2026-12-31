---
id: TLS-249
team: tools
owner_team: engineering
title: A kind that starts the simulator another way cannot stand beside a spending approval with no end day
status: approved
resume: -
priority: low
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: two follow-ups from the reviews of TLS-222 (the lock script) and TLS-216 (the spending approval)
evidence: the review of TLS-216 (Dec 31; its Log): in `agents/orchestrator/job_auth.py`, `simulates()` knows a simulator's kind by its group or by a word of its `start` that is the simulator's path, and `endless()` rests on it; the reviewer's made-up kinds that start `python3 -m agents.sim.sim`, or `bash -c` with an open `rest`, were taken as script-only checks beside `no end day` (`endless` returned True for both). No kind of `agents/config/resources.yaml` does this, and adding one is a change of a guarded file that needs a second party's word
depends_on: -
paths: agents/orchestrator/job_auth.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_sim_jobs test_run_job; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Since TLS-216 the spending approval may carry no end day when every kind it names is a script-only check. The
script that decides what a script-only check is reads the simulator's path as a word of the kind's command. A
kind written later that reaches the simulator as a module, or through a shell that takes its command from the
job, would not be seen as a simulator's kind.

## Expected outcome
A kind whose command can start the simulator in any spelling the settings allow, or that hands a shell an open
command, is not a script-only check: it cannot stand beside `no end day`, and a job of it needs the owner's
own yes like every simulator job.

## Proposed change
`agents/orchestrator/job_auth.py`: `simulates()` also knows the module's spelling of the simulator, and
`endless()` refuses a kind whose `start` is a shell that reads its command from `rest`. Tests with made-up
kinds for both. Every kind of today's settings keeps its verdict. It makes a refusal stricter and changes no
rule the owner set.

## Accepted when
- The made-up kinds of the review are refused beside `no end day`, each by a test that fails on the script
  before.
- Every kind of `agents/config/resources.yaml` gets the same verdict from the script before and after, and the
  settings check prints 0 faults.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bc.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of a review that changes no rule (the owner's O29 of Dec 30); low priority, not built in this audit (O60)
- 2026-12-31, orchestrator: From QA N (Dec 31, at f59783a3; QA's evidence in its own words): (1) 'A made-up kind that starts players as a module (python3 -m agents.players.playthrough), or runs `claude -p` with needs_model false, is accepted beside `no end day`. So starts no players is not enforced for those spellings. No real kind does this and adding one needs a guard word.' (settings_fault with such a made-up kind in covers returned ''; `bash -c` and `bash fleet.sh play` were refused). (2) job_auth.py, about lines 208-209: 'An entry whose yes is dated after today is reported as has no day and no words of the owner although it has both. That line then holds every check too (documented), so whoever reads it may look for the wrong fault.' Both are for this ticket's builder: (1) inside what the ticket asks; (2) a wording in the same file, to be put right with it or named as left.
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
