# QA of batch 10: land/batch10 at 5d3430c9 (on origin/dev d09b3cd7)

Recommendation: **ready**. All six tickets ready. No must-fix.

## Must-fix
None.

## Should-fix
1. TXT-038: no record that the owner picked one of the ticket's three options or saw the box's words.
   `agents/work/ideas-1/for-the-owner-improvements.md` told the owner "pick one of three; the line"; the ticket's
   `Decided` is empty and its Log has only the list approval. If it was not asked, ask before the push. The box:
   "PROF. BIRCH: Your menu has QUESTS. / Next Step there says where to go."
2. TXT-043: no unit test holds it (the task I was given says one does). 1c27f875 changes three `scripts.inc` files
   only. The ticket does not ask for a test. Nothing stops these words from coming back.
3. "No line calls the type's legendary flying or sky" does not hold game-wide. Already in TXT-045: FortreeCity
   lines 96-97, match_call 2316 and 2330, MtPyre_Summit 635-638, event_scripts.s 1117. In no ticket:
   `MtPyre_Summit_Text_SuperAncientPokemonTaughtUs` (app/data/maps/MtPyre_Summit/scripts.inc:544), "The embodiments
   of the land, sea, and the sky". Add it to TXT-045.

## Notes
- SootopolisCity 1534 and 1590 say "came down from the sky": true on screen (the sprite comes down out of the storm).
- TXT-042's test reads a hand list of 11 lines and does not catch a wrong "an". I found no other trade line with an
  article before a species buffer.
- TXT-039: Birch's second register (Emerald's) has one quoted line, not two. His row has two.
- DOC-062: the League's demands (three spots, four rematches) stand in STORY steps 30-31 and in DESIGN line 261.
  Route 103's "Lv3 to 5" stands on both pages (not one of the twelve topics). The two untrue sentences the builder
  left are DOC-065.
- agents/work/ideas-1 holds paths with the cloud scratch folder's number; dev already has such paths.
- tools_check prints one ResourceWarning (unclosed `.run.lock` in a temp folder); not a fault of a check.

## Per ticket
| Ticket | Word | Why |
|---|---|---|
| DOC-064 | ready | 15 of 18 and four pairs recounted from the tables; ROM sha1 92c70bdd equal (DOC-064's build and the main checkout's build, whose app/ equals origin/dev) |
| DOC-062 | ready | ten removed or moved facts all found; docs_check clean; link anchors resolve |
| TXT-042 | ready | test passes; with the old scripts it fails with 17 lines; picture seen |
| TXT-039 | ready | base_lines.py on the pre-TXT-034 state marks all five changed map lines Emerald's and "green" prints both rival calls; broken copies of the script fail the tests |
| TXT-043 | ready | new words generic for Fire, Ice, Dragon; widest 183 of 208 pixels; sheet seen; owner's yes in the Log |
| TXT-038 | ready | test passes and fails without the line (monotype.c:1910); both yes/no paths reach the box once; story scenes clean; see should-fix 1 |

## Checks run (my own checkout)
| Check | Result |
|---|---|
| `make -j4` | exit 0, 3m08s, ROM d8fa7481c1357759464ee20d7d7eae823d87cc39 |
| `make check -j4` | exit 0, 21m00s: 5835 passed, 0 failed, 18 known failing, 18 assumptions failed, 393 to do, 9 expect failing, 6273 total (same as TXT-038's claim); 159 Monotype PASS lines |
| new test "Prof. Birch names QUESTS in the lab, for every type" | PASS |
| new test "no in-game trade line says \"a\" before a vowel..." | PASS |
| the two new tests with the old scripts (temporary, restored) | both FAIL (test/monotype.c: 153 tests, 151 passed, 2 failed) |
| `python3 tests/docs_check.py` | 215 documents, 0 missing paths, 0 stale commands |
| `python3 tests/tools_check.py` | 256 tests, OK, 4 skipped |
| `uv run tests/play/smoke.py` | 55/55 passed, 0 FAIL, 0 WARN |
| `uv run tests/play/story_check.py --scenes m -j 2 FIRE WATER` | 2/2 types clean, 31 s (34 s wall); box seen on the sheet |
| `python3 tests/evidence_check.py` | 0 changed or missing |
| `check_config.py` / `check_sets.py` | 0 faults / no output (pass) |
| game-tables tests / orchestrator tests | 64 OK / 984 OK |

## Not run or not checked
The whole story check; `ticket.py check`; sim-tests, calibration-tests, calibration check, check_harness and
check_double_ko (all named by `pre_push.py --list`); any player or simulation. DOC-062: I did not search all twelve
topics exhaustively beyond reading both pages. TXT-039: I did not re-verify every statement of the voices page (108
quotes checked by script; the box's buffer and mentor-box rules not checked).

## In the batch and in none of the six tickets
`agents/players/questions.csv` (new), `agents/tickets/` (new proposed tickets and follow-ups, proposals, board, the
ninth landing's closed records), `agents/work/ideas-1/` (research, proposals, pictures), `docs/HANDOFF.md`. Every
change under `app/` belongs to a ticket.
