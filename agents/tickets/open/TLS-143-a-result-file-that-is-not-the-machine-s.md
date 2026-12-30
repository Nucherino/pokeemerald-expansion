---
id: TLS-143
team: tools
owner_team: engineering
title: A result file that is not the machine's is a fault of the round
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: what QA of the second batch found
evidence: TLS-111's Log (the reviewer's note and QA's finding of Dec 30: with a differing local result file as the only problem, the round read "complete: yes", `faults: []`, and `--check` ended with 0)
depends_on: TLS-113, TLS-121
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py, agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py
assignee: coder-136
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/evidence_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
Since TLS-111, `aggregate.py ROUND --from-branch REF` brings a job's result files from a machine's branch and never
overwrites a file that is here. When the file here has other bytes than the machine's, it prints one line and goes
on: the manifest then lists the local file's size and sha1 as the job's result, the job is not failed, `faults` is
empty and `--check` passes. A table that the machine did not write can so stand in a complete round, and a later
run without `--from-branch` has nothing left that shows it. TLS-111's own "Proposed change" called this "a fault
that is reported".

## Expected outcome
A round is complete only when each result file here is the one the job wrote, and a file that is not is named in
the manifest's `faults` every time the round is collected, with or without `--from-branch`.

## Proposed change
- `run_job.py` writes into the record of a try that ended as done the size and the sha1 of each file its command
  names after `--out` and `--summary` (a new field `results`; a record without it stays valid).
- `aggregate.py` compares each result file here with its record: a file whose bytes are not the record's is listed
  under the job's `missing_results` as "not the file its record names", the job is failed, and the round's `faults`
  name it. For a record without the field (every record so far), the manifest says for the file "not shown to be
  the machine's", which is a gap and no fault.
- With `--from-branch`, a file here that differs from the branch's is also a fault of that run, as it is printed
  today.
- No stored record and no stored result is rewritten: the new field is only in records written from now on.

## Accepted when
- A made-up round whose only problem is a result file here with other bytes than its record names: `complete` is
  false, `faults` names the file, the job is failed, and `--check` ends with 1, with and without `--from-branch`.
