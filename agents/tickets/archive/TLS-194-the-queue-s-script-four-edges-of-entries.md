---
id: TLS-194
team: tools
owner_team: engineering
title: The queue's script: four edges of entries written by hand
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by the reviewers of TLS-183, TLS-175 and TLS-182, and by the second landing
evidence: the build and the review of TLS-182, Dec 30, at `1a3bf628` (the notes are on the Log of TLS-148); the build of TLS-148 at `225fbb5e` left all four, as its report says
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py
assignee: senior-coder-4
reviewer: tools.reviewer-15
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
Four things the queue's script does with an entry or a reason that a person wrote by hand:
1. `plan`, and every event but `withdrawn`, end in a traceback on a whole entry whose `history` is not a list
   (`event started`: AttributeError).
2. `failed` and `slot-lost` store a reason with line breaks, which `status` then prints; `withdrawn` refuses
   one since TLS-182.
3. A reason with terminal escape sequences is one line to the check and is printed raw by `status`.
4. A whole entry for this machine that was written by hand as `assigned` is withdrawn without
   `--session-ended`.

## Expected outcome
The script refuses in one line what it cannot read, and stores and prints only one line of printable text as a
reason.

## Proposed change
- An entry whose `history` is not a list is refused by `plan` and by every event in one line that names the
  job, as other entries that are not whole are.
- `failed` and `slot-lost` hold a reason to the rule `withdrawn` has; all three refuse a reason with control
  characters.
- For the fourth: the builder says whether it is a fault (a job of this machine has no session to end) and
  builds a refusal only if it is one.

## Accepted when
- A test for each of the first three, each failing without the change; for the fourth, a test of what was
  decided, or a sentence in the report on why nothing changes.
- The replay of `agents/orchestrator/tests/lost-slot.json` prints the same lines as before.
- The existing tests of `test_scheduler.py` pass unchanged.

