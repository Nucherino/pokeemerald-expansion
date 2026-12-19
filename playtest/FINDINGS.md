# Findings

Emptied on Dec 18 2026 (history: `git show f386a0277b:playtest/FINDINGS.md`). Only what a new test run, sim or
agent playthrough found goes below: measured numbers and checked claims, each with its date and where it came from.

## Dec 18, evening: 18 Haiku runs on the final build (one per type, "average" player, starters 0/1/2 by type)

Started 18:27 (13 runs), all 18 from 19:26, 15 at once. Reports: `playtest/results/agent_reports.md`.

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
  late). The reports are kept in `playtest/results/agent_reports-dec18-2030.md`. What they came to:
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
