---
id: TLS-294
team: tools
owner_team: engineering
title: A round's working papers ask only the quick checks
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: yes [The option's text: "Quick checks only for that folder. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card on Dec 31, answered at 16:44 UTC.]
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: what the trial of three real games showed, and the push gate's question on working papers
evidence: agents/config/test-routing.yaml (`agents/work/` is named for Markdown pages only); on Dec 31 a list in `agents/work/ideas-1/` made the landing ask all 19 checks, the story check too, until it was turned into a page
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md, docs/ops/reference/
assignee: coder
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_reference; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
A running round keeps its papers in `agents/work/`. Its Markdown pages ask four quick checks at a push; a list, a picture or a plan beside them
(`.csv`, `.png`, `.txt`) is a path the table does not know, so it asks every check, the long story check too. Nothing in that folder reaches the game.

## Expected outcome
A round's lists and pictures reach `dev` in minutes, so that nothing of a round is lost with a machine.

## Proposed change
One line in the table: every file under `agents/work/` asks what its Markdown pages ask. It loosens the gate's table, so the owner says yes first and a
second party gives its word.

## Accepted when
- `pre_push.py --list` for a commit that adds a list and a picture under `agents/work/` names the four quick checks and no other.
- A file one folder higher still asks every check.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-h.md.
- 2026-12-31, orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md, docs/ops/reference/' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md').
- 2026-12-31, orchestrator: tests set to 'cd agents/orchestrator/tests && python3 -m unittest test_routing test_reference; python3 agents/orchestrator/check_config.py' (it was 'python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py').
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes [The option's text: "Quick checks only for that folder. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card on Dec 31, answered at 16:44 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 16:44 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built first; TLS-289 follows in the same worktree, by the same coder, because both change the same table
- 2026-12-31, orchestrator: Built by the coder in a worktree (commit db5d421d there, not pushed); the reviewer reads it. The diff was read by the orchestrator.
