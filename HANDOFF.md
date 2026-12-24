# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.


**Dec 24, 13:35 UTC:** all games stopped, the changes of the day built (source and ROM are the same again), fresh games with the tag `sonnet3` on the five machines until 18:55 UTC. The next list for the user: "Fourth look" in `playtest/FINDINGS.md`.
**Dec 24, 14:30 UTC:** the next build is in the source, not in the ROM the games play: G1 League, G2 Gym trainers, G4 Wattson, G5 Juan, S2 font, S3 pages in the shop, T1 after Badge 8 (all picked by the user). Three cloud machines ("Battle simulator A, B, C") read the win rates; floor 65% for every type. Then: build and check when the games stop at 18:55 UTC, put the new Badge 8 words into `playtest/play_tools.py` (line with "The LEAGUE asks more than BADGES"), update the showcase's levels and teams.

## Now (Dec 24)

- **All 18 types have a finished game** (starter 0, Haiku). Results: `playtest/FINDINGS.md`, "final results".
- **The picks from the first fleet's reports are built** (user, Dec 24: "All of A, B1, B3, B4, B5, B6, C1-5", guardians at the party's
  average level with perfect IVs; "stop all runs, implement the changes and restart the runs fresh"). C6 (map flag) was not picked. The
  Mart screen is the user's option A of three. What each is: `FINDINGS.md`, "Built from the third look"; `DESIGN.md`.
- **Second fleet, tag `sonnet2`, fresh games on that build.** Machines 1 (Normal Fire Water), 2 (Grass Electric Ice), 5 (Rock Ghost Dragon),
  6 (Dark Steel Fairy), each on its branch `claude/playtest-fleet-N`; the first machine plays Flying Psychic Bug Fighting Poison Ground here
  (`playtest/batch.sh`). Told at 09:52 UTC: merge, build, `fleet.sh check` (story check, sim of the League and the rival), then, if clean, `fleet.sh play`
  with `TAG=sonnet2 STARTERS="0 1 2" LEVELS="average novice expert" STOP_AT=1798138500` (18:55 UTC, before the plan's week ends at 19:00).
  `python3 playtest/fleet_bosses.py average` reads the new games, `TAG=sonnet` before it the old ones (the comparison).
  To collect: `git fetch origin claude/playtest-fleet-N`, `git checkout FETCH_HEAD -- playtest/saved_runs/NAME playtest/results/fleet`,
  `uv run playtest/backup.py restore NAME`, then `playthrough.py --report`.
  To keep a machine awake, wait on the process id (`while kill -0 $(cat playtest/results/batch.pid)`), not on `pgrep`.
  All five machines play since 10:21 to 10:43 UTC. Checks before it all clean (`FINDINGS.md`).
- **Watch in the new games:** the rival before the League above all (38% in the sim, Steel 5%); do guardians still fall in one or two hits (then the battle-only boost in `data/scripts/monotype_trials.inc`, not the
  level); is the League still walked through; the rival at Lilycove (42) and before the League (62); the new screens.
- **The user's picks from those results are built** (Dec 24): G2, G3, G4, G5, G7, G8, G9, G10; all of Q; S1, S3 to S9, S11. What
  they are: `DESIGN.md` and `STORY.md`. **Not picked: G1, G6, S2, S10: leave those as they are** (`IDEAS.md`).
- The checks and the sim after them, and the six match-ups eased for the 65% floor: `playtest/FINDINGS.md`, last section. Showcase updated.
- Everything below this section is from while the games ran.

## Where things are

- Branch `claude/intelligent-ride-by2f3m` has everything. **Not merged into `monotype`: the user hasn't approved
  that yet.** No pull request unless they ask.
- Done and pushed on it: cloud mGBA, the money and text fixes, the bigger wild lists, the mentor's Gym TMs, Ice and
  Dragon at 30 families, the exchange aides (any line of your type at Lv. 5), the showcase. `make check` after the
  exchange change: 0 failed, 5,725 passed (18 known failing, 393 to do).
- The agents that play the game were rebuilt to play like people (`CLAUDE.md`, "The agents play as people").

## The goal (user, Dec 23)

Play every type with every starter through the whole game (18 x 3 = 54 runs). Report every bug, **visual ones too**, to
a file, and suggestions that would make the game more enjoyable. Agents as close to a human player as possible for the
fewest tokens. The user asked whether to rent more machines and whether Sonnet at medium effort is the right player.

## Approved, and nothing beyond it

User, Dec 23: "Fix the walking tool then open as many haiku high-effort test runs as we can fit into my token window",
and every run must report its party and levels at each Gym Leader and whether it won or lost, "to track how much
grinding is necessary". On this one machine: more machines were not asked for. No Sonnet runs.

## Running: full games, Haiku at high effort, tag `high`

```
sh playtest/batch.sh            # start or resume (54 games in line: every type with starter 0, then 1, then 2; four at once)
uv run playtest/playthrough.py --report     # the table, reports, and playtest/results/gym_attempts.md (+ .csv)
```

- `gym_attempts.md` is what the user wants: party, levels, result and training before every try.
- The launcher waits by itself when the plan's 5-hour window is 85% used or the week 90% (`hold`).
- After about five losses to one Leader the tool sets their HP to 1 so the run goes on; the table marks those wins.
- `sh playtest/keep.sh` in the background commits and pushes backups every 15 minutes (ends after two hours: start it again).
- Dec 23, 08:40 UTC: the first four games have 6 Badges after 1 h 50 min (first results in `FINDINGS.md`, last section).
  The plan's limits hardly move (week still 62%): the 4 cores are the limit, not tokens.
- `state` shows the quest log's real line since 08:41 UTC (it showed only the Badge's): sessions pick it up as they start.
- 11:24 UTC: paused for a new build (user's yes): quest log lines, Pokedex weaknesses, the pick-three screen (`FINDINGS.md`,
  last section). Every game was moved to it with `move_run.sh`; Fire is done (Champion).
