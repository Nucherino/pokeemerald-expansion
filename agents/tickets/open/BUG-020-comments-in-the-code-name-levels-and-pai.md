---
id: BUG-020
team: bugs
owner_team: engineering
title: Comments in the code name levels and pairs the game no longer has
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/work/ideas-1/audit/docs-for-the-design-phase.md and tools-making-a-chapter.md; confirmed by the round's second checker
depends_on: -
paths: app/src/monotype/trials.c, app/src/monotype/data/legendary_spots.h, app/src/monotype/data/bosses.h, app/src/monotype/monotype.c
assignee: coder-4
reviewer: code-reviewer
tests: make -j4; make check -j4 TESTS=Monotype
tokens: 0
---

## What
trials.c:257 calls the Totem Den's levels "that Gym's ace" and 66 "the Champion's ace" (they are its own levels; Wallace's ace is 72);
legendary_spots.h:32 names Juan's ace 53 (it is 59); bosses.h:8 says up to three pairs follow a boss's team (up to four do).

## Expected outcome
Whoever changes the levels for a longer campaign reads true comments beside them.

## Proposed change
The comments only; no number changes. The tables of levels that a longer campaign has to move together are listed in the round's digest.

## Accepted when
- The built ROM is byte for byte the same as before.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: One more comment of the same kind, found by the reviewer of DOC-056: app/src/monotype/monotype.c:324 says '8 under it for the three Leaders raised later (Winona, Tate and Liza, Juan)'; Juan's wild level is 10 under his ace (57 - 8 = 49 against 59).
- 2026-12-31, orchestrator: proposed to approved. comments in the code that are not true any more: a fault that needs no yes; it lands with BUG-021
- 2026-12-31, the orchestrator: paths set to 'app/src/monotype/trials.c, app/src/monotype/data/legendary_spots.h, app/src/monotype/data/bosses.h, app/src/monotype/monotype.c' (it was 'app/src/monotype/trials.c, app/src/monotype/data/legendary_spots.h, app/src/monotype/data/bosses.h').
- 2026-12-31, the orchestrator: assignee set to 'coder-4' (it was '-').
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