## Decided
2027-01-01: complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aa.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix of four edges of the queue's script that the builder and the reviewer of TLS-182 found: a traceback becomes a refusal in one line and a stored reason is one printable line; it adds no check to the push gate and loosens nothing; approved under CLAUDE.md (tool fixes are built without asking) and reported to the owner in the questions page, point 26
- 2026-12-30, orchestrator: From QA of TLS-148 (Dec 30, at `0f5d5bf5`), for this ticket's builder, text only: the opening text of scheduler.py says a record must name the entry's slot and does not name `here` for a job of this machine; the refusal does (`(slot here)`) and docs/WORKFLOWS.md does. One clause.
- 2026-12-30, orchestrator: From the review of TLS-190 (Dec 30, at `24b162a4`), for this ticket's builder: (1) `agents/orchestrator/sim_jobs.py`, about line 119, builds `scheduler.Queue(scheduler.load(args.queue), settings)` without `ask_dev=True`, so the count it prints of jobs the queue would hold leaves out the hold TLS-190 added (the real plan holds them): pass it, with a test; the file and its test are added to this ticket's paths when it goes to its builder. (2) An annotated tag's object id written as a job's commit passes as a commit `dev` holds, because git peels it: a job's commit is a commit's id, say so or refuse it, with a test.
- 2026-12-30, orchestrator: The second point of the line above (an annotated tag's object id as a job's commit) is taken by TLS-149, which has both scripts in its paths; this ticket keeps the first (sim_jobs.py's count).
- 2026-12-30, orchestrator: From QA of TLS-190 and TLS-186 (Dec 30, at `b2cd1cca`, made-up repositories), for this ticket's builder, both in `agents/orchestrator/scheduler.py`: (1) `not_on_dev()`: with `refs/remotes/origin/dev` missing, a local branch whose name is exactly `refs/remotes/origin/dev` answers in its place and the job is planned; ask for the ref in a form that only the remote-tracking ref answers. (2) Nothing checks a kind's `reads` or `commit` before a machine does: a misspelt key (`Reads:`) is the old comparison in silence, and a word the scripts do not know is refused only on the machine, after its session is paid for. `settings_fault()` names a kind whose `reads` or `commit` holds another word than the scripts know, and a key of a kind that no script reads. A test each.
- 2026-12-30, orchestrator: From the review of TLS-149 (Dec 30, at `7ad20e9a`), for this ticket's builder: `held()` asks whether a job's commit is a commit (`not_a_commit`) only for a job for the pool. For a job for this machine whose commit is a tag's id, `plan` says RUN HERE and `run_job.py --here` then refuses it. Hold it in the plan as well, with a test.
- 2026-12-30, orchestrator: From QA of TLS-151 (Dec 30, at 12f784b2), a note for this ticket's builder, since this ticket changes agents/orchestrator/sim_jobs.py: for a planner line cut into parts, each part's note says its own count of fights 'is the whole line', which is untrue (a made-up round, --rate 0.01, a line of 126 fights cut into 2 jobs with --builds-on: each note reads '63 fights, about 105 minutes at 0.01 a second; that is the whole line, and it builds on 1 earlier files'). Put right here, with a test.
- 2026-12-30, orchestrator: From the documents' review of TLS-203 (Dec 30, at a6da8f32), for this ticket's builder, since this ticket changes agents/orchestrator/sim_jobs.py: its opening text and its printed line say that sim.py fights only what is lacking 'of the same game, simulator and switches' and name only the result files for the commit; since TLS-203 the settings files (.json) beside the named results must be in the job's commit too, and a controlled job with other settings is stopped by the simulator instead of fighting what is lacking. Make those sentences true here.
- 2027-01-01, the orchestrator: assignee set to 'coder-22' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, the orchestrator: implementing to approved.
- 2027-01-01, orchestrator: Not started: the only free slots' branches hold variety work that is not joined yet. It is built once the join is in the session branch.
- 2027-01-01, the orchestrator: assignee set to 'coder-22' (it was 'coder-22').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-22: Built on a machine of its own (branch claude/build-slot-4, 107b5754, 20 minutes): edges 1 and 2 were already built by TLS-149; the one gap left, a heartbeat on a running job with such a history, is refused too. Edge 3: failed, slot-lost and withdrawn refuse a reason with a character that does not print, and status and plan print a stored one escaped. Edge 4: nothing changed, it is not a fault (the report says why). Every new test fails without the change. Not fixed: three points of the Log are in sim_jobs.py, outside the paths; isprintable() refuses more than control characters; docs/WORKFLOWS.md, 'Jobs and locks', says less than the code. The ticket's test command as written fails on an older import (test_locks); run from the tests folder it passes.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-8' (it was '-').
- 2027-01-01, tools.reviewer-8: verdict accept for commit 107b5754fa597a998920f16e02b1ebb08fe9bacc: The machine's reviewer: accept after 0 fix rounds.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, orchestrator: verdict fix for commit 107b5754fa597a998920f16e02b1ebb08fe9bacc: After the merge of four tool works into the session branch, python3 tests/tools_check.py fails in one test (Fleet, 'play an entry as authorize writes it'): scheduler.py authorize now refuses the test's stand-in settings with 'agents/config/resources.yaml: priorities is not a list of names'. Seen by the builder of TLS-161 on its machine and by the orchestrator here (264 tests, 1 failure). Back to a builder as a second try; tests/tools_check.py joins the paths so that the cause can be put right where it lies.
- 2027-01-01, the orchestrator: paths set to 'agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py' (it was 'agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py').
- 2027-01-01, the orchestrator: paths set to 'agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py, tests/tools_check.py' (it was 'agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py').
- 2027-01-01, the orchestrator: paths set to 'agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py' (it was 'agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py, tests/tools_check.py').
- 2027-01-01, the orchestrator: review to implementing.
- 2027-01-01, the orchestrator: assignee set to 'senior-coder-4' (it was 'coder-22').
- 2027-01-01, senior-coder-4: Second try (branch t/TLS-194-2, 6cfcc699): the first try ran the settings check before every command, authorize included, which reads no queue; main() now skips it for authorize only, and a new test runs authorize with approval-only settings and with a misspelt kind key (both fail without the fix). tests/tools_check.py is unchanged: 264 tests OK. The four edges are untouched. Still open from the first report: three points in sim_jobs.py and the sentences of docs/WORKFLOWS.md, 'Jobs and locks', both outside the paths.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-15' (it was 'tools.reviewer-8').
- 2027-01-01, tools.reviewer-15: verdict accept for commit 6cfcc69958e7123b6b900c8311ea5754679499b4: Review of 6cfcc699: accept, no must-fix. Skipping is right: authorize builds no queue and asks what the play line asks; 5753 made-up settings gave no traceback and no entry written on a refusal. The skip is one command wide: status, add, plan, replay and all six events still refuse a misspelt key. The new test fails with the old line. tools_check 264 OK; test_scheduler 117 OK.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit c4a0bdafc6187481db99e85b4256476ae548e1f9: QA of the tools batch at c4a0bdaf (both tries): ready. Three mutations caught, the first try's fault among them; the replay's output unchanged; test_scheduler 117 OK. Should-fix: docs/WORKFLOWS.md, 'Jobs and locks', lags the change. Paper: agents/work/ideas-1/reviews/qa-tools14.md.
- 2027-01-01, the orchestrator: review to complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.
