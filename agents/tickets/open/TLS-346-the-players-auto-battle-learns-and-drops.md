---
id: TLS-346
team: tools
owner_team: engineering
title: The players' auto battle learns and drops moves unasked; four small faults in the tools' lists
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator
evidence: play20, the bugs analyst: Water Pulse dropped and Reversal learned over Rock Tomb unasked (ice-average-0-p20 bugs.md:12, 15; battles.py:228-256); poor auto moves against Wally (poison-average-0-p20 bugs.md:5); lead(1) says '2 to 6' (team.py:104; bug p20b:6); the Mart list prints POKE_BALL-style names (fighting p20:10, poison p20:6); the switch list has no HP (dragon p20b:7); the screen list asks about 'the DexNav' without saying it opens with R in the Pokédex (books.py:21)
depends_on: -
paths: agents/mcp/play/battles.py, agents/mcp/play/team.py, agents/mcp/play/services.py, agents/mcp/play/books.py, tests/play/check_play.py, agents/mcp/README.md
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
Faults of the play tools (agents/mcp/play) that a human player does not meet. (1) In an automatic battle a new move is learned over an old one without the player being asked: Water Pulse was dropped, and Reversal learned over Rock Tomb (battles.py:228-256). (2) lead(1) answers '2 to 6' (team.py:104). (3) The Mart's list prints names like POKE_BALL. (4) The list for switching shows no HP. (5) The list of screens asks the player to open 'the DexNav' without saying that it opens with R in the Pokédex (books.py:21), so players reported the DexNav as missing. To look at, not yet established: the automatic battle's choice of moves against Wally (players lost on auto and won by hand); the balance numbers of a play test depend on it, so what is found is written down with the numbers before anything is changed.

## Expected outcome
An AI player's team holds the moves the player chose; the lists say what a person would see on the screen; a play test's reports are about the game, not about the tool.

## Proposed change
A new move in an automatic battle is not learned over an old one unless the player has said which (the tool stops and asks, or keeps the old moves and says so); the four lists repaired. For the automatic battle's choice of moves: a written finding only (what it picks and why, on three of the lost Wally fights from the play test's battles.csv), as a Log entry; changing how it fights is a ticket of its own, because it changes what a play test measures.

## Accepted when
A step in the play tools' checks shows a level-up with four moves in an automatic battle leaving the four moves as they were and telling the player of the new move; lead(1) is accepted or refused with true words; the Mart's list prints the names as the game shows them; the switch list shows each Pokémon's HP; the screen list says how the DexNav opens; each step fails without the change; smoke and the story check for four types still pass; the Log holds the finding on the automatic battle's moves.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/mcp/play/battles.py, agents/mcp/play/team.py, agents/mcp/play/services.py, agents/mcp/play/books.py, tests/play/check_play.py, agents/mcp/README.md' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool repair found by the play test; the owner's blanket yes of Jan 2, 2027 for tool faults (agents/work/ideas-1/ledger.md), and the standing yes of Jan 1 for tool tickets that repair. It changes no rule and nothing of the game.
