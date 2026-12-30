---
id: TLS-121
team: tools
owner_team: engineering
title: A pool machine takes the approval and the kinds from dev, and a refused second run writes no record
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings queue-1 (confirmed, medium), queue-2 (partly, low), queue-7 (confirmed)
depends_on: TLS-108
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py
assignee: coder-16
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
`run_job.py ID --slot N` reads the queue from `dev` on GitHub, but the spending approval, the pool's settings and
the kinds' command patterns from its own checkout, which is the job's commit. So an approval taken back on `dev`
does not stop a job on a machine, and `agents/results/implementation-status.md` (section 5, item 3) says a pool
machine reads the approval from `dev`: it does not. A second `--slot` run of a job that is running writes a
record that says `lock-timeout` and removes the first run's `still-running.json`. And with `--here`, when the
queue refuses the last event after the command ran, the message says the job "does not run".

## Expected outcome
What a pool machine may run is decided by `dev` alone: the queue, the approval and the patterns. A refused run
leaves no trace that reads as an end.

## Proposed change
- With `--slot`: the sections `spending`, `pool` and `job_kinds` come from `agents/config/resources.yaml` as the
  fetched `dev` holds it (the fetch that reads the queue); the machine's own sections (`machine`, `locks`,
  `groups`) from the checkout. `--here` is unchanged.
- A run that the locks refuse because the job already runs writes no record and leaves `still-running.json`.
- The write of the last event has its own message, which names the record file and says the command ran.

## Accepted when
- Tests with a made-up repository and a made-up `dev`: an approval that only the checkout holds does not start
  the job; an approval taken back on `dev` stops it; a kind that only the checkout defines is refused; a second
  run beside a running one leaves the first run's files as they were and writes none of its own.
- Every test of `agents/orchestrator/tests` passes; no emulator and no session is started by the tests.
- The builder's report gives the sentence that corrects item 3 for docs/WORKFLOWS.md.

## Decided
2026-12-30: complete. built by a coder (6d0ed99d), two reviews' points fixed by two other coders (c28a0a0c, e0c645a0), accepted by a code-reviewer that built none of it, merged as 5aca4fca; QA in a checkout of its own: READY, no must-fix (15 new tests, all failing on the old script; every way tried to run what dev does not allow was refused before anything was written, short of changing the checkout's git on purpose). Follow-ups in TLS-149.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, qa-release: seen again by QA of TLS-108 (Dec 30): with dev set to approved: false and the job's checkout to true, a harmless pool job ran through run_job.py --slot: the approval is read from the machine's checkout (the job's commit), not from dev, so withdrawing the approval on dev does not stop a queued job (removing the job from dev's queue does)
- 2026-12-30, the orchestrator: assignee set to 'coder-16' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: review of 6d0ed99d: ACCEPT, with one should-fix that goes to another coder: the script's first lines say 'dev alone decides what may run', but 'retired_profiles' (which can refuse a job: the owner's rule of Dec 29) is still read from the checkout, so a profile retired only on dev did not stop a pool job (the reviewer's probe: exit code 0, the tool ran, a record was written). Decision: 'retired_profiles' comes from dev too, with a test that fails without it; 'priorities' stays the checkout's (it orders, it does not allow) and the first lines say so. All 11 new tests fail on the run_job.py of 2e7cc913; the diff touches only run_job.py and the new test file.
- 2026-12-30, orchestrator: coder-16 (6d0ed99d): with --slot, spending, pool and job_kinds come from dev's resources.yaml, from the fetch that reads the queue; a second run of a running job is refused before it writes anything; 11 new tests with a made-up dev. coder-18 (c28a0a0c): retired_profiles comes from dev as well (a dev without the key retires nothing); 3 new tests, all failing on 6d0ed99d.
- 2026-12-30, code-reviewer: Review of c28a0a0c: FIX asked once more. retired_profiles now comes from dev and the tests show it (264 orchestrator tests pass), but a retired_profiles on dev that is not a list of names runs the job with nothing retired and no message: a text, an empty text, a mapping, a list that holds a mapping, a number or a list each returned 0 and wrote a record; null, false and a number refused only with a TypeError text. Note: the test helper until() returns when still-running.json exists, which can be before its text is written (one failure of test_beside_one_that_still_waits_for_its_locks under load).
- 2026-12-30, orchestrator: coder-25 (e0c645a0): a retired_profiles on dev that is not a list of names runs nothing (exit 3, one line, nothing written); the test helper waits for a file's text; one new test over 12 wrong shapes. Probed too: spending, pool and job_kinds absent, empty, a text, a list, a number, true or false all refuse with exit 3 and one line.
- 2026-12-30, code-reviewer: Review of e0c645a0: ACCEPT. Every wrong shape of retired_profiles tried on a made-up dev exits 3 with one line and leaves no record and no lock (a good name followed by a bad entry and a list of 20,000 names with a number at the end included); an absent key, an empty list and a name with spaces run as before; wrong shapes of spending, pool and job_kinds run nothing. All 15 tests fail on the old run_job.py and pass 10 times of 10; the whole folder 265 OK. Notes for a follow-up: --here, add and plan still take a wrong-shaped retired_profiles from the checkout (scheduler.py, settings_fault); a record that cannot be written after the command ran still reads 'does not run' (TLS-149).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as 5aca4fca with its sentences in docs/WORKFLOWS.md ('Jobs and locks') and docs/HANDOFF.md. After the merge, in the main checkout: test_run_job.py 15 OK, test_scheduler.py 53 OK, the replay's 35 lines, check_config and docs_check 0 faults.
- 2026-12-30, qa-release: QA of the merged commit 5aca4fca, read at 74660c51 in a checkout of its own: READY. No must-fix. test_run_job.py 15 OK, and all 15 fail on the old run_job.py; the whole folder 335 with one failure that the change does not cause (test_a_players_job_is_not_over_while_its_players_run fails under unshare with the old script too); the replay's 35 lines; ticket, config, documents and evidence checks 0 faults. Refused with exit 3, one line and nothing written: the approval on dev false, a text, expired, dated in the future, of another kind, without covers or marks, with 0 machines; a second slot in use with machines 1; a command wider than dev's pattern; a job with no yes, of another commit or ROM, stopped, waiting, done, running, on another slot, or absent from dev; dev's settings or queue not readable; no dev on the remote; slot 0, -1, 19; a start beside a killed run whose command lives; a second start; raised minutes. Passed as it should: dev allows and the job's commit says not approved: one run, the record names job, try, commit, ROM and command; two and four starts at once ran the tool once. Should-fix, for follow-ups (TLS-149): the queue and the settings are two reads of the ref's name, not of one commit id; a checkout whose git was changed on purpose (the remote pointed elsewhere, git replace, an index flag) still runs a job dev does not allow, and the script's first lines say 'dev alone decides'.
- 2026-12-30, orchestrator: review to complete. built by a coder (6d0ed99d), two reviews' points fixed by two other coders (c28a0a0c, e0c645a0), accepted by a code-reviewer that built none of it, merged as 5aca4fca; QA in a checkout of its own: READY, no must-fix (15 new tests, all failing on the old script; every way tried to run what dev does not allow was refused before anything was written, short of changing the checkout's git on purpose). Follow-ups in TLS-149.
