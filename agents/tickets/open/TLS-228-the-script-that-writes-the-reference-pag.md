---
id: TLS-228
team: tools
owner_team: engineering
title: The script that writes the reference pages is under a guard of the push gate
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: QA of batch K (Dec 30), its note on TLS-214: `agents/orchestrator/reference.py` is under no guard of `agents/config/test-routing.yaml`; only its test file is, through the guard `test-folders`; the script writes six pages under `docs/ops/reference/` that people read as the tools' own words, among them the table of the gate's checks and the ticket tool's states
depends_on: TLS-218
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_reference test_pre_push; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
A change of `reference.py` can make a generated page say something other than the tool it describes while
`--check` still reports "0 differ", because the check compares the pages with what the script writes, not with
the tools. Such a change needs no second party's word today.

## Expected outcome
The owner decides whether a change of the script asks a second party's word at a landing.

## Proposed change
Three options. A, best practice and heavily recommended: `reference.py` joins the guard `check-scripts`. B: it
stays outside, and its tests gain one case a page that pins a sentence of each page to the tool's own text.
C: nothing.
A adds a file to a guard of the gate's table: the owner's.

## Accepted when
- The owner's dated yes names the option.
- A: `pre_push.py --list` names the guard for a change of the script; old table against new: no path asks for
  fewer checks or guards.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
