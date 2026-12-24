# Findings

Emptied on Dec 18 2026 (history: `git show f386a0277b:docs/FINDINGS.md`). Only what a new test run, sim or
agent playthrough found goes below: measured numbers and checked claims, each with its date and where it came from.

## Dec 18, evening: 18 Haiku runs on the final build (one per type, "average" player, starters 0/1/2 by type)

Started 18:27 (13 runs), all 18 from 19:26, 15 at once. Reports: `agents/results/agent_reports.md`.

- **Load, measured:** 6 runs 39% CPU, 13 runs 65 to 78%, 18 runs 89 to 93% (over the limit), 15 runs about 72%.
- **Usage, measured:** the 5-hour window read 4% at 18:30 and 8% at 19:25 with 13 runs (from the sessions' own
  rate-limit events; this session's use is in it). The week read 40% at 18:30.
- **After 55 minutes:** 13 runs at 4 to 6 Badges, 6.3 to 9.7 hours of play, 1.0M to 2.1M weighted tokens each.
- **Tools, fixed: a TM just received was used as another TM or an HM.** The bag sorts the TM pocket when it is
  shown; the tools read the row before that. Agents filed it as "the mentor said Rock Slide, TM037 taught
  Strength" (Electric, Fire, Fighting, Flying and others). Checked on a copy of the Steel run with TM92 last in
  memory: it now teaches TM92's move, and a cursor on another item is refused. Not a game bug.
- **Tools, fixed: three runs ended as "stuck" on Route 119** (Electric, Fighting, Normal, at 5 Badges) while
  still beating trainers: the launcher's limit was 45 minutes of play without a new trainer, level or place,
  and one long `go` call can pass that. Now two hours; the three were put back in play.
- **Stopped at 20:30** on the user's word, to fix what was filed: 124 bugs, 277 issues, 0 ideas. Badges then:
  five runs at 8 (Fire, Grass, Steel, Ghost, Psychic), Fighting 7, nine at 5 or 6, Dragon and Fairy at 0 (started
  late). The reports are kept in `agents/results/agent_reports-dec18-2030.md`. What they came to:
- **Game, fixed: the Cave of Origin stayed shut after Badge 8.** The old man stands in its door once the storm
  is over, and the League asks for the legendary inside. All five runs with 8 Badges stopped there. He steps
  aside at Badge 8 and says the cave stirs again. Walked on a copy of the Steel run: in, and the first grunt
  fought.
- **Game, fixed: the Weather Institute's storm hint was still behind the credits** (Emerald's rule), so the two
  storm caves could not be found before the League. Now from Badge 8. Played on the same copy: the scientist
  named Route 129, the dive there led into Marine Cave and to its first grunt.
