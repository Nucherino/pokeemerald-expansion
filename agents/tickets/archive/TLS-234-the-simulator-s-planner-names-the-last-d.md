---
id: TLS-234
team: tools
owner_team: engineering
title: The simulator's planner names the last day of the owner's yes, and the stored replay follows
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review; filed Dec 30, 22:38 UTC)
evidence: the build and the review of TLS-131 (Dec 30, commit `558a5d99` of its branch, accepted inside its four files): with it, `scheduler.py add` holds a simulator job whose `owner_yes` names no last day (`until`) and no digest. `agents/orchestrator/sim_jobs.py` writes a yes from `--yes-date` and `--yes-words` only, so every plan it makes with a yes is refused, and five tests of `agents/orchestrator/tests/test_sim_jobs.py` fail on the merged state; the stored replay `agents/orchestrator/tests/lost-slot.json` holds three simulator jobs whose yes names no last day, so the documented replay refuses them (the tests add the day in memory)
depends_on: -
paths: agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_sim_jobs.py, agents/orchestrator/tests/lost-slot.json
assignee: coder-189
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_sim_jobs test_scheduler test_run_job; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
The owner decided on Dec 30 that a yes for paid work names its last day and the exact job (TLS-131). The
planner's script for simulator jobs is the one tool that writes such a yes into a plan, and it cannot name the
day. After TLS-131 every plan it writes with a yes is held by the queue, and its tests fail. The stored replay
of a lost slot has the same gap in its three simulator jobs.

## Expected outcome
`sim_jobs.py` takes the yes's last day and writes it where the queue reads it, so a plan made with the owner's
dated yes is added and planned as before TLS-131, and one made without the day is refused by the planner with
a line that says what is missing. The stored replay runs again and shows a failed simulator job stopped at its
first failure, as the owner decided.

## Proposed change
`sim_jobs.py`: an option `--yes-until DAY` beside `--yes-date` and `--yes-words`, all three or none; it goes
into each job's `owner_yes` as `until`, and the script asks the queue's own check whether the job would be held
before it writes the plan. The tests of `test_sim_jobs.py` give their yes a current date and a last day.
`lost-slot.json`: the three simulator jobs' yeses get a last day inside the replay's own dates. No rule changes:
this carries the rule of TLS-131 into the tool that writes the yes.

## Accepted when
- `test_sim_jobs`, `test_scheduler` and `test_run_job` pass on the state that holds TLS-131 and this change; a
  test fails without the new option.
- The stored replay runs to its end with the documented command, and a failed simulator job in it is stopped
  with no second try.
- A plan with `--yes-date` and `--yes-words` but no `--yes-until` is refused by the planner in one line, and
  writes no file.

