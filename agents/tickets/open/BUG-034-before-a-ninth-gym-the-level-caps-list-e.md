---
id: BUG-034
team: bugs
owner_team: engineering
title: Before a ninth Gym: the level caps list eight Badge flags (app/src/caps.c)
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: bugs.analyst
evidence: BUG-031's refresh of Jan 2, 2027: app/src/caps.c:10-21 and 87-98 list eight Badge flags; BUG-031 named the file under app/src/monotype/, where it is not. Caps are off in this game, so nothing is wrong for a player today.
depends_on: BUG-025
paths: app/src/caps.c
assignee: coder-79
reviewer: -
tests: make -j4; make check -j4
tokens: 0
---

## What
app/src/caps.c lists eight Badge flags by name (lines 10-21 and 87-98). Level caps are switched off in this game, so nothing is wrong for a player today; with a ninth Badge the list would be one short if caps were ever switched on.

## Expected outcome
The caps read the game's own list of Badges, or the build stops when the list is one entry short. Nothing a player sees changes.

## Proposed change
A build-time guard beside the two lists (the count of entries against NUM_BADGES), with a comment that says why (rule 4: a small change to the base's code). No behaviour changes.

## Accepted when
The build passes today and stops, with a message that names the list, when NUM_BADGES is raised by one in a scratch build (undone). The unit suite passes.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/caps.c' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BUG-025' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A part of BUG-031 (which holds the owner's yes) under its right path; a guard that changes no rule and nothing a player sees.
- 2027-01-02, the orchestrator: assignee set to 'coder-79' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