- A record without `results`: the manifest names the gap, and the round's other judgments are as before.
- `python3 agents/orchestrator/aggregate.py r4 --check` prints what it prints today.
- The tests of the two scripts pass, and `tests/evidence_check.py` finds no stored file changed.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-f.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From the documents' review of TLS-154 (Dec 30, at `f2b81bdc`), for this ticket's builder, text only, both in `agents/orchestrator/aggregate.py`: (1) the opening text says a game whose rows differ between machines is counted nowhere; the code compares only `ktokens` for the players' rows (rows with another number of calls and the same `ktokens` were counted once): say `ktokens`. (2) The line that tells the reader to delete a token file to take newer rows: only before the file is committed; once `dev` holds it, it is a stored result that the evidence check holds to its bytes, and it stays. No behaviour changes.
- 2026-12-30, orchestrator: From QA of TLS-154 (Dec 30, at `8ed00929`, made-up rounds), for this ticket's builder, all in `agents/orchestrator/aggregate.py`: (1) a token file whose `unreadable` is not a list gets the gap 'cannot be read: its rows are in no total' and its rows are counted all the same (the script never writes such a file; a hand-broken one must be in no total); (2) a branch whose token file name is longer than the file system allows ends `--from-branch` in a traceback after the job records are copied and before a manifest is written: refuse it by name before anything is copied; (3) a ref written `remotes/origin/X`, as a commit id or as `X^{...}` becomes a second machine with a token file of its own (tokens are still counted once; the gap lists each alias); (4) three gap wordings: 'token rows hold no whole number' counts games, not rows; a call that one branch holds twice and another once is said to be counted once and is counted twice; two branches with one file name and the same rows are reported as 'here already with other rows'. A test each where the behaviour changes.
- 2026-12-30, orchestrator: Three points for this ticket's builder, from QA of TLS-149 (batch G, Dec 30), all in `run_job.py`; at assignment the paths gain `agents/orchestrator/tests/test_run_job.py`. (1) SHOULD-FIX: when `locks.run` returns without having started the command (the locks were not had in time; by reading also its exit 2 cases) and the record cannot be written, the line says "job 'X' ran (lock-timeout, exit code 74), but its record ... could not be written" and exits 1. The command did not run: the line must say so. QA's case: another process holds the group, `wait_minutes` 0.01, the record's path is a link to nothing. (2) A tree's id, a file's id or a tag of a tree is refused as 'this checkout does not have the job's commit', not with the line TLS-149 added for an id that is no commit. (3) With a record that cannot be written, the same line run again runs the command again (old and new scripts alike; a dangling link at `record-try1.json`, run twice, ran the command twice). Judge whether the runner can find that out BEFORE the command starts (for example by writing the record's file first), so that a job whose record cannot be kept does not run at all; if that changes more than this ticket should, say so and leave it as a finding.
- 2026-12-30, orchestrator: For its builder, from the writing of DOC-031 (Dec 30, tried in made-up repositories): the text of `whole_checkout` in run_job.py names what a `reads: everything` comparison leaves out (the queue, the list of authorized jobs, record files) but not what it does not see: a new file that git ignores (a `.gitignore`, `.git/info/exclude`, `core.excludesFile`), a new empty folder, and a changed mode where `core.fileMode` is false. docs/WORKFLOWS.md says it since DOC-031; the script's own text should not say less. And see TLS-206's Log for the sentence 'its readers count such a fight once'.
- 2026-12-30, orchestrator: From QA of TLS-203 (Dec 30, 19:13 UTC), for this ticket's builder, whose paths hold run_job.py: (1) the opening text says of a played-mode top-up that 'a later try of it is refused'; that holds only while the earlier try's settings file is still there (in a fresh checkout the later try ran); TLS-206 refuses such a top-up altogether, so read the sentence again once TLS-206 is merged; (2) in `put_earlier`, where the second of two writes fails, the settings file is already written and the job is refused; a later try accepts that file, so it does no harm, but 'before anything is written' is not exact for that case.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py, agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py' (it was 'agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py, agents/orchestrator/run_job.py, agents/orchestrator/tests/test_scheduler.py').
- 2026-12-30, orchestrator: At assignment (Dec 30, 19:26 UTC) the paths are: aggregate.py, test_aggregate.py, run_job.py and test_run_job.py. test_scheduler.py is taken out: the tests of run_job.py live in test_run_job.py since TLS-203, and TLS-127's builder changes test_scheduler.py at the same time. The builder's notes gain a point 8 (the three text points of the last lines above, in run_job.py) and the round stored today (`audit-dec30-sim`), whose `--check` must print what it prints today, as r4's.
- 2026-12-30, orchestrator: assignee set to 'coder-136' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: The first builder (coder-136, commits ad90ed65 and ac78f4a5 on t/TLS-143) built points 1 and 3 to 8 of the orchestrator's notes and stopped before the collector's comparison, as the notes told it to: for the stored round audit-dec30-sim the new gap adds one line to what `aggregate.py --check` prints (exit code 0 as before; r4 unchanged). Decision: that one line is accepted, as the ticket's Proposed change has it (a record without the field is a gap and no fault); no stored file is rewritten. A second builder (coder-172) builds the comparison on those two commits; the reviewer then reads the whole.
- 2026-12-30, coder-172: coder-172 (a32f80d6, on ad90ed65 and ac78f4a5): point 2 built: result files are compared with the record's `results` (other bytes: job failed and a fault; no field: a gap), and a --from-branch difference is a fault of that run; points 1-8 done; test_aggregate + test_run_job 121 OK, test_scheduler + test_sim_jobs 94 OK; r4 --check identical to the base, audit-dec30-sim one gap line more (exit 0), evidence_check 0 changed; whole folder and test_locks not run.
- 2026-12-30, code-reviewer: verdict accept for commit a32f80d6035ff17a16c15dd59a5d63b5c65dc663: Review of TLS-143 at a32f80d6 (base 574ccf64): accept, no must-fix; test_aggregate + test_run_job 121 OK, test_scheduler + test_sim_jobs 94 OK, mutations caught, r4 --check identical, audit-dec30-sim one added gap line with exit 0; one should-fix for a follow-up (under --from-branch, a differing file beside a differing local record is no fault); documents still to be written.
- 2026-12-30, coder-137: fixer coder-137 (c3786953): with --from-branch a differing result file is now a fault also where the local record was changed and the branch holds that try; one new test (failed before, passes); test_aggregate + test_run_job 122 OK, test_scheduler + test_sim_jobs 94 OK, r4 --check identical to the base, audit-dec30-sim --check one accepted gap line more, evidence_check 0 changed; whole folder and test_locks not run.
- 2026-12-30, code-reviewer: verdict accept for commit c37869539aab1ed8244862e47e4a319f0cb8a06e: reviewer (574ccf64..c3786953): accept; the should-fix on --from-branch is fixed and its test fails without it; 122 and 94 tests OK; r4 --check identical, audit-dec30-sim --check one accepted gap line; evidence_check 0 changed; notes only (documents to follow).
- 2026-12-30, orchestrator: The four lines above are the second builder's, the reviewer's, the fixer's and the second reviewer's own (4 agents, 448,969 tokens; the first builder: 241,008). The reviewer's one should-fix was fixed before the second look. Notes kept, none fixed here: a result file swapped for a link or deleted fails the job without a line in `faults` (the round still cannot read complete); the same branch given twice writes its fault twice; with --from-branch a differing file is no fault where the newest record here has a try number the branch has no record for (right for a real later try; a record added by hand would pass the same way); a run killed between making and removing its record's part file leaves an untracked file that a kind reading the whole checkout then refuses, naming it. The stored round audit-dec30-sim is run only with --check: its stored manifest does not hold the new gap line. Documents: one writer, next.
