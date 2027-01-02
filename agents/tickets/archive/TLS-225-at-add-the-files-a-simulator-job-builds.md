---
id: TLS-225
team: tools
owner_team: engineering
title: At `add`, the files a simulator job builds on are looked at
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: 2027-01-01: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.] And, Jan 1, 2027, about 18:00 UTC: 'Yes have agents/orchestrator/tests/test_sim_jobs.py join TLS-225's paths' [the owner's own words; the earlier yes was of 2026-12-31]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: the fourth landing's guard reader (a QA agent, Dec 30, over `27f8bf6a..c21b6ed7`): in a made-up queue a simulator job with a made-up sha1 in `builds_on` and another key is accepted beside an identical job and reads "may start"; `agents/orchestrator/scheduler.py`, `builds_on_fault()` and `same_work()`; `agents/orchestrator/run_job.py` refuses it only on the machine, after a pool session would have been started; the job still needs its dated yes and the approval that covers its kind
depends_on: TLS-131
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_sim_jobs.py
assignee: coder-41
reviewer: tools.reviewer-24
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_run_job test_sim_jobs
tokens: 0
---

## What
Since TLS-151 two simulator jobs with the same command, commit and ROM are not the same work when the files
they build on differ. `add` does not look at those files, so a sha1 that names no file gets a second identical
job past the refusal; the job's machine refuses it later, after a session was paid for.

## Expected outcome
`add` refuses a job whose `builds_on` names a file that the job's commit does not hold with that content.

## Proposed change
In `builds_on_fault()`, read each named file from the job's commit and compare its sha1 with the one the job
gives; a missing file or another content is a fault at `add`.

## Accepted when
- Tests in a made-up queue: a made-up sha1 is refused at `add`; a true one is accepted as today.
- Old script against new: nothing that was refused is accepted.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1; on dev with the fifteenth landing (374c69dc)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-01, the orchestrator: assignee set to 'coder-30' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-30: Built on a machine (slot 5, from 9491cae4, last commit 0234acc9, 8 minutes) and STOPPED: it cannot be finished inside its paths. Built and committed on claude/build-slot-5: add reads each builds_on file from the job's commit and refuses a missing file or another sha1 (scheduler.py, files_fault; new tests in test_scheduler.py: 9 OK, 4 of 6 fail on the old script). One test outside the paths now fails: test_sim_jobs.TopUp.test_a_line_names_the_files_of_its_out_name_with_their_sha1 writes made-up result files that no commit holds, then runs add with --commit HEAD. To finish: agents/orchestrator/tests/test_sim_jobs.py would join the paths and the test would get a made-up repository that holds the files (its assertion stays). Also outside the paths: a sentence of docs/WORKFLOWS.md on builds_on, and sim_jobs.py's docstring line. Not reviewed. The work is not merged.
- 2027-01-01, the orchestrator: implementing to blocked. Its work on claude/build-slot-5 fails one test outside its paths (test_sim_jobs, a top-up test whose made-up result files no commit holds). Changing that test's fixture is a change to a test of a gate check: asked of the owner on Jan 1, 2027.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.] And, Jan 1, 2027, about 18:00 UTC: 'Yes have agents/orchestrator/tests/test_sim_jobs.py join TLS-225's paths' [the owner's own words; the earlier yes was of 2026-12-31]"
- 2027-01-01, orchestrator: The owner's yes of Jan 1, 2027: test_sim_jobs.py joins the paths. To finish: the top-up test (test_a_line_names_the_files_of_its_out_name_with_their_sha1) gets a made-up repository that really holds the files it names; its assertion stays. The first builder's work is on claude/build-slot-5 (0234acc9). It waits for TLS-239, which is being built in the same two files.
- 2027-01-01, the orchestrator: assignee set to 'coder-41' (it was 'coder-30').
- 2027-01-01, the orchestrator: blocked to implementing.
- 2027-01-01, the orchestrator: implementing to approved.
- 2027-01-01, the orchestrator: the owner's yes taken back, approved to proposed: "2027-01-01: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.] And, Jan 1, 2027, about 18:00 UTC: 'Yes have agents/orchestrator/tests/test_sim_jobs.py join TLS-225's paths' [the owner's own words; the earlier yes was of 2026-12-31]". Reason: The owner allowed agents/orchestrator/tests/test_sim_jobs.py to join the paths (Jan 1, 2027, about 18:00 UTC)
- 2027-01-01, the orchestrator: paths set to 'agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_sim_jobs.py' (it was 'agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py').
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.] And, Jan 1, 2027, about 18:00 UTC: 'Yes have agents/orchestrator/tests/test_sim_jobs.py join TLS-225's paths' [the owner's own words; the earlier yes was of 2026-12-31]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-41: Finished by the second builder at 751cec56 (branch t/TLS-225, on the first builder's work): only the fixture of one test in test_sim_jobs.py changed, lines 310 to 336 (a made-up repository that holds the files; add run in-process; commit_of mocked to its HEAD) and line 341; the assertions are unchanged. test_scheduler, test_sim_jobs, test_run_job 222 OK; the whole folder of the orchestrator's tests 1049 OK; the replay of lost-slot.json the same as the session branch's; reference pages, check_config, docs_check clean. Outside the paths: docs/WORKFLOWS.md line 1039 (the builds_on bullet) does not name the new refusal; sim_jobs.py's docstring says it refuses what the queue would not take, untrue for uncommitted --builds-on files.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-24' (it was '-').
- 2027-01-01, tools.reviewer-24: verdict accept for commit 751cec56cba1b2cf10669e1ba2dce5e1ed405739: Review at 751cec56: accept, no must-fix. The fixture holds only additions and the assertions are unchanged; the mock of commit_of hides nothing under test (a planner writing wrong sha1s still fails it). Probes as required: a missing file, a wrong sha1, an uncommitted file, climbing or odd paths, a mixed batch, no builds_on, another kind. The 4 new tests fail on the old script. The real queue plans the same with old and new script. Not must-fix: a symlink committed under the named .csv is taken by add when the sha1 is that of the link's target text (run_job.py refuses links later). For the landing: TLS-239 does not touch the same lines; a trial merge was clean. Not run: the whole folder of the orchestrator's tests, make, emulator.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1; on dev with the fifteenth landing (374c69dc)
