# QA of the variety batch and two tool tickets

Commit checked: 137b041ae6c3cdeffec08292ae431332122e429a, against origin/dev 2432a07fd6262f31a640c36f580f1a417f1f1da3.

The session branch moved while I worked. It is now at 227ecd4ebb0a, with tool tickets (TLS-153, 160, 194, 210 and others) and handoff lines on top. I did not check those commits. The results below are for 137b041a only.

## Recommendation

ready. No must-fix. Five should-fix points.

| Ticket | Verdict |
|---|---|
| BAL-039 | ready |
| BAL-040 | ready |
| BAL-041 | ready |
| BAL-043 | ready |
| BAL-044 | ready to land in part, not to close (Mudbray's line waits for the owner) |
| BAL-045 | ready |
| BAL-046 | ready |
| TLS-270 | ready (see should-fix 1) |
| TLS-309 | ready |

"ready" means ready to land. Closing the balance tickets needs more: see "Notes", first point.

## Must-fix

None.

## Should-fix

1. Two documents are untrue after TLS-270. `docs/WORKFLOWS.md` line 1351 and `agents/teams/README.md` line 295 still say "every count is a floor". The script now says a count can be too high or too low. The builder's report had named both lines for the merge.
2. `app/src/monotype/data/gym_advice.h` line 51 (Ground before Roxanne): the mentor still advises buying TM Metal Claw for Sandshrew. Sandshrew now learns Metal Claw at level 12 by level-up. The script would say Thief. It was kept because Oldale's hand-written box (in `app/dev_scripts/monotype_mentor_text.py`) names the table's picks. The batch causes this, and a player sees it. Fix the row and the box together before a release.
3. `docs/DESIGN.md` line 107: "no Ground attack at Lv25 to 27". It is Lv24 to 27. I computed Mudsdale's default four moves with Iron Head added at 24: no Ground attack at 24, 25, 26 or 27.
4. `docs/DESIGN.md` line 252: "The rows that had drifted from the script before that wait for BAL-048". Five of the 17 rows taken had already drifted before the batch (Fairy 8, Fighting 6, Ice 4, Psychic 8, Water 6). Each took the script's whole row, so part of the old drift is in. Ice 4 now has two picks instead of three (Sentret's pick is gone).
5. `agents/tickets/open/BAL-048-the-gym-advice-table-no-longer-matches-i.md` is stale. It says the table was left as committed and names 14 rows. 17 rows were taken. Today 30 rows differ from the script's output, Ground 1 among them.

## Claims, one by one

1. Build and tests: holds.
   - `make -j4` exit 0.
   - `make check -j4` exit 0. PASSED 5849, TOTAL 6287, KNOWN_FAILING 18, ASSUMPTIONS_FAILED 18, TO_DO 393, EXPECT_FAILING 9, no failure. The stored record of the base, `agents/results/checks/c6bbcf073fbaaf647d1579f449f60080741ff9fe/unit-tests.json`, has 5844 of 6282 and the same other counts.
   - `uv run tests/play/smoke.py -j 4` exit 0, 55/55. Two earlier tries ended with exit 1 for a reason of my checkout's place, not of the batch (see "Notes").
2. Species: holds. I preprocessed both trees and compared all 1573 species entries.
   - 65 species and forms are named by the tickets. All have the ticket's types and the named moves at the named levels. Each has at least two damaging moves of the new type by level.
   - Types changed: 65, all named. Level-up learnsets changed: 46, all named. No move was removed.
   - Other fields changed only for Watchog, Gumshoos and Gumshoos's totem (base stats, total now 450). BAL-039 names the first two. The totem was raised the same way.
   - Unchanged as they should be: Alolan Sandshrew and Sandslash, Alolan Marowak and its totem, Hisuian Samurott, White-Striped Basculin, Mudbray, Mudsdale.
3. Wild lists and starters: holds. 20 table rows differ. Each is a slot a ticket names (Klink early, Oshawott rare, 18 stretch rows). No starter changed. No other table of wild picks changed. The other changed files under the data folder are the three generated ones.
4. Generated tables: holds.
   - The exchange and Gym TM scripts write nothing new.
   - The mentor text script writes `app/src/monotype/data/mentor_text.h` exactly as committed.
   - The advice table differs from origin/dev in exactly the 17 rows listed, each as its script writes it now. The script's output changes 18 rows because of the batch; the one not taken is Ground 1.
   - No trainer file, map script or C source of the game changed.
5. Exchange exception: holds. With `KEPT` emptied and the list written again, Alolan Marowak leaves Fire's list. "Monotype: Fire's exchange has Cubone and Alolan Marowak both" fails (1 of 10 in `tests/unit/monotype/exchange.c`, make exit 2). Restored.
6. Second-type test: holds. Its table has 65 rows, the same 65 as point 2, with the same types.
   - Gigantamax Kingler put back to pure Water: fails, EXPECT_EQ(1497, 0).
   - Dondozo's Dragon Tail taken out: fails, EXPECT_EQ(1366, 0).
   - Restored: exit 0, 1 of 1.
7. DESIGN counts: holds. With a copy of the study's counter, `agents/work/ideas-1/variety/count_families.py.txt`: mean 41.11, least 34 (Dragon), most 60 (Water). Base: 39.28 and 30.