- **Game, fixed: the quest log kept sending the player to Slateport's Harbor** until Team Aqua's hideout was
  done (it read Capt. Stern's flag, set after the hideout). It now reads the Harbor scene's own flag.
- **Game, changed: the mentor's Gym TM has two spares.** He hands over the first of three that someone in the
  party can learn. Real cases: Fairy's Fidough and Ralts could not learn Water Pulse (Ralts now gets a spare),
  Fire's Cyndaquil no Rock Tomb (and none of the spares: left as is). Most "can't learn it" reports were the
  tool fault above (Flying's Corvisquire does learn U-turn).
- **Tools, fixed: seven runs stuck at 6 Badges in Team Aqua's hideout.** Its two entrance grunts leave after the
  Harbor scene, which starts three steps left of the Harbor's door; the hint said to talk to Capt. Stern, who
  stands at the door. Water passed the hideout and beat Matt once the hint was right.
- **Tools, fixed:** `go` to a wild Pokémon took the nearest one even behind a wall (a dozen "going round in a
  loop" reports from Granite Cave and Jagged Pass; 4 battles in 4 after the fix); go(to="Mart") in Oldale walked
  to the clerk in the street, so no Ball could be bought there; a catch with a full party left the "add to your
  party?" question open and one run sent a team member to the PC; the bag listed TMs by number only, read as
  Emerald's TMs ("TM26 is not Earthquake"); the mentor was listed as "var 4" (two runs "found no mentor"); the
  League hint named the Weather Institute's wrong floor and gave no way to a storm cave (it now gives the tile,
  read from the game); a team with no attack PP left fought on instead of healing (Ground's Sandile).
- **Not bugs (checked):** Ghost on Dark and Steel on Electric are resisted, Psychic does nothing to Dark, Water
  is resisted by Grass (today's chart); the trial's guardian joins after a win and goes to the PC when the party
  is full (Steel's Aggron); the mentor was in every Center the reports named (Dark and Water got those TMs);
  Wattson is not in his Gym until New Mauville is done, as in Emerald, so his rematch waits for that.
- **Balance, not changed (needs the user):** see "Agents' balance complaints" below.

## Agents' balance complaints, Dec 18 (unmeasured: agents play on auto, often with one to three Pokémon)

- Roxanne and Brawly were lost three to five times by Bug, Dark, Electric, Fighting, Fire, Flying, Ghost, Ground,
  Normal; Wattson by Bug (five), Fighting, Grass, Ice, Steel; Norman by Ghost (four), Ice; Flannery by Water (five),
  Flying, Steel; the rival on Route 110 by Electric, Fire, Ghost, Grass, Ground, Poison, Psychic, Rock; Wally at
  Mauville by Electric, Ice (five), Psychic, Steel.
- The same reason in nearly all of them: after a loss there is nowhere to train. Wild Pokémon near Rustboro and
  Dewford are Lv3 to 9, on Route 110 Lv12, on Route 112 Lv14 to 16, while the team is 5 to 20 levels above.
- **Measured from the 18 runs' battles.csv (first fight with each boss and every retry):** Roxanne 46 lost of 62
  (at a loss: 2.1 Pokémon, the best 0.2 under her ace), Brawly 64 of 80 (3.2, 1.2 under), the rival on Route 110
  34 of 50 (3.8, 4.0 over), Wally 20 of 36, Wattson 19 of 35 (4.5, 1.4 over), Flannery 15 of 31, Norman 13 of 29
  (6.0, 2.8 over), Winona 2 of 17, Tate and Liza 0 of 6, Juan 1 of 6. The wall is the first four Badges, with
  thin teams whose backups trail the starter (Fire met Roxanne with Quilava 16 and Vulpix 10 and 11, and won at
  Quilava 20). The sim gives the player a full, even team at the ace's level. Built on the user's word (21:10): wild levels follow
  the team (at most 4 under its strongest, capped 2 under the next ace, and not past the level before the wild
  one's own evolution). Played on a copy of the Fairy run (Fidough 17, one Badge): Route 104's wild Pokémon came
  at Lv13 instead of Lv3 to 8, and five battles took Fidough to 18. Still to do: a sim with the teams the agents
  had.
- The four Gym rematches for the League (Lv50 to 52, six Pokémon) were lost by Fire (four Leaders) and Psychic.

## Dec 18, night: runs on the wild-level build (started 21:13; checked every two hours)

The user's plan for the night: every two hours read the reports, fix real bugs (the look too) and tool faults,
move the runs to the fixed build and start them again; with no notable bug in a window, let them play on to the
end of the game. Balance complaints are recorded here and left for the user.

- **New Mauville's switch doors (tools, fixed 22:00).** Not a bug in the game: the blue and green buttons undo
  each other, as in Emerald, and the way to the generator is blue (30,38), green (18,36), blue (16,22), green
  (17,10); an item ball lies on two of those buttons and has to be picked up first. The tools stepped on
  whichever button was near, once each, and walked over others on the way, so `go` ended in "No way" or a loop
  (Psychic and Steel reported it). Now `go` reads from each button's script which doors it shuts and opens,
  searches the order, walks round the buttons it does not mean to press and picks up an item lying on one.
  Played on a copy of the Steel run: from the door to the generator's button ("The generator appears to have
  stopped") and back out to Route 110. The same search serves Trick House puzzle 2 (not played).

### First half hour (21:13 to 21:44): 99 reports, almost all from the road to the League

Twelve of the sixteen runs stood at seven or eight Badges, so the road to the League was played by agents for the
first time. The two launchers with those runs were stopped at 21:44; the early-game group played on.

Bugs in the game (fixed, 22:00):
- **The Cave of Origin's legendary could not be reached** (Dark, Fighting, Fire, Ghost, Grass, Normal, Psychic,
  Steel). It stood inside the pit at (9, 7), a floor below the walkway. It now rests at the pit's edge, where
  Wallace stood. Walked on a copy of the Fire run: from Ever Grande's Center to the cave, `interact`, "a wild
  Entei", beaten, 1 of 3. The story check had warped in beside it; it now walks from the door.

Faults in the tools (fixed):
- **Storm caves.** `go(to="storm")` walks and Surfs to the storm's cave mouth or dark patch, across maps (the way
  over Route 125's sea leaves the route and comes back: "You left Route125" ended five trips); from there
  `go(to="TerraCave_End")` and `go(to="MarineCave_End")` walk in and dive, because the storm's route is now read
  from the game's memory, not the map file. Played on copies: Fire, land (Route 118: both grunts, Maxie beaten,
  Heatran met); Fighting, sea (Route 125 (53,19): both grunts, the end room).
- **The hint named a storm as if it were the only one.** It now says that an ended storm is not lost (the
  scientist names a new one each time), and that Surf and Dive need no teaching: six runs tried to teach HM08
  and took "can't be learned" for a closed road. `use_item` on an HM answers the same.
- **"Pass the three trials"** was said to runs that had passed all three (Electric, Rock, Dark, Normal, Water):
  they searched for a fourth. The hint now says the trials are done and gives the tile where the summit's scene
  starts.
- **From Sootopolis's Center, "No way" to the Cave of Origin**: the plan read the old man from the map file, in
  front of the door. He stands aside at Badge 8 and the plan now knows.
- `look` listed all eight Terra Cave mouths as doors (Steel walked up to two closed ones): only the storm's now.
- A rematch already won today was taken for a missing prompt (Grass had 5 of 4): the hint says when the four are
  won, and that a lost rematch can be tried again at once.
- `catch` stopped at "Use next Pokémon?" when its text had gone by in an earlier call (Ghost).

Not bugs (checked): the Terra and Marine Cave's legendary "behind a wall" (it wakes when the player walks the
bottom row, as Groudon and Kyogre do in Emerald; the hint now gives the tile); the Sky Pillar's summit (its scene
starts on the only way up); Gym rematches (once a day after a win, as built).

Tool faults not fixed: in the Space Center's tag battle with Steven the switch tool picked from the wrong list
(Flying; it got through by hand).

Left for the user (complaints, not bugs):
- A storm ends after 999 steps, as in Emerald. Four runs left a cave to heal after the grunts and found it gone;
  the scientist then names another route. A player without Fly's patience may find that harsh.
- Dragon at Badge 2 and 3: the rival on Route 110 (Vanillite, Froslass) won four times, then Wattson's Chinchou
  with Icy Wind. Fairy lost twice to the rival's Venonat (Venoshock).
- Mono-type teams against the Lv50 to 55 road: Fire lost rematches to Roxanne, Norman and Juan; Grass and Psychic
  lost to Archie and Maxie; Fighting to Tate and Liza's rematch.

### 22:30 to 00:20: eight runs beat the Champion; 226 reports, no new bug in the game

Dark, Fire, Flying, Ice, Normal, Poison and Steel finished the game on the fixed build, Rock and Ground stood in
the League, eight runs were recorded as stuck. Every stuck run was stopped by the tools, not the game:

- **No way out of the storm caves** (Bug, Dark, Electric, Fairy, Fighting, Fire, Grass, Psychic, Water): their
  exit is a door whose target the game keeps in memory, and the plan did not read it. It does now. Tried on
  copies: Water healed from Marine Cave's end room, Psychic from Terra Cave's.
- **"Round in a loop" on Victory Road** (twelve runs; many took the rocks at B1F (20,25) for a wall) was two
  faults. A trip that starts on the ladder it has to take stood still (fixed: it steps off and on). And past
  the cave the rival stands before the League's door and fights there: the plan from afar walked up, found the
  door shut and turned back. `go` now walks up and starts that fight. Tried on a copy of the Ghost run.
- **"No way to DRAKE"** in the League (ten runs): the doors open one at a time, and the lobby's guards stand in
  the door until spoken to. `go(to="WALLACE")` now walks room after room; "WALLACE" means the Champion (six runs
  were led to the Cave of Origin's Wallace). Tried on the Ghost copy: the rival, the guards, Sidney, Phoebe.
- **A storm ended on the way** (Flying five times, Bug, Dark, Fire, Ground): the trip to a storm beat every
  trainer and picked up every item on the way, and a storm lasts 999 steps. It now only walks, and says so if
  the storm is gone.
- The Harbor hint left out the first half: with the crowd before the Harbor's door, Capt. Stern outside has to
  be spoken to (Dragon, Fairy, Bug). The hideout hint now names its boss (`go(to="MATT")`).
- The rematch hint lists the Leaders not yet won (Bug took the three it had won for a daily lock).

Checked and not bugs: the weather scientist's "no abnormal weather" (both cave legendaries done); the League
lobby's guard (Emerald's script; the reported jump to Lilycove is not in it and could not be repeated).
Not looked into: `use_item` failed on medicine inside the League (Normal, Steel, Fire); one crash screen on
Victory Road B2F, an assert in the expansion's overworld-encounter code when a wild Kingler was touched while
surfing ("the selected object is invalid": the release build has no asserts).

Left for the user (complaints): Glacia stopped Ground five times, Poison six, and Fire, Flying; Wallace stopped
Dark, Fire, Ice (five losses); Phoebe stopped Normal (no move hits Ghost); no healing between the League's rooms
and bags without Revives; Maxie and Archie against Psychic and Grass.

### 00:35 to 01:45: all 18 runs reached the Hall of Fame; 80 reports, no bug in the game

Every type has now beaten the Champion on the Dec 18 night build (Dragon and Fairy played it from Badge 0 and 1,
the others from Badge 5 to 8). The runs are stopped: the night's rule was to go on until a window brings no bug
in the game, and this one brought none. `make check` on the final source: 5,717 passed.

Checked and not bugs:
- "No legendary in Marine Cave after Archie" (Dragon, Fairy, Psychic, Grass): it was fought. `go` plays a
  legendary like any wild battle and reports "1 wild battles on the way", so the agent never saw it; the spot
  counted afterwards. A tool fault: a legendary should be handed to the agent, who may want to catch it.
- "Wattson is not in his Gym" (Dragon, Electric, Water): he stands in the city until New Mauville's generator
  is off, as in Emerald. The rematch hint now says so. Four of the other seven Leaders are enough.
- "No abnormal weather" from the scientist (Water): both cave legendaries were done; the third was the Cave of
  Origin's.

Tool faults still open (no run is stopped by them any more, they cost calls):
- In the League, after a loss, `go(to="WALLACE")` from Hall 5 answered "No way" for eight runs before it went
  on; after a win it sometimes walked back through the room just won and fought that trainer again.
- `use_item` on medicine failed inside the League (Normal, Steel, Fire, Fairy, Electric).
- Three runs that reached the Hall of Fame stayed "playing" in status.json (set to done by hand).
- The Champion's win is not written to battles.csv (the credits follow at once): the table below has his losses only.

Measured, for the user (boss fights lost / fought on the way to the Hall of Fame, 18 runs, each on auto, mostly
with no healing items between the rooms):

| | Sidney | Phoebe | Glacia | Drake | Wallace (losses) | Rival at the door | Wally |
|---|---|---|---|---|---|---|---|
| all 18 | 2/215 | 18/214 | 54/195 | 69/142 | 54 | 5/23 | 7/26 |

By type, the most losses: Glacia 7 Dragon, 6 Poison and Psychic, 5 Bug, Fairy, Fire, Flying, Ground; Drake 6
Electric, Fighting, Grass, Psychic; Wallace 5 Fire, Ghost, Ground, Ice; Phoebe 5 Psychic, 4 Fighting. Every
fight after Sidney was mostly met with a party already worn down: a loss sends the player back to the first room.

Complaints repeated this round: no healing between the League's rooms (ten runs); each loss restarts all five;
Glacia's entry Spikes and Full Restores; storms that end before the cave is reached (Psychic, Grass).

## Dec 19: the sim's new rules and the win-rate floors

Rules (user): the player's party is as large as the boss's up to the fourth Gym and six after; at each Gym everyone who
can learn the mentor's TM knows it; against the Elite Four and Champion two or three of the team are trial guardians or
legendaries. Floors: 65% for every boss at level (rival and Wally 60%), a boss at most four levels down, softer
Pokémon or moves instead (rival and Wally may go lower).

Win rates over all 18 types, 60 battles a cell, one level under to one over the ace:

| | Roxanne | Brawly | Wattson | Flannery | Norman | Winona | Tate & Liza | Juan | Sidney | Phoebe | Glacia | Drake | Wallace |
|-|-|-|-|-|-|-|-|-|-|-|-|-|-|
| old rules | 77 | 68 | 71 | 66 | 67 | 60 | 54 | 59 | 81 | 70 | 54 | 43 | 27 |
| new rules, untuned | 88 | 71 | 75 | 69 | 88 | 71 | 67 | 73 | 90 | 86 | 74 | 61 | 53 |
| after tuning (full run, 33,480 battles) | 88 | 77 | 77 | 79 | 91 | 77 | 76 | 74 | 90 | 85 | 75 | 74 | 73 |

- Rival after tuning: Route 103 98, Rustboro 79, Route 110 78, Route 119 87, Lilycove 83, Ever Grande 70. Wally: Mauville 86,
  Victory Road 69. Story villains 87 to 97.
- 23 cells of the full run read under their floor at 60 battles. Read again at 180: 14 were noise, 9 moved a level or two
  and then read at or over the floor. Brawly against Poison read 64 and got one more level (to -2): not read since.
- Maxie and Archie in the weather caves read 42 and 24 before tailoring. After (own level rows, hardest coverage moves
  trimmed, a soft third Pokémon and a softer-move ace for the types still short): every type read 65 or more at both.
- Not measured: no full run of all 29 bosses on the final build. Four story-villain cells read 55 to 62 and were left
  (Grass at Maxie's hideout and at Archie, Fire at Archie, Steel at Maxie on Mt. Chimney: no per-type lever there).
  Wally in Mauville reads 96 to 100 for Ice, Psychic and Bug (a level cliff: one level up reads 20 to 50).

## Dec 19, 22:04: 15 fresh Haiku runs on the tuned build (commit 2bcf3fe5a0)

### Check at 00:07 (two hours in): 6 runs at the Hall of Fame, 2 bugs in the game, both fixed in 44828db212

Hall of Fame: Fighting, Water, Bug, Fire, Flying, Poison, Steel. Usage: 9% of the 5-hour window, 54% of the week.

Bugs in the game (both from upstream's engine, both still in upstream):
- **The overworld stops taking input on a rainy route** (Dark on Route 120, Grass on Route 121). Read from the frozen
  game: a trainer who walked into view held sprite 0, the player's. Sprite templates built on the stack left the new
  `freeable` field unset, and with all 64 slots in use (rain, wild Pokémon in view, trainers) `CreateSprite` freed a
  "freeable" sprite, here the player's. Fix: those templates are zeroed. Not reproduced after the fix (it needs a full
  sprite table); both runs went back to their last save and play on.
- **Fatal error screen "battleScriptsStack is full"** (Ice, a wild Sealeo on Route 119). Rest failing because the other
  side's Uproar is on used a script that ends in `goto MoveEnd`, which ran the effect again until the stack was full.
  Reproduced in a test, fixed, test added (tests/unit/battle/move_effect/rest.c).

Not bugs, but five runs stood still on them (Ghost and Ground for six sessions):
- The steps after the sixth Badge come in order (Mt. Pyre's summit, Magma hideout, Harbor, Aqua hideout). Runs tried
  later steps first and reported the Jagged Pass grunt, the Harbor scene and the Aqua hideout's grunts as broken. The
  hint now names one step as the next and says nothing later opens before it; Mt. Pyre's couple stands 26 tiles above
  the summit's door, which one run never walked up to.
- After a loss in the League `go(to="WALLACE")` said "no way" from the halls (six runs): the four's trainer flags stay
  set after a loss while the story flags that open the doors are cleared. The tools now read the story flags. Tried on
  a copy: a loss to Drake, then one call from the lobby to Sidney's battle.

Tool faults still open (each run got past them by hand):
- The Marine Cave's underwater pocket: `go` and `heal` loop between Underwater_Route125 and Underwater_MarineCave
  (Electric, Rock).
- "Poké Balls vanished" (Flying, Steel, around the third Badge): not verified; `catch` on the way may have thrown them.

Complaints, for the user (not measured; agents play on auto):
- No healing between the League's rooms, and a loss sends you back to Sidney (Bug, Fighting, Fire, Flying).
- Glacia's Mega Glalie and Wallace's Wailord with a Full Restore (Flying, Bug); Juan's Whiscash against Electric.
- The first stretch with one or two Pokémon: the rival on Route 103 for Dark and Grass, Roxanne and the rival on
  Route 110 for Electric (five losses), Brawly for Dark, Fire and Fighting, the Route 102 trainer's Poochyena for Psychic.
- A storm ends while the team is healed on the way to its cave (Fire, Flying).
- A catch with a full party goes to the PC without a clear word (Fighting, Flying, Ghost).
- Steven's TM is named Steel Wing in his line but is Smart Strike, which Klink, Magnemite and Pawniard can't learn
  (Steel): to check.
- Fixed after the check: Steven's line named STEEL WING for the TM he gives, which is Smart Strike (text only; whether
  Klink, Magnemite and Pawniard should learn it is a balance question). `train` found no battle on Route 117 from the
  Verdanturf side: `go` arrives in a one-tile dead end at the map's edge, and `train` looked for grass only from there;
  it now walks to the map's nearest grass. `train` on Routes 104 and 116 and `heal` from Sootopolis Gym worked when tried.

### Check at 02:33: all 15 runs at the Hall of Fame; no new bug in the game after the fixes

The five reopened runs (Dark, Grass, Ice, Ghost, Ground) finished on the fixed build without another freeze or crash.
Tokens: 2.4M to 5.1M a run. Usage after the round: 57% of the week.

Still open in the tools:
- "No way to WALLACE/DRAKE/GLACIA" from a League hall or the lobby went on after the story-flag fix (Ice, Rock, Ghost,
  Electric, Dark, Ground). Six tries on copies (healthy and half-fainted teams, after a loss, after `heal`, by member
  name and by WALLACE) all walked on, so the failing state is not known. `go` now keeps a snapshot
  (`states/noway.ss`, `states/loop.ss`) and a line in the run's `stops.log` at every "No way" and every loop.
- `go` to the League's lobby from Ever Grande looped once in VictoryRoad_B2F (19,12) and worked on the next try.
- Poké Balls gone (Flying, Steel): in both runs the Balls were in the bag at Mauville's Center after Badge 3 and gone
  at the next wild Pokémon, after one `go` to Fallarbor through six trainer battles (Irene, Travis, Larry, Carol,
  Trent, Brice) with no throw reported. Nothing in the game's scripts removes items there; wild and trainer battles
  on a copy kept the Balls. Not explained: to try from a save at Mauville with three Badges.

Complaints added since 00:07, for the user:
- A catch with a full party goes to the PC even when the question is cancelled (Ghost).
- Potions and Elixirs don't help fainted Pokémon between League rooms, and Escape Rope is refused there (Grass, Dark,
  Electric): the League gauntlet without a heal was the most repeated complaint of the round.

## Dec 20, 02:41: second round of 15 Haiku runs (fresh games, build 8a1020179d)

The PC crashed at about 03:45 (faulty RAM); the runs were restarted at 06:09 from their snapshots. Tracked files and
the ROM were intact.

### Check at 06:10: no new bug in the game; five tool loops fixed

- **Ghost (Gastly) and Psychic (Abra) can't get past Route 102** (stuck at 0 Badges): Allen's Zigzagoon and Taillow
  are immune to Gastly's only attack, and Calvin's Poochyena to Abra's. Known since Dec 17 (DESIGN.md, "Open"); it
  needs the user's choice. Both runs are left stuck.
- Tools fixed (each replayed on a copy from the run's own snapshot, `states/loop.ss` or `noway.ss`):
  - Magma Hideout: boulders off screen were not cleared, so the plan walked through them (six runs).
  - Jagged Pass: the planner climbed the Acro Bike slopes on foot (five runs).
  - Lilycove: the store elevator's MAP_DYNAMIC warp sent the plan to Littleroot through the Move Deleter's house
    (five runs).
  - Mossdeep Gym: a switch the player stood on was never pressed again, and each switch was tried once although it
    turns statues, not tiles (22 "No way"s).
  - A Leader behind a Gym's switches or maze (Wattson, Tate and Liza) could not be planned to from outside.
- Not reproduced: the battle switch that "only toggles SHIFT" (Steel, Grass; switching worked twice on a copy);
  `use_item` leaving "Use on which POKéMON?" open (Steel; four items worked on a copy).
- Not bugs: Seviper is Poison/Dark in this build (Dark flagged it as its type); the Mt. Chimney cable car attendant
  stands in the corridor and starts the ride.

### Check at 08:00: ten of fifteen at the Hall of Fame; no new game bug

- Fixed (user's choice, 06:39): Gastly gets Smog, Abra, Hatenna and Solosis get Pound at level 1. Fresh Ghost and
  Psychic runs got past Route 102 within twenty minutes (1 and 3 Badges at 06:56).
- Tools fixed:
  - Sootopolis: the expert at the Cave of Origin's door was planned around as if he never moved, so from any other map
    `go(WALLACE)` said "No way" (Bug stuck six sessions; Steel and Ghost lost hours). From the Bug run's own save,
    `go(WALLACE)` now walks into the Cave of Origin B1F.
  - League halls: each `go` in the League now reads the rooms again (five runs said "No way" after a loss). The same
    spot from Normal's snapshot walked on in a fresh process, so the old reading is the likely cause; not proven.
  - Hall of Fame: a run whose credits ended at the title read 0 Badges and was never marked done (Grass).
- The crash at 03:45 left null bytes in nine run files; the Dragon and Fire launches died on them at 06:09 and stood
  still for two hours. Cleaned and restarted at 08:09.
- Not bugs: Archie and Maxie in front of Juan's Gym (the story's, until the Sky Pillar); the credits ending at the title.
- Not checked: Grass says catching Sceptile with a full party dropped Gloom from the party.

### Check at 09:41: fourteen of fifteen at the Hall of Fame

- Dragon, Electric, Fire, Ghost and Psychic finished. Bug was stuck again: the 08:00 Sootopolis fix never applied
  (the Badge-8 rule put the expert back on the cave's door, and `go(WALLACE)` found Sootopolis's hidden Wallace).
  Fixed and checked from Bug's save in the Center; Bug restarted at 09:44.
- Not checked: Dragon's Walking Wake in the Marine Cave "fled" after four Ultra Balls; Electric could not walk into
  the door above Route 118 (9,7); Grass's full-party catch.
- Not bugs: Psychic's party at 0 HP after Elixirs (they restore PP, not HP).

### Check at 10:45: all fifteen at the Hall of Fame

- Bug finished after the Sootopolis fix (Hall of Fame at 17:56 of play).
- The three open reports are not game bugs:
  - Walking Wake did not flee: Dragon lost to it (a white-out), came back and caught it.
  - Grass's Gloom went to the Box: catching with a full party offers the Gen 7 swap (`B_CATCH_SWAP_INTO_PARTY`).
  - Route 118's door at (9,6) is Terra Cave's, open only while the weather points there; Electric got in later.
- Game bugs this round: one, Ghost's and Psychic's starters on Route 102 (fixed at 06:39; fresh runs of both
  finished). Every other stop was a tool fault, fixed above.

## Dec 22: one Fairy run to Badge 3, played by hand through the `gba` tools (cloud session, run `fairy-cloud`)

Starter Flabébé, 4:03 of play, 58 trainer battles logged, no freeze or crash. One player and one type, so the
fights below are single tries, not win rates.

- **Bosses:** May on Route 103 lost at level 5, won at 8. Roxanne lost (13/12/9), won (14/14/12). May in Rustboro
  won. Brawly lost (three Pokémon, 17/16/14), won (five, best 20). May on Route 110, Wally and Wattson won first try.
- **Game, fixed Dec 23: evolution items the TM clerk sells couldn't be used.** A Whipped Dream (4000) on Swirlix answered
  "there's a time and place for everything!". `I_USE_EVO_HELD_ITEMS_FROM_BAG` is FALSE, so every item built on
  `EVO_HELD_ITEM_FIELD_FUNC` is refused from the bag (read in the source: also Metal Coat, King's Rock, Up-Grade,
  Electirizer, Magmarizer, Reaper Cloth, Protector, Sachet, Dragon Scale, Dubious Disc, Razor Claw and Fang).
  Only the Whipped Dream was tried. Moon and Shiny Stones worked. The setting is now TRUE: on this run's own save
  the same Whipped Dream made Swirlix a Slurpuff, and a test in `tests/unit/monotype.c` covers every item sold.
- **Game, fixed Dec 23: three wrong lines.** Roxanne says a TM can be used only once (they are reusable); May calls the
  Dowsing Machine an ITEMFINDER; the mentor says Wattson's Gym is all Electric, but three of its five trainers
  have no Electric type (now: Wattson's team is). Route 104's TM advice and four other ITEMFINDER lines had the
  same mistakes and were fixed with them.
- **Tests, fixed Dec 23:** the Totem Den test failed under `make check -j3` (29 for 24): a team left by the test
  before it raised the wild level. It clears the party first now.
- **Game, open: the mentor's scenes run strictly in order.** Skipping the one in Oldale silently holds back every
  later one, gifts included, until the player goes back.
- **Balance, one player's view:** two stones at 3000 each made Florges (21) and Clefable (20) before Wattson.
  Brawly's Croagunk was the hard part of that Gym for Fairy, and the mentor's Facade is only neutral there.
- **Tools, fixed Dec 23:** auto-battle repeated a move the game refuses (Disable, Torment, a Choice item; after one
  refusal every `battle` call came back without a turn played); the move question on the evolution screen; `go` to
  Mr. Briney looping while he runs around; `go` to Mauville's Gym with Wally at the door; `buy` and the TM clerk
  (item="TM" lists their goods); party numbers after a switch. **Open:** medicine inside the League sometimes fails.

## Dec 23: the pilot, one Haiku and one Sonnet (medium) player, Dragon with Bagon, to Badge 2

| | Haiku | Sonnet |
|---|---|---|
| play time / battles / losses | 3:11 / 187 / 6 | 2:11 / 88 / 2 |
| tool calls, time at the machine | 367, 19 min | 336, 22 min |
| list price | $0.07 | $1.02 |
| hints asked, false bug reports | 3, 3 | 0, 0 |

- A whole game was about 4,500 calls on Dec 17-20. At the pilot's price a call: Haiku about $0.90 a game ($46 for 54),
  Sonnet about $14 ($740 for 54), and 4 to 5 hours each. Two games left 38% of the 4 cores idle: about three fit.
- **Game bug, open (visual, from the album; neither player reported it, though Sonnet was shown the page):** the
  Pokedex's "Weak to:" line runs into the HT/WT box when a Pokemon has many weaknesses (Applin: six).
  `PrintMonWeaknesses` in `app/src/pokedex_plus_hgss.c`: on the info page even the narrowest font doesn't fit.
- **Not game bugs:** Petalburg's boy (Haiku, twice), the Goomy that became a Marill (tool, fixed). Granite Cave's wild
  Pokemon "out of reach" (Sonnet): they stand on the upper ledge, reached by the ladders; `go` and `train` looped there
  (tool, fixed the same day).
- Both players: 3 of 5 for each stretch. Liked: building the team, Brawly's fight. Disliked: training after a loss.
- All 35 sheets looked at. Rusturf Tunnel is pale from the original game's fog. The phone call box and the shop list
  still have the old green frame, not the player's colour.

## Dec 23: the first four full games (Haiku, high effort; Normal, Fire, Water, Grass, first starter), Badges 1 to 6

Six Badges in 1 h 50 min at the machine, 9:30 to 11:40 of play and about $0.34 each. Every try with party and levels is in
`agents/results/gym_attempts.md`. The table there counts the two pilot runs too; this one is the four games alone:

| Leader | won first try | tries to win | their level above the ace at the win | wild battles before the win |
|---|---|---|---|---|
| Roxanne | 2 of 4 | 1.50 | +3.0 | 46 |
| Brawly | 0 of 4 | 2.50 | +4.2 | 40 |
| Wattson | 4 of 4 | 1.00 | +2.8 | 7 |
| Flannery | 4 of 4 | 1.00 | +3.0 | 10 |
| Norman | 2 of 4 | 1.50 | +3.2 | 2 |
| Winona | 4 of 4 | 1.00 | +7.2 | 20 |

- **Training is an early-game matter:** Roxanne and Brawly take 40 to 50 wild battles each, the next three almost none.
  By Winona everyone is 6 to 9 levels over her ace, partly because they were lost for hours (below).
- **Tool fault, fixed the same day: `state` showed only the Badge's line of the quest log,** never the story lines that
  stand in for it ("The sea to MOSSDEEP is blocked. Climb MT. PYRE..."). So the players were lost far more than a person
  would be: all four at Oldale, on the way to Lavaridge and at Lilycove. Sessions that began before 08:41 UTC have the
  old tool. Don't read their hints there as faults of the game. (The pilot's notes on Oldale have the same cause.)
- **Where the log itself is silent (game, open):** Petalburg's west exit until you see Dad in his Gym (4 of 4 lost);
  the boat to Dewford until Mr. Stone's errand (4 of 4); Fortree's Gym door behind an unseen Kecleon until Steven on Route 120
  gives the Devon Scope (3 of 4); the Cycling Road gate north of Slateport (3 of 4).
- **Tool fault, fixed: "15 Balls thrown" with none gone** (3 runs): the wild Pokemon was up in the air or underground
  (Bounce, Dig), where the game refuses a Ball. `catch` waits a turn now, counts real throws, and names who fainted.
- **Not game bugs:** the Oldale and Petalburg road blocks, the Lilycove and Route 124 grunts and the Aqua Hideout's two
  door grunts (all story gates).
- **Pictures:** the maps, menus, evolutions, bosses, Pokedex pages 2 and 3 and one sheet of battle backs looked at; the
  text, front and shop sheets not yet. The Pokedex "Weak to:" line also runs into the HT/WT box for Dolliv, Swadloon,
  Chesnaught, Omanyte and Carvanha, and over the sprite of most tall Pokemon. Swadloon's "Leaf-Wrapped POKeMON" is cut off.
- **Players' wishes:** the mentor's TM should fit the player's own Pokemon (Chikorita can't learn Erika's Thief; no Fire
  Pokemon in a party of five can learn Bulk Up).

## Dec 23, 10:30 UTC: Badge 7 to the League's door

- **Game fault, open, the worst so far: the quest log skips two steps after Badge 7.** It says "DIVE on ROUTE 128 to reach
  the SEAFLOOR CAVERN", but an Aqua grunt bars that door until you beat Maxie beside Steven on the upper floor of Mossdeep's
  Space Center and then visit Steven's house. All four games went to the cavern first; three stood at the grunt for hours
  and were stopped as stuck. Fire got through with a friend's hint. The way itself works (played on a copy of the Water
  game: battle, HM Dive, the grunt is gone). Fix: two lines in `BufferMonotypeQuestEntry` (`app/src/monotype_mentor.c`), before
  the cavern's: while `FLAG_DEFEATED_MAGMA_SPACE_CENTER` is off, and while `FLAG_RECEIVED_HM_DIVE` is off.
- Until the ROM has them, `state` shows both lines (`MISSING_STEPS_7` in `play_tools.py`); the three games go on since 10:29
  UTC. Hours they lost before that are the game's fault, not training: leave them out of any count of grinding.
- Steven must be spoken to twice (he talks, then asks if you are ready): players walked off after the first.
- **Game fault, open (visual):** "Choose POKeMON and confirm." runs under the CONFIRM button on the screen where you pick
  three for that battle; the Ball beside the button covers the last party box.
- **Not game bugs:** "four rival Brendans" in the underwater cave are the submarine (a tool's name for its parts); the
  grunt who "never battles" (above).
- `gym_attempts` counted League rematches as more tries at a Gym; they have rows of their own now.

## Dec 23, 11:30 UTC: fixed in the game, and the first game played to the end

- **Fire (first starter) is Champion** after 17 h 48 min of play: party Lv. 65 to 74 against Wallace's 54 to 62. It lost
  once each to Brawly (twice), Roxanne, Norman, Juan's rematch, Phoebe and Glacia. Normal, Water and Grass have 8 Badges.
- **Fixed (new build):** the quest log names Dad's Gym, Mr. Stone, Steven's letter, the Devon Scope, the Space Center and
  Steven's house; Capt. Stern's line says that Team Aqua blocks Route 110. The Cycling Road needed no line of its own:
  Stern's was there and the old tool hid it. What was missing there was the letter.
- **Fixed:** the Pokedex's weaknesses take two lines when they need to, under the picture, which stands 8 pixels higher.
  The screen where you pick three Pokemon has CONFIRM and CANCEL side by side, clear of the text and of the sixth row.
- Seen on the pictures: every new line in the game's box, the pick screen, eight Pokedex pages.
- Fixed (tool): from the Marine Cave `go` and `heal` looped (they surfaced on the cave door); auto-battle broke off once the foe had
  its second Pokemon out and yours had no useful move (Electric against Maxie). Open (tool): a long
  `go` walks on with a lead at 1 HP (Fire, Normal). Open (visual, small): Swadloon's "Leaf-Wrapped POKeMON" is cut off.

## Dec 23, 13:45 UTC: four Champions, and what the League costs

- **Fire, Water, Normal and Grass are Champion** (17:48, 19:09, 21:40 and 23:08 of play). All four met Wallace at his full HP.
  Grass lost five times to Drake after its first try at Wallace, so its last win over Drake was a walkover (his team's HP set
  to 1, the rule for a wall): count Drake as a wall for that Grass team.
- The new quest log lines were followed by Ice, Electric and Fighting. Ice and Fighting still asked for help at "Steven on Route
  120": `go(to="STEVEN")` took the name for his house and two caves and walked to the wrong end of the route. **Fixed (tool).**
- **Fixed (tool):** beside Juan `go` and `heal` found "No way" out (190 times in five runs): they now drop through the ice.
- **Suggestion from three runs (Fire, Grass, Electric):** the League has no healing between its rooms. As Emerald; not a fault.
- **Electric at the League:** Drake's Flygon and Vibrava and the rival's Mega Excadrill take nothing from Electric moves; the
  team lives on one Bug move. To watch: does it get past Drake?
- Not a fault: the "four rival Brendans" in the Seafloor Cavern's pool are Emerald's invisible stand-ins; on screen it is the submarine.
- Fixed (report): wins over Wallace were missing from the Gym table, and "HP set to 1" was printed after five tries, not five losses.
- Open (tool): a catch with a full party asks which Pokemon goes to the PC and the tool does not say so (Electric, Fighting).

## Dec 23, 15:35 UTC: seven Champions, and the shop in the League's hall

- **Electric (18:10), Fighting (15:00) and Ice (19:19) are Champion too.** Seven of seven that got there. Electric lost five times to
  Drake after its first try at Wallace, so its last win over Drake was a walkover (HP set to 1), as Grass's was.
- **The League measured harder than it is.** Its hall has a shop (Hyper Potion, Max Potion, Full Restore, Revive), but
  `go(to="Mart")` flew players to Mossdeep, and several reported that the League has no healing items. Ice finished
  with 408,000 unspent. Fighting bought 15 Hyper Potions and 6 Revives in Mossdeep and then beat all five in one go. **Fixed (tool):** "Mart" in
  the hall is that counter, and `state` there names the nurse and the shop. Read League tries before this time with care.
  The suggestion "healing inside the League" should wait for runs that know the shop.
- **Fixed (tool):** `go(to="nurse")` with no nurse on the map went to Dewford; now to the nearest Center.
- Not faults: "the save is gone after the credits" (Ice: the save loads, CONTINUE works), the weather scientist's hint ending in
  "ROUTE 105..." (as Emerald), the Rollout tutor opening the PC box (`OW_CHOOSE_FROM_PC_AND_PARTY`).
- Poison's low point is Flannery: five tries, the most of any run there. To watch in Poison's other two starters.
- Open (tool): `go` to the League can go round in a loop in Victory Road (B1F and B2F); a second call or Surf by hand gets on.

## Dec 23, 16:50 UTC: new Leader levels, simulated and in the build

All 18 types, the Leader's team at its new level, the player at the level agents arrive with (4 battles a type, 72 a Leader:
good to about 5 points for a Leader, no use for a single type):

| Leader | ace before | ace now | sim wins |
|---|---|---|---|
| Roxanne | 15 | 13 | 86% |
| Brawly | 20 | 18 | 93% |
| Wattson | 25 | 25 | 81% |
| Flannery | 31 | 31 | 85% |
| Norman | 32 | 32 | 97% |
| Winona | 36 | 42 | 92% (96% at 40) |
| Tate & Liza | 43 | 48 | 81% |
| Juan | 47 | 53 | 81% (72% at 54) |

- The sim plays better than the agents: they won 78% of first tries at Wattson and Flannery (sim 81 and 85%), and 56% at Norman (sim 97%).
- Watch in the games: Winona (maybe still easy), the types 1 of 4 in the sim (Dark at Roxanne; Flying at Tate & Liza; Water at Winona),
  whether double experience cuts the 53 wild battles before Roxanne's Badge, and players' levels at Juan and the League.
- The Gym table of `gym_attempts.md` mixes both builds: the Leader's levels in each entry tell them apart.
- `make check` 5726 passed, `smoke.py` 54 of 54, `story_check.py` scene x (rematch, Totem Den, exchange) for Fire, Water and Grass.
- The four games moved part way did not get the early experience before their first Badges.

## Dec 23, 18:35 UTC: first games on the new levels

Ground and Poison are Champions (nine games now: one loss at Drake for Ground; Poison lost to Glacia four times and to Drake once).
First tries at a Leader on the new levels only (few games, so a first look):

| Leader | first tries won | who |
|---|---|---|
| Roxanne | 1 of 2 | Rock won, Bug lost once |
| Brawly | 1 of 2 | Bug won, Rock lost once |
| Wattson | 4 of 4 | Bug, Flying, Psychic, Rock |
| Flannery, Norman | 3 of 3 each | Bug, Flying, Psychic |
| Winona | 2 of 3 | Flying and Psychic won; Bug lost twice so far |
| Tate & Liza | 2 of 2 | Flying, Psychic |
| Juan | 3 of 3 | Ground, Flying, Psychic |

- Wild battles before Roxanne's Badge: Rock 7, Bug 16 (53 on average before).
- Best Pokémon over Juan's ace: 2 to 4 levels (Poison, on the old levels, 11).
- Psychic's first Brawly loss was on the old build; it lost once more on the new one and won the third try at Lv24.
- Not faults: "super effective" Body Slam from Glacia's Mega Glalie (Refrigerate makes it Ice); the weather scientist's hint.

## Dec 23, 20:20 UTC: 11 Champions; new levels so far

Flying (Phoebe and Wallace once each) and Psychic (Phoebe and Glacia, Drake: four losses) are Champions; Bug and Rock have 8 Badges, Ghost 6.
All first tries on the new levels (replaces the 18:35 table):

| Leader | first tries won | lost by |
|---|---|---|
| Roxanne | 1 of 3 | Bug, Ghost |
| Brawly | 1 of 3 | Ghost, Rock |
| Wattson, Flannery, Norman | 5 of 5 each | |
| Winona | 3 of 5 | Bug (won on try 3), Rock (try 2) |
| Tate & Liza | 4 of 4 | |
| Juan | 5 of 5 | |

- Every loss at Roxanne and Brawly was won on the second try.
- Wild battles before Roxanne's Badge: Rock 7, Bug 16, Ghost 67 (53 on average before). Ghost trained to Lv18-19 against her Lv13 ace,
  then again 77 wild battles before Flannery.
- Best Pokémon over Juan's ace: Bug 6, Flying 2, Ground 3, Psychic 4, Rock 7 (Rock meets him at 50).
- Losing before the first Center was used puts the player in their own house: as in Emerald, not a fault.

## Dec 24: final results, all 18 types are Champion

One finished game per type (Haiku players, high effort). From `gym_attempts.csv`, `playthrough_battles.csv`, `hints.md` and `agent_reports.md`.
The suggestions drawn from this are in `IDEAS.md`, "To pick from".

- Per game: 12.7 to 23.1 h of play, 357 to 585 battles, 4 (Steel) to 23 losses (Dragon).
- **Leaders, won on the first try**, old levels then the levels of Dec 23: Roxanne 3/11, 3/7; Brawly 3/11, 4/7; Wattson 7/9, 7/9; Flannery
  7/9, 9/9; Norman 5/9, 8/9; Winona 9/9, 6/9; Tate & Liza 8/9, 9/9; Juan 8/8, 9/10. Wild battles before Roxanne 50, then 28; Brawly 32, then
  14. Highest level over the ace at the first try: Winona 7.2, then -1.0; Tate & Liza 9.9, then 2.4; Juan 11.5, then 4.7.
- **League, won / tries (first tries of 18):** Sidney 91/92 (18), Phoebe 81/91 (12), Glacia 57/80 (13), Drake 29/58 (7), Wallace 18/31 (10).
  Not counted as wins: the players' tool set the boss's HP to 1 after five losses, for Dragon (Glacia), Electric and Grass (Drake).
- Rematches, first try: Brawly 8/8, Flannery 15/15, Norman 12/14, Roxanne 11/14, Winona 12/15, Juan 6/9, Tate & Liza 4/6.
- The rival: Route 103 lost on the first try by 8 of 18; Route 110 lost 13 times by 5 types (Dragon 5, Fighting 3).
- **Longest stretch: Badge 8 to Sidney**, median 3 h 45 (next: Tate & Liza to Juan 2 h 15; Badge 1 1 h 15). All 18 asked for help about the
  legends: the log does not say which or where. Next: the Seafloor Cavern (18 games), Lavaridge and Mt. Chimney (18), Stern in Slateport (15).
- Six players (Bug, Dark, Ghost, Psychic, Rock, Steel) looked for Wattson's rematch in his empty Gym: he is there only after New Mauville.
- Several players never found the shop in the League's hall and went in without Revives.
- **Game fault, fixed Dec 24:** a Pokémon caught above Lv10 before the first Badge ignored about half its orders (5 of 53 early catches), and
  nothing said so. `B_OBEDIENCE_MECHANICS` is `GEN_7`: your own catches always obey.
- Checked, not faults: Sky Pillar's second floor from the east (cracked floor, Mach Bike); the "$" in the Hall of Fame (the font's male sign
  is right, the code too); the scientist's line that "stops"; the submarine as "rival brendan" (the tool's name for the sprite).
