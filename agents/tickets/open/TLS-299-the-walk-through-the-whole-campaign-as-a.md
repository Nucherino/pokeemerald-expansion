---
id: TLS-299
team: tools
owner_team: engineering
title: The walk through the whole campaign as a tool
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, Dec 31, 2026: what the last tool reviews and the filming of every move's animation left behind
evidence: agents/work/ideas-1/answers/walk-model.md (the model as text, run on Dec 31: about 20 seconds) and forced-fights.md beside it; agents/work/ideas-1/answers/checks.md (what its first version got wrong)
depends_on: -
paths: agents/orchestrator/campaign_walk.py, agents/orchestrator/tests/test_campaign_walk.py, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_campaign_walk.py"
tokens: 0
---

## What
`map_check.py` looks at one map. Nothing looks at the way through all of them: whether the next stop of the story can still be reached after a
map was changed, how far the player walks between two events, and which trainers no way goes round. A script that does this was written for
one paper on Dec 31 and is kept as text only.

## Expected outcome
After a chapter was planned or built, one command says for each step of the story: reachable or not, the steps of the walk, the fights that
cannot be avoided.

## Proposed change
Only when a campaign direction is chosen and new maps are being planned; until then the text is enough. The model becomes a script with its
list of stops in one table, that also reads a plan of new maps, with two trainers who face each other treated as the second look of Dec 31
found (both are fought).

## Accepted when
- It gives today's numbers for today's game and says "not reachable" for a map with its way closed (a test with a made-up map).
- It names what it cannot see: boulders, turning gates, people whom a script moves, story flags.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-k.md.
- 2026-12-31, orchestrator: Seen again in round ideas-1 (agents/results/ideas-1/report-engineering.md): 26 of the 53 rows of sStorySteps have no entry in NEXT_STEP of the story check, and for no gate does a check walk through after the flag is set. The proposal that would have built the walk was found not ready by QA (one outside claim its pages do not carry) and is in the owner's short list.
