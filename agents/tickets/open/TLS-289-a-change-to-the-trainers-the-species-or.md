---
id: TLS-289
team: tools
owner_team: engineering
title: A change to the trainers, the species or the maps runs the tests that read them
status: approved
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: small [The option's text: "A small check of about half a minute. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card on Dec 31, answered at 16:44 UTC.]
size: small
seen: 1
found_by: The orchestrator, Dec 31, from QA of TLS-285, TLS-283, TLS-240 and TLS-226
evidence: agents/config/test-routing.yaml; agents/orchestrator/tests/test_level_curve.py, agents/orchestrator/tests/test_map_sketch.py, agents/orchestrator/tests/test_map_check.py and agents/orchestrator/tests/test_map_table.py read the game's own files; QA of TLS-285 (its Log, Dec 31): for app/src/data/trainers.party and a species file the push gate names docs, evidence, tickets, sets, build, unit-tests, smoke and story, and not these tests
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_ci.py, .github/workflows/ci.yml, docs/WORKFLOWS.md, docs/ops/, docs/learn/tutorials/4-read-a-push-gate-record.md
assignee: coder
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_ci test_pre_push test_reference; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Four test files of the orchestrator's folder read the game's real trainers, species and maps: the level curve and the three map scripts. A
push that changes those files of the game does not run them. A Leader moved by more than five levels, a species with another experience
yield, or a map whose walls change would pass its own push, and the next, unrelated push of a tool would fail on it. The longer campaign
changes just these files.

## Expected outcome
The push that changes the trainers, the species or a map is the one that shows what the tests say about it. A figure that is meant to change
is changed in the same work, with the reviewer's word.

## Proposed change
The owner's choice of Dec 31: the small check. A check of its own in the routing file that runs only the four test files that read the game's trainers, species and maps (test_level_curve.py, test_map_sketch.py, test_map_check.py, test_map_table.py: 12 seconds on Dec 31), and one rule that asks it for app/src/data/trainers.party, app/src/data/pokemon/**, app/data/maps/** and app/data/layouts/**. It is the table's twentieth check: the workflow file for GitHub gets its step, because a test holds the two together (GitHub's checks stay off), and the pages that count the checks say twenty.

## Accepted when
- `python3 agents/orchestrator/pre_push.py --list` names the tests for a change to each of the four places, and no more than today for any other.
- The table in docs/WORKFLOWS.md says so.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-f.md.
- 2026-12-31, orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_ci.py, .github/workflows/ci.yml, docs/WORKFLOWS.md, docs/ops/, docs/learn/tutorials/4-read-a-push-gate-record.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md').
- 2026-12-31, orchestrator: tests set to 'cd agents/orchestrator/tests && python3 -m unittest test_routing test_ci test_pre_push test_reference; python3 agents/orchestrator/check_config.py' (it was 'python3 -m unittest discover -s agents/orchestrator/tests -p "test_pre_push.py"').
- 2026-12-31, orchestrator: section 'Proposed change' written.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: small [The option's text: "A small check of about half a minute. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card on Dec 31, answered at 16:44 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 16:44 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
