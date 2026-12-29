---
id: TXT-002
team: text
owner_team: player-experience
title: "27 kinds" in one place, "25 kinds" in another
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: players
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 134115
---

## What
Two texts give different counts of the type's kinds.

## Proposed change
Find both and print the counted number.

## Log
The two places are the quest log's "Pokédex" entry and Prof. Birch's reward line, not the type's kinds (seen in
`agents/saved_runs/grass-average-1-sonnet3/bugs.md`: "Caught: 27 kinds" in the log, then "25 kinds of POKéMON
caught!"). They are different numbers on purpose: the log gave the kinds caught, Birch the milestone the reward is
for, worded as the count caught. Birch now says both, each as what it is: "A reward for 25 kinds! You have caught
27 by now." His count of caught kinds is the log's. The type's count ("kinds of X that Hoenn has for you") is stated
only in the quest log, from one function; no second text gives it.

Checks: `make -j4`; `make check -j4 TESTS="test/monotype.c"` 63 of 63 (the new test fails with the old wording of
the number); `uv run tests/play/smoke.py` 54/54, no FAIL or WARN; pictures of both reward boxes looked at. Not run:
the full `make check`, `tests/play/story_check.py`.
