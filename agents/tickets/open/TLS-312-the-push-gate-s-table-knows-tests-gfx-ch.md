---
id: TLS-312
team: tools
owner_team: engineering
title: The push gate's table knows tests/gfx_check.py and tests/play/clip.py
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes the two new scripts, tests/gfx_check.py (TLS-161) and tests/play/clip.py (TLS-309), get their entries in the push gate's table [the owner's own words, Jan 1, 2027, about 18:00 UTC]
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
assignee: coder-38
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The owner's yes of Jan 1, 2027: 'Yes the two new scripts, tests/gfx_check.py (TLS-161) and tests/play/clip.py (TLS-309), get their entries in the push gate's table'. Today no rule knows either script, so a change to one asks for every check, and neither stands under the guard that asks a second party's word for a change to a check's script.

## Expected outcome


## Proposed change
In agents/config/test-routing.yaml: each script joins the guard check-scripts, and each the rule beside its sibling script (gfx_check.py beside the other scripts of the screen checks; clip.py beside anim_sheet.py). No rule, check or guard is taken out or loosened; no file may ask for fewer checks than before except these two, for which the owner's yes stands: the floor test (test_no_file_asks_for_fewer_checks_than_before) gets exactly these two files named as the allowed exception, with the date and the owner's words, and nothing wider. docs/ops/reference/push-gate-checks.md is made again with agents/orchestrator/reference.py.

## Accepted when
pre_push.py --list for a change of tests/gfx_check.py alone, and of tests/play/clip.py alone, names the guard check-scripts and the checks of the sibling's rule, not all twenty. test_routing passes; its floor test fails if any third file asks for fewer checks. reference.py --check: 0 differ.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'cd agents/orchestrator/tests && python3 -m unittest test_routing; python3 agents/orchestrator/reference.py --check' (it was '-').
- 2027-01-01, the orchestrator: needs_owner set to 'yes' (it was 'no').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes the two new scripts, tests/gfx_check.py (TLS-161) and tests/play/clip.py (TLS-309), get their entries in the push gate's table [the owner's own words, Jan 1, 2027, about 18:00 UTC]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-38' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
