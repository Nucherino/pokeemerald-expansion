---
id: TLS-246
team: tools
owner_team: engineering
title: One part of the play tools' check fails now and then: the catch after the learned move
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 31: two follow-ups from the reviews of TLS-232 (the play tools after a lost fight)
evidence: the second look at TLS-232 (Dec 31, its Log): one of two whole runs of `uv run tests/play/check_play.py` failed in `check_bag`, at the `catch` after the learned move: "AssertionError: catch {}: wanted ': caught. Balls: 0 thrown, left 3 POKE_BALL.'", got "No battle is on and no wild FIRE Pokémon is in view"; the part alone then passed 12 of 12 runs with TLS-232's change and 12 of 12 without it; the first review of TLS-232 found a part of the same file that failed 3 of 20 runs because one move does not always end a fight
depends_on: -
paths: tests/play/check_play.py
assignee: coder
reviewer: code-reviewer
tests: uv run tests/play/check_play.py
tokens: 0
---

## What
The play tools' check is one of the push gate's checks (`play-tools`). A part of it that fails by chance turns
a push red for no fault of the change, and "run it again" hides real faults. The cause is not known: it
showed once in a whole run and not in 24 runs of the part alone, so it may depend on what the parts before
it leave behind (the random numbers, a wild Pokémon in view) or on the machine's load.

## Expected outcome
The cause is found and named in the ticket's Log. The part passes whatever the parts before it did, and
still fails when `catch` is broken. If the cause is the tool `catch` itself and not the test, that is said
and becomes a ticket for the tool.

## Proposed change
Whoever builds it first runs the whole check until it fails again (40 whole runs at most, on a quiet machine)
and keeps the failing run's log; then makes the part's start certain (its own save, or a wait for the wild
Pokémon it needs) in `tests/play/check_play.py` only. A check script changes: a second party's word at the
landing (the guard `check-scripts`).

## Accepted when
- The Log names the cause, with the failing run's lines.
- 40 of 40 whole runs pass; the part fails when `catch` is made to fail.