- 13:45 UTC: Fire, Water, Normal and Grass are Champion; Electric, Ice, Fighting and Poison play (`FINDINGS.md`, last section).
- 15:35 UTC: Electric, Fighting and Ice are Champion too (seven in all). Poison has 7 Badges, Ground 6; Flying and Psychic
  have begun. The League's shop is now found by `go(to="Mart")`: League tries before this are harder than a player's.
- 15:45 UTC: asked by the user: players also suggest screen and menu upgrades (kind "ui", built), and ideas for the difficulty
  curve (in `IDEAS.md`, waiting for the user's choice). Change no levels before that.
- 16:50 UTC: new levels in the build (user, Dec 23: "only change the leaders levels and early exp", no cap): aces Roxanne 13,
  Brawly 18, Winona 42, Tate & Liza 48, Juan 53, rematches 58; double experience under the next ace until Badge 3; wild levels 8 under
  the three raised aces. Poison, Ground, Flying and Psychic were moved to it part way. Results and what to watch: `FINDINGS.md`.
- 20:35 UTC (user): **one finished game a type, then stop** (`batch.sh` now plays starter 0 only and ends by itself; `STARTERS="0 1 2"`
  for more). Left: Bug, Rock, Ghost, Dragon (playing), Dark, Steel, Fairy. Then: put the data of all 18 together and suggest changes
  to the game; the full list of screen improvements with a suggested change each (`IDEAS.md`; the user picks before anything is
  built); go through `playtest/results/agent_reports.md` and fix the bugs and tool faults that are real.
- 20:40 UTC (user: other machines for the last three): this machine plays Bug, Rock, Ghost and Dragon
  (`TYPES="BUG ROCK GHOST DRAGON" sh playtest/batch.sh`); Dark, Steel and Fairy each have a cloud session of their own that pushes
  its backup to `claude/playtest-dark`, `-steel` and `-fairy`. When one is done: `git fetch origin claude/playtest-dark`, then
  `git checkout FETCH_HEAD -- playtest/saved_runs/dark-average-0-high`, `uv run playtest/backup.py restore dark-average-0-high`.
- 22:25 UTC: 14 of 18 are Champion (Bug, Rock and Ghost finished). Dragon has 8 Badges; Dark, Steel and Fairy have 7. The wrap-up also
  covers the user's wish for clearer quests (`IDEAS.md`, "Clearer quests").
- Screen changes wait for one batch (user, Dec 23): the list is in `IDEAS.md`. Add checked "ui" reports to it.
- Pictures are not in the backup: make sheets (`album.py --new`) and look at them now and then while the machine lives.
- On a new machine: `backup.py restore`, then `batch.sh`.

## The pilot: done (Dec 23)

Both runs reached Badge 2; results and open faults are in `playtest/FINDINGS.md` (last section), ideas in `IDEAS.md`.
The runs are kept in `playtest/saved_runs/` (`backup.py restore`) and can be played on with a higher `--until`.

## Traps

- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`); `playthrough.py` raises it.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 5 minutes, `check_server.py` 1. Run both after changing `play_tools.py` or `mcp_server.py`.
- To try a tool: `playtest/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.
- The two pilot runs began before runs got their own hour of the day: all their outdoor pictures are at night.

## Open with the user

- Merge the branch into `monotype`?
- Leave Bloodmoon Ursaluna and Eternal Floette in the exchange list?
- May the three finished cloud sessions (Dark, Steel, Fairy) be archived? Their games are saved here.
- Known gap: battle animations are off in agent runs, so nobody sees those. Medicine inside the League sometimes fails
  for the agents' tool.