## Decided
2026-12-31: complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 47e1458f; not yet on dev (it lands with the next landing)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-av.md.
- 2026-12-30, orchestrator: proposed to approved. approved by the orchestrator under the owner's rule of Dec 30, 16:25 UTC (a follow-up that changes no rule): it carries the owner's decision of Dec 30, 19:47 UTC (a yes names its end day and the exact job; TLS-131) into the one tool that writes such a yes, and into a stored replay; listed for the owner in the report
- 2026-12-30, orchestrator: assignee set to 'coder-189' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: found_by set to 'The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review; filed Dec 30, 22:38 UTC)' (it was 'The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review, Dec 30, 22:40 UTC)').
- 2026-12-30, coder-189: coder-189: built at 7e2d0127: sim_jobs.py takes --yes-until (all three or none) and refuses a yes the queue would not take or would hold as over; lost-slot.json's simulator yeses have a last day and the replay runs (sim-fire stops at its first failure). test_sim_jobs 13 OK, four queue test files 231 OK, folder 775 with 1 failure (test_reference: commands.md and queue-and-locks.md to be written by reference.py at the merge); evidence_check's 6 missing are origin/dev's newer files.
- 2026-12-30, code-reviewer: verdict accept for commit 7e2d0127a1d7ce8119fbb22261bbcb35acf3b2ff: Review of 7e2d0127: accept. The three Accepted-when lines are met and the tests fail without the change; only the three files changed. For the merge: WORKFLOWS.md, the two dry-run documents and the two generated reference pages are out of date. Tried beside the builder's own tries: a last day with a trailing newline, a leading space, full-width digits, a time or no hyphens is refused and nothing is written; a yes is accepted at 23:59:59 of its last day and refused one second later; a past yes with `--where here` is refused. Not repeated: the builder's comparison of 240 made-up command lines.
- 2026-12-30, orchestrator: The two lines above are the agents' own (branch t/TLS-234, its base 81754d90 is TLS-131's code as reviewed, on the integration branch; the reviewer's second sentence is taken from its summary). No finding inside the three paths. Older expectations of test_sim_jobs.py changed and none was removed, and the builder and the review say why: a yes now needs a last day, so the tests' yes has one, and the queue entries given that yes carry its digest. The builder's whole-folder run had one failure (test_reference: two generated pages are stale until `reference.py` writes them at the merge) and its evidence check named six files that only `dev`'s two newest commits hold: neither is a fault of the change. For the documents (one writer, together with TLS-131's): the `sim_jobs.py` bullet and the replay sentence of docs/WORKFLOWS.md, the replay's output in docs/learn/tutorials/2-read-the-queue-dry-run.md and docs/ops/how-to/07-run-the-queue-dry-run.md. One note changes nothing now: the queue's refusal of a past day ends "withdraw it and add the job again", which reads oddly for a plan that was never added (scheduler.py's text; passed on to TLS-216, which changes that script next). The push gate will ask a second party's word for the test folder at the landing.
- 2026-12-30, doc-keeper-151: Untrue: the sim_jobs bullet named two yes options; both replay pages and the replay sentence showed a second try and a second failure. Changed in WORKFLOWS.md: the bullet (--yes-until, all three or none, no plan file for a refused yes) and the replay sentence. Changed in tutorial 2, step 4: output taken again, text and one heading follow it; how-to 07: three output lines and the TICKET table row. The tutorial's quoted setting is story-check's (retries: 1), still true, so it stays. Seen, not changed (not from TLS-234): steps 1-2 of both pages show an empty queue; this checkout's queue.json holds 12 jobs, and the dry run now prints a LOOK line. Seen, not changed: the TLS-131 commit (45cc6c85) has Co-Authored-By and session-link lines, against the one-line message rule and the no-ids rule of this public repository. Amend before any push. Could not check: sim_jobs' refusals were read in the code and --help, not tried with a plan.
- 2026-12-30, code-reviewer: verdict accept for commit b7bdfeb922a7e5a43ae0bd82075c00028f385455: Review of the documents of TLS-234 at b7bdfeb922a7e5a43ae0bd82075c00028f385455: accept. The sim_jobs.py bullet matches six tries with its yes options, the replay output on both pages matches the replay line for line, and the generated pages, document checks and orchestrator tests pass.
- 2026-12-30, code-reviewer: verdict accept for commit 63da7115f6813e477e930bc3abff410c96e05308: Second look at the documents of TLS-234 at 63da7115: accept; there was no finding to fix, the planner's and replay's passages read true, the replay runs with exit code 0, and docs_check, reference --check and ticket.py check pass.
- 2026-12-30, orchestrator: The three lines above are the agents' own (the documents' writer, their reviewer and the reviewer's second look after the other ticket's sentences were put right; integration branch t/docs-j16, where this ticket's code stands as reviewed at 7e2d0127: the three files are the same blobs). Decided on the notes: (1) steps 1 and 2 of the tutorial and of guide 07 show an empty queue, while the stored queue holds 12 jobs and the dry run prints a LOOK line: not from this change; it goes to the last pass over the two document sets (logged on DOC-018). (2) The writer read the planner's refusals in the code and its help text; the reviewer tried them (six tries with the yes options) and they held. (3) The writers' commits are pushed nowhere: the merge is one new commit with the orchestrator's message.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged on the audit's branch as 47e1458f (one commit: the code as reviewed at 7e2d0127, the regenerated commands page, and its documents as accepted at 63da7115 of the integration branch), right after TLS-131 (bd39248d); its tests run on the merged state now
- 2026-12-30, orchestrator: Tests on the merged state (the orchestrator, in a checkout of its own at 47e1458f): the ticket's three test files are part of the whole folder's run there (`python3 -m unittest discover -s agents/orchestrator/tests`: Ran 788 tests in 503.463s, OK, Dec 30, 23:43:33 to 23:51:57 UTC); `python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json`: exit code 0, 35 lines, 'TICKET: sim-fire failed 1 times (the slot was lost) and is stopped: open a ticket for it.', last line 'end: 3 jobs: 0 waiting, 1 assigned, 0 running, 1 done, 1 stopped' (23:52 UTC). The merged files are the same blobs as the reviewed ones (7e2d0127 for the three code files; the integration tip 63da7115 for the documents and the generated page). `reference.py --check` 0 differ; docs, settings, ticket and evidence checks clean.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit 3674d17555d6b513e86a224884418413754e06c1: QA of TLS-234 at 47e1458f: ready; three yes options or none, no plan for a bad yes, 15 failures on the old planner, replay exit 0 in 35 lines. Open: a failed job cannot be planned again by the planner, and no test runs lost-slot.json as stored. WHY: All three yes options or none, no plan file for a bad yes, the replay runs, and the planner does not import the simulator FINDINGS: [note] agents/orchestrator/tests/test_sim_jobs.py and lost-slot.json: '15 of its tests fail' is 15 failures counting subtests, in 4 of the 13 test methods. Older tests are as strict as before (yes now dated 2026-12-30 with a last day, made-up clock, digest written where `add` would). lost-slot.json changes the three yeses' `until` and also its 'about' sentence.
- 2026-12-31, orchestrator: The line above is QA's, in its own words (an agent of the QA seat that built and reviewed none of this, in a checkout of its own at 3674d175; the run from Dec 30, 23:54:31 UTC). Ready. Its two open points are TLS-131's (2) and (4): a failed share cannot be planned again by the planner (a follow-up ticket), and no test runs the stored example as stored (TLS-216's builder).
- 2026-12-31, orchestrator: review to complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 47e1458f; not yet on dev (it lands with the next landing)
