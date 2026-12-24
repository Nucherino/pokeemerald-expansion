# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.


**Dec 24, 21:00 UTC.** Everything the user picked is built: P1 to P5 and P7 are the last (`playtest/FINDINGS.md`, "Built from the fifth look"). All checks clean. **No game has been played on this build.**

**`master` is the branch now** (user, Dec 24): everything was merged into it, and every commit was rewritten with the user as author, so ids from before that evening are gone (a copy from before needs `git fetch`, then `git reset --hard origin/master`). The other branches are the user's to delete.

- **Next, only on the user's word:** fresh games on it (18 average ones were proposed; they use the plan's new week). Read them with `TAG=... python3 playtest/fleet_bosses.py average` and
  `playtest/grind.py`; watch Route 103, Winona, Juan and the League against `DESIGN.md`, "Win targets".
- **No machine plays now.** The twelve cloud sessions (Dark, Steel, Fairy, fleets 1 to 6, simulators A to C) are archived. All their games, tables and sim logs are merged here (`playtest/saved_runs`,
  `playtest/results/fleet`, `playtest/results/dec24/sim*.tar.gz`).
- **Their branches can go** (`claude/playtest-dark`, `-steel`, `-fairy`, `claude/playtest-fleet-1` to `-6`, `claude/sim-a`, `-b`, `-c`): a session may not delete branches (403), the user does it on GitHub.
- How such a fleet is run: `playtest/fleet.sh`, `playtest/batch.sh` (`TAG`, `STARTERS`, `LEVELS`, `TYPES`, `STOP_AT`), one branch a machine. Keep a machine awake by waiting on the process id.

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

## Traps

- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`); `playthrough.py` raises it.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 5 minutes, `check_server.py` 1. Run both after changing `play_tools.py` or `mcp_server.py`.
- To try a tool: `playtest/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.
- The two pilot runs began before runs got their own hour of the day: all their outdoor pictures are at night.

## Open with the user

- Leave Bloodmoon Ursaluna and Eternal Floette in the exchange list?
- Start 18 fresh average games on the new build?
- Known gap: battle animations are off in agent runs, so nobody sees those. Medicine inside the League sometimes fails
  for the agents' tool.
