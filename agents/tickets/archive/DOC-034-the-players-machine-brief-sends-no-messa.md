---
id: DOC-034
team: docs
owner_team: engineering
title: The players' machine brief sends no message, and the pool brief says what to do when a push is refused
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: DOC-033's Log (Dec 30): its writer, its reviewer and the orchestrator's decisions (1) and (2); `agents/players/fleet_machine.md` tells a machine to report with `send_message` to `@parent` at the end of its games and when something is broken; `agents/orchestrator/WORKER.md`, since DOC-033: "It never calls a tool that sends a message", and its step 4 pushes `still-running.json` without saying what follows a refused push
depends_on: -
paths: agents/players/fleet_machine.md, agents/orchestrator/WORKER.md, agents/orchestrator/CHECKER.md, docs/WORKFLOWS.md
assignee: doc-keeper-136
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 tests/tools_check.py
tokens: 0
---

## What
A pool machine given a players job is sent by `WORKER.md` to `agents/players/fleet_machine.md`, which asks for
a message to the orchestrator; `WORKER.md` forbids one, because such a message waits in the machine's own
session for a permission and does not arrive (Dec 30, the five check machines). No players job is given to a
slot today, so the two texts have not met. And `WORKER.md`'s step 4 does not say what the machine does when
the push of `still-running.json` is refused.

## Expected outcome
The two briefs agree: the branch is the report, and the machine says how its games ended as the last words of
its own session. Step 4 names what follows a refused push. Nothing about how players are started changes.

