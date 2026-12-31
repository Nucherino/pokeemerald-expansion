---
id: DOC-053
team: docs
owner_team: documentation
title: The next session's prompt says what a fresh copy needs, and its opening questions carry their options
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: what a rehearsal of the next session's first hour stumbled over
evidence: an analyst that knew only the repository went through the first hour of `docs/NEXT_SESSION.md` at `f44f3ff9` in a fresh shallow clone (Dec 31, 10:09 to 10:14 UTC) and reported 21 stumbles: its evidence check could not run (a cut-short history), `git config core.hooksPath` was empty, the round's script hands an agent only `question`, `rules`, `machine` and its own item's keys, no page says who writes a long paper or who audits, the opening questions have no options although the page asks for three each, and `agents/teams/README.md` says role files are read when a session starts, which the product's documentation (`code.claude.com/docs/en/sub-agents`, read the same day) and this session (types `analyst` and `artist` started by name in a process older than their files) contradict
depends_on: -
paths: docs/NEXT_SESSION.md, agents/orchestrator/workflows/README.md, agents/teams/README.md
assignee: orchestrator
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The next session starts with nothing but the repository. Its prompt is the owner's draft with the audit's
additions, and nobody had walked through it in a fresh copy. The walk showed that a session could begin, and where it
would lose time or start agents that do not know what the owner wants: the owner's direction for the game never
reaches the round's agents unless somebody hands it on, and the script does not say so.

## Expected outcome
A session that knows only the repository gets through its first hour without a guess: it knows when a start makes
sense, which commands bring the history and the two branches, what to read first, what it may do before the owner's
answers, and which text to give the round's agents. The owner gets the opening questions with three options each, one
decision a question.

## Proposed change
- `docs/NEXT_SESSION.md`: the hour before which a start is useless; the order of the reading (its list is not cut);
  the first commands of a cut-short copy, tried in one; what the environment's set-up has built; the round's
  `direction.md` and a ready text for its `rules`; a suggested auditor for each team; who writes the campaign
  directions, voice guides, map concepts and visual options; the sample of the animations; where the maps' table
  comes from; what may start before the owner's answers; ten opening questions with three options each; where a
  session's tokens are counted from; the list of what differs from the owner's draft.
- `agents/orchestrator/workflows/README.md`: that a step hands on only `question`, `rules`, `machine` and the item's
  keys, and what to put where.
- `agents/teams/README.md`: a new or changed role file is picked up in a running session (the product's
  documentation), with the one exception it names.

## Accepted when
- Each command the page gives was run in a fresh shallow clone, and what it printed is in the Log.
- A second walk by an agent that has not read this ticket finds no must-fix point.
- No rule changes: nothing of the owner's draft is taken away, and each added limit is one that a page of the
  repository already holds.
- The documents check, the configuration check and the reference pages show no fault.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bs.md.
- 2026-12-31, orchestrator: proposed to approved. documents only: it brings a page in line with what the repository and the product already hold, gives the owner's questions their options, and changes no rule, no check and no tool
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. DOC-051, which held two of its files, is closed
- 2026-12-31, code-reviewer: verdict fix for commit c2aebf379cf12ccff7bc798565b84e0f5892ae02: Reviewer at c2aebf37: fix. One must-fix: opening question 2 no longer says that the owner already put the held tickets first (O84), and its option C goes against that and O94. Script facts, seats, simulation standing yes and limits held.
- 2026-12-31, qa-release: verdict ready for commit c2aebf379cf12ccff7bc798565b84e0f5892ae02: QA of c2aebf37: ready, no must-fix; five light checks clean. Accepted-when 1 and 2 have no result in the Log yet, so do not close. Should-fix: scripts are 1.1 million characters, not 900,000; ticket cost and inspector figure mislabelled; 09:58 unsourced; questions 2 and 4 cut across the owner's words.
