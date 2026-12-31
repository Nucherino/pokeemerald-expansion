---
id: TLS-289
team: tools
owner_team: engineering
title: A change to the trainers, the species or the maps runs the tests that read them
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: small [The option's text: "A small check of about half a minute. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card, answered at 16:44 UTC.] Then "A", at 17:05:58 UTC, to the question "May I add that entry to agents/config/resources.yaml and let the check also run for those files?" [The option's text: "yes to both. It lands tonight if its checks finish before 19:00 UTC, otherwise with the next session's first bug fix."]
size: small
seen: 1
found_by: The orchestrator, Dec 31, from QA of TLS-285, TLS-283, TLS-240 and TLS-226
evidence: agents/config/test-routing.yaml; agents/orchestrator/tests/test_level_curve.py, agents/orchestrator/tests/test_map_sketch.py, agents/orchestrator/tests/test_map_check.py and agents/orchestrator/tests/test_map_table.py read the game's own files; QA of TLS-285 (its Log, Dec 31): for app/src/data/trainers.party and a species file the push gate names docs, evidence, tickets, sets, build, unit-tests, smoke and story, and not these tests
depends_on: -
paths: agents/config/test-routing.yaml, agents/config/resources.yaml, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_ci.py, .github/workflows/ci.yml, docs/WORKFLOWS.md, docs/ops/, docs/learn/tutorials/4-read-a-push-gate-record.md
assignee: coder
reviewer: code-reviewer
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
The owner's choice of Dec 31: the small check. A check of its own in the routing file that runs only the four test files that read the game's trainers, species and maps (test_level_curve.py, test_map_sketch.py, test_map_check.py, test_map_table.py: 7 to 12 seconds on Dec 31), and one rule that asks it for app/src/data/trainers.party, app/src/data/pokemon/**, app/data/maps/** and app/data/layouts/**. It is the table's twentieth check: the workflow file for GitHub gets its step, because a test holds the two together (GitHub's checks stay off), and the pages that count the checks say twenty.

Two things more, on the owner's word of 17:05:58 UTC (row O137 of the audit's ledger): one entry with exactly this command under the kind `script-check` of agents/config/resources.yaml, because a check has to be a command that its kind of job may run; and the check is also asked when the four test files or the scripts they load change, or another file of app/ that they read (tilesets, metatile behaviours, map objects, wild lists, the bosses' and rivals' tables).

## Accepted when
- `python3 agents/orchestrator/pre_push.py --list` names the tests for a change to each of the four places, for the tests and scripts themselves and for the other files of app/ they read, and no more than today for any other.
- A job of the kind `script-check` may run the new check's command, and nothing else that it could not run before.
- The table in docs/WORKFLOWS.md says so.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-f.md.
- 2026-12-31, orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_ci.py, .github/workflows/ci.yml, docs/WORKFLOWS.md, docs/ops/, docs/learn/tutorials/4-read-a-push-gate-record.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md').
- 2026-12-31, orchestrator: tests set to 'cd agents/orchestrator/tests && python3 -m unittest test_routing test_ci test_pre_push test_reference; python3 agents/orchestrator/check_config.py' (it was 'python3 -m unittest discover -s agents/orchestrator/tests -p "test_pre_push.py"').
- 2026-12-31, orchestrator: section 'Proposed change' written.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: small [The option's text: "A small check of about half a minute. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card on Dec 31, answered at 16:44 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 16:44 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: Heavily recommended: small [The option's text: "A small check of about half a minute. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card on Dec 31, answered at 16:44 UTC.]". Reason: the paths and the rule grow by what the owner allowed at 17:05:58 UTC (row O137 of the audit's ledger); the yes is taken back only to write them in, and recorded again at once with both answers
- 2026-12-31, orchestrator: paths set to 'agents/config/test-routing.yaml, agents/config/resources.yaml, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_ci.py, .github/workflows/ci.yml, docs/WORKFLOWS.md, docs/ops/, docs/learn/tutorials/4-read-a-push-gate-record.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_ci.py, .github/workflows/ci.yml, docs/WORKFLOWS.md, docs/ops/, docs/learn/tutorials/4-read-a-push-gate-record.md').
- 2026-12-31, orchestrator: section 'Proposed change' written.
- 2026-12-31, orchestrator: section 'Accepted when' written.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: small [The option's text: "A small check of about half a minute. I build it today if it still fits before 19:00 UTC, otherwise the next session does." Asked by question card, answered at 16:44 UTC.] Then "A", at 17:05:58 UTC, to the question "May I add that entry to agents/config/resources.yaml and let the check also run for those files?" [The option's text: "yes to both. It lands tonight if its checks finish before 19:00 UTC, otherwise with the next session's first bug fix."]"
- 2026-12-31, orchestrator: proposed to approved. the owner's two answers of Dec 31, 16:44 and 17:05:58 UTC (rows O135 and O137)
- 2026-12-31, orchestrator: approved to implementing. TLS-294 is in review: the shared files are free
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit bf42735683d5372e37079588abad5740b565ba00: Judged uncommitted, with the resources entry: no path asks less; game-tables passes in 12 seconds and fails on a failing test; the four tests read no tracked file that misses it; 172 tests pass; only exact command added. (The merged commit 12af313e: same patch as 816bd8c3, the same 15 files and nothing more, matching the worktree I judged.) At bf427356 the test lists exactly the second rule's ten paths; it passes, and fails on all ten with that rule taken out.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. One question came up while it was built: the queue's list of commands needed an entry outside the ticket's paths, and the other files those tests read needed the rule too. The owner was asked and said yes (O137) before either was built.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA read this commit
- 2026-12-31, qa-release: verdict ready for commit bf42735683d5372e37079588abad5740b565ba00: All three accepted points hold, game-tables passes and can turn red, and the four modules pass. Without the second rule the new paths fail ten times.
- 2026-12-31, orchestrator: The line above: QA's own words. QA also found: the check allows five levels at each boss, so a run that passes is no proof that no trainer's level changed; and an older test already held the second rule, so bf427356 repeats it in part.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
