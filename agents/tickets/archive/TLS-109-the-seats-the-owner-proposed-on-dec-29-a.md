---
id: TLS-109
team: tools
owner_team: engineering
title: The seats the owner proposed on Dec 29 are in force (decision D4)
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best practice: decide D4 now. Put the table you proposed on Dec 29 in force (Fable leads at high effort, analysts, artists and so on). I move it into models.yaml and the role files in one reviewed ticket, so every agent runs from a checked seat.
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/config/models.proposed.yaml; agents/results/audit-dec30/ledger.md, section 4, O8
depends_on: -
paths: agents/config/models.yaml, agents/config/models.proposed.yaml, agents/config/proposed-roles/, .claude/agents/, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md, agents/players/interview.py
assignee: coder-3
reviewer: code-reviewer
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
The owner's table of seats (four teams with leads, analysts and artists; specialists; the orchestrator and the
caretaker) has waited in `agents/config/models.proposed.yaml` since Dec 29. On Dec 30 the owner decided D4: that
table is in force. `agents/config/models.yaml`, the role files and `agents/teams/README.md` still say the old seats.

## Expected outcome
One table in force. Every seat of the owner's table is in `agents/config/models.yaml` with its model and effort;
the role files, the launchers' own defaults and the README's table agree with it; `check_config.py` fails when
they do not; nothing reads or mentions the proposed file any more.

## Proposed change
- `agents/config/models.yaml`: the seats of `models.proposed.yaml` (teams, specialists, the orchestrator, the
  caretaker, the player), each with model and effort, and which role file serves which seats. A role file has one
  model and one effort: where its seats differ, the file carries the setting most of its seats have and the table
  says that the orchestrator gives the seat's own model and effort at each start.
- `.claude/agents/`: `team-lead.md` becomes Fable at high effort; `analyst.md` and `artist.md` move in from
  `agents/config/proposed-roles/` (with the line that withholds the tools that start cloud sessions and scheduled
  tasks, as every role file has); the other files keep or take the table's values. `doc-keeper.md` serves two
  seats (routine: Haiku, medium; architectural: Sonnet, high).
- The interviewer: Haiku at medium effort, in `agents/players/interview.py` (the table's value; today Sonnet, low).
  The player stays Haiku at high effort; `playthrough.py` is not changed.
- `agents/orchestrator/check_config.py` and its tests: the new shape of the table, a role file that serves several
  seats, and no script or document may name `models.proposed.yaml`, which is deleted with
  `agents/config/proposed-roles/`.
- `agents/teams/README.md`: the table "Who does what" and the sentences about D4 say what is in force.

## Accepted when
- `python3 agents/orchestrator/check_config.py` ends with 0 faults, and its tests show a fault for: a role file with
  another model or effort than its seats allow, a seat without a role file, the README's table against the settings,
  and a file that still names the proposed table.
- Every test of `agents/orchestrator/tests`, `tests/tools_check.py` and `tests/docs_check.py` passes.
- No model session is started by any test.
- The builder's report lists every seat with its model, effort and role file, as the settings now have them.

## Decided
2026-12-30: complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files

## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best practice: decide D4 now. Put the table you proposed on Dec 29 in force (Fable leads at high effort, analysts, artists and so on). I move it into models.yaml and the role files in one reviewed ticket, so every agent runs from a checked seat."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-3' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-3: built in its own worktree (commit 825be471 on the ticket's branch): the owner's seats are in force in models.yaml (29 seats, each [model, effort]; the role files that serve them; the seats without one; the launchers), the role files (team-lead Fable high, doc-keeper Haiku medium, new analyst and artist), the interviewer (Haiku medium), check_config.py and the teams guide's two tables; the proposed table and the draft folder are deleted. tools_check and docs_check pass; test_check_config 20 tests pass; check_config printed 2 faults, both for a sentence of agents/README.md outside the ticket's paths
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, code-reviewer: review of 825be471: FIX. Must fix: agents/README.md line 13 still names the retired proposed table and folder, so check_config.py prints 2 faults. Should fix: docs/HANDOFF.md still lists D4 as waiting. Notes: a launcher is compared only when a seat without a role file names it; only the first section 'The seats' of the guide is read; a seat can be moved to no_role_file and then no role file's header holds it. A second coder could change nothing: every finding is in a file outside the ticket's paths
- 2026-12-30, orchestrator: the orchestrator put the reviewer's two fixes in with the merge commit, as the documents' text (agents/README.md row config/, docs/HANDOFF.md D4, the header of agents/config/questions.proposed.yaml, the role-file row of docs/WORKFLOWS.md). On the merged tree: check_config.py 0 faults, test_check_config 20 tests OK, tools_check OK, docs_check clean. A reviewer that wrote none of it reads the merged commit before this ticket closes
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, code-reviewer: second review, of the merged commit 7659aa17: ACCEPT. Both earlier findings are fixed (agents/README.md no longer names the retired table or folder; docs/HANDOFF.md says D4 is closed). The four document edits are true at that commit. models.yaml has the same 29 seats, values and order as the retired proposed table (compared by script); all 9 role files' headers match. check_config.py: 0 faults, and 1 fault each on four deliberate breaks (a role file's model, the retired table named in a document, a role-file key given twice, the interviewer's effort set back). 20 check_config tests, docs_check and tools_check pass. No frozen file touched; no earlier refusal left untested; nothing new starts a session. Notes: docs/team-setup.png still shows round 4's models (captioned as round 4); the check for the retired names skips results, tickets and saved runs, where dated records keep them
- 2026-12-30, qa-release: QA of the merged commits (7659aa17, read at b8290246), in a checkout of its own: READY. check_config prints 0 faults and failed on eight breaks of QA's own (a seat's effort in the guide, the launcher's default model, the draft folder brought back, a 30th seat, a role file's maxTurns, a guide row removed, a seat key given twice, the row of who does what); 20 tests pass; by script the 29 seats equal the owner's table in values and order. Not checked here: what the runtime really gives each seat (TLS-142)
- 2026-12-30, orchestrator: review to complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files
