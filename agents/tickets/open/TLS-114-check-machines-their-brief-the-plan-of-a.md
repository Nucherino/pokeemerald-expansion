---
id: TLS-114
team: tools
owner_team: engineering
title: Check machines: their brief, the plan of a check's parts, and how the parts come back
status: review
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best for us: Claude check VMs. I start up to 5 script-only cloud sessions through the queue, each playing 4 types at once: about 15 minutes instead of 100. Estimated 0.1-0.3M weighted tokens per machine for its caretaker. Works today. I record your dated yes and the spending approval in the settings.
size: hard
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/audit-dec30/ledger.md, section 4, O2, O12 and O15; agents/orchestrator/WORKER.md
depends_on: TLS-108, TLS-112, TLS-113
paths: agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/CHECKER.md, agents/orchestrator/README.md, agents/config/resources.yaml, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_locks.py, agents/orchestrator/scheduler.py, docs/WORKFLOWS.md
assignee: senior-coder-1
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
With parts (the ticket before) and kept sessions, three things are still done by hand and nowhere written down:
making the queue's jobs for the parts of one commit, publishing a machine's records on its branch without moving
its checkout, and bringing the parts back to the commit that is checked. The order of events matters: the queue
must be on `dev` before a machine runs, and the commit that is checked must not change after its checks began.

## Expected outcome
One script for the three steps, one brief for a check machine, and the order of events written down and tested
with made-up repositories, so that a gate run on five machines is a list of commands.

