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
