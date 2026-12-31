---
id: TLS-130
team: tools
owner_team: engineering
title: A players job runs no more emulators than its kind counts, and starts only itself
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: yes. The same change, with the two pages added. This answer replaces your yes of Dec 30. [The option the owner chose, as it was put to them on Dec 31; answered at 12:21 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings appr-1 (partly) and queue-6 (confirmed) and the verifier's "missed" 2 of locks and queue
depends_on: -
paths: agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, docs/ops/reference/queue-and-locks.md, docs/WORKFLOWS.md
assignee: coder
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
An authorized play job may ask for four games at once (`J=4`), but the queue's two kinds for players count three
emulators: beside it the queue may start a job with one more, five on a machine of four. And a queued players
job's command may name any authorized job (`JOB=other`), not only itself.

## Expected outcome
The number of games a job asks for and the emulators its kind counts are one number, and a queue entry starts
the job of its own name.

## Proposed change
`J` is held to the kind's emulators (or the two kinds count four: the owner chooses), and the queue's pattern
for a players job asks for `JOB=` and the entry's own id. This changes a rule of what a play job may ask for, so
it waits for the owner's yes.

## Accepted when
- A test for each: a job with `J` above its kind's count is refused; a queue entry that names another job is
  refused.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: count four. The players' kinds count four emulators, so a job may still ask for four games and nothing else starts beside it. A queue entry starts only the job of its own name. [The option the owner chose, as it was put to them on Dec 30; answered at 19:47 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: For this ticket's builder, from QA of TLS-131 (Dec 31, at 3674d175): the digest of an entry's yes (scheduler.py, NAMED and `digest_of`) does not name the entry's id, so a yes copied to a second entry is accepted where both entries name the same kind, place, command, commit, ROM, round and last day: QA showed it for two `targeted-play` entries with the same play line (p1 failed and stopped; p2 with p1's yes and digest was handed out). Once a players' entry's `JOB=` must be its own name (this ticket), two entries can no longer share a play line; show that with a test (a yes copied from one players' entry to another is held). A ticket of its own is filed for the id in the digest (research jobs have no command).
- 2026-12-31, orchestrator: Not built in the audit of Dec 30 and 31, and why (Dec 31, 01:39 UTC). The change cannot be built whole inside this ticket's five paths: the generated page docs/ops/reference/queue-and-locks.md shows each kind's count of emulators and is written from agents/config/resources.yaml, so `python3 agents/orchestrator/reference.py --check` fails once the players' kinds count four and the page is not written again; docs/WORKFLOWS.md is the commands document that would say the new count and that a queue entry starts only the job of its own name. Neither is in the paths, and under the owner's recorded yes the paths may only lose entries (the owner's rule of Dec 30, O43). The orchestrator did not take the yes back to add them: the session's own safety check refused that step, and it was not done another way. The owner decides how the two paths are added (asked in the audit's last report). The notes prepared for its builder are with the audit's records.
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-30: Best for us: count four. The players' kinds count four emulators, so a job may still ask for four games and nothing else starts beside it. A queue entry starts only the job of its own name. [The option the owner chose, as it was put to them on Dec 30; answered at 19:47 UTC.]". Reason: the owner was asked on Dec 31 whether the two pages the ticket did not list may be added, and answered at 12:21 UTC: the same change with the two pages added, and this answer replaces the yes of Dec 30
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/scheduler.py, tests/tools_check.py, agents/orchestrator/tests/test_scheduler.py, docs/ops/reference/queue-and-locks.md, docs/WORKFLOWS.md' (it was 'agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/scheduler.py, tests/tools_check.py, agents/orchestrator/tests/test_scheduler.py').
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes. The same change, with the two pages added. This answer replaces your yes of Dec 30. [The option the owner chose, as it was put to them on Dec 31; answered at 12:21 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:21 UTC
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, docs/ops/reference/queue-and-locks.md, docs/WORKFLOWS.md' (it was 'agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/scheduler.py, tests/tools_check.py, agents/orchestrator/tests/test_scheduler.py, docs/ops/reference/queue-and-locks.md, docs/WORKFLOWS.md').
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built now: TLS-281 is merged; the owner's yes of Dec 31
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit e75c2995b621a62f528c0122700a9e5c599f9e89: Every older refusal of the play line stands; the new J and JOB= refusals only add. The added WORKFLOWS words say what the count of four holds back, both ways. The four new tests fail without the change; scheduler, locks, run_job and sim_jobs tests passed.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Its one note (J is held only where a kind has an integer count) stays: the file's own rule says so. Merged with TLS-287, whose test helper the orchestrator put right in the reviewer's words after its first look.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit e75c2995b621a62f528c0122700a9e5c599f9e89: QA at b7568a2f: J above the count and another job's JOB= are refused; every new test fails without the change. Counts are four. scheduler 107, locks 68, run_job 78, sim_jobs 13, tools_check 222 (4 skipped), documents checks pass. Whole orchestrator folder not run here. The tickets' own lines are unchanged since their closing commits; later edits are TLS-286's or in other WORKFLOWS.md sections. Their tests passed here and failed on the parents' files. Whole test files and document checks were run at b7568a2f only, not at those two commits.
- 2026-12-31, orchestrator: The line above: QA's own words. QA judged b7568a2f; asked whether its word holds for the closing commit, it said yes. The files differ between the two only by TLS-286 (its entry in resources.yaml and the pins of it) and by other sections of docs/WORKFLOWS.md. QA corrects the reviewer's count: the commit adds three test methods to test_scheduler.py, not four. The whole folder of orchestrator tests ran at this commit's own landing, not in QA's checkout.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
- 2026-12-31, orchestrator: Correction of the orchestrator's line above: the whole folder of orchestrator tests has not run on this change yet. The landing's own gate run does it, at the merge commit, before anything reaches dev; the four test files that this change touches or uses ran in QA's checkout.
