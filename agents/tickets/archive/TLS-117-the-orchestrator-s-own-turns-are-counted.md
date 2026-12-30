---
id: TLS-117
team: tools
owner_team: engineering
title: The orchestrator's own turns are counted with the agents'
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/rounds.md, the two rows of Dec 29 ("Not in these numbers: the orchestrator's own turns"); agents/tickets/README.md, tokens
depends_on: -
paths: agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py
assignee: coder-6
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/docs_check.py
tokens: 0
---

## What
`agents/orchestrator/agent_cost.py` counts every agent's transcript but not the session's own: the orchestrator's
turns are missing from every round's cost, and were the larger part on Dec 29 (about 12.5M of 42.8M). The owner
compares the session's count with the usage page at 150M, 300M and 450M, so the count has to be whole.

## Expected outcome
One command gives the weighted tokens of the whole session: the orchestrator's own turns, every agent, each
workflow run; with the marks of `agents/config/resources.yaml` beside the total.

## Proposed change
- `agent_cost.py --session FILE`: FILE is the session's own transcript. Its messages are counted once each (a
  message written in several lines counts once, with its last numbers), as one row `orchestrator`. With `--marks`
  the total is printed against `spending.marks`: which marks are passed and how far the next one is.
- Nothing that names the session, the machine or a person is printed, as today.

## Accepted when
- New tests with made-up transcripts: a message repeated over several lines is counted once; the row and the total
  add up; a cut-short last line refuses the count as for an agent; `--marks` names the passed marks and the next.
- Every test of `agents/orchestrator/tests` passes.
- The builder's report gives the text for docs/WORKFLOWS.md; the orchestrator puts it in with the merge.

## Decided
2026-12-30: complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files

## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'coder-6' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: built in its own worktree (90bf4e1f): agent_cost.py --session FILE (one row orchestrator, counted like an agent, apart with --by-ticket) and --marks (the total against spending.marks); 14 new tests on made-up transcripts. Review: FIX. Must fix: a transcript given to --session that also lies in FOLDER was counted twice. Should fix: a second --session silently replaced the first; the marks line left out the one-hour cache surcharge. Fixed by a second coder (65dc1a93): both are refused with a sentence; the marks are held against the total with the one-hour cache at 2. Second review: ACCEPT, each fix has a test that fails without it; 48 tests pass. Notes kept: a copy or hard link of an agent's transcript given as --session is still counted twice, and so is a message id shared by two files (real transcripts share none)
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA at b8290246, in a checkout of its own: READY. 48 tests pass; made-up transcripts of QA's own matched the sums worked out by hand (a message on three lines counted once; the total held against the marks with the one-hour cache at 2); an empty list of marks is said and ends with 0, a filled one names the marks passed and the next; a second --session, a session file that is also an agent's, a missing file and a cut last line are refused; no path is printed. The paragraph in docs/WORKFLOWS.md is true; it does not say that with --json the marks line goes to the error stream. Not checked: a real session's transcript (the orchestrator counted this session with it at 04:27 UTC)
- 2026-12-30, orchestrator: review to complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files