- **Tool faults, fixed Dec 24** (`play_tools.py`): `go` looped in Victory Road (a wild Pokémon in a corridor counted as a wall; replayed from
  Fire's and Water's saved loops, both arrive now), went on with one Pokémon standing, and said "beside you" where nobody was; `catch` knocked
  targets out and spent the Master Ball; a double battle listed the partner already out as able to come in.
- Still open in the tool: the full-party catch prompt, and `go` loops at Route 118 (0,11), Shoal Cave's entrance and Magma Hideout 4F.

## Dec 24: checks and short sim of the picked changes

- `make check`: 5,728 passed, 0 failed. Smoke test 54/54. `story_check.py`: 18/18 types clean, all scenes. `check_play.py` and
  `check_server.py`: all passed. The full suite first hung on two item-stealing tests: a recorded battle skips the nickname question,
  so `Cmd_givecaughtmon` began with a leftover state (`app/data/battle_scripts_2.s` resets it now; players never met this).
- Bug fixed on the way: after a Potion the party screen lost the maximum HP ("160/").

**Where players arrive** (levels pinned in `sLeagueLevels`; 360 battles a boss, all types, average hands), win %:

| Rival Route 103 | Rival Route 110 | Flannery | Norman | Tate & Liza | Juan | Sidney | Drake |
|-|-|-|-|-|-|-|-|
| 99 | 90 | 65 | 85 | 67 | 62 | 82 | 71 |

