# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.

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
- 10:29 UTC: batch restarted. Normal, Water and Grass were stuck at the Seafloor Cavern (the quest log skips two steps:
  `FINDINGS.md`, last section); `state` shows the missing lines for now. Remove `MISSING_STEPS_7` once the game has them.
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
- More machines for the 54 games? The Pokedex "Weak to:" fault (FINDINGS.md) waits for a yes to fix.
- **Two quest log lines after Badge 7 (Space Center, Steven's house): the worst fault so far**, and CONFIRM over the text.
- Four lines the quest log lacks (Petalburg's Gym, Mr. Stone and the boat, the Devon Scope at Fortree, the Cycling Road gate):
  they need a ROM build, so not while games run.
- Known gap: battle animations are off in agent runs, so nobody sees those. Medicine inside the League sometimes fails
  for the agents' tool.
