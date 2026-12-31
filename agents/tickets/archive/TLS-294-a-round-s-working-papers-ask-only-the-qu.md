---
id: TLS-294
team: tools
owner_team: engineering
title: A round's working papers ask only the quick checks
status: complete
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
reviewer: code-reviewer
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
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-h.md.
- 2026-12-31, orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md, docs/ops/reference/' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md').
- 2026-12-31, orchestrator: tests set to 'cd agents/orchestrator/tests && python3 -m unittest test_routing test_reference; python3 agents/orchestrator/check_config.py' (it was 'python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py').
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes [The option's text: "Quick checks only for that folder. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card on Dec 31, answered at 16:44 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 16:44 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built first; TLS-289 follows in the same worktree, by the same coder, because both change the same table
- 2026-12-31, orchestrator: Built by the coder in a worktree (commit db5d421d there, not pushed); the reviewer reads it. The diff was read by the orchestrator.
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit bf42735683d5372e37079588abad5740b565ba00: Only paths under agents/work/ ask for less, exactly as the ticket says; 28 routing tests pass at db5d421d, the new one fails on the base table. Follow-up: a Python script there no longer asks `tools`, which checks imports of the simulator. At bf427356: TLS-294's rule, test and row are untouched since 8904a624: TLS-289's commits remove no line of them and change none about agents/work/; my accept holds.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. db5d421d is the builder's commit, 8904a624 the same patch merged; bf427356 holds it with TLS-289's two commits. The follow-up is filed: TLS-303.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA read this commit
- 2026-12-31, qa-release: verdict ready for commit bf42735683d5372e37079588abad5740b565ba00: The accepted points hold, only agents/work/ asks less, and the four test modules pass. Without the change the new test fails five times.
- 2026-12-31, orchestrator: The line above: QA's own words. Its first report said not-ready for one reason: the long test run had been held back by the orchestrator's brief; it was run at bf427356 (172 tests, OK).
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