Lowest: Grass at Flannery 30, Fighting at Tate & Liza 35, Dark and Fairy at Juan 45, Bug and Fighting at Flannery 45 (20 battles each).

**At the ace's level** (the user's floor is read here: 65% for every type; 540 battles a boss, Drake 900), win %:

| Flannery | Tate & Liza | Juan | Sidney | Drake |
|-|-|-|-|-|
| 89 | 83 | 77 | 88 | 71 |

Under the floor, and eased (`floor.py`, level shifts): Tate & Liza against Fighting 63 (-2 to -3), Juan against Fire 53 (-1 to -3), Drake
against Ground 48 (+1 to -2), Fighting 58 (-3 to -4), Dark 62 (-2 to -3) and Rock 64 (0 to -1). Sidney against Psychic reads 63 on 30
battles and is at the lowest shift: left alone.
Read again after the change (40 battles each): Tate & Liza against Fighting 85, Juan against Fire 65, Drake against Ground 82, Fighting 72, Dark 70, Rock 68.

## Dec 24: the fleet (Sonnet, medium effort), first look after 45 minutes

Twenty games on five machines, 5 or 6 Badges each after 45 minutes and about 5.5 hours of play (the Haiku round: about two hours to there).
Fixes and changes wait until the games end, so that every game is played on one build. Seen by several players each:

- **To fix (text or logic, seen in the code or in several games):** TM messages print three digits and no move name ("Obtained the
  TM099!"); "a ELECTRIC type", "a ICE type" (aide, off-type catch); HM moves can't be forgotten though nobody needs them; Wally names BUDEW
  without having one (Grass); gifts of a TM the player has already (Steven, Roxanne, the mentor).
- **To check:** (the silent exchange aide: a fault of the players' tool, see the 08:35 check); R on the Pokedex list opened
  no DexNav (Bug); Prof. Birch is not where the Pokedex reward says (Bug, Littleroot); a wild Pokemon's data in party slot 1 (Rock, once:
  perhaps the tool).
- **Not a bug:** "Lv3 instead of Lv13" in battle (four players): the pictures show Lv13. The thin 1 touches the v: a pixel between them
  would help.
- **Balance:** the rival is far too weak at Route 110 and Lilycove (Fire, Electric, Steel...: ten levels under the player); the first fight
  is lost to a counter-pick before anything can be caught (Fire: Nacli, Rock: Tinkatink).
- **Screens, most asked for:** "Weak to" on the Pokedex page as type badges in a box of its own; the level kept beside FNT or PSN in the
  party; the quest list with a title and what is new or done; types in the PC box; type, power and accuracy of a TM in the Bag; how many
  you own in the Mart; which move a TM teaches on the party screen.

### After two hours: 20 finished games of average players (06:07 UTC)

`python3 agents/players/fleet_bosses.py average` prints the whole table (first try, tries, best level on each side). $3.70 a game, 10 to 12 hours of
play, about 330 battles. Early figures: average players only, no Fighting, Poison or Ground yet.

| Stretch | Won at the first try | Levels, player against boss |
|---|---|---|
| Rival, Route 103 | 26 of 30 | 5.4 / 4.5 |
| Roxanne, Brawly, Wattson | 83%, 82%, 92% | +1 each |
| Flannery, Norman | 86%, 68% | about even |
| Winona, Tate & Liza, Juan | 100%, 95%, 100% | about even |
| Magma and Aqua after Badge 5 | all 100% | +5 to +8, the weather caves +11 |
| Rival at Route 119, Lilycove, Ever Grande | 95%, 100%, 100% | +8, +15, +16 |
| Gym rematches | 62% (Tate & Liza) to 100% | +3 to +5 |
| Sidney, Phoebe, Glacia, Drake | 18 of 18, each | +5 to +9 |

- **From Badge 6 on nobody is stopped**: the last three Gyms are easier in players' hands than Norman although they stand at the player's level.
- **The League is walked through** at 5 to 9 levels over its aces. The players arrive at 66 to 70 (the rematches and the road give those
  levels), the aces are 62 to 66. The simulator pinned the player lower.
- **The rival falls behind from Route 110 on** and is 15 levels under at Lilycove and Ever Grande.

### Display faults the machines found on the pictures (first look, 06:00 UTC, about 830 sheets)

Each machine looked at its own sheets; crops are in `agents/results/fleet/visual-*` on the machines' branches. To fix after the games:

- **A magenta bar under the sixth row of the party screen**, all four machines and three times here: x 184 to 232, y 139 to 143, after a
  healing item used from the Bag, in the moment between the message box closing and the screen fading. Three of about 12,000 pictures here.
  Not from the card tiles (BG1); something six tiles wide on column 23, row 17. Cause open, needs the running game.
- **"Weak to:" on two lines is still drawn over the feet of tall pictures** in the Pokedex (Cacturne, Quaquaval, Golem of Alola, Ting-Lu,
  Hydreigon...): the fix of Dec 23 holds for one line only. Best solved with the box of type badges the players ask for.
- **The message box hides the sixth Pokemon of the party**, also when the message is about it ("Latios wants to learn...", "Muk is not
  compatible"); a bit of the CANCEL Ball looks out below the box.
- **"a ICE type", "a ELECTRIC type"**: `a {T} type` in `app/dev_scripts/monotype_boss_text.py`, about lines 333 to 349 (nurse, aide).
- The move-replace screen's last line ("A: REPLACE  B: KEEP OLD MOVES") runs over the bottom frame.
- The Bag cuts the item's name in half above a message box ("used the Max Repel", "DAD's advice").
- Rustboro: May tells twice that she passed Mr. Briney, before and after the fight (`RustboroCity_Text_MayMrBrineyHint`).
- Unclear: white flakes in the Magma Hideout (perhaps Emerald's own ash).

### Third look, 08:35 UTC: 41 finished games of average players, 14 novices on their way; about 520 new reports besides the reviews

First tries, average player (45 games; `fleet_bosses.py average`): Roxanne 84%, Brawly 82, Wattson 93, Flannery 82, **Norman 71**, Winona 93,
Tate & Liza 97, Juan 97; rival at Route 103 82, at Route 119 91; all of Magma and Aqua after Badge 5 100 (+6 to +10 levels); rematches 75
(Tate & Liza) to 100; Sidney, Phoebe, Glacia, Drake 155 of 156 (+4 to +8). Novices so far: like the average player (Roxanne 84, Flannery 77,
Norman 9 of 9).

**Found in the game (nothing fixed yet: the games go on on one version). The first three are confirmed in the code, the first also by
replaying the moment; the others are the players' reports, most of them from several games:**

- **X items, Dire Hit and Guard Spec. "won't have any effect" unless the Pokemon in battle is first or second in the party.**
  `ItemUseInBattle_BagMenu` (`app/src/item_use.c:1336`) puts the battler's party slot into `gPartyMenu.slotId`, and `CannotUseItemsInBattle` refuses
  every slot above 1 (cases INCREASE_STAT, SET_FOCUS_ENERGY, SET_MIST, INCREASE_ALL_STATS). Replayed with X Accuracy (Flying 1, Juan).
- **A move learned in a tag battle also overwrites the partner's move.** `app/src/battle_script_commands.c:3473` compares battler 2's party index
  with the learner's without asking whose party it is; Steven's first Pokemon is index 0 of his own party. The same test stands in
  `IsMonGettingExpSentOut` (4205) and `BS_UpdateChoiceMoveOnLvlUp` (7883). Seen: Steven's Aggron got Rotom's Discharge (Fire 0).
- **Verdanturf Mart: the lass stands on the only tile in front of the TM clerk** (she 3,2; clerk 1,2; the counter between them). The other
  Marts are free.
- **Wally names a Pokemon he doesn't have** (VULPIX with Ninetales in the team, BUDEW): `{WM}` in `WallyWeCanBeatAnyone`.
- **Mentor gives a TM "our type can answer them with" that answers nothing** (16 games): Facade before Brawly (Water, Grass, Ice), Body Slam
  before Winona (Ice) and Juan (Dark, Fairy), Swift before Juan (Electric, Psychic), Stone Edge (Rock), Earthquake (Steel) and Crunch (Poison)
  before Juan, Dark Pulse before Flannery (Ghost), Iron Head before Tate & Liza (Rock), Knock Off before Wattson and Thief before Roxanne
  (Dark), Mud Shot before Roxanne (Grass, already strong). Either another TM or another line.
- **Retyped Pokemon that can't use their new type:** Ninetales Fire/Fairy (no Fairy move, refuses TM20, 76, 77), Raichu
  Electric/Ice (refuses Ice Beam), Rotom Wash (no Water move, refuses Water Pulse, Scald, Hydro Pump). Also Heracross without
  X-Scissor, Greavard without Shadow Claw, Bagon without Breaking Swipe (the TM Oldale sells first). Checked:
  none of these moves is in their lists in `teachable_learnsets.h`.
- The summit's line "The awakened ZAMAZENTA flew off" for one without wings; Raging Bolt's Pokedex "paranomal"; Maxie's "You have calculated
  your advantage well" to Grass; Scott's new line and his old "Well, maybe not" contradict each other; May's defeat line twice at Rustboro.
- The three-digit TM numbers without a move name: 44 games. HM moves that can't be forgotten: 7 games.

**What most players ask for in the story** (games that wrote it): the quest line "Pass the THREE TRIALS first" names no place and Wallace says
nothing of them (24); the guardians stand at Lv 25, 36, 46 against teams of 48 to 56 (17); a gift TM the player already has (17); the League's
levels run backwards: Sidney 62 to 67, Drake 55 to 64, Wallace 54 to 64 (14), and the League is a walkover (10); May at Lilycove Lv 29 to 34
(9) and before the League Lv 47 to 54 (5); the storm ends in silence after about a thousand steps, often while the player heals between the
boss and the legendary (6); the Items pocket is full at 30 kinds by the League (3).

**Screens** (261 new suggestions; in brackets the games that wrote about that screen, not all with the same wish): type badges in a box of their own for "Weak to" (35); types, item and the level kept beside
FNT or PAR in the party (34); quest log as one titled card with marks and counts (23); Mart: "in bag", TM type and power, who can learn it (15);
Trainer Card: the run's type and badges in colour (13); Bag: a TM's type, power, accuracy, PP (14); map with a flag on the next goal (20, with
the quest reports); the START menu's bare player name should say CARD (9). The level "Lv17" is read as "Lv7" behind the gender sign (9 games;
the 1 is there, too thin and too close): a real screen fault.

**Not faults of the game:** the silent aide (7 games), the silent scientist at the Weather Institute (2) and the man at the League's road: they
do speak, but the players' `interact` drops a text that is the same as the last one (`new_text` in `play_tools.py`; replayed on a copy of
Poison 1). To fix after the games. The coloured squares behind the Pokemon in the credits (5 games) and the dark Surf mount (5) are Emerald's
own; both look broken to new eyes, so worth a change. The refused switch without a message (2): the code does show one.

### Built from the third look (Dec 24, user's picks A1 to A6, B1 to B6, C1 to C5)

- **X items** work for whoever is in battle (replayed: X Attack, X Speed and Dire Hit on the third Pokemon of a party). **Tag battle:** a learned
  move no longer lands on the partner's Pokemon. **Verdanturf:** the lass moved off the TM clerk's tile. **Retyped Pokemon** learn the TMs of
  their new type (every one checked). **HM moves** can be forgotten. Texts: "an ICE type", TM names, Wally's Pokemon, "set off".
- **Levels:** Elite Four aces 65, 66, 67, 68, Wallace 70, in order for every type (the per-type shifts halved); May 42 at Lilycove and 62
  before the League. Guardians: the party's average level (25, 36, 46 at least), perfect IVs.
- **Mentor TMs** answer the next Gym and are never one the player owns. **The storm** stays until its legendary was met. **Trial places** stand in
  the quest log and Wallace names them.
- **Screens:** level in battle, type badges for "Weak to", party (level beside the status, types), TM facts in the Bag, the quest log as one page,
  the Mart as a page (the first try, a box between the disc and the text, was too crowded: user). All 133 cards of the TM shop looked at; the
  longest text takes three lines, and by the font's widths every item and decoration of the game fits.
- **Checks:** `make check` on the A and B part: no failures; smoke 54 of 54; `check_play.py` and `check_server.py` clean, buying included.
- **Story check** clean for all 18 types (its two "Reward" lines were the check reading the old menu: fixed). **Full `make check` on the final version:**
  0 failures, 5,728 passed.
- **Short sim, level with the boss, average hands (20 battles a cell; 12 types whole, 6 in part):** Sidney 92%, Phoebe 88, Glacia 77, Drake 70,
  Wallace 61, the rival at Lilycove 68, **at Ever Grande 38 (Steel 5, Water 20, Fire and Fairy 30)**. The last one is under the 60% floor. Played games did
  far better than the sim before (155 of 156 in the League), so the new games decide: change nothing until they are in.


## Mid-morning look at the fresh games (Dec 24, 12:30 UTC, tag `sonnet2`)

First tries won, all machines: Route 103 72%, Roxanne 76, Brawly 75, Wattson 95, Flannery 80, Norman 75, May on Route 119 80, Winona 95, Tate & Liza 85, Juan 94; May at Ever Grande 12 of 13; Sidney, Phoebe and Glacia 12 of 12; Drake 10 of 12. Players reach the League at about Lv 70. (The simulator, level with the boss, gives May at Ever Grande 38% and Steel 5%: change nothing until the played games decide.)

**Player tools, fixed (no new ROM):** `state` failed wherever the quest log's trials step came up (it reads the C source, and that step was rewritten); `buy` bought the wrong thing, because the shop dropped presses: it now follows the cursor's row; "TRIAL PASSED!" was cut from long reports. Reports about these three are not the game's.

**Fixed in the source, in the next build (the running games keep theirs):**
- The shop answered only half of the presses at a quick pace. Filling a window went pixel by pixel; `FillBitmapRect4Bit` now does eight at a time, and every press counts. Other screens draw the same picture as before.
- Pokédex page: the weaknesses stand on one line under the Pokémon, never over it; three letters a type where the names are too long; "x4" stands beside its type.

- **Also in the build of 13:35 UTC (user, Dec 24: "build in the changes we've discussed and restart the runs"):** the mentor named another TM than the
  one given (20 players: asked again after the gift, the TM was owned and the next one's turn came); the magenta bar under the sixth row
  (the old CANCEL button's colours); messages about the sixth Pokemon stand at the top; the PP Up question has its box; the relearner's arrows stand on the
  box's edges; "A REPLACE, B KEEP" in the summary's top bar; "TM05" for "TM005"; "You already have one of these!" for "sold out"; where Birch and the
  Meteorite are; the rival's line about Briney; four spelling faults.
- Guardians: 58 fights in the new games, 47 won, 11 caught, none lost (old games: 157, none lost, 3 ran). They come at the party's average level as meant (Lv 49 to 51 at Badge 7, where they were 25 to 46). A fight lasts 53 seconds of play time in the middle (37 before): about a turn more, still short. Next lever: a stronger boost that counts only in the battle. **Done in the source (user, Dec 24), in the next build:** +1/+2/+1/+1/+2 (Atk, Def, Speed, Sp. Atk, Sp. Def), +2/+3/+2/+2/+3 and +3/+3/+2/+3/+3 at the three trials. The auto-battler with 13 players' saved teams, no items: 4.1 turns and 0.4 fainted before, 7.0 turns and 1.1 fainted now (three at most), every fight won. Raising the defences alone hardly told.

### Fourth look: what players ask for (39 runs of `sonnet2`, 557 entries; for the user to pick from)

Counts are runs. **Play:** the League still easy (13 of 15 who finished; Drake's unevolved Bagon and Vibrava named by 3); filler trainers in Gyms flat (19);
hideouts and Mossdeep's warps long (14); Wattson has no answer to resisting types (12); Juan easy (8); the first rival fight hard for Electric, Grass,
Rock, Fire (6); the rival's fights at Rustboro, 110 and 119 behind the player's level (5). **Screens:** EXP and held item in the party (14); the narrow
font's w, and M against W (11); page jump or tabs in the TM shop (10); type per TM and who can learn it in the Bag (10); DexNav's empty areas
(10); types in the PC (9); the party's action menu hides cards (8); effect in words in the FIGHT menu (7); type and coloured Badges on the
Trainer Card (7). **Words:** what to do after Badge 8 (8); late mentor visits tell old news (9).
Open, not decided: Lavaridge Gym's fog sets Misty Terrain (stops Flannery's burns); Raging Bull reads NORMAL; Route 115's storm cave needs the Mach Bike
and nobody says so; the Pokedex AREA page doesn't know the type picks.
- From machines 2 and 5 (pictures, 12:30 UTC): in the bag a TM's "Pow 60 Acc 100" touches the box's right frame; the move screen's footer is clipped at the bottom; the TM shop marks a TM OWNED, then says "sold out". Both machines also saw the magenta bar, the hidden sixth row, the relearner's arrow and the replace hint over the frame. Crops: `agents/results/fleet/visual-dark-new-*.png` on machine 6's branch.

### Third fleet (`sonnet3`), 15:45 UTC: half time

Ten games are through the League. First tries: Norman 15 of 20, Tate & Liza 17 of 20, Roxanne 22 of 26, Juan 17 of 17, the Elite Four 39 of 39.
Guardians with the stronger boost: 53 of 54 fights won or caught, one lost (Fighting against Hawlucha), median 68 seconds instead of 51.
Rematches bite: Wattson 4 of 8, Norman 8 of 11, Winona 5 of 7. New faults: "FightingPow 75" in the Bag's TM line (fixed in the source). Seen again and open: coloured
boxes behind the Pokemon in the credits, Route 115's storm cave (the log names the Mach Bike in the next build), a wild Low Key Toxtricity that is Amped once caught.
**Done in the source (user: yes; a test checks every level):** 19 of the 54 guardians know no attack of the player's type (last four level-up moves at the usual level: Greninja for Water and Dark,
Dragapult for Ghost and Dragon, Emboar, Kommo-o, Pidgeot, Togekiss, Gengar, Dragalge, Armaldo, Froslass, Farigiraf, Klefki, Scovillain, Garchomp, Gardevoir,
Primarina). They fight that way and join that way. Each gets one good attack of the type in place of its weakest move (`sGuardianAttacks`; 32 entries: some lack one only at some levels).
Checked, not a fault: "no cursor in the summary's move list" (it blinks).
Small visual faults still open (Dec 24, 15:52 UTC): the replace-a-move screen cuts the feet of y and p in names; slivers of row 1 round the party's top message; a stray "c" of
CANCEL beside the choose-a-team box; the small font's 4 looks like a 9; the Bag's message cuts an item name. Not a fault: "no Greninja in Seafloor Cavern" (Dark): it was fought and
beaten there before the report, by the travel tool.

**Win-rate band (user, Dec 24, 16:10 UTC):** 35 to 75% on boss fights, harder later in the game, lower for counter matchups (Fire against the Water Gym); no grinding everywhere, a
little in particular spots. Replaces the 65% floor. Agreed (16:30 UTC), first-try wins of real players, good matchup / even / counter: Gyms 1 to 3 stay as they are, a little lower for counters (they have few good moves so early);
Gyms 4 to 6 75 / 65 / 50; Gyms 7 and 8 70 / 55 / 40; the League about as the first three Gyms (real players 83 to 91%), because a loss still starts it again from Sidney; the rival
and Wally in the band; Magma, Aqua and route trainers easier. The sim compares types; real games set each boss's level.
Juan, second try: 48% over all types in the sim; Fighting 20, Flying 28 and Dark 28 are under the band (`agents/results/dec24/juan_second.txt`).

**What a loss costs** (`TAG=sonnet3,sonnet2 python3 agents/players/grind.py average`, 76 average games, medians): players come with their best Pokemon at the Leader's level (top minus ace: Roxanne +1,
Brawly +1, Wattson +1, Flannery 0, Norman 0, Winona -1, Tate & Liza -1, Juan +1, the League +3 to +4). After a loss it takes one more try nearly every time: 12 to 15 fights and 15 to 24
minutes at Gyms 1 to 3, 6 fights at Flannery, 0 to 5 later (they heal, change the lead and go again). Lost first tries: Norman 17 of 67, Roxanne 16 of 76, Brawly 15 of 74, Flannery 10 of 70,
Tate & Liza 7 of 51, Wattson 6 of 72, Winona 3 of 60, Juan 1 of 44, the whole League 7 of 38 games.

Rock, Ghost and Dragon machine, 16:47 UTC (not all checked): Maxie says his type line of Mt. Chimney again word for word in the Magma Hideout (a second line would fit: for the user to pick); the Froslass guardian
used Snowscape every turn (it will know Shadow Ball in the next build: look again); choose-three icons overlap at the Space Center; type tabs half behind the HP cards in double battles;
two frames overlap on the Pokedex SIZE page; one flat white and red frame on using DIVE or SURF (seen twice, cause unknown); Steven's TM57 fits nobody on some Rock teams.

**How to read the sim against real players (Dec 24, 17:00 UTC).** The sim's player has fixed levels (`sLeagueLevels` in `app/src/monotype_sim.c`: League 66 to 69, about the real party AVERAGE), so a sim number needs no
correction for the real players' lead over the ace. In log odds real players do about 1.7 better than the sim at the League and Winona, 0.7 at Tate & Liza, the same at Flannery and 2.4 worse at Norman. The League aim of
86% real is therefore about 57% in the sim; the +2 League (sim means 86, 80, 61, 51, 46) was close on average and only uneven by type. Now aces 67 to 71 with a shift per type.
Juan: his harder team (sim mean 30%, real about 70%?) stays, with levels per type toward 42 (good matchup) / 30 (even) / 22 (counter) in the sim. Real games must check it: the correction rests on 43 wins of 44.

**Gyms 4 to 7, the rival and Wally (17:55 UTC).** Sim means over 18 types (25 battles a cell, `results/dec24/gyms_4_to_7.txt`): Flannery 68%, Norman 80, Winona 93, Tate & Liza 75. With the correction above they moved
per type toward the targets: Flannery up to +2, Norman 0 or +1, Winona up to +3, Tate & Liza up to +2. Estimated real first tries: 73, 70, 82 (she needs a second step if games agree), 71. The rival: Rustboro 14, Route 110 18,
Route 119 30, Ever Grande 64; Wally: Mauville 19, Victory Road 62 (base levels; the lead is 2 higher). Gyms 1 to 3: one level up for Fire, Flying, Bug (Roxanne), Rock, Steel, Dark (Brawly), Water, Flying (Wattson).

### Third fleet (`sonnet3`), final (18:55 UTC, 52 games, 33 Champions)

Average players, first tries won, `sonnet2` then `sonnet3`: Route 103 28 of 39, 33 of 44; Roxanne 28/39, 37/44; Brawly 29/38, 37/44; Wattson 34/37, 39/44; Flannery 29/36, 40/44; Norman 24/34, 33/44; Winona 32/34, 38/41;
Tate & Liza 27/30, 34/41; Juan 23/24, 37/38; the rival before the League 19/20, 31/34; Sidney and Phoebe all of 53; Glacia 19/20, 32/33; Drake 16/19, 32/33; Wallace 8/10, 22/24. Rematches (`sonnet3`): Wattson 15/20, Norman 17/20,
Winona 14/17, Juan 8/10, Tate & Liza 10/11. Guardians 117 of 119 won or caught, 1 lost, median 60 seconds (51 before). Nothing blocked a game except Route 115's storm cave: one Normal game lost hours there (Mach Bike; the log says so in the new build).
New wishes: the bag's Items pocket (30 slots) was full at the League's shop; the log's Next line does not change inside the League; "VENUSAUR, waiting in Route119" is a 140-tile route with wild Venusaur on it.

### Checks of the new build (19:30 UTC)

Full suite on 6181e0664a: 5,729 passed, 0 failed. Smoke 54 of 54. `check_play.py`, `check_server.py` ok. Story check on 6fdaf8581f (the same but for three League level cells and a test): 18 of 18 types clean, sheets read. League in the sim (20 battles a cell):
Glacia 66, Drake 69, Wallace 63 (aim 57); then Drake +2 for Steel, +1 for Flying, Wallace +1 for Poison, not simulated again.
Line breaks to tidy some time: the League official's "first-" / "hand" and a lone "0."; lone last words in several mentor lines and in May's Route 110 line.

### Built from the fifth look (user: "Implement P1-5 and P7"), Dec 24, evening

- **P1** Maxie's own three type lines in the Magma Hideout. **P2** the log says where a guardian stands (Routes 110, 111, 117, 119, 120, Mt. Chimney, Mossdeep, Pacifidlog; each spot
  checked on the drawn map). **P3** 43 Items slots; a save from the old build loads with nothing lost (a test, and a fleet save looked at). **P4** Next Step inside the League. **P7** the first
  rival fight: Lv3 to 5 (lost 11 of 39 in `sonnet2`, 13 of 53 in `sonnet3`, nearly all by six types). No game has been played on it yet.
