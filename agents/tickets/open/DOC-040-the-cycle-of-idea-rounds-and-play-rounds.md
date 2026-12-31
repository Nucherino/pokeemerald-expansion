---
id: DOC-040
team: docs
owner_team: documentation
title: The cycle of idea rounds and play rounds, and what a play round gives each team
status: approved
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)
evidence: the owner's request of Dec 31 (rounds from the code and from research, between play tests; tickets from play tests for the Art and Story teams); `agents/teams/README.md` has "A proposal round" and no order of rounds; the briefs of story, maps, text, sprites, ui and animation name no part of a play round as theirs
depends_on: -
paths: agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/ops/reference/approvals.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The teams' guide says how a proposal round and a team's round run, but not in which order rounds follow one
another, and no brief says what its team gets from a play round and what it cannot get. The owner asked on
Dec 31 for rounds that work from the code and from research alone, placed between play tests, and for play
tests that give the Art and Story teams their tickets.

## Expected outcome
Whoever leads the next sessions reads one section and knows the order: which round comes when, what each
needs from the one before, and what may run side by side. Each lead knows where its part of a play round is.

## Proposed change
`agents/teams/README.md`: a section "The cycle" after "A proposal round": an idea round (a proposal round:
the code, the stored evidence and research; the owner's teams side by side), the owner's picks, the build
(one team at a time), the simulator on what changed for a boss (each job on the owner's yes), a play round
(on the owner's yes), then each team reads its part (`team_digest.py`, the interview digest, an inspector on
the picture sheets) and the next idea round starts from it. No second play round before the teams have read
the first. What may run beside a play round: reading and research, never a build (CLAUDE.md, rule 2). A table
"What a play round gives each team, and what it cannot": one row a team.

Each brief of the paths gets a short part "From a play round": its command, what the lines are, what play
cannot show it. `agents/players/README.md`: the interviewer's topics and the file of shown pictures.
`docs/WORKFLOWS.md` and `agents/orchestrator/README.md`: the new script's command and row. The two documents
that quote the settings check get its new count of scripts. `tests/README.md` if it lists the test files.

## Accepted when
- Every command, flag and path the new text names exists at the commit it is written on.
- The order of rounds contradicts no rule of CLAUDE.md or of the guide: a round starts on the owner's word;
  one team at a time when a round builds, plays or simulates; no build while a player, a story check or a
  simulation runs.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands; the two quoted counts are the count the
  settings check prints.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bg.md.
- 2026-12-31, orchestrator: proposed to approved. Documents; they follow the two scripts of this file and the owner's request of Dec 31. Written after TLS-261 and TLS-262 are merged and TLS-258 is in review (it shares three paths with TLS-258).
- 2026-12-31, orchestrator: paths set to 'agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/ops/reference/approvals.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md' (it was 'agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md').
- 2026-12-31, orchestrator: The owner's answers of Dec 31, 04:18 UTC, which this ticket writes down (their words are in the audit's ledger, rows O92 to O95): (1) beside a play test, reading and research may run; proposals wait until each team has read its part of the play test; nothing is built while one runs. (2) The default size: a small play test after each batch of changes (18 games, one a type), the full one (126 games) only before a release; every play test still starts only on the owner's own yes, and they can change the size each time. (3) TLS-263 and TLS-264 are approved and built first in the next session, before the first play test. (4) A standing yes for simulator jobs on the orchestrator's own machine, through the queue, until Jan 7, 2027; a simulator job on a cloud machine and every play test keep their own yes. So `docs/WORKFLOWS.md`, "Balance" ("No standing yes is recorded") and the row of a simulator job in `docs/ops/reference/approvals.md` change with this ticket; the path of that page is added.
