# One machine of a fleet: the brief

The orchestrator starts one cloud session per machine and gives it this file with two things: the machine's `TYPES`
and the line that starts its games. The session looks after the machine; it does not play, does not change the game
or the tools, and does not open a pull request. Players cost tokens: a fleet starts only on the owner's word.

1. **Check the machine.** `git log --oneline -1` is the commit the orchestrator named, or a later one of `master`.
   Finish the build with `make -j4` (the machine's setup may have cut it short) and run `bash agents/mcp/setup.sh` if
   `agents/mcp/mgba/` is missing. Then `uv run tests/play/smoke.py TYPES` must pass for every starter.
2. **Start the games** with the line the orchestrator gave (it calls `sh agents/players/fleet.sh play`). It starts
   the games and a keeper that commits and pushes a backup to this session's branch every 15 minutes.
   `tail agents/results/batch.log` should show the sessions starting.
3. **Keep the machine awake until the games end.** Wait in a background command on the games
   (`while pgrep -f "playthrough.py .*--tag" > /dev/null; do sleep 60; done`, with the longest timeout allowed). When
   it ends or times out, look at `tail -n 5 agents/results/batch.log` and whether the keeper runs (`pgrep -f keep.sh`),
   then wait again. Keeper gone while games run:
   `ROUNDS=100 setsid nohup sh agents/players/keep.sh > agents/results/keep.log 2>&1 < /dev/null &`. Launcher dead
   with games unfinished: the starting line again (it resumes the games). A log line saying a game waits for the
   plan's window is normal: leave it. Never run `make` or anything else that rebuilds the ROM once games run. Keep
   your own turns short and few: do not read the players' talk or pictures.
4. **When every game has ended** (`done`, `stuck` or `parked` in the table of
   `uv run agents/players/playthrough.py --report`): run that report and `uv run agents/players/backup.py save`,
   make the album sheets of the players' Pokémon and bosses
   (`uv run agents/players/album.py --kinds front,back,evolve,dex,boss,levelup`; the machine the orchestrator names
   makes every kind) and add them with `git add -f agents/results/album`, commit everything under
   `agents/saved_runs` and `agents/results` (author: the author of `origin/master`'s last commit) and push it to
   this session's branch. Where the checkout holds saved games of an earlier round, name your own games to
   `backup.py save` and `album.py`. Then, unless the orchestrator said the round is collected from the branches, send
   ONE message to the session that created you
   (`send_message` with session_id `@parent`) with, for each game: type, starter, final state, Badges, hours of play,
   sessions, thousand tokens and dollars as the report shows them, and the branch's last commit. Do not start any
   game again.

Send an earlier message only if something is broken that you cannot put right: the build fails, the smoke test fails,
or no game starts. A message from the orchestrator may ask you to take tool fixes from `master` (a checkout of named
files, no rebuild, no stop of the games): do that and nothing more. The repository is public: nothing private in
commits.

## A machine with one game

The orchestrator may give only six words, for example `TYPE=FIRE STARTER=1 TRAVEL=explorer TAG=r4e MODEL=haiku
EFFORT=high`, and a commit. Then:

- The game's name is the type in lower case, `average`, the starter and the tag: `fire-average-1-r4e`.
- Step 1's smoke test is `uv run tests/play/smoke.py FIRE`.
- Step 2's start line, with the six words filled in:
  `TYPES="FIRE" MODEL=haiku EFFORT=high TAG=r4e LEVELS=average STARTERS="1" J=1 TRAVEL=explorer HOLD_FIVE=0.85 HOLD_WEEK=0.80 sh agents/players/fleet.sh play`.
  `tail agents/results/batch.log` should show one session starting.
- Step 4 names the game: `uv run agents/players/backup.py save fire-average-1-r4e` and
  `uv run agents/players/album.py --kinds front,back,evolve,dex,boss,levelup fire-average-1-r4e`; the commit's message
  is "Playtest: the game fire-average-1-r4e". Saved games of earlier rounds in the checkout are left alone.
- Such a round is collected from the branches: no message at the end. A message goes to the session that created you
  (`send_message`, session_id `@parent`) only when something is broken that you cannot put right.
