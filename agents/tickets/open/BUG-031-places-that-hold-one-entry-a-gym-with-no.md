---
id: BUG-031
team: bugs
owner_team: engineering
title: Places that hold one entry a Gym with no guard, to be closed before a ninth Badge: the mentor's advice bits, the boss rows, the simulator's count, the loss and revenge variables
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: 2027-01-02: Give that ticket my approval to touch the evidence tables check
size: hard
seen: 1
found_by: qa-release
evidence: QA's third look at 71477640: inside BUG-025's paths mentor.c:273 (a ninth collides), data/bosses.h:22 with monotype.c:635 and 760, sim.c:380 (< 8); outside: caps.c:12-19 and 89-96 (caps off), vars.h:273-280 with loss.c:139, revenge.c:75 (a ninth overwrites BEATEN_BY_OTHER), loss.c:445
depends_on: BUG-025
paths: app/src/monotype/data/bosses.h, app/src/monotype/monotype.c, app/src/monotype/sim.c, tests/evidence_check.py, tests/unit/monotype/rules.c, docs/ARCHITECTURE.md
assignee: senior-coder-11
reviewer: -
tests: -
tokens: 0
---

## What
BUG-025 made every count of Badges read one list, but QA's third look found places that still hold exactly one entry a Gym, or count to eight, with no guard: mentor.c:273 (the advice bits: a ninth collides), data/bosses.h:22 with monotype.c:635 and 760 (the Gym rows), sim.c:380 (< 8) and sim.c's start, which sets the first eight Badge flags by number (restored to that form by BUG-032, because the evidence check watches the file); outside BUG-025's paths: caps.c:12-19 and 89-96 (caps are off), vars.h:273-280 with loss.c:139, revenge.c:75 (a ninth overwrites BEATEN_BY_OTHER), loss.c:445. None is wrong with eight Badges; each goes wrong with a ninth.

## Expected outcome
A ninth Badge can be added without a table, a bit field or a variable silently running over: each place either reads the list or stops the build when it is one entry short. Nothing a player sees changes while there are eight Badges.

## Proposed change
- Each place named above reads gBadgeFlags / NUM_BADGES, or gets a build-time guard like BUG-025's, with a unit test that fails on the old code where behaviour can be tested.
- The simulator's part of the game (app/src/monotype/sim.c) moves to the list too: its start sets and clears the flags through gBadgeFlags, and its count at line 380 follows the list. This file is watched by tests/evidence_check.py. The owner's yes of Jan 2, 2027 covers this: the check's table gets one entry for this file, dated, with the reason and the new bytes' id, so that the check accepts this one intended change and goes on watching the file from then on (an entry that stops watching the file is not wanted). If the table has no form for that, the smallest addition to the check that gives one is part of this ticket, with its own test.
- The change to sim.c is shown to do the same with eight Badges: the simulator's unit tests pass, and one queue job of the simulator (the standing yes for queue jobs on the session's machine) gives the same result before and after for one type.
- Saved games: the variables for losses and revenge are not renumbered; if a ninth entry needs room, the ticket says where it goes and that an old save reads as before.

## Accepted when
- Each named place: the line after the change, and the guard tried one entry short (the build stops), in the report.
- tests/evidence_check.py passes with the new entry and fails when sim.c is changed once more by one byte (tried, undone).
- The whole unit suite has no failure; smoke passes; the story check passes for four types.
- No flag or variable number moves (compared with dev).

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/monotype/mentor.c, app/src/monotype/data/bosses.h, app/src/monotype/monotype.c, app/src/monotype/sim.c, app/src/monotype/caps.c, app/src/monotype/loss.c, app/src/monotype/revenge.c, app/include/constants/vars.h, tests/evidence_check.py, tests/unit/monotype/rules.c, docs/ARCHITECTURE.md' (it was '-').
- 2027-01-02, the orchestrator: size set to 'hard' (it was 'normal').
- 2027-01-02, the orchestrator: depends_on set to 'BUG-025' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Give that ticket my approval to touch the evidence tables check"
- 2027-01-02, orchestrator: proposed to approved. a bug fix that changes no rule of the game; its one part that touches the evidence check's table has the owner's words of Jan 2, 2027
- 2027-01-02, orchestrator: From QA of BUG-025 at the landed commit: BUG-025's line 'a grep for FLAG_BADGE01_GET + finds one line' finds three while sim.c counts by number; when this ticket is built, that grep is run again and must find one line (flags_frlg.h's), and that result goes into this ticket's checks.
- 2027-01-02, orchestrator: Before briefing a builder: refresh the ticket. BUG-026 (87466b42) already fixes the advice-bit collision and the ninth revenge variable's overwrite (its reviewer's finding 5).
- 2027-01-02, bugs.analyst: Brought up to date against the session branch (which holds BUG-025, BUG-026, UI-034, TLS-313), before a builder is briefed. DONE by BUG-026, not to be built again: the mentor's advice bits (revenge.c:60-82, vars.h:108) and the loss and revenge variables (vars.h:111-121; revenge.c:24-30, 52-57; loss.c:139, 447). STILL OPEN as written: the boss rows (data/bosses.h:22 has no guard on the Gym rows; monotype.c:687, 812-822: without a ninth row Sidney is read as Gym 9); sim.c:380 compares with 8; sim.c:327-333 sets Badge flags by number over NUM_BADGES, so a ninth would be FLAG_VISITED_LITTLEROOT_TOWN; tests/evidence_check.py (today's tables suffice: an ALLOWED 'differs' line plus a PINNED id for sim.c; only if that fails, the smallest addition to the check with a test); rules.c's test; ARCHITECTURE.md:37-39 drops the exception. The level caps: the list of eight Badge flags is in app/src/caps.c (10-21, 87-98), a path this ticket does not hold (it names app/src/monotype/caps.c, which does not exist): that part goes to a ticket of its own. BUG-025's grep finds 3 lines today (sim.c:330, 332; flags_frlg.h:1337) and must find one (flags_frlg.h) afterwards. A builder's note: C cannot assert a value inside sMonotypeBosses at build time; the Gym rows need a count of their own. The brief for the builder is this line plus the ticket's text.
- 2027-01-02, the orchestrator: paths set to 'app/src/monotype/data/bosses.h, app/src/monotype/monotype.c, app/src/monotype/sim.c, tests/evidence_check.py, tests/unit/monotype/rules.c, docs/ARCHITECTURE.md' (it was 'app/src/monotype/mentor.c, app/src/monotype/data/bosses.h, app/src/monotype/monotype.c, app/src/monotype/sim.c, app/src/monotype/caps.c, app/src/monotype/loss.c, app/src/monotype/revenge.c, app/include/constants/vars.h, tests/evidence_check.py, tests/unit/monotype/rules.c, docs/ARCHITECTURE.md').
- 2027-01-02, orchestrator: From BAL-055's review (Jan 2): sim.c:173 and 181 treat any Leader below eight Badges as the next Gym; before Brandon is simulated this must follow the road. It is in this ticket's file and in its sense (the simulator reads the list); the builder says whether it fits the ticket's words or needs a ticket of its own.
- 2027-01-02, the orchestrator: assignee set to 'senior-coder-11' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
