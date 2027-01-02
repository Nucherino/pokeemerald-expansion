---
id: TLS-345
team: tools
owner_team: engineering
title: The players' travel tool loops at story-shut roads, takes WALLY for his house and finds no way to NORMAN
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator
evidence: play20 (twenty games, Jan 2), the bugs analyst's reading of all 208 reports and 123 stops: 19 loops at Slateport's museum grunts (8 games), 15 at Route 110's grunts and the Cycling Road (9 games), go('WALLY') to his Petalburg house in 5 games, go('NORMAN') 'no way' at Petalburg Gym with 4 Badges in 4 games (6 stops)
depends_on: -
paths: agents/mcp/play/maps.py, agents/mcp/play/travel.py, tests/play/check_play.py, agents/mcp/README.md
assignee: coder-80
reviewer: -
tests: -
tokens: 0
---

## What
Faults of the play tools (agents/mcp/play), which a human player does not meet, and which cost the AI players time and made three of them ask for hints. (1) go loops at roads the story keeps shut: the list SHUT (maps.py:132) lacks Slateport's museum grunts (FLAG_HIDE_SLATEPORT_CITY_TEAM_AQUA, the row y=27, cleared by the DOCK scene) and Route 110's grunts (FLAG_HIDE_ROUTE_110_TEAM_AQUA, x 7-10, y=83), and the planner does not know that the Cycling Road needs a bike. (2) go('WALLY') goes to his house in Petalburg: the dict of Wally's places (travel.py:231) lacks the plain name, so the map's name matches. (3) go('NORMAN') answers 'no way' at Petalburg Gym (4,111) with four Badges; the cause is not established (the door loop, travel.py about 787): it needs a replay. Also to look at: 71 'no way' to Lavaridge in all 20 games, which fit the real story gates (the grunts before the cable car, Jagged Pass until Maxie): the reply must say which gate and what opens it.

## Expected outcome
A player's go to a place behind a story gate is told at once what shuts the road and what opens it, instead of walking in a loop; WALLY and NORMAN are found where the story has them.

## Proposed change
Two entries in SHUT and a bike gate for the Cycling Road; 'wally' in Wally's places by the story's state; the NORMAN case replayed from a game of the play test (agents/saved_runs/bug-average-0-p20 or another of the four, at four Badges) and repaired at its cause; the Lavaridge reply checked to name the gate. Each with a step in the play tools' own checks that fails without it. No change to the game.

## Accepted when
From a saved game before the DOCK scene, go to a place beyond Slateport's museum grunts answers with the gate and what opens it, and no loop; the same at Route 110's grunts and at the Cycling Road without a bike; go('WALLY') before the Mauville fight goes to Mauville's Gym door; go('NORMAN') with four Badges reaches the Gym; the replies for Lavaridge name the gate; tests/play/check_play.py (or the check the tool's tests use) has a step for each that fails without the change; smoke and the story check for four types still pass.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/mcp/play/maps.py, agents/mcp/play/travel.py, tests/play/check_play.py, agents/mcp/README.md' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool repair found by the play test; the owner's blanket yes of Jan 2, 2027 for tool faults (agents/work/ideas-1/ledger.md), and the standing yes of Jan 1 for tool tickets that repair. It changes no rule and nothing of the game.
- 2027-01-02, the orchestrator: assignee set to 'coder-80' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
