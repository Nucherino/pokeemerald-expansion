---
id: DOC-057
team: docs
owner_team: engineering
title: The teams' guides hold the owner's answers of Dec 31
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: The owner's five answers the guides now hold: It's supposed to be 6 haiku and 1 sonnet per type for the full play testing. For shorter rounds request a specific model for me to approve. (O111, 12:24 UTC) | Best for us: listed, no retry (O117, 12:28) | Best for us: engineering lead (O119, 12:28) | Best for us: where needed (O123, 12:33) | Best for us: missing numbers (O124, 12:33)
size: small
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/results/audit-dec30/ledger.md, section 4, O111, O117, O119, O123 and O124 (the owner's answers of Dec 31, 12:24 to 12:33 UTC)
depends_on: -
paths: agents/teams/README.md, agents/orchestrator/workflows/README.md, agents/players/README.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Five answers of the owner change how a round runs, and the guides still say the older rule or nothing: who plays a full test (six Haiku
games and one Sonnet game a type; a shorter round's model is asked for by name), what happens to an idea that is turned down (listed with
the reason, no second try, no ticket), who leads the documents in an idea round (the engineering lead), and when a simulation or a small
player test may run beside an idea round (only for a number nobody has; only where an idea cannot be judged without one, on its own yes).

## Expected outcome
An orchestrator who reads only the guides does what the owner decided.

## Proposed change
The sentences go where each rule lives; the older sentences go.

## Accepted when
- Each of the five answers is found in one place, with its date.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands; `python3 agents/orchestrator/check_config.py`: 0 faults.

## Decided
2026-12-31: complete. a ticket of documents closes on the reviewer's word


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's five answers the guides now hold: It's supposed to be 6 haiku and 1 sonnet per type for the full play testing. For shorter rounds request a specific model for me to approve. (O111, 12:24 UTC) | Best for us: listed, no retry (O117, 12:28) | Best for us: engineering lead (O119, 12:28) | Best for us: where needed (O123, 12:33) | Best for us: missing numbers (O124, 12:33)"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31 is recorded (DOC-056 needs none: false lines of documents)
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. written in a worktree of its own
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 6414c0ff14e30718177398cdfac221e868be1ea0: Reviewer accepts after the second reading: line 25 of the teams' guide now agrees that the engineering lead leads the documents in a proposal round, and 'Who plays' says what the owner said about shorter rounds.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The words went in as shown to the owner in the conversation (13:16 UTC) or as the ledger holds them.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word
- 2026-12-31, orchestrator: Correction of the line above that speaks of 13:16 UTC: the owner had not been shown those words then; the ledger holds the owner's answers this ticket rests on. See DOC-055's Log and the ledger of the audit, section 12, 'What was never sent' (Dec 31, 16:28 UTC).
