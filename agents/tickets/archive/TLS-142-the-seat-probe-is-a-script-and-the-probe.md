---
id: TLS-142
team: tools
owner_team: engineering
title: The seat probe is a script, and the probe the owner approved is run with it
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Yes: every seat (Recommended). Every seat of the table once, with its own model and effort (about 22 starts). Shows the tools and the model each seat really gets. (The question: may one fresh cloud session start each seat once, ask it only which tools it is offered, save the answers on its own branch and end, once TLS-109 is reviewed and on the session's branch; players and the interviewer not started.)
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: what the reviewer and QA of TLS-107 found, and the seat probe
evidence: agents/results/audit-delta.md, row T22 ("the first act of the next session is one probe with the real tools"); agents/orchestrator/check_config.py, its first lines ("a setting, not yet a proof"); agents/results/audit-dec30/ledger.md, decisions O10 and O18
depends_on: -
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py, agents/results/audit-dec30/probe/
assignee: coder-9
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
`check_config.py` reads what a role file asks for. Whether a seat really runs with its model and effort, and
whether the runtime really withholds the tools that start cloud sessions and scheduled tasks (also through a tool
search), is shown only by starting the seat. The one probe so far (Dec 29) was made on a scratch project and read
by hand. The owner approved one probe of every seat that has a role file (Dec 30): one fresh cloud session starts
each seat once, asks it only which tools it is offered, and stores the result. No script turns such a session
into a result that can be checked again.

A session keeps, beside each agent's transcript (`agent-ID.jsonl`), a file `agent-ID.meta.json` with `agentType`
and `description`. The transcript's lines of type `assistant` carry `message.model` (the model that answered),
`effort`, `toolLimits.disallowedTools` (what the runtime withholds) and the tools the agent called; a line of type
`attachment` whose `attachment.type` is `deferred_tools_delta` lists in `addedNames` the tools that can be loaded
later. So the result can be read from the files, and the agent's own answer is only one part of it.

## Expected outcome
One script plans the probe from `agents/config/models.yaml`, turns the session's transcripts into a result with no
id, path or exact model name in it, and checks a stored result against the settings of the day. The probe the
owner approved has run once with it and its result is stored.

## Proposed change
`agents/orchestrator/seat_probe.py`, three words:
- `plan [--json]`: one line for each seat that has a role file: seat, role file, model, effort, and whether model
  and effort have to be given at the start (they differ from the role file's own). It also prints the question,
  which the script holds as one constant: the seat answers with one JSON object and nothing else, `callable`
  (every tool it can call now), `loadable` (every tool it is told can be loaded later), `search_found` (it makes
  exactly one call, to the tool search, with `select:` and one name for each withheld tool and three of the
  withheld server's tools, and lists the names a definition came back for); it calls no other tool and reads no
  file. The withheld names come from `check_config.py`, not from a second list.
- `collect FOLDER --out DIR`: FOLDER holds a session's agent transcripts at any depth. An agent belongs to the
  seat its `description` names. For each planned seat one entry: the role file it was started from, the model's
  family as served (`sonnet`, `opus`, `haiku`, `fable`; never the exact name), the effort, what the runtime
  withheld, how many tools were loadable and which of them are withheld tools, the tools it called, and its
  answer's three lists as far as they may be stored. Stored by name: built-in tools, the tools of the
  repository's own server (`.mcp.json`) and of the withheld server. Every other server's tools are counted, not
  named. A seat passes when exactly one agent names it, role file, family and effort are the planned ones, the
  runtime's list holds every withheld name, no withheld tool is loadable or in any list of the answer, and the
  agent called nothing but the tool search, once at most. Writes `DIR/seats.json` (stable order) and
  `DIR/README.md` (the table and the totals, with each seat's weighted tokens as `agent_cost.py` weighs them).
  Exit code 1 when a planned seat is missing or does not pass; the result is written all the same.
- `check DIR`: the stored result against today's `models.yaml`: every planned seat has an entry that passes and
  no entry names a seat that is not planned. It only reads.

## Accepted when
- Tests with made-up transcripts that the tests write themselves (no real transcript is in the repository): a
  clean seat passes, and each of these fails with its reason: another family, another effort, a withheld tool
  loadable, a withheld tool in the answer, the runtime's list one name short, another tool called, two agents
  for one seat, a seat missing, an answer that is not the JSON object, a transcript cut short.
- A test reads every file a made-up probe wrote and finds no agent id, session id, path, exact model name or
  name of another server's tool.
- `plan` on today's settings lists 25 seats, 6 of them with model and effort to give at the start.
- `check` passes on a made-up result and fails after a seat's model is changed in a copy of the settings.
- Every test of `agents/orchestrator/tests` passes; `check_config.py` and `tests/docs_check.py` pass.
- The probe itself, by the orchestrator on the owner's yes: one fresh cloud session starts each of the 25 seats
  once with the question, runs `collect`, and commits the result on a branch of its own; the result is brought to
  `agents/results/audit-dec30/probe/`; `check` passes on it, or what fails is reported as found. Players, the
  interviewer and a second probe are not part of the yes.

## Decided
2026-12-30: complete. the script was built by one coder, fixed by others, accepted by a reviewer that built none of it and found ready for the probe by QA in its own checkout; the one approved probe has run and its stored result passes the script's check on a second machine (25 of 25, 0 faults)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-e.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Yes: every seat (Recommended). Every seat of the table once, with its own model and effort (about 22 starts). Shows the tools and the model each seat really gets. (The question: may one fresh cloud session start each seat once, ask it only which tools it is offered, save the answers on its own branch and end, once TLS-109 is reviewed and on the session's branch; players and the interviewer not started.)"
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the reviewer and QA of TLS-107, or the script for the probe the owner approved on Dec 30; no decision about the game
- 2026-12-30, orchestrator: assignee set to 'coder-9' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: the script: built by coder-9 (5954ed0c, 26 tests). First review: fix (what the tool search really returned was not read). Fixed by a second coder (afe8080d, 29 tests); second review: accept, with the note that a search answered by an error or by plain text passed as 'returned nothing'. The orchestrator then tried the script once on one agent of this session (the probe's question with two control tools added; the script passed the seat and read the real record's form). Third change by coder-14 (cc9cba77, 32 tests): the query also asks for the controls NotebookEdit and WebSearch, and a seat that searched and could load one passes only if one came back. Third review: accept; six mutations each made a test fail; an error result, a plain-text result and an empty result each fail the seat; whole folder 275 of 276 with the one known load failure. Merged as 48cdc60b with the text for docs/WORKFLOWS.md and agents/README.md; after the merge test_seat_probe.py 32 OK, docs_check and check_config 0 faults. Still to do under this ticket: the one probe the owner approved, and its stored result
- 2026-12-30, qa-release: QA of the merged script 48cdc60b, read at 69fd24e5 in a checkout of its own: READY as a script, no must-fix. 32 tests OK; made-up transcripts were judged as stated (a withheld tool loadable, returned, answered or called fails; a missing, empty or plain search result fails; two searches, a wrong family, effort or role file fail; 'check' catches a changed copy of the settings and writes nothing). Should-fix before the one approved probe: a seat that ran no search, or whose query left out the withheld names, still passes, and 'check' says nothing about it. Notes: capitalised words in the answer's lists are stored as tool names; an agent that names no seat is counted, not judged; facts edited by hand in seats.json cannot be detected. The probe itself was not part of QA.
- 2026-12-30, orchestrator: coder-23 (8bf94d82): QA's should-fix done: a seat that made no search, or whose query lacks a withheld name or a control, fails with 'the search was not made as asked' in collect and check; 33 tests (three tests that asserted the old rule were changed or replaced; the old tests fail on the new script with exactly that fault).
- 2026-12-30, code-reviewer: Review of 8bf94d82: ACCEPT. A seat with no search, only the controls, another query or any one name left out fails in collect and in check; the printed query still passes; 33 tests OK and three mutations are caught. Notes: two searches fail with the older words 'not once at most'; no test fails when the select: prefix alone is dropped; a seat that could load neither control still passes on an empty result (the earlier decision, kept).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as 9361bb45 with the corrected paragraph of docs/WORKFLOWS.md ('The seat probe'). After the merge: test_seat_probe.py 33 OK, check_config and docs_check 0 faults, and 'collect' over the one real transcript taken on Dec 30 (one seat, the code reviewer's): that seat passes with no fault, searched as asked, both controls returned, no withheld tool returned ('1 of 25 planned seats pass', the other 24 were not started).
- 2026-12-30, qa-release: QA of the merged commit 9361bb45, read at d1646b1a in a checkout of its own: READY, and READY FOR THE PROBE. test_seat_probe.py 33 OK; the whole orchestrator folder 320 OK; collect on the one real transcript: 1 of 25 planned seats pass, 24 never started, the code reviewer's seat without a fault; a made-up run of all 25 seats passes 25 of 25. Refused with the true reason: the search removed, only the controls, another query, each of the ten names left out, no select:, a second search, a result removed or emptied, a withheld name in the result, the answer wrapped in words, another or no seat in the description, wrong agent type, model or effort, other tools called, a cut transcript. Should-fix, for a follow-up (TLS-164): a search that answered with an error passes when the seat could load neither control; a runtime error adds reasons that are not true. Two precautions for the one run: the probe's session notes which withheld names it can load itself, and runs collect and reads every fault before it ends.
- 2026-12-30, orchestrator: The probe the owner approved ran once (Dec 30, 06:42 to 06:50 UTC): one cloud session of its own started each of the 25 planned seats once with the one question, ran collect and check, and committed three files on its own branch (1c4aa983, its parent is the probed commit 6973efd9; nothing else is in that commit). Taken in unchanged as 2caa66fe. On the orchestrator's machine, 'seat_probe.py check' on the fetched files: 25 of 25 planned seats pass, 0 faults, exit 0; a scan of the three files finds no session id, agent id, path or exact model name. Every seat was served the family and effort of the table, the runtime withheld all six names from every seat, and none could load one. The driver's own count of the session: 1,391,563 weighted tokens, plus 83,890 for the one-hour cache, not final (the session was still running). Beside the result, from the driver's own search: a cloud session started without a role file is offered the tools that start sessions and scheduled tasks; only its brief keeps it from them (goes to the risk register and the caretaker's audit).
- 2026-12-30, orchestrator: review to complete. the script was built by one coder, fixed by others, accepted by a reviewer that built none of it and found ready for the probe by QA in its own checkout; the one approved probe has run and its stored result passes the script's check on a second machine (25 of 25, 0 faults)
