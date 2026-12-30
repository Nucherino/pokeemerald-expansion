---
id: TLS-152
team: tools
owner_team: balance
title: A collected simulator job keeps its settings file, and the manifest sets the jobs side by side
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F4 and BAL-O3 (partly: the verifier's corrections), BAL-F6
depends_on: TLS-134
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
assignee: coder-73
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_aggregate.py; python3 agents/orchestrator/aggregate.py r4 --check
tokens: 0
---

## What
`sim.py` writes a settings file beside its results. The collection from a machine's branch (TLS-111) takes the
results and leaves that file, so a collected run loses its expanded settings and the hash of its seeds. Nothing
sets two jobs' configurations side by side.

## Expected outcome
Every collected table can be told apart by ROM and configuration and fought again from its settings.

## Proposed change
The collection also takes the settings file beside each result file; the manifest lists each simulator job's
configuration hash and ROM; `--check` reports jobs of one lever setting that differ in configuration or ROM (not
jobs of different settings, which differ on purpose).

## Accepted when
- A test with made-up branches: the settings file arrives, the manifest lists hash and ROM, and two jobs of one
  setting with different ROMs are a GAP.
- `python3 agents/orchestrator/aggregate.py r4 --check` prints what it prints today.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-134' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: From the review of TLS-134 (Dec 30, at `b84435a2`), for this ticket's builder: since TLS-134 a commit or a ROM's hash that is not 40 hex digits is a fault and is left out of the comparison, so one junk value beside two different real commits reads `comparable: unknown` where it read `no`. Do not read `unknown` as 'no difference seen'. A game's entry keeps `commit` and `rom_sha1` as written (also an empty value): filter with `is_hash`. And when a junk value is the reason for `unknown`, the GAP line still says the commit and the ROM are 'not recorded' (`why_unknown` in `collect`): put that line right here, with a test.
- 2026-12-30, orchestrator: From QA of TLS-134 (Dec 30, at `a1c7ef4b`), two notes for this ticket, the next on `agents/orchestrator/aggregate.py`: (1) the script's opening text says a missing game or job makes a round's comparability "unknown"; with two differing commits the script says "no" (QA ran it). Make the text say both. (2) `docs/ops/reference/evidence-manifest.md`, the row on `faults`, does not say that the hex letters of a commit or ROM hash must be small.
- 2026-12-30, orchestrator: assignee set to 'coder-73' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
