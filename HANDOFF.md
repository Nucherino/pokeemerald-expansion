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

## The pilot: go on with it

Runs `dragon-average-1-haiku` and `dragon-average-1-sonnet` (Dragon, Bagon). On a new machine:

```
make -j$(nproc)                                   # if the setup script didn't finish it; then git status
uv run playtest/backup.py restore                 # saved_runs/ -> runs/, from each run's last save in the game
uv run playtest/playthrough.py --report           # where they stand
```

Then each in the background, both at once (the same command resumes a run; it ends by itself at Badge 2):

```
uv run playtest/playthrough.py DRAGON --levels average --starters 1 --until 2 --sessions 60 -j 1 --model haiku  --effort low    --tag haiku
uv run playtest/playthrough.py DRAGON --levels average --starters 1 --until 2 --sessions 60 -j 1 --model sonnet --effort medium --tag sonnet
```

`python3 playtest/talk.py RUN -40` shows what a player is doing. While they play, every 15 minutes or so:
`uv run playtest/backup.py save && git add playtest/saved_runs && git commit && git push`.

### When both have Badge 2

1. `uv run playtest/playthrough.py --report` (calls, tokens, dollars, hints; writes `playtest/results/agent_reports.md`).
2. `uv run playtest/album.py dragon-average-1-haiku dragon-average-1-sonnet`, and look at **every** sheet in
   `playtest/results/album/`. Looked at so far (both runs to about 0:50 of play): boss, dex, front, map, menu, screen;
   no fault found. Still to look at: all text sheets, back, levelup, shop, and everything later.
3. Check each reported bug against the game's source before calling it one.
4. Write the results to `playtest/FINDINGS.md`, ideas to `IDEAS.md`; delete the two runs from `saved_runs/`; commit.
5. Tell the user, short: cost of each and of 54 full runs at that rate, how many games fit on one machine (4 cores;
   an emulator took 1 to 1.8 cores while it was busy, 50% of the machine with two), real against false reports, and
   whether Sonnet notices enough more to be worth it. Then ask about the 54 runs and more machines.

### Seen so far (03:05 on Dec 23)

- **Sonnet's run is done** (03:12): Badge 2 at 2:11 of play, 2 losses, $1.02, no hint asked; only Haiku's is left to resume.
  To check: its report that wild Pokemon in Granite Cave 1F (x16-26, y3-5) can't be walked to (the game, or `go`?).
- Price: Haiku about 1 cent a session of 40 turns, Sonnet 14 to 22 cents.
- Sonnet beat Roxanne on its second try at 1:07 of play (Dracovish from the exchange aide, moves chosen turn by turn).
  Haiku let `auto` play and needed four tries (1:46), after a lot of training.
- Both lost to Roxanne the first time with Dragon at Lv. 11 to 13. The user said not to worry about difficulty yet.
- Haiku got lost twice, a real hint for the quest log: before the first Badge it says only "ROXANNE's GYM is in
  RUSTBORO CITY", nothing about meeting the rival on Route 103 or seeing Dad in Petalburg, and the road is shut at both.
- Haiku's false reports: Petalburg's boy walking you back to the Gym (the game's own scene, twice) and "a Goomy turned
  into a Marill" (the `train` tool had beaten the Goomy; fixed).
- Sonnet's review of the first stretch: 3 of 5; the team building was fun, the training after the loss dragged.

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
