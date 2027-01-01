# QA of batch 11: t/TLS-304 at 753649e2 (on origin/dev d09b3cd7)

## Recommendation

- **The landing as it stands: not-ready.** One check that this change needs fails: four of the orchestrator's tests.
- **The six tickets: each ready.** The failure comes from a commit that belongs to none of them.

## Must-fix

1. **Four orchestrator tests fail, so the push gate's `orchestrator-tests` check would refuse the landing.**
   - Where: `agents/orchestrator/tests/test_seat_probe.py` (line 151 and line 165) and
     `agents/orchestrator/tests/test_check_config.py` (line 420, reached by two sub-cases of
     `test_a_role_file_with_another_setting`).
   - What: commit df7e2340 ("Seats: the balance and engineering leads run on ...") changed the seat settings; the
     tests still hold the old ones (25 seats with 6 to be given model and effort at the start; today there are 8;
     and a line that was expected once in the settings file now stands twice).
   - How I know: `python3 -m unittest discover -s agents/orchestrator/tests` gave exit 1, 984 tests, 4 failures. In
     a shared clone, the two test classes gave 14 tests OK at df7e2340's parent and 14 tests with 4 failures at
     df7e2340. The earlier batch (5d3430c9) had 984 OK, and df7e2340 came after it.
   - `check_config.py` itself passes (0 faults), so the tests' expectations are what is behind. No later branch in the
     repository has a fix for them.

## Should-fix

1. **ANI-037, step 3 is not met as written.** The line asks for the frame count the sheet prints. The sheet prints
   the whole turn: 331, 363, 371, 443, 411 frames (5.5 to 7.4 s), over every figure. In substance it holds: the
   ticket's starting figures were taken by a shorter count, and by that count every clip is at or under its figure
   (table below). Record the measure in the ticket, and tell the owner that a whole turn with these moves still
   takes 5.5 to 7.4 s.
2. **ANI-037, step 1's list stands only in the message of commit 75c4ea42.** The ticket's Log has one sentence of it.
   "Who looked and who listened" belongs in the ticket: an agent looked at stills; nobody listened.
3. **TLS-304's ticket still says `implementing`** and holds no reviewer and no verdict. The tool needs the review
   recorded before QA's word can close it.
4. **Milcery (Fairy) still cannot evolve.** No Sweet stands on any map or in any script. BAL-037's new test passes
   because the seven Sweets are on its exception list, marked there as open. This is BAL-047, for the owner.
5. **Tools:** every emulator script fails in a checkout under `/tmp` with `harness.lua never answered`. mGBA shows a
   dialog ("The ROM appears to be loaded from a temporary directory") that no one can press; I saw it in a picture
   of the hidden display. `TMPDIR` set to another folder ends it. `tests/play/check_play.py` also hands its server
   only `DISPLAY`, so neither `MGBA_QT` nor `TMPDIR` reaches it. Worth a tools ticket.

## Notes

