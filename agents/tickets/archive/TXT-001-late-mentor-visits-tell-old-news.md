---
id: TXT-001
team: text
owner_team: player-experience
title: Late mentor visits tell old news
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 9
found_by: players, fourth look
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 201956
---

## What
9 runs met the mentor late and heard lines about things already done.

## Proposed change
Skip or shorten a visit whose step is behind the player (app/dev_scripts/monotype_mentor_text.py).

## Log
- Dec 25: built on t/TXT-001. Rule: the mentor waits at the latest visit the Badges have opened; the gifts of the
  visits walked past come first. Once a visit's rival fight is won it says less: Oldale drops the ROUTE 103 box,
  Slateport, Mauville and Lilycove keep the greeting and the gift. Three gift lines reworded so they stand alone.
  Checks: `make -j4`; `make check -j4 TESTS="test/monotype.c"` 59/59 (the two new tests fail without the rule);
  smoke 54/54; story check `--scenes m FIRE WATER` clean. Not run: full `make check`, full story check.
  Unsure: Ever Grande's send-off still plays unchanged if first heard after the League.
