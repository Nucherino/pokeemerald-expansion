---
id: DOC-023
team: docs
owner_team: balance
title: The teams' guide and the lead's role file say that a lead starts no simulator run
status: review
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the builds and reviews of DOC-019 (the balance brief)
evidence: the build and the first review of DOC-019 (its Log, Dec 30, commit ac37408d): the balance brief now says that the lead does not start a simulation; agents/teams/README.md ("Who does what", the row Team lead, column "Never") and .claude/agents/team-lead.md do not
depends_on: DOC-019
paths: agents/teams/README.md, .claude/agents/team-lead.md
assignee: doc-keeper-35
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Since DOC-019 the balance team's brief says that its lead names the fights and does not start the simulator. The
teams' guide still lists for a lead, under "Never": "changes the game, starts players or other agents, runs
`ticket.py`". A simulator run is not in the list, and the lead's role file does not forbid one either. The same
guide forbids an analyst to start one. A lead of another round reads the guide and the role file, not the balance
brief.

## Expected outcome
The three texts a lead works by say the same: a lead starts no simulator run.

## Proposed change
- `agents/teams/README.md`, the row Team lead, column "Never": "changes the game, starts players, a simulator run
  or other agents, runs `ticket.py`".
- `.claude/agents/team-lead.md`: its line of what the seat never does names a simulator run too. No model, effort
  or tool of the seat changes.

## Accepted when
- Both texts name a simulator run among what a lead never starts.
- `python3 tests/docs_check.py` and `python3 agents/orchestrator/check_config.py` pass (the settings check reads
  the role file against the guide's table).

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-q.md.
- 2026-12-30, orchestrator: proposed to approved. a correction of two texts that DOC-019's build and review ask for; no decision about the game, the story or paid work; filed after the owner's answer O27 and approved under CLAUDE.md (documents are built without asking); its paths name no frozen surface, and no model, effort or tool of the seat changes
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-35' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-35: DOC-023 built on t/DOC-023 as c9bcdf95: the teams' guide (Team lead, Never) and team-lead.md rule 2 now say a lead starts no simulator run; docs_check, check_config and tools_check pass.
- 2026-12-30, code-reviewer: DOC-023 reviewed at c9bcdf95: accept. Both texts say a lead starts no simulator run; only the ticket's two paths changed; docs_check, check_config and tools_check pass; no check guards the wording itself.
- 2026-12-30, orchestrator: The two lines above are the writer's and the reviewer's own (the review at `c9bcdf95`, verdict accept). The reviewer's note: the role file asks for "the `plan.py` line" in the lead's report where the brief asks for "the `plan.py` call that prints their lines"; a lead reads both, and the brief settles it. No check guards the wording (the ticket asks for none): the first acceptance line rests on the reviewer's reading of the two changed lines. The role file's first lines (name, description, model, effort, tools) are unchanged.
- 2026-12-30, doc-keeper-40: DOC-023: one commit. 'the `plan.py` line' reads as one of the planner's output lines, so team-lead.md now uses the brief's words; header untouched.
- 2026-12-30, code-reviewer: Review of the documents of DOC-023 at d3d94019: accept. team-lead.md now matches balance.md step 3; I found no other brief or role file that lets a lead start a simulator run (WORKFLOWS 'Balance' is DOC-024).
- 2026-12-30, orchestrator: The two lines above are the documents' writer's own words for this ticket, from its report, and the documents' reviewer's own line. Merged on the audit's branch as `da6af679`: the two sentences as their reviewer accepted them (`c9bcdf95`), and the one sentence of the role file that the second writer brought to the balance brief's words, accepted by the documents' reviewer (`d3d94019`); the lines between the two rules at the top of `.claude/agents/team-lead.md` are unchanged (`check_config.py`: 0 faults).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
