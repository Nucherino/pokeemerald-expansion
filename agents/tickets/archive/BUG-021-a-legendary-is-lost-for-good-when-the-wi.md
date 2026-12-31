---
id: BUG-021
team: bugs
owner_team: engineering
title: A legendary is lost for good when the wild Pokémon leaves the fight by itself
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 3
found_by: The orchestrator, Dec 31, 2026: the one fault of the game that costs a player something, found while reported faults were traced in the code
evidence: agents/work/ideas-1/answers/doubtful-faults.md, part 1 and "Ready for a ticket"; app/data/maps/MarineCave_End/scripts.inc, lines 47 to 54 (the script asks only for won, ran and the player's own Teleport; anything else sets the flag as if the legendary had been beaten); recorded games: Golisopod in Marine Cave fled in 3 of 7 fights (runs bug-average-1-r4f, bug-average-2-r4e, bug-average-2-r4f)
depends_on: -
paths: app/data/maps/MarineCave_End/scripts.inc, app/data/maps/TerraCave_End/scripts.inc, app/data/maps/DesertRuins/scripts.inc, app/data/maps/AncientTomb/scripts.inc, app/data/maps/IslandCave/scripts.inc, app/data/maps/CaveOfOrigin_B1F/scripts.inc, app/data/maps/SkyPillar_Top/scripts.inc, tests/unit/monotype.c, tests/play/story_check.py
assignee: coder-1
reviewer: code-reviewer
tests: make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4 BUG ELECTRIC
tokens: 0
---

## What
After Badge 8 a legendary of the player's type waits at each of six spots. Golisopod (Bug, Marine Cave) leaves the fight by itself when it
falls to half its HP: that is its Ability, Emergency Exit. The spot's script does not know this ending and goes on as if the player had
beaten it: the Pokémon never comes back, and the spot counts as faced. Raging Bolt (Electric in Terra Cave, Dragon in Ancient Tomb) can end
the fight the same way with Dragon Tail; that one was read in the code and not seen in a game.

## Expected outcome
A legendary that leaves by itself is there again on the next visit, as after the player ran.

## Proposed change
In the seven scripts, the outcomes "the wild Pokémon left" (`B_OUTCOME_MON_TELEPORTED`, `B_OUTCOME_MON_FLED`) go to the same label as "the
player ran". The words said there are looked at: they must fit both. No battle rule, no Ability, no number changes.
Not part of it, and the owner's to say: whether a saved game in which this has already happened gets its Pokémon back. If the next
version starts as a new game (the first opening question of the next session), nobody needs it.

## Accepted when
- A step of the story check ends such a fight by the foe's own leaving and finds the spot's flag unset and the Pokémon back after the room is
  entered again; the step fails with today's scripts.
- Won, caught, ran and lost end as they do today.

## Decided
2026-12-31: complete. QA's ready recorded for commit 0215e97852.


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-j.md.
- 2026-12-31, orchestrator: proposed to approved. a fault of the game, which CLAUDE.md lets the orchestrator put right without asking; the next session builds it first
- 2026-12-31, orchestrator: For its builder, from the test of the next session's start (Dec 31): (1) the words can stay: 'The … flew away!' (app/data/event_scripts.s, said today after the player ran) fits a Pokémon that left by itself too, so that file is not in the paths. (2) The story check's own fight() sets the foe to 1 HP, where it faints and Emergency Exit does not fire: for this ticket's step set the foe just above half of its most HP and let one hit land. (3) BUG-020 (comments) lands with it: one set of checks for both.
- 2026-12-31, orchestrator: The question this ticket's text calls the first opening question of the next session, whether today's saved games must still load, is answered: no, the next version starts as a new game (the owner, Dec 31, row O132 of the audit's ledger). So nothing is to be done for games in which the fault has happened.
- 2026-12-31, the orchestrator: assignee set to 'coder-1' (it was '-').
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-1: Built on t/BUG-021 as 3ebd7e9a (coder-1's word): in the seven spot scripts a legendary that teleports or flees goes to the 'ran' label, so it is there again; the story check fights each legendary twice and fails on the old scripts (0 of 2, flag set at all 7 spots), passes after for BUG and ELECTRIC (2 of 2, 807 s). make ok; Monotype tests 157/157; tools_check 252 OK, 3 skipped; check_double_ko ok; check_harness ok; smoke 55/55. Differs from the ticket: in Desert Ruins, Island Cave, Ancient Tomb and Sky Pillar the Pokemon was not removed, the spot only counted as faced. Not run: full make check, the story check for all types; MON_FLED is exercised by no step; no unit test (map scripts cannot run there).
- 2026-12-31, the orchestrator: implementing to testing.
- 2026-12-31, code-reviewer: verdict accept for commit 0215e97852a6fba6cf4b0e097c99be7f7dd2e160: Accept for commit 3ebd7e9a; nothing must or should be fixed. Looked up in constants/battle.h, battle_script_commands.c and battle_util.c: the foe's Teleport, Roar, Whirlwind, Dragon Tail, Circle Throw, Emergency Exit or Wimp Out give outcome 10 and the foe fleeing gives 6, and both now go to the "ran" label; the player's versions (5) and running (4) already went there; a double KO (3) and a loss (2) white out with the flag unset; won (1) and caught (7) still set the flag. "Ran" sets no flag or storm variable, so re-entry shows the Pokemon again and the spot count is right. The level-50 write stays in the battle copy. Ran story_check.py --scenes sl: new ROM DRAGON clean (91 s), BUG and NORMAL 2 of 2 clean (89 s); the pre-change ROM with the new check fails for ELECTRIC with "flag is set" at all 7 spots. Notes, outside this ticket: NavelRock_Top/scripts.inc:66 and BirthIsland_Exterior/scripts.inc:90 check only the player's Teleport; no step exercises MON_FLED; at Terra and Marine Cave the step proves the battle starts again, not that the sprite is seen. Not checked: full story check, make check, smoke, tools_check, a one-script revert.
- 2026-12-31, orchestrator: merged as one commit, 0215e97852 (8 files); checks passed before it: python3 tests/docs_check.py.
- 2026-12-31, the orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit 0215e97852a6fba6cf4b0e097c99be7f7dd2e160: Verdict: `ready` for the batch and for TXT-035, TXT-034, BUG-020, BUG-021. No must-fix. No change outside the tickets and records. Checks, against the claims: - Fresh build: 92c70bdd..., same. - Monotype tests: 157/157. `smoke.py`: 55/55. `tools_check.py`: 252 OK, 3 skipped. - Story `--scenes sl BUG ELECTRIC`: 2/2 clean. With the new compares disabled in a ROM copy: both fail at all 7 spots. - BUG-020: a rebuild with the old comments gives the same sha1. - LANDING-9: 13/13 records passed. Should-fix (evidence, not code): - TXT-035: no stored test or picture of the two article lines. For ICE and ELECTRIC the generated strings read right. - TXT-034: the box pictures are the builder's word; no unit test covers these map lines. Changed lines measure 190 px at most (limit 208). Outside the tickets: `SootopolisCity/scripts.inc:1681` still says "that flying POKéMON". The reviewer noted the Cave of Origin grunt's "One will wake here" can follow the catch (not verified). Not checked: full `make check`, full story check, harness, double-ko, caught/ran/lost in play, `MON_FLED`.
- 2026-12-31, orchestrator: QA's ready recorded for commit 0215e97852.
- 2026-12-31, the orchestrator: review to complete. QA's ready recorded for commit 0215e97852.
