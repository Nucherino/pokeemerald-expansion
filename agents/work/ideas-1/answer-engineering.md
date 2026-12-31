# Engineering's answer to campaign directions A, B and C

*Round `ideas-1`, seat engineering.architect, Dec 31, 2026. Read-only: nothing built, played or simulated. "Checked" = looked up in the repository today; "arithmetic" = worked out, not measured.*

## 1. What each needs

|What|A|B|C|
|--|--|--|--|
|Trainer ids (limit 864, 0 free)|63, sum of its table holds; limit 927|91, holds; limit 955. Its 29 Leader tier teams sit on ids that exist|179, holds; limit 1,043. The seven Watch Leaders are not in the 179|
|Flags (278 free, `app/README.md`; the papers say 279)|19, holds|"about 45"; its table sums to 42|64, holds|
|Variables (35 free)|0|3|none named; the Posts need 1|
|New maps|0|0|0|
|Second layouts|3|paper says 2, its table 1|4|
|Doors|Mirage Tower's steady door and Steven's cave: scripts|"six closed rooms": see below|the same Aqua rooms, 1 Cave of Origin door, ways to 31 island maps (paper: 30)|
|Bosses built for 18 types|3 (Tabitha, Matt, Steven), holds|paper measures 3; its table holds 9 trainer fights (3 captains, rival, Matt, Tabitha and Shelly twice) and 5 Totem fights|8, holds, plus 7 Watch Leaders; the mentor is 18 teams, built in code like the rival|
|Simulated fights, first pass (arithmetic)|39 bosses (36 of today's 40 move, 3 new): 632,000, 48 to 81 hours on four cores|17 (9 new, 8 moved): 275,000, 21 to 35 hours; 46 with the tiers|about 32: 518,000, 39 to 66 hours|
|Text boxes, my count|about 740 (paper: 300)|about 1,070 (paper: 845)|2,000 to 3,100 (paper: no sum)|
|Next Step rows (64 today)|9 or 10, holds|25, holds; all in the Badge 7 group|about 32 new, and the 14 of Badge 7 to 8 reordered (paper: none)|
|Story-check steps|3 bosses, 6 chapters|14 fights, 9 chapters, `league_road` rewritten|15 bosses, 12 chapters, `sky_pillar` and `league_road` rewritten|
|Level tables (facts, part 6)|all 20 rows, from Wattson up|all rows above 58; Den and spots get new levels|all rows, from Norman up|

- **Map folders**: 42 of those the papers name were looked up; all exist.
- **Raising the limit** (checked): two constants in `app/include/constants/opponents.h`. The flag array grows one byte for eight trainers (C: 23 of 128 free bytes in save block 1); system flags and Badges renumber by themselves. By hand: the size in `tests/unit/save.c`, the numbers `0x860` and `0x500` in `tests/play/story_check.py` (lines 537, 1612), `0x867` and `0x1320` in `tests/tools_check.py` (lines 1646, 1662). The five stored saves in `agents/mcp/saves/` are then misread and must be made again; the simulator's hash holds `route101-bag.sav`. The players' tools read their offsets from the ROM and follow.
- **A boss for 18 types costs**: an id, a team with pairs and spares in `app/src/data/trainers.party`, rows in `app/src/monotype/data/bosses.h` (pairs, swaps, 18 shifts), a line by type, entries in the story check, `agents/sim/sim.py` (a fixed file: a reviewed exception each time), `check_sets.py` and `level_curve.py`; 16,200 fights, 74 to 125 minutes (arithmetic). Today's admins have no row in `sMonotypeBosses` (15 rows: Gyms, League, storm caves), so B and C build them from nothing.
- **Text rule**: 3 boxes a trainer, 15 a scene (today's mean), 2 a passage by type times 18, plus the floor of `answers/story-lines.md`. The papers leave out the trainers' own lines (189, 273, 537 boxes).
- **The closed Aqua rooms** hold no warp event. Their squares, counted by tile behaviour: room 1 one door and one arrow, room 2 four doors and 25 pads, room 3 three doors and 5 pads. That is up to 39 warp events and their pairs; no file says which pad leads where. "3 doors, the pads' warps" understates it.

## 2. What the engine lacks

**A, re-levelling.** By script, not by hand: `trainers.party` has 2,039 level lines, and by hand the rule is lost with the first edit. `level_curve.py` already sorts trainers into nine stretches by map, so one rule file can feed the model and a writer in `app/dev_scripts/`. Three things the paper does not say:
- The rule must also evolve species. A Geodude raised from 21 to 60 pays and fights as a Geodude; the fit's central number assumes foes worth their level. Not verified: the fit's script is not stored.
- 64 route trainers have four later teams each (256 teams, checked in `gRematchTable`). They top out at 28 to 46 and would stand under their own first fights: they move by the same rule, or the Vs. Seeker tiers go. So A re-levels about 750 teams, not 491.
- Inside a stretch the levels must climb by map, or the first route after Norman stands at Winona's level.

The wild cap is one line (`sNextAces`, `monotype.c` 312) and its test (294); the other written levels are at lines 1764, 3358, 3931 and 3972 of `tests/unit/monotype.c`. Smallest proof: `--relevel RULE` in the model, no game change. Breaks first: every boss's fitted shifts.

**B, Juan last.** The base can do it; the hack's own counting cannot yet. Badge 8 is named in 25 files of the game and means "late game": Waterfall (`field_move.c`), the braille ruins (`braille_puzzles.c`), the Desert Underpass tunnel, every Gym's rematch, the Cave of Origin. B uses the ruins, the Underpass and Leader rematches before Badge 8, so each gate is re-keyed. The wild cap, wild lists, shops, Totem Den and mentor scenes count Badges in three loops (`monotype.c` 319, `trials.c` 68 and 265) and `shop_criteria.c`: with 36 levels inside one count they need a stage beside the Badge. Seals "at 62, 66, 70 by order" is a level set by a variable for 39 trainers: the hook exists for listed bosses only (`battle_setup.c` 2293). Smallest proof: a state "storm over, Badge 8 not held" in which the cap, a shop and Next Step follow the stage and Waterfall still refuses. Breaks first: Next Step, whose rows are grouped by Badge (about 36 rows in one group).

**C, another order and four layouts.** Possible, and the widest change to the base's scripts: the storm's state stands in `VAR_SOOTOPOLIS_CITY_STATE` (54 lines, 12 files), the abnormal weather (46 lines, 14 files) and Kyogre's flag (16 lines, 9 files): 29 files in all. C also needs B's stage key. Layouts: `setmaplayoutindex` exists (14 maps), but a neighbouring map is drawn from its fixed header (`fieldmap.c`, `GetMapHeaderFromConnection`). Sootopolis, the one town that changes today, has no neighbour; Fallarbor, Slateport, Lavaridge and Pacifidlog have. Seen from the next route the town shows its old face and changes at the border, unless the edge strip stays alike or a small base change is made. This holds for A's and B's layouts too. Read, not tested. Smallest proof: Fallarbor in ash, walked in from Route 113, saved and loaded. Breaks first: the order test's 81 hand-set stages and `agents/mcp/play/story.py`.

## 3. Work and order

Coder tickets are my judgement, not a plan.

||A|B|C|
|--|--|--|--|
|First|`--relevel` in the model (small)|limit and saves made again (normal)|limit and saves (normal)|
|Second|limit and saves (normal)|stage key beside Badges (hard)|stage key (hard)|
|Third|one level table and the re-level writer with its test (hard)|a walk of the doors in order, one type (hard)|event order as a state table, chapters 4 and 5 on today's maps (hard)|
|Then a chapter costs|2 to 5 tickets|4 to 6|4 to 6|
|In all|about 28, 5 hard|about 46, 11 hard|about 65, 17 hard|

- A chapter with a boss: trainers and map events (normal), scenes, flags and Next Step (normal), the boss for 18 types (hard), its story-check step (small); closed rooms add one hard.
- Side by side: text for 18 types, map plans with `map_sketch.py`, and chapters in different map folders. Every chapter also writes to `opponents.h`, `trainers.party`, `bosses.h`, `quests.h`, the story check and `tests/unit/monotype.c`, so one early ticket reserves all ids, flags and quest rows; otherwise chapters land one at a time.
- Checks per chapter: unit tests 9 to 14 minutes, smoke 1, story check 97 to 145 today. Counted as about 46 scenes and fights (my count), that grows to about 125 to 185 (A), 155 to 230 (B), 175 to 265 (C); arithmetic, no time per scene is recorded.
- Cut it differently: a letter per chapter (18 types, minutes), a walk in order with one type, and the whole check when `dev` goes to `master`. That changes the push gate, so the owner decides.

## 4. Greatest risk and test plan

- **A**: every boss's balance is void at once, and about 750 teams come from a rule nobody has run.
- **B**: Badge 8 carries two meanings; three rooms nobody has walked.
- **C**: the base's storm machine is rewritten, on top of B's risk; 31 island maps whose scripts never ran here; the Hall of Fame clears five island legends' flags.

A chapter's new step must prove, for 18 types where text differs: the door opens from the state the chapter before leaves, set by a script and not by the test; the boss says its type line and fights; after a loss the player wakes where the paper says, with no money lost and beaten trainers still beaten; the healer heals; Next Step names the next place at each stage; a second layout survives save and load and is seen from its neighbour; for B and C, Waterfall refuses before Juan.

No check sees today: the order of the road, route trainers' levels against the stretch, a layout across a border, width of hand-written text, hours and fight length, Totem and guardian fights in the simulator, a party above the ace.

## 5. Side by side

||A|B|C|
|--|--|--|--|
|Coder tickets|about 28|about 46|about 65|
|Text boxes|740|1,070|2,000 to 3,100|
|Simulator, first pass|48 to 81 h|21 to 35 h|39 to 66 h|
|Base scripts rewritten|few|Badge 8 gates, 25 files|the storm, 29 files, and B's|
|New engine parts|re-level writer, level table|stage key, levels by order, 39 warps|B's, plus event order and border layouts|
|Greatest risk|all balance at once|Badge 8's two meanings|order of events|
|Must exist first|`--relevel`, higher limit|higher limit, stage key, ordered walk|the same, and the owner's place for Juan|
|Story check after|2 to 3 h|2.5 to 4 h|3 to 4.5 h|

## 6. Not verified, not reached

- Nothing was built: the save sizes, the border effect and the remade saves are read from code.
- A's fit (88, 100): its script is not in the folder.
- Ticket counts, story-check times and simulator hours are arithmetic.
- Free flags: 278 or 279, not settled by me; my own name count gave 282 before uses.
- The 69 files of a ninth Badge, the trial maps, music, RAM and sprite slots: not looked at.
- Whether the old island scripts run, and whether a level set by order counts as an open rule: the owner's and a play test's.
- Part 4 of `answers/places-ready.md` and `answers/story-lines.md` were read for their sums only.
