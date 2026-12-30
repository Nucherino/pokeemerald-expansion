---
id: TLS-168
team: tools
owner_team: engineering
title: The cost count takes each message once, also when an agent was asked again
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the documentation group's verifier, and the orchestrator group's findings 6 and 7: 14 agents with two transcripts); the orchestrator's count of Dec 30, 07:10 UTC: 137 of the agents' messages are in two transcript files, 3,466,765 weighted tokens counted twice of 69,857,692
depends_on: -
paths: agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py
assignee: coder-39
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_agent_cost.py; python3 tests/docs_check.py
tokens: 0
---

## What
An agent that is asked again after its first report gets a second transcript file, and that file repeats the
messages of the first. `agent_cost.py` counts a message once inside one file, not across the files of one folder,
so every re-asked agent's first turns are counted twice. On Dec 30 the count was 3.47M too high of 69.86M (5%), and
the share grows with every fix round. The marks at which the owner is told (`--marks`) and each ticket's cost
(`--by-ticket`) come from this count.

## Expected outcome
A message is counted once for the whole folder, whatever number of transcript files hold it, and the total says
how many repeated messages were left out.

## Proposed change
- `agent_cost.py` keeps the ids of the messages it has counted for the whole run (all transcript files of the
  folder and the session's own file) and leaves a repeated one out; a repeated message goes to the agent whose
  file is read first, in a fixed order.
- The total's line says how many messages in how many files were left out as repeated.
- `docs/WORKFLOWS.md`: the sentence on the cost command says so.

## Accepted when
- A new test, failing without the change: a made-up folder with one agent's two transcripts that share three
  messages gives the sum of the distinct messages, with and without `--by-ticket` and `--marks`.
- A test shows that a message without an id is still counted (as today), and that two agents' different
  messages are both counted.
- The existing tests pass unchanged.

## Decided
2026-12-30: complete. built by coder-39 (`76125cd9`), accepted by a reviewer that did not build it; its documents written by doc-keeper-27 and accepted by another reviewer; merged on the audit's branch as `dfb0de66`; QA in a checkout of its own: ready, all three acceptance lines hold. Not yet on `dev`: the second landing brings it, after all checks. A clean run of the whole test folder is owed with that landing (three load failures outside this change, TLS-127).


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. a fault of a tool shown by a run of Dec 30 (its evidence line); tool fixes are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work; not started under the audit's present scope
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py' (it was 'agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py, docs/WORKFLOWS.md').
- 2026-12-30, orchestrator: docs/WORKFLOWS.md is taken out of the paths so that this ticket can be built beside TLS-169, which named it too: the builder gives the sentence for the commands document in its report and the orchestrator applies it at the merge, where the reviewer reads it.
- 2026-12-30, orchestrator: assignee set to 'coder-39' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-39: coder-39: agent_cost.py counts each message once across all transcripts and says how many repeats it left out (76125cd9); test_agent_cost 65 OK, seat_probe 44 OK, docs_check and check_config 0 faults; on a copy of the real records 162 messages in 17 files left out, 126,015,740 to 121,959,836; docs/WORKFLOWS.md sentence still to apply.
- 2026-12-30, code-reviewer: Review of TLS-168 (76125cd9): accept; 65 tests OK, 5 of 6 new tests fail on the old script; at the merge the WORKFLOWS text must also replace 'one row per agent'; follow-up candidate: seat_probe.py still counts shared messages twice.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the second wave's run). Built in a worktree of its own on the audit's branch at f16ea921; not merged yet: it is merged after the first landing's candidate is fixed, with the builder's sentence for docs/WORKFLOWS.md ('What a ticket cost': one row per transcript, a message counted once), which a reviewer reads there. The reviewer's notes are TLS-178 (proposed): seat_probe.py still adds a seat's transcripts one by one; the script's first lines still call a file one agent; a row's model column may name a model whose messages were counted in another row.
- 2026-12-30, doc-keeper-27: TLS-168: docs/WORKFLOWS.md, "What a ticket cost": one row per transcript, each message counted once, repeats named on the `all` line.
- 2026-12-30, code-reviewer: Review of the documents of TLS-168 at 214ec0b2: accept. The changed sentences match agent_cost.py (tried on made-up transcripts); 65 tests OK, docs checks clean; the script's 'one agent' opening text is left to TLS-178.
- 2026-12-30, orchestrator: The two lines above are the writer's and the reviewer's own, about this ticket's documents: one writer brought the documents of three merged fixes up to date on an integration branch (one commit a ticket), and a reviewer that wrote none of it read every changed sentence against the code. Merged on the audit's branch as `dfb0de66`: the builder's change as its reviewer accepted it (`76125cd9`) and this ticket's documents, in one commit. `214ec0b2` is the integration branch's last commit, which the reviewer read; outside the ticket files and the audit's own records its tree is the tree of `ccffd199`, the last of the three merges (`git diff --stat` prints nothing). QA has not looked yet.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of TLS-168 at dfb0de66: ready; all three acceptance lines hold, 65 tests pass, 5 of 6 new tests fail on the old script, and the live count leaves out the 162 repeats in 17 files the builder reported.
- 2026-12-30, orchestrator: The line above is QA's own, from a checkout of its own at `7f283828` (the audit's branch after the three merges). QA also ran the whole folder of the orchestrator's tests once on the merged state (`7f283828`): 437 tests, 2 failures and 1 error, which QA calls "not a pass". All three are in the tests of the queue and the locks, which none of the three merged changes touches; each failed again alone, and QA traced them to the four emulators of the first landing's check run, which fill this machine's count of four (two pass with a process list of their own; the third passes when the count is raised; TLS-127 holds all three). A clean run of the whole folder is still owed: it comes with the checks of the second landing, which must pass before `dev` takes any of this. QA's one note (if two copies of a message ever differed in their numbers, the first file by path would win) goes to TLS-178.
- 2026-12-30, orchestrator: review to complete. built by coder-39 (`76125cd9`), accepted by a reviewer that did not build it; its documents written by doc-keeper-27 and accepted by another reviewer; merged on the audit's branch as `dfb0de66`; QA in a checkout of its own: ready, all three acceptance lines hold. Not yet on `dev`: the second landing brings it, after all checks. A clean run of the whole test folder is owed with that landing (three load failures outside this change, TLS-127).
