---
id: TLS-111
team: tools
owner_team: engineering
title: Simulator results are collected from a machine's branch
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/implementation-status.md, section 9, item 5; agents/orchestrator/aggregate.py, its first lines
depends_on: -
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
assignee: coder-5
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/aggregate.py r4 --check; python3 tests/evidence_check.py
tokens: 0
---

## What
`aggregate.py ROUND --from-branch REF` copies a round's job records out of a machine's branch, but not what a
simulator job wrote beside its record: the two CSV files its command names with `--out` and `--summary`. They stay
on the machine's branch and the manifest does not say whether they exist.

## Expected outcome
One command brings a simulator job's result files into the round's folder with its record, never overwriting a
file that is already there with other bytes, and the manifest lists for every job the files its command names:
there with their size and sha1, or missing.

## Proposed change
- `--from-branch`: for each job record copied (or already there), also the files the record's command names after
  `--out` and `--summary`, only when they lie in the job's own folder of the round. A file that exists here with
  other bytes is a fault that is reported; nothing is overwritten.
- The manifest: per job, `results` (path, bytes, sha1) and `missing_results`; a job whose command names result
  files that are not there does not count as done.
- Stored rounds are read as before: `aggregate.py r4 --check` gives what it gives today.

## Accepted when
- New tests in `agents/orchestrator/tests/test_aggregate.py` with a made-up round and made-up branches: the two
  files arrive; a second run changes nothing; a different file here is reported and kept; a job without its result
  files is listed as failed with that reason; a job whose command names no result files is judged as before.
- `aggregate.py r4 --check` prints what it printed before the change, and `tests/evidence_check.py` passes.
- The builder's report gives the text for docs/WORKFLOWS.md; the orchestrator puts it in with the merge.

## Decided
2026-12-30: complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files

## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'coder-5' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: built in its own worktree (fbda8269): aggregate.py --from-branch also takes the files a job's newest record names after --out and --summary, only plain files of the job's own folder, never over a file that is here; the manifest lists results (size, sha1) and missing_results, and a job without its result files is failed. Review: FIX: a timed-out try collected first left its partial files listed under a later done job. Fixed by a second coder (90f903c7): result files are taken only when the job's newest record says done with exit code 0; a two-run test shows it. Second review: ACCEPT; 18 tests pass, the summary of r4 --check is unchanged, evidence_check passes. Notes kept: a differing local file of a done job is only printed, not listed in faults; a command written as --out=PATH names no result file (the queue pairs option and word the same way); the simulator's settings file beside the CSV is not collected
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA at b8290246, in a checkout of its own: READY, with one follow-up. 18 tests pass; aggregate.py r4 --check prints the same nine lines before and after the change (exit 1 both times); in a made-up round a path with dots, an absolute one, another job's folder, a link, a hidden file and a subfolder were not taken, nothing outside changed, and those jobs were failed; a differing local file was kept. Follow-up (TLS-143): with a differing local result file as the only problem the round reads complete, faults is empty and --check ends with 0, and the manifest lists the local file's sha1
- 2026-12-30, orchestrator: review to complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files
