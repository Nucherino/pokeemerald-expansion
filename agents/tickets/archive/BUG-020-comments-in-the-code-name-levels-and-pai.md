---
id: BUG-020
team: bugs
owner_team: engineering
title: Comments in the code name levels and pairs the game no longer has
status: complete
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
2026-12-31: complete. QA's ready recorded for commit 8c557dad57.


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: One more comment of the same kind, found by the reviewer of DOC-056: app/src/monotype/monotype.c:324 says '8 under it for the three Leaders raised later (Winona, Tate and Liza, Juan)'; Juan's wild level is 10 under his ace (57 - 8 = 49 against 59).
- 2026-12-31, orchestrator: proposed to approved. comments in the code that are not true any more: a fault that needs no yes; it lands with BUG-021
- 2026-12-31, the orchestrator: paths set to 'app/src/monotype/trials.c, app/src/monotype/data/legendary_spots.h, app/src/monotype/data/bosses.h, app/src/monotype/monotype.c' (it was 'app/src/monotype/trials.c, app/src/monotype/data/legendary_spots.h, app/src/monotype/data/bosses.h').
- 2026-12-31, the orchestrator: assignee set to 'coder-4' (it was '-').
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-4: BUG-020: comments corrected (Totem Den levels, Juan's ace and wild level, four pairs); no code change, ROM identical (015f9ed3), Monotype tests 157/157; commit 17d047f8. One more comment of the kind at trials.c:237 was corrected too. Seen and left: monotype.c:310 and data/bosses.h:111.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, code-reviewer: verdict fix for commit 17d047f816b34303b17f12a324bc2cac17d74065: Two comments under the paths are still untrue: monotype.c:310 (sNextAces ends 57, 63; Juan's ace is 59 and Sidney's first is 62) and data/bosses.h:111 (aces about 65 to 70; the base aces are 67, 68, 71, 70, 72 and with the shifts the levels do not climb for 15 of 18 types). Notes: monotype.c:324-325 and legendary_spots.h:32 copy numbers that go stale; words would do. Held: every changed line is a comment, line counts equal, the ROM's sum 015f9ed3, trials.c 237 and 257-258 true, four pairs true, the wild rule's numbers agree with the code and DESIGN. Not checked: no rebuild of a base ROM, no make check.
- 2026-12-31, orchestrator: testing to implementing. the reviewer's two should-fix findings go back to the builder
- 2026-12-31, coder-4: Second commit 981bcd01: the reviewer's four points put right (monotype.c:310 and 324-325, data/bosses.h:111-112, data/legendary_spots.h:32), comments only; the ROM's sum unchanged (015f9ed3), Monotype tests 157/157. The words 'halved after that script wrote them' keep the old comment's claim, which was not verified.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, code-reviewer: verdict accept for commit 8c557dad5732dd15e7a84ed8718542ec674c0986: accept (commit 981bcd01, the ticket's whole change). Both should-fix findings are answered. Only comment lines changed (4/4, 2/2, 1/1); the ROM, rebuilt after the last edit, has SHA-1 015f9ed3b7783a2c8a3d083925d49304634591b3, and the tree is clean. data/bosses.h:111-112: keep it; it gives the reason for the warning, docs/DESIGN.md:236 says the same, and rival_shift.py does write those five League rows; the halving itself could not be checked (the history starts Dec 28 with the comment already there). Note, monotype.c:310: "not the aces" overstates it, since 25, 33, 34, 42 and 50 equal the aces; "not always the aces" would be exact; it does not block. monotype.c:324-327 and legendary_spots.h:32 are true and agree with the code. For the merge: docs/DESIGN.md:236 says "a few types" meet a League member above the next, but by the sum of base aces and shifts it is 15 of 18. Not checked: no rebuild of my own, no make check, no emulator or story check.
- 2026-12-31, orchestrator: merged as one commit, 8c557dad57 (4 files); checks passed before it: python3 tests/docs_check.py.
- 2026-12-31, the orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit 8c557dad5732dd15e7a84ed8718542ec674c0986: Verdict: `ready` for the batch and for TXT-035, TXT-034, BUG-020, BUG-021. No must-fix. No change outside the tickets and records. Checks, against the claims: - Fresh build: 92c70bdd..., same. - Monotype tests: 157/157. `smoke.py`: 55/55. `tools_check.py`: 252 OK, 3 skipped. - Story `--scenes sl BUG ELECTRIC`: 2/2 clean. With the new compares disabled in a ROM copy: both fail at all 7 spots. - BUG-020: a rebuild with the old comments gives the same sha1. - LANDING-9: 13/13 records passed. Should-fix (evidence, not code): - TXT-035: no stored test or picture of the two article lines. For ICE and ELECTRIC the generated strings read right. - TXT-034: the box pictures are the builder's word; no unit test covers these map lines. Changed lines measure 190 px at most (limit 208). Outside the tickets: `SootopolisCity/scripts.inc:1681` still says "that flying POKéMON". The reviewer noted the Cave of Origin grunt's "One will wake here" can follow the catch (not verified). Not checked: full `make check`, full story check, harness, double-ko, caught/ran/lost in play, `MON_FLED`.
- 2026-12-31, orchestrator: QA's ready recorded for commit 8c557dad57.
- 2026-12-31, the orchestrator: review to complete. QA's ready recorded for commit 8c557dad57.