## Proposed change
- `agents/orchestrator/gate_parts.py plan NAME N --commit SHA --base SHA --yes-date DAY --yes-words "..."
  [--first-slot S]`: writes a plan for `scheduler.py add`: N `gate-part` jobs for pool slots S to S+N-1 (pinned),
  each with the commit, the ROM built here (it must be the ROM of the build's record for that commit), its command,
  a key and the owner's yes.
- `gate_parts.py publish --branch NAME` (on a check machine): puts the records of the job that just ended (the part
  record under `agents/results/checks/`, the job's record) into one commit whose parents are the checked commit and
  the branch's last commit, and pushes it to that branch. The machine's checkout stays on the checked commit, with
  nothing changed in it.
- `gate_parts.py collect NAME --from REF ...` (the orchestrator's machine): copies the part records out of those
  fetched branches into this checkout, never over a different file; says which parts are there, which are missing,
  and whether the gate would count the set (the gate's own judging, not a second one).
- `agents/orchestrator/CHECKER.md`: the brief of a check machine that is kept for several jobs: fetch the named
  commit, check it out, finish the build (never while a job runs), check the ROM's sha1 against the job's, run the
  one line `python3 agents/orchestrator/run_job.py ID --slot N` in the background, publish, report once to the
  session that started it (job, state, exit code, minutes, the branch's commit), then wait for the next message.
  It changes no file, starts no session, agent or schedule, and never runs a job twice.
- The order of events for the orchestrator, as text for docs/WORKFLOWS.md in the builder's report: the candidate
  commit; the plan and the queue's commit on `dev`; `dev` merged into the candidate; the machines and this machine
  run their checks on that merge commit; collect; the records' commit; the push; the queue's events after it.

## Accepted when
- New tests in `agents/orchestrator/tests/test_gate_parts.py` with made-up repositories: `plan` writes jobs the
  queue accepts and refuses a ROM that is not the build's; `publish` makes the commit with both parents and only
  the records added, and leaves the checkout unchanged; `collect` brings a full set that the gate counts, reports a
  missing part, and keeps a different file; the whole order of events is played once from the plan to a gate that
  says yes, with a stand-in check.
- Every test of `agents/orchestrator/tests` passes. No session, machine or emulator is started by the tests.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-112, TLS-113' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: Claude check VMs. I start up to 5 script-only cloud sessions through the queue, each playing 4 types at once: about 15 minutes instead of 100. Estimated 0.1-0.3M weighted tokens per machine for its caretaker. Works today. I record your dated yes and the spending approval in the settings."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/CHECKER.md, agents/orchestrator/README.md, agents/config/resources.yaml' (it was 'agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/CHECKER.md, agents/orchestrator/README.md').
- 2026-12-30, orchestrator: depends_on set to 'TLS-108, TLS-112, TLS-113' (it was 'TLS-112, TLS-113').
- 2026-12-30, orchestrator: decided by the orchestrator, Dec 30: this ticket also adds the queue's kind gate-part to agents/config/resources.yaml (no emulators and no groups of its own, because the check it runs takes its own kind's locks and the locks are not taken twice; 150 minutes; the one command python3 agents/orchestrator/pre_push.py --base SHA --only NAME --part K/N, each word held by the pattern) and adds the kind to what the spending approval covers; a test shows the queue accepts that command and refuses one with another word
- 2026-12-30, orchestrator: for the builder: (1) the comment above spending in agents/config/resources.yaml says the scripts hold 'a job of any other kind'; QA of TLS-108 showed a simulator job that runs here without model sessions is held by its own dated yes alone, not by the approval: make the comment say 'a job that costs tokens' (comment only). (2) From the review of TLS-112: part records from several machines must reach the branch as plain commits one after another (copy the files into one commit); a merge commit of record branches counts as a commit of its own and the gate then finds no record. (3) From the balance lead's audit: check_sets.py and every play check need a built checkout, so a check machine builds first and its ROM's sha1 must be the one the build's record names
- 2026-12-30, the orchestrator: assignee set to 'senior-coder-1' (it was '-').
- 2026-12-30, orchestrator: for the builder, Dec 30, after the tickets it builds on were merged: (4) the order of events is written down in agents/results/audit-dec30/plan.md, section 3: build and test exactly that order. (5) TLS-121 (in review) makes a pool machine take 'spending', 'pool', 'job_kinds' and 'retired_profiles' from dev's resources.yaml, so the kind gate-part and the approval that covers it must be on dev before a machine can run such a job: the brief and the order of events say so. (6) Five fixed branches, one a slot, are reused for every gate run of the audit (the owner, O15): 'publish' must work on a branch that already holds an earlier run's record commits. (7) One part was run for real on this machine: 'pre_push.py --only story --part 1/9' gave a passing part record for two types in 709.1 s on the baseline's ROM (agents/results/audit-dec30/baseline/trial/).
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, the orchestrator: paths set to 'agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/CHECKER.md, agents/orchestrator/README.md, agents/config/resources.yaml, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_locks.py' (it was 'agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/CHECKER.md, agents/orchestrator/README.md, agents/config/resources.yaml').
- 2026-12-30, orchestrator: senior-coder-1 (b8235914): gate_parts.py (plan, publish, collect), CHECKER.md, the folder's README, the kind gate-part and the kind in what the approval covers; 8 new tests, the order of events played twice on two made-up machines. Review: FIX (must-fix: three existing tests pin the list of covered kinds, in two test files outside the ticket's paths; should-fix: publish took any claude/ branch). senior-coder-2 (e01dab04): publish takes claude/check-slot-N only, with a refusal test. Second look: FIX (the pinned tests still fail; new should-fix: collect --round takes a job record left on a reused branch by an earlier run).
- 2026-12-30, orchestrator: decided by the orchestrator, Dec 30, on the two reviews' must-fix: the two test files join this ticket's paths for exactly four edits, each adding the kind gate-part where a test pins the list of kinds the spending approval covers (test_scheduler.py: COMMANDS, COVERED and one expected line; test_locks.py: the sorted list in test_what_the_owner_set_and_what_must_agree). The tests are not wrong and are not loosened: they pin the list so that a change of it is made on purpose, and this one is (the decision above in this Log, under the owner's words O2, O16 and O19: script-only check jobs, one part as a queue job). Their failure before the edits is kept in the builder's and both reviewers' reports (327 tests, 10 failure lines: 9 the pins, 1 known). Both files are guarded: the push needs a second party's word for them.
- 2026-12-30, orchestrator: senior-coder-2 (204f0a86, on the merged state): the four pinned places name gate-part and nothing else changed in the two test files; collect takes a job's record only when that job wrote a part record of this commit, asks the gate about each part record before copying it, has --parts N, names a failed part's file to take out and the --base to give; publish refuses another slot's branch and no longer carries an earlier run's job record; the reference pages written again by the script. test_gate_parts 10 OK, test_scheduler 53 OK, test_locks 31 OK, test_pre_push 44 OK; the whole folder 378 tests, 1 known failure (TLS-127). Third look by the reviewer: FIX, wording only (a second try cannot be done on a check machine for the same merge commit as the brief said; the text for the commands document lands with the merge); no fault found in what the gate would accept; the whole order of events replayed in a made-up repository with three machines gave an empty --gate.
- 2026-12-30, orchestrator: senior-coder-2 (199e3d0d): the brief, the README and gate_parts.py's header say a failed part is not run again on a check machine for the same merge commit; words only; test_gate_parts, reference --check and docs_check pass.
- 2026-12-30, orchestrator: The reviewer's third look ended with 'fix' (its own line: Third look at 204f0a86: fix. The claimed fixes hold and are tested; still to do is the second-try wording (a retry on a check machine cannot reach dev for the same commit) and the WORKFLOWS.md text in the merge.). The builder's 199e3d0d answers it. The orchestrator took the ticket's files and the builder's text for docs/WORKFLOWS.md and agents/README.md into the audit's branch as 7c1c40d5 BEFORE the reviewer had seen 199e3d0d or the merged text: the ticket stays in implementing until the reviewer's fourth look, which is asked for now. Checks on the merged state: test_gate_parts 10 OK, test_scheduler 53 OK, test_locks 31 OK, test_pre_push 44 OK, test_reference 24 OK, reference --check 0 differ, check_config 0 faults, docs_check 69 documents 0/0, tools_check OK.
- 2026-12-30, code-reviewer: Fourth look: second-try wording confirmed at 199e3d0d; `WORKFLOWS.md` needs three small corrections (exit code, failed record's command, the queue's leftover retry) before the ticket leaves `implementing`.
- 2026-12-30, orchestrator: The line above is the reviewer's own. Its report also says: 199e3d0d changes only prose and the first lines; the ticket's files in 7c1c40d5 are those of 199e3d0d; a gate-part job runs only pre_push.py --base SHA --only NAME --part K/N, and only checks with parts (today the story script alone), so the approval's list still holds script-only checks, and a check later given parts in test-routing.yaml would be covered too. The first two corrections are in docs/WORKFLOWS.md as 11f5002f, in the reviewer's words. The third (after a failed part the queue offers the job once more) goes back to the builder: the kind's retries is asked to be 0, so that the queue itself does what the documents say; the stop command the reviewer proposed was not run by it and would record a session as ended that is kept.
- 2026-12-30, orchestrator: senior-coder-2 (dcccedf8): gate-part has retries 0, so the first failed event stops the part and no plan offers it again; new test fails with retries 1; README, header and reference page agree; all eight checks pass.
- 2026-12-30, orchestrator: Taken into the audit's branch as 3d140c68 with the builder's two sentences for docs/WORKFLOWS.md (the queue stops a failed part at its first failed event; a run on a check machine after all takes a new plan, new jobs, a new merge commit and every check again). The builder also says: a lock-timeout or a lost slot now stops the part at once as well, even when the check never ran. On the merged state: test_gate_parts 10 OK, test_scheduler 54 OK, test_locks 31 OK, test_reference 24 OK, reference --check 0 differ, check_config 0 faults, docs_check 69 documents 0/0. The reviewer's fifth look (this fix, and the three corrections of its fourth look as merged) is asked for now; the ticket stays in implementing until it has answered.
- 2026-12-30, code-reviewer: Fifth look: accept; `gate-part` now stops at its first failure, its test fails with one retry, and the documents match.
- 2026-12-30, orchestrator: The line above is the reviewer's own, on dcccedf8 and on the merged 11f5002f and 3d140c68. Its report also says: after a failed event, a slot-lost event and a lock-timeout record the plan printed one TICKET line each and no START; a new plan with the new base of dev took slots 1 to 3, and the old base is refused; the ticket's files are identical in 3d140c68. Its optional sentence (a lost slot or a lock-timeout stops the part too; when it left no record, run it on the orchestrator's machine) is in docs/WORKFLOWS.md as 92ff52d7, in its words. Not checked by the reviewer: a real lock-timeout run, a real machine, the whole test folder. QA of the merged state is asked for now.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of d3df5d6a: the parts order works end to end on made-up repositories and the tests pass but for one known timing failure; not ready until the documents say how to record a failed candidate's jobs before planning again.
- 2026-12-30, orchestrator: The line above is QA's own (a fresh QA agent in a checkout of its own, at d3df5d6a; verdict NOT READY, a text fix). Its must-fix: the queue's events are recorded only after the push, and a failed candidate is never pushed, so after a fixed candidate every new job waits for a slot that still counts as in use; the documents must say how the failed candidate's jobs are recorded before the next plan. Its should-fix: a job that left no part record cannot be published, so step 3 of the checker's brief stops every later job on that machine. Gaps it met when following the order by hand with three made-up machines: the queue's START line names the pool machine's brief for a part too; where step 7's events are run; that dev must take no other commit between the plan and the push; that the machine must be sent its words, and COMMIT means two things; no fetch command in step 6; with --parts a skipped record still ends with 0; gate_parts.py's first lines say a failed record of another command is not copied, and it is; publish needs a git identity. Back to implementing for one fix round by the senior coder, then a reviewer, then QA's second look.
- 2026-12-30, orchestrator: review to implementing. QA found the documents not ready: a failed candidate's jobs cannot be recorded as written
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/CHECKER.md, agents/orchestrator/README.md, agents/config/resources.yaml, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_locks.py, agents/orchestrator/scheduler.py, docs/WORKFLOWS.md' (it was 'agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/CHECKER.md, agents/orchestrator/README.md, agents/config/resources.yaml, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_locks.py').
- 2026-12-30, senior-coder-2: (aa1622d1): QA's ten points and the audit's three. The order of events now says how a given-up candidate frees its slots, has one meaning for each word, starts one machine first and says how a lost part is handled; CHECKER.md sets the hook and the commit's author; START names CHECKER.md for gate-part. Two new tests, 66 OK; replay unchanged; played by hand in made-up repositories only.
- 2026-12-30, code-reviewer: Review of aa1622d1: fix (words only): CHECKER.md step 3 says one author is on every commit (the full history has 403), and the give-up block says `collect` prints the events whatever its exit code (a `--from` branch that does not exist ends it with 2 and prints none); tests and document checks pass.
- 2026-12-30, senior-coder-2: (4f589006): the reviewer's four fixes: the true reason for a check machine's identity; collect is given only branches that exist (a missing one is refused, exit code 2, no event printed); the given-up test has a job that left nothing, whose slot takes a new job after slot-lost; gate_parts.py's exit codes as the code has them. 66 tests OK, reference and docs checks clean.
- 2026-12-30, code-reviewer: Review of 4f589006: accept: the four points of the review of aa1622d1 are answered and match the code, 66 tests and both document checks pass; one note: after a refused `collect` (exit 2) run it again rather than going to `slot-lost`.
- 2026-12-30, orchestrator: The four lines above are the builder's and the reviewer's own (a fresh reviewer, two looks). Taken into the audit's branch as d4306405, one commit for the builder's two, with one sentence of the orchestrator's in docs/WORKFLOWS.md from the reviewer's last note (after a refused collect, exit code 2, the command is put right and run again before any job is recorded as lost). On the merged state: test_gate_parts and test_scheduler 66 OK, reference.py --check 0 differ, check_config 0 faults, docs_check 73 documents 0 missing paths 0 stale commands. The reviewer's notes that stay open are in TLS-169. Not run by anyone: a real machine, a real session's state, a real time-out. QA's second look at the merged state is asked for.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