- **P5, fixed and looked at in the game:** move texts that ran off the replace-a-move screen, the new move's name there (its shadow filled the letters: "D1g"), the cut feet of letters; long move
  names in the FIGHT menu; the Pokédex's SIZE page (one card, no grey slab) and stubs of lines on CRY; the Bag's message over half an item name; the "c" and the piece of a Ball
  beside the party's menus; crosses in the DexNav's empty box; the small fonts' 4 (it read as a 9); lone last words and "first-hand" in the story's texts.
- **Not faults:** the red, white and cyan frame at SURF and DIVE is Emerald's own lightning flash in a storm (its colours are the last row of the game's lightning table). "ELECTR" on the DexNav is Emerald's
  own badge. Rotom Mow's back sprite and the type tabs behind the HP cards are the expansion's own.
- **Left as they are:** party icons still touch each other (32-pixel icons in 24-pixel rows; only the first moved off the edge); a sliver of the Ball under the message while a move is taught.
- **Checks of this build (21:30 UTC):** full suite 5,730 passed, 0 failed; smoke 54 of 54; story check 18 of 18 types clean; `check_play.py` and `check_server.py` ok.
- Still open for the user: hideouts and Mossdeep's warps, EXP and held item in the party, types in the PC, the DexNav's empty areas, type per TM and who learns it in the Bag, late mentor
  visits, the credits' coloured boxes, wild Low Key Toxtricity, Lavaridge fog's Misty Terrain, Raging Bull shows NORMAL, the Pokédex's AREA page, "27 kinds" against "25 kinds", Steven's TM57 on some Rock teams.
