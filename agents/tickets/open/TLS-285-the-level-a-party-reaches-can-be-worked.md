---
id: TLS-285
team: tools
owner_team: balance
title: The level a party reaches can be worked out from the game's own files
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: what the first audits of the idea round showed the next session would lack
evidence: agents/work/ideas-1/audit/tools-making-a-chapter.md, rank 5 ("The level curve has no single source and no calculator"); audit/story-2-shape.md and audit/balance-1-rosters-and-growth.md each wrote the same sums as a scratch script that is gone; the owner's first focus is "the way to level 100"
depends_on: -
paths: agents/orchestrator/level_curve.py, agents/orchestrator/tests/test_level_curve.py
assignee: coder
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests -p test_level_curve.py
tokens: 0
---

## What
Every proposal for a longer campaign must say which level a team of six, and which the whole roster, has when it stands before the
League. Two audits of the round `ideas-1` each worked this out with a script of their own, and both are gone.

## Expected outcome
One command gives the level at each Badge from today's trainers, and says what a chapter with so many trainers of such levels would add.

## Proposed change
One new script that only reads the game's files (the growth tables, the species' experience yields, the trainers' parties, the hack's
rules for experience as the code has them): the experience to go from one level to another for each growth rate; what a named trainer or
a made-up one ("10 trainers, 3 Pokémon each, level 70") gives a member of the party, sent out or not, by the game's own formula with its
scaling by level; and the curve of a whole campaign: the stretches between the Badges with their trainers (required ones, and a share of
the others), the level at each boss, for a team of six or for a roster of N. A plan file adds stretches, so that three directions for a
longer campaign can be compared in one table.

## Accepted when
- The formula is tested against numbers worked out by hand from the code (at least four cases: a foe above, at and below the party's level;
  a member that was not sent out).
- With today's trainers the level at each Gym is within three levels of round 4's medians (14, 19, 26, 32, 35, 42, 51, 58, League 71), or
  the report says where it is not and why.
- A plan that adds one stretch changes only what comes after it.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-c.md.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: proposed to approved. approved by the orchestrator: a script that only reads (or a page), no rule, check or gate changes; within the owner's request of Dec 31, 12:12 UTC, for items that let the next session begin with the game
- 2026-12-31, orchestrator: approved to implementing. built now