- df7e2340 (seat settings) is in the landing and in no ticket of the batch.
- The push gate also asks a second party's word for `check-scripts` (`tests/play/story_check.py`,
  `tests/tools_check.py`) and `unit-tests` (`tests/unit/monotype.c`). I read those diffs: checks are added, none is
  weakened (the TM counter's item list is longer, the mentor scene reads 20 presses instead of 18). I recorded no
  approval.
- The "Move Animations don't leak" tests do not run in `make check` (`T_SHOULD_RUN_MOVE_ANIM` is FALSE). I ran them
  by switching them on for a moment, limited to the six moves.
- BAL-037's ticket asked for one look in the game before leaving Prism Scale and Oval Stone off the clerk's list.
  The builder judged from the files only; I did not check it in the game either.
- UI-033: `app/include/monotype_party_grid.h` is outside the ticket's paths (three declarations). Link and Battle
  Tower battles of two half teams use the changed screen, and none was run. BUG-024 (partner's gender) is filed.
- DESIGN's "New Gyms may give new Badges" matches the owner's words as `agents/work/ideas-1/ledger.md` records them.

## Per ticket

| Ticket | Word | Why | Still waits for the owner |
|---|---|---|---|
| TXT-038 | ready | The box is the owner's words letter for letter; seen on the story sheets; the lab and mentor scenes are clean for 18 types; the test passes | The optional play round |
| BAL-037 | ready | The clerk's three items are held to 2 Badges; the two tests fail without the change and pass with it; check_sets is silent; the three lines turn wild at 2 Badges, so no team below that can draw them | Milcery (BAL-047) |
| ANI-036 | ready | 3 of the 4 sign tests fail without the call; the frame test fails (445 against 440) when the chime keeps its own pace, and passes as built | Seeing and hearing the clips: a plain one, one with a super effective hit, one at FAST |
| ANI-037 | ready | All 18 first mentor scenes name both options; the story check and the unit test fail with the old text; the five clips are shorter by my own films; leak tests 10 of 10. Step 3's wording: should-fix 1 | Listening at FAST (step 1's ear column) |
| UI-033 | ready | Six cards on both tag screens; the layout test fails without the change; `screens.py choose` reports 12 problems on the old layout and none on the new; pictures seen in two types | Nothing in the ticket |
| TLS-304 | ready | On the real ROM the cursor reached its card in 24 of 24 walks with the new code, and the old code failed 10 of 24; tools_check's case fails on the old code (24 of 38); check_play passes | Nothing |

## Checks run (my own checkout)

| Command | Exit | Counting line |
|---|---|---|
| `make -j4` | 0 | 3m05s, ROM sha1 b7b9354ab44eb519a60263e419f54dabb6e0e531 |
| `make check -j4` | 0 | 5844 passed, no failed line, 18 known failing, 18 assumptions failed, 393 to do, 9 expect failing, 6282 total (earlier batch: 5835 of 6273; the nine more are the new tests) |
| `python3 tests/docs_check.py` | 0 | 224 documents, 0 missing paths, 0 stale commands |
| `python3 tests/tools_check.py` | 0 | 257 tests, OK, 3 skipped (twice) |
| `python3 tests/evidence_check.py` | 0 | 0 changed or missing |
| `python3 agents/sim/check_sets.py` | 0 | no output |
| `python3 agents/tickets/ticket.py check` | 0 | 571 tickets, 0 faults (4 notes on later commits) |
| `python3 agents/orchestrator/check_config.py` | 0 | 0 faults |
| `python3 -m unittest discover -s agents/orchestrator/tests` | **1** | 984 tests, **4 failures** |
| game-tables tests | 0 | 64, OK |
| `python3 -m unittest discover -s agents/sim/tests` | 0 | 4, OK |
| `python3 -m unittest discover -s agents/sim/calibration/tests` | 0 | 42, OK |
| `python3 agents/sim/calibration/check.py` | 0 | 6 report folders, 0 faults |
| `uv run tests/play/smoke.py -j 4` | 1, 1, then 0 | The two first runs met the `/tmp` dialog (should-fix 5); with `TMPDIR` set: 55/55 |
| `uv run tests/play/story_check.py -j 4 --scenes m` | 0 | 18/18 types clean |
| `uv run tests/play/screens.py OUT choose`, dark and electric saves | 0, 0 | no problem line |
| `uv run tests/play/check_play.py` with only `MGBA_QT` | 1 | `No emulator at .../agents/mcp/mgba/usr/bin/mgba-qt`, as the builder said |
| `uv run tests/play/check_play.py` with a launcher of mine in `agents/mcp/mgba` (ignored by git, removed after) | 0 | 35 `ok` lines, no fault line |

Beyond the list, each with an emulator and one at a time: `anim_sheet.py` (after, before and FAST), a walk of the tag
battle's cursor on the ROM with the new and the old `party_cursor`, and `screens.py choose` on a ROM without UI-033.

Temporary edits in my own checkout, each restored (tree clean, ROM back to b7b9354a): old clips and mentor text; old
party screen; each change taken out for its tests (`make check TESTS="Monotype"`: 165 tests, 6 failed;
`TESTS="Party grid"`: 5 tests, 1 failed); the chime's tempo line removed; the leak tests switched on
(`TESTS="Move Animations don't leak"`: 10 of 10).

## ANI-037's frame counts at NORMAL, before to after, as I measured them

| Move | Move's script | Script start to turn end | Sheet's title | Figure met by |
|---|---|---|---|---|
| Shadow Sneak | 196 to 164 (2.75 s) | 244 to 212 | 363 to 331 | script (2.8 s) |
| Shock Wave | 252 to 208 (3.48 s) | 296 to 252 | 407 to 363 | script (3.5 s) |
| Icy Wind | 278 to 218 (3.65 s) | 328 to 268 (4.49 s) | 431 to 371 | from script start (4.5 s) |
| Draining Kiss | 324 to 268 (4.49 s) | 376 to 320 | 499 to 443 | script (4.5 s) |
| Flash Cannon | 329 to 247 (4.14 s) | 374 to 292 (4.89 s) | 493 to 411 | from script start (5.0 s) |

I looked at the compare sheets, Pika Papow's with Shock Wave's: each effect is still there and ends sooner. They are
small pictures and do not judge motion.

## Differences from the claims

- tools_check: 3 skipped, not 4. The three are the cases root cannot run; the fourth they saw is most likely the one
  that needs a built ROM.
- Pika Papow: 379 to 367 frames with the sheet's default user. With `--user PIKACHU` the after-count is 359, the
  builder's figure.
- TLS-304: "check_play passed with a link" holds in substance; in a `/tmp` checkout a plain link is not enough.
- The orchestrator's tests were in no claim, and they fail.
- Everything else I measured matched.

## Not run or not checked

- The whole story check (check machines, at the landing).
- `check_server.py`, `check_harness.py`, `check_double_ko.py` (needed by the push gate's list, not in my task; the
  TLS-304 builder reports them passed).
- The release build, any simulation, any player.
- The 144-cell comparison of boss teams for BAL-037 (I judged from the code and the wild lists).
- A link or Battle Tower multi battle.
- The chime and FAST by ear. The burst's look: I filmed no critical hit.
- Step 1 of ANI-037 by eye: I filmed the five cut clips at FAST for their counts only.
- The builder's 56-move comparison and the reviewer's compiled-C walk for TLS-304 (I walked the ROM instead).
- The reviewer's note that `showcase/data.js` is out of date after BAL-037.
- UI-033's pictures in two more type colours (the builder reports four).
