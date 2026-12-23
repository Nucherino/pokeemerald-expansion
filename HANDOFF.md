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

"Do the prep then run the two-play pilot": one Haiku run and one Sonnet (medium) run, same type and starter, **to
Badge 2**, on this machine, on the user's plan. The 54 runs, more machines and Sonnet as a checker each need a new yes.

## The pilot: done (Dec 23)

Both runs reached Badge 2; results and open faults are in `playtest/FINDINGS.md` (last section), ideas in `IDEAS.md`.
The runs are kept in `playtest/saved_runs/` (`backup.py restore`) and can be played on with a higher `--until`.
Next: the user's answer on a first batch of 18 Haiku games (one per type), three at a time. Nothing runs until then.

## Traps

- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`); `playthrough.py` raises it.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 5 minutes, `check_server.py` 1. Run both after changing `play_tools.py` or `mcp_server.py`.
- To try a tool: `playtest/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.
- The two pilot runs began before runs got their own hour of the day: all their outdoor pictures are at night.

## Open with the user

- Merge the branch into `monotype`?
- Leave Bloodmoon Ursaluna and Eternal Floette in the exchange list?
- The 54 runs, which model, and more machines (after the pilot).
- Known gap: battle animations are off in agent runs, so nobody sees those. Medicine inside the League sometimes fails
  for the agents' tool.