| Type | Catch | With gifts, guardians, legendaries |
|---|---|---|
| Normal | 48 | 56 |
| Fighting | 43 | 52 |
| Flying | 45 | 53 |
| Poison | 36 | 44 |
| Ground | 38 | 47 |
| Rock | 38 | 47 |
| Bug | 40 | 46 |
| Ghost | 35 | 45 |
| Steel | 37 | 45 |
| Fire | 36 | 46 |
| Water | 60 | 69 |
| Grass | 49 | 57 |
| Electric | 38 | 46 |
| Psychic | 44 | 54 |
| Ice | 37 | 46 |
| Dragon | 34 | 42 |
| Dark | 43 | 52 |
| Fairy | 39 | 48 |

   - Also true: Steel 37; Fighting and Dark 52, Fairy 48, Ice 46, Steel 45; three early kinds for Dragon, Fairy, Ice and Electric and four for Fire; at most six kinds in a stretch; the Bug routes and Norman's rematch Zangoose; the stretches named in the Dragon, Ice and Electric bullets; 450 or more for the retyped final forms; the 17 rows.
   - Not true or not exact: should-fix 3 and 4. Also line 66, "15 of the stretches' kinds by Badge 4": the mean over types of list slots in the first four stretches is now 15.8 (median 15.5); it was 15.3.
8. Tool tickets: holds.
   - `python3 -m unittest discover -s agents/orchestrator/tests -p "test_team_digest.py"` exit 0, 25 tests OK.
   - Round 4, old script against new: 126 games, not read 0 in both. Maps reports 169 to 160, several teams 278 to 275, no team 781 to 786, quest log 128 to 125. As the ticket log says.
   - `| head -1` ends with 0.
   - `python3 tests/tools_check.py` exit 0, 262 tests, 3 skipped.
   - Two clips filmed with `uv run tests/play/clip.py`, both exit 0. Critical hit (Slash, Farfetch'd with Leek): h264 720x480 and aac 44100 Hz stereo, 15.25 s both, 911 frames, sign of a critical hit at 3.33 s, 0 silences left. Flash Cannon at FAST: 10.53 s both, 629 frames, 0 silences left. Both have real sound (mean about -20 dB).
9. Quick checks: holds.
   - `python3 agents/tickets/ticket.py check` exit 0, "578 tickets, 0 faults".
   - `python3 tests/docs_check.py` exit 0, "233 documents checked, 0 missing paths, 0 stale commands".
   - `python3 tests/evidence_check.py` exit 0, "0 changed or missing", compared with origin/dev 2432a07fd6.
   - `python3 agents/orchestrator/check_config.py` exit 0, every line "0 faults".

## Other checks the push gate asks for

`python3 agents/orchestrator/pre_push.py --list` names 20 checks and 3 guards, because no rule knows `tests/play/clip.py`. Beyond those above I ran:

| Command | Result |
|---|---|
| `python3 -m unittest discover -s agents/orchestrator/tests` | exit 0, 1010 tests OK |
| the four game-table test files | exit 0, 64 tests OK |
| `python3 agents/sim/check_sets.py` | exit 0, no output (that is its pass) |
| `python3 -m unittest discover -s agents/sim/tests` | exit 0, 4 OK |
| `python3 -m unittest discover -s agents/sim/calibration/tests` | exit 0, 42 OK |
| `python3 agents/sim/calibration/check.py` | exit 0, "6 report folders checked, 0 faults" |
| `python3 app/dev_scripts/monotype_rich_palettes.py --check` | exit 0, "guard rails: 0 failures" |
| `uv run tests/play/check_server.py` | exit 0, "all checks passed" |
| `uv run tests/play/check_play.py` | exit 0, every line "ok", 775 s |
| `uv run tests/play/check_harness.py` | exit 0, ok |
| `uv run tests/play/check_double_ko.py` | exit 0, ok, 3 of 3 |

19 of 20 ran. I did not run them through the gate, so they left no records.

The guard for the unit tests needs a second party's word. I read the changed base tests. Each swaps a retyped species for one that keeps the old type. The one loosened assertion is in `tests/unit/battle/move_effect_secondary/order_up.c`: exact 1.3 times became 1.3 times plus or minus 2. It still tells 1.3 from 1.0.

## Notes

- Closing: each of BAL-039, 040, 043, 044, 045 and 046 has an "Accepted when" line that asks for simulator runs on the owner's dated yes. None was run. The story check also was not run.
- BAL-039, for the owner: after a lost fight with Juan, the first TM a Fighting player is given is now Energy Ball, not Close Combat (`app/src/monotype/data/gym_tms.h`).
- BAL-045: the ticket log calls Snubbull a Fairy starter. It is not a starter. It is one of Fairy's early wild kinds.
- BAL-044: Ground before Roxanne is should-fix 2.
- The new wild slots also feed the rival's teams (`app/src/monotype/teams.c`). Nothing measured them.
- Some trainers' Pokemon changed type with the species (Sandshrew, Sandslash, Zangoose, and others). Not measured.
- `showcase/data.js` was not made again. An update of the showcase needs the owner's yes.
- TLS-309: the reviewer's points stand (a bad output path is found only after filming). The routing table does not know the script, so a change to it asks for every check.
- Not from this batch: in a checkout under the temp folder, mGBA stops at a dialog ("loaded from a temporary directory") and the tools only say "harness.lua never answered". I ran the emulator checks with TMPDIR set to a sibling folder. For `check_server.py` and `check_play.py` I also put a small wrapper named uv first in PATH, because their server does not inherit TMPDIR. A tools ticket could set TMPDIR in the server, or say why it failed.

## Not checked

- `uv run tests/play/story_check.py -j 4` (the check machines run it).
- Any simulation or balance effect.
- The clips by ear or on a phone, and whether the owner has the builder's six clips.
- The owner's words quoted in the tickets against their source.
- That each changed base test still fails when the code it tests is broken.
- The builders' own counts and run times in their reports, beyond what is repeated above.

## What I changed

Nothing in the repository and nothing pushed. I made three scratch worktrees (the checkout, and two to run the generator scripts at the candidate and at the base), and removed them at the end.