## Decided
2026-12-31: complete. QA's word ready at 54bc5231; the check script is the same file at this merge


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-az.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: It showed again on Dec 31, 08:26 UTC, in the push gate's run at the last landing's candidate 5fb599fb (play-tools, exit code 1, the same line and the same message; the record is kept with that commit's records). The cause, found by the orchestrator with an instrumented copy of the part outside the repository: the catch's experience takes the Cyndaquil to Lv20 or only to Lv19, by the level it had in the saved game that the check's first part makes. Saved at Lv5 (149 experience): the Rare Candy makes it Lv6 with 179, the catch of a foe made Lv100 with Beldum's yield brings it to Lv20, Quilava learns Flame Wheel at 20, so the evolution stops at its own question with the battle still on, and `catch` says caught. Saved at Lv6 (190): the candy makes it Lv7 with 236, the catch brings it to Lv19 only; Cyndaquil's own Flame Wheel (Lv19) is asked and answered, the evolution asks nothing, `answer` returns with the player standing on the map, and `catch` rightly says that no battle is on. On the failed run's save the part failed 11 of 11 times, on a save of 04:40 UTC it passed 2 of 2. With one line that writes a species of a slightly higher yield (Bulbasaur, 64 in place of 60) into the foe before the Master Ball, both saves reached Lv20 and passed, 2 of 2 each. The tool is right; the test left its start to chance.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. a red check of the push gate is put right before anything else (CLAUDE.md, rule 1; the owner's O14)
- 2026-12-31, orchestrator: implementing to approved. back for one correction of its own text: the tool writes a section only before the building starts; the builder works on
- 2026-12-31, orchestrator: assignee set to 'coder' (it was 'coder').
- 2026-12-31, orchestrator: approved to implementing. a red check of the push gate is put right before anything else (CLAUDE.md, rule 1; the owner's O14)
- 2026-12-31, orchestrator: What counts as accepted, changed by the orchestrator while the ticket was being built (the tool writes a ticket's sections only before it is approved, so it stands here). The section above asks for 40 whole runs of 40, to catch a cause that was not known. It is known now, and it is the level in the saved game, not chance inside the part: 40 whole runs would only count how often the check's first part saves at one level or the other. In their place: the changed part passes 10 of 10 on a saved game of each kind (the Cyndaquil at Lv5, and at Lv6); the part as it was fails on the Lv6 save each time; the changed part fails when `catch` is made to fail, and says what is wrong when a later change of the game moves the experience or the move's level; two whole runs pass, beside the push gate's own. QA says whether this proof is at least as strong.
- 2026-12-31, coder: `check_bag` now writes Bulbasaur (yield 64, was Beldum's 60) into the foe before the Master Ball, so Quilava reaches Lv20 and its evolution asks about Flame Wheel; a new assert before the last `catch` names the Pokémon, its level and what to look at; 8 lines added, one file, not committed. It fails before the change on b-0825.sav (QUILAVA:19) and passes 3 of 3 on each of the two saves after it. It still fails with `fate` in wild.py made to answer "on"; that edit is taken back and `git diff --stat` names only check_play.py. I kept the orchestrator's approach: it is one write, and any yield from 61 to 71 works for all four levels. Left as it is: the comment "The Rare Candy made it Lv6" is true only for a Lv5 save (it is Lv7 from a Lv6 save); the three moves hold up to a Lv8 save.
- 2026-12-31, coder: The levels by the game's own formula, from the same report: Wild foe: yield*100/5, times table[210]/table[110+L], plus 1; added to the medium slow minimum of L (the level after the candy). No other multiplier applies (Cyndaquil evolves at 14). Lv20 is 5460..6457 experience. Bulbasaur 64: from Lv6 5824, Lv7 5761, Lv8 5723, Lv9 5715: Lv20 from all four. Beldum 60: from Lv6 5471 (Lv20), Lv7 5416, Lv8 5385, Lv9 5384 (Lv19). Yields 61..71 give Lv20 from each of 6..9.
- 2026-12-31, orchestrator: The two lines above are the builder's own words. The orchestrator corrected one older comment of the part (the Rare Candy leads to Lv6 or Lv7, not always to Lv6), read the change and committed it as 54bc5231. A reviewer and a QA agent, both new to it, read and run it now; one whole run of the check by the orchestrator goes beside them.
- 2026-12-31, orchestrator: implementing to testing. built and committed as 54bc5231; its reviewer and QA are at work
- 2026-12-31, code-reviewer: verdict accept for commit 54bc5231abf2c48eb8293477b28c16bd1e940ab2: Review of TLS-246 at 54bc5231: accept; the test was wrong (the saved level decided whether the evolution asks), not the tool; fails before on Lv6, passes on Lv5 and Lv6, fails with catch broken two ways of my own; no must-fix.
- 2026-12-31, code-reviewer: The reviewer on the cause: Yes, the test was wrong. The part needs Quilava at exactly Lv20, because Flame Wheel is at 20 in Quilava's learnset and the evolution asks only for the level reached. With Beldum's yield (60), a catch after the Rare Candy gives 5471 experience from Lv6 (Lv20) but 5416 from Lv7 (Lv19; Lv20 needs 5460). On a Lv6 save the evolution therefore asked nothing, `answer` finished the battle, and `catch` correctly said that no battle was on. I confirmed it: the old part passes on a-0440.sav and fails on b-0825.sav with that reply. The orchestrator's account holds. With yield 64 the totals are 5824, 5761, 5723 and 5715 from Lv6 to Lv9, all Lv20, computed from Cmd_getexp, ApplyExperienceMultipliers, the game's scaling table and the medium slow table. No other multiplier applies here. Yields 61 to 71 would also work, so the builder's report is right. A separate cosmetic fault of the tool is noted below; it did not cause the red check.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. the reviewer accepts it at this commit
- 2026-12-31, qa-release: verdict ready for commit 54bc5231abf2c48eb8293477b28c16bd1e940ab2: QA of TLS-246 at 54bc5231: ready; part 10/10 on Lv5 and Lv6 saves, 1/1 on Lv7, Lv8; old part fails 2/2 on Lv6; broken catch and the new message fail it; whole run exit 0 on the 2nd try (1st: uv TLS fetch in my fresh checkout, before the part); docs and ticket checks clean.
- 2026-12-31, qa-release: QA on the proof that replaced the 40 whole runs: For this fault it is at least as strong as 40 of 40 whole runs, and more direct, since it plays both failing and passing levels on purpose instead of whichever one the first part happens to save; it would miss another rarer chance failure elsewhere in the check, and a saved level not played (I played Lv5 to Lv8, not Lv9 or higher).
- 2026-12-31, orchestrator: The lines above by the reviewer's and QA's seats are their own words. Beside them: one whole run of the check by the orchestrator passed at 54bc5231 (08:48:59 to 08:59:37 UTC) and one by QA (ended 09:09:39); QA's first try ended in the set-up of its fresh checkout, before the bag part (a download that got no certificate), and is filed as a ticket of its own. QA and the reviewer both note that the commit's message is loose in one place: `catch` is called while the evolution runs, answers its question itself and then says caught. The part does not test `catch`'s look into the party or the PC, before the change or after it.
- 2026-12-31, orchestrator: review to complete. QA's word ready at 54bc5231; the check script is the same file at this merge
