---
id: BUG-034
team: bugs
owner_team: engineering
title: Before a ninth Gym: the level caps list eight Badge flags (app/src/caps.c)
status: review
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
reviewer: bugs.reviewer-37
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
- 2027-01-02, coder-79: Built in a worktree (ef33c6a4 on bug-034-build; the worktree stood on an old commit of dev, d829a5e8 of Dec 31, where app/src/caps.c is the same file as on the session branch). A build-time guard beside each list, not the game's own list, since both lists pair a flag with a cap and hold one more entry for the Champion; caps are off (app/include/config/caps.h:14-15, 28). With NUM_BADGES raised by one the build stops: 'src/caps.c:23:5: error: static assertion failed: "app/src/caps.c: sLevelCapFlagMap needs one entry per Badge and one for the Champion"' and the same at :102 for sEvCapFlagMap; undone. make passed and the ROM's sha1 is the same before and after; Monotype tests 157 of 157 and the docs check clean ON THAT OLD TREE. Outside the path: gBadgeFlags[NUM_BADGES] (app/src/event_data.c:39) would fill a ninth entry with zero silently. On the session branch as 6ad30604; its build there is checked by the reviewer and QA.
- 2027-01-02, the orchestrator: reviewer set to 'bugs.reviewer-37' (it was '-').
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, bugs.reviewer-37: verdict accept for commit ef33c6a400bcf9616458cd806372a6320d8c7c6f: Accept (read on the session branch at 57a4b519 with -E and -fsyntax-only, no make): today's file passes; with 8 made 9 in the preprocessed text both asserts fail and name their list. Both lists hold 9 entries (8 Badges and the Champion); NUM_BADGES and ARRAY_COUNT are visible; no #if surrounds them; the build uses gnu17. Rule 4 holds. Note: STATIC_ASSERT (global.h) is the commoner form but takes no message; the raw keyword is already used in battle_partner.c and battle_info.c. The builder's remark on gBadgeFlags is already guarded (event_data.c:52-53). Not checked: the whole build, the unit suite and the ROM's sha1 on the current tree (QA's).