## Proposed change
`agents/players/fleet_machine.md`: its reporting steps written as DOC-033 wrote the pool brief's.
`agents/orchestrator/WORKER.md`, step 4: one sentence for a refused push (as step 5 has for the record's).
`docs/WORKFLOWS.md`: only if a sentence there says a players' machine reports by message. Sentences only.

## Accepted when
- Following `fleet_machine.md` from its first line: no path ends in a message being sent.
- No script, test or setting changes; the tools' tests that read the brief pass unchanged.

## Decided
2026-12-31: complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 28055ff5; not yet on dev (it lands with the next landing)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed from DOC-033's writer and reviewer (Dec 30). Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the ledger, O29): sentences only, in two briefs, so that the players' machine brief agrees with the rule the pool brief holds since DOC-033 (no message; the branch is the report); no script, test, setting or rule changes, and nothing is started. No players job is given to a machine today (O12, O16), so the text is read by no machine before the owner opens that. Written after TLS-205's documents are merged (both hold docs/WORKFLOWS.md) and while no documents pass runs.
- 2026-12-30, orchestrator: proposed to approved. a document's correction that changes no rule (O27, O29): the players' machine brief no longer asks for a message the pool brief forbids
- 2026-12-30, orchestrator: paths set to 'agents/players/fleet_machine.md, agents/orchestrator/WORKER.md, agents/orchestrator/CHECKER.md, docs/WORKFLOWS.md' (it was 'agents/players/fleet_machine.md, agents/orchestrator/WORKER.md, docs/WORKFLOWS.md').
- 2026-12-30, orchestrator: Its paths gain agents/orchestrator/CHECKER.md, for three wording points QA left on Dec 30 (19:13 UTC), all sentences only: CHECKER.md, lines 83-84, says test_gate_parts.py plays the brief's commands, and the test plays four of them (the build, run_job.py, the publishing and the checkout; not step 1's hooks path and lock status, step 3's git settings, setup.sh or sha1sum); WORKER.md, lines 17-18, names one of the two test files of run_job.py (test_run_job.py holds 58 tests of it); and WORKER.md says nothing for a traceback of run_job.py outside the errors it catches, beyond step 5's 'Otherwise' (QA: unsure, not tried). NOT in this ticket: `agents/sim/calibration/MACHINE.md`, step 4, also asks a machine for a message, and it lies in the frozen calibration folder: the owner's page.
- 2026-12-30, orchestrator: Its scope gains one point from the fourth landing (Dec 30; the ledger, section 10, the entry that begins 'Check machine 2 published nothing'): a check machine called a tool of the session's connector that its brief does not ask for (to stop a session, with a made-up id); the call waited for a person's approval and the machine published nothing. So the three briefs say that a machine calls no tool of that connector at all, and the commands document says, in the landing's order, that a session waiting for a person has stopped early: the orchestrator looks at the sessions' states, ends such a session and runs its part here. Sentences only, in the four files of the ticket's paths; no script, test or setting changes; who may start what is unchanged. Written in two parts by two writers one after the other (O76).
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-136' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. the documents' writer is free; none of its four files is a builder's (TLS-131, TLS-213 and TLS-217 hold scripts and tests)
- 2026-12-30, doc-keeper-136: DOC-034 part 1 (points 1, 2, 4, 5): players' brief sends no message; pool brief covers a refused still-running push and a traceback, names both run_job.py tests. Checks pass. bcfff887..344f4ebc
- 2026-12-30, doc-keeper-137: DOC-034 part 2: CHECKER.md names the four commands its test plays; the three briefs forbid every tool of the session's connector; WORKFLOWS.md says what follows a session waiting for a person (7a already true). Checks pass.
- 2026-12-30, code-reviewer: verdict fix for commit 222fc405f906991b618ce88b02545018d8c41492: Review of DOC-034 at 222fc405: fix. WORKFLOWS.md's waiting-session sentences must be limited to a machine whose branch holds no record (a published one must not be rerun or marked slot-lost). The rest holds; checks pass. For the merge: HANDOFF.md still says players' machines send messages.
- 2026-12-30, doc-keeper-138: Fix pass of DOC-034: docs/WORKFLOWS.md now runs a part here and records slot-lost only for a waiting session whose branch holds no record of it; a published one is only ended and collected (13f949e5). The listed checks passed.
- 2026-12-30, code-reviewer: verdict accept for commit 13f949e5b55fec17bb714734479da8e021552a4d: Second look at DOC-034 at 13f949e5: accept. The finding is put right: only a waiting session with no record of its part is run here and recorded slot-lost; checked against collect and the queue's events; docs, config, reference, unit (86) and tools (157) checks pass.
- 2026-12-30, orchestrator: The five lines above are the agents' own: two writers one after the other on the branch t/DOC-034 (base 1d5ec3b3), a reviewer that wrote none of it, a third writer for its one finding, and the reviewer's second look. The reviewer's notes that lie outside this ticket's four files are passed on: docs/HANDOFF.md's two sentences on players' machines that send a message (the orchestrator's own file: put right with the next handoff commit); the three briefs say that EVERY call of a tool of the session's connector waits for a person, which was seen for two kinds of call only, a message and a stop (a note on DOC-037: say what was seen); CHECKER.md's and WORKFLOWS.md's sentences that say a step was not tried on a real machine, after the fourth landing's five machines (DOC-008, the orchestrator's records of what the check machines did); the tools check ends with three skipped tests in these worktrees where the notes gave four (which test is skipped depends on the machine's state; named in the tests' record). Merged next as one commit.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged onto the audit branch as one commit (28055ff5: the four files byte for byte as reviewed at 13f949e5 of the ticket's branch)
- 2026-12-30, orchestrator: Checks on the merged state (the orchestrator, Dec 30): at 28055ff5 in the main checkout `tests/docs_check.py`: 83 documents, 0 missing paths, 0 stale commands; `check_config.py`: five lines, each 0 faults; `reference.py --check`: 6 pages, 0 differ; `ticket.py check`: 432 tickets, 0 faults; the evidence check: 0 changed or missing. In a checkout of its own at the same commit, ended 22:37 UTC, beside one reviewer's tests: `python3 tests/tools_check.py`: 'Ran 167 tests in 56.724s', 'OK (skipped=4)', exit 0 (the writers' worktrees, made from an older commit, ran 157 tests with 3 skipped). Machine-dependent: the skipped tests are those that need a state of the machine. QA has not read it yet.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-31, code-reviewer: verdict accept for commit 3674d17555d6b513e86a224884418413754e06c1: Look at the later changes under DOC-034's paths at 3674d175: accept; no added sentence sends a message, starts a session or calls a connector tool; its points still hold. Note: TLS-133's 'NO BACKUP ... report the line' names no next action. WHY: The later additions send no message and call no connector tool, and each of its points still holds. FINDINGS: [note] agents/players/fleet_machine.md, lines 44-45 (step 3, added by fd3713b4, TLS-133): 'With NO BACKUP there ... report the line, as a new keeper refuses too' names no next action. DOC-034's opening rule says to report and 'then do what that sentence says next', and the other reports in the brief say to go on, wait or stop. The likely reading is to go on looking after the games. It sends no message and makes no DOC-034 point untrue.
- 2026-12-31, qa-release: verdict ready for commit 3674d17555d6b513e86a224884418413754e06c1: QA of DOC-034 at 28055ff5: ready; no path in the three briefs ends in a message or a connector tool; the tests that play their commands pass (not tried on a real machine). Note: no test reads a brief's text, the tests play their own copy of the commands. WHY: no path in the three briefs sends a message or calls a connector tool, and the tests that play their commands pass FINDINGS: [note] agents/orchestrator/tests/test_gate_parts.py, test_scheduler.py, test_run_job.py: No test reads a brief's text: they play their own copy of the commands, so a wrong edit of a brief's command would not fail them. 'The tools' tests that read the briefs pass' means no more than that.
- 2026-12-31, orchestrator: The two lines above are a reviewer's look at what later merges changed under this ticket's paths, and QA's, each in its own words (agents that built and reviewed none of this, in checkouts of their own at 3674d175; the run from Dec 30, 23:54:31 UTC). Accept and ready. The reviewer's note (step 3 of the players' machine brief names no next action after 'report the line') is handed to the writer of TLS-157's documents, who changes that brief today. QA's note stands as a limit: no test reads a brief's text; the tests play their own copy of the commands, and no brief has been followed on a real machine since the change (the next landing's checks run on the orchestrator's machine: see TLS-131's Log).
- 2026-12-31, orchestrator: review to complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 28055ff5; not yet on dev (it lands with the next landing)
