---
id: TLS-111
team: tools
owner_team: engineering
title: Simulator results are collected from a machine's branch
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'coder-5' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
