# One machine of a fleet: the brief

The orchestrator starts one cloud session per machine and gives it this file with two things: the machine's `TYPES`
and the line that starts its games. The session looks after the machine; it does not play, does not change the game
or the tools, and does not open a pull request. Players cost tokens: a fleet starts only on the owner's word.

It never calls a tool that sends a message (`send_message` or any other), to the orchestrator or to anyone: such a
message waits in the machine's own session for a permission that only the owner can give, and arrives only when the
owner has given it. It calls no tool of the session's connector at all (the tools whose names begin
`mcp__claude-code-remote__`: to send a message, to stop, end, start, list or read a session, to make a schedule, to
change an environment), with any argument, also not to try one: on check machines a call that sends a message and
one that stops a session were seen to wait in the machine's own session for a person's approval, and the machine
does nothing from then on (the other kinds were not tried). The branch it pushes is its report. Where this brief
says to report something, say it here in your own session, sent to nobody, and then do what that sentence says
next. Where that is to stop or to wait, make the report the last words of your turn and end the turn. Do not end
your session yourself.

1. **Check the machine.** `git log --oneline -1` is the commit the orchestrator named, or a later one of `master`.
   Finish the build with `make -j4` (the machine's setup may have cut it short) and run `bash agents/mcp/setup.sh`
   if `agents/mcp/mgba/` is missing. Then `uv run tests/play/smoke.py TYPES` must pass for every starter.
2. **Start the games.** Where this machine takes over the games of one that was replaced, first put them back, in a
   command of its own: `uv run agents/players/backup.py restore NAME…`, with the names of their folders in
   `agents/saved_runs/`. Where the checkout holds those folders, the launcher starts nothing without that
   (`nothing is started:` in `agents/results/batch.log`), the line ends with 4 and the job gets no second try. Then
   start them with the line the orchestrator gave: `agents/players/fleet.sh play JOB=ID`, one word and nothing
   else. Run it exactly as written and alone: one command, nothing before it, nothing chained after it. The
   repository's `.claude/settings.json` lets no command run without a question (the owner's yes of Dec 30), so
   whether you are asked first depends on what the repository does not hold: the machine's own
   `settings.local.json` in `.claude/`, your user's own settings and your session's permission mode (what a fleet's
   cloud machine is asked: [UNVERIFIED]). When the answer is no, or none comes, report that and stop. The line
   starts players only for a job the orchestrator has authorized on `dev`, of this commit and this ROM; when it
   answers `no players`, report that line and stop: do not start the games any other way. A line that ends with a
   failure started no games, or its launcher is already gone: report its last lines and stop. Do not run it again:
   the queue gives a failed players job no second try, and the orchestrator looks before anything is started again.
   One case differs: with `already running with tag TAG` (it ends with 1), a launcher of that tag runs. Start
   nothing more, report the lines and go on looking after its games (step 3). And one more: where
   `NOT PLAYED under this job` stands in `batch.log` for every game of the line that is not over, the launcher
   ended because it may play none of them. Do not run the line again and move no game; run your other lines, go on
   looking after the games that run, and name the refused ones as step 4 says. A line that works starts the games
   and a keeper that commits the backup and the reports, and nothing else, and pushes this session's branch every
   15 minutes. In a second command, `tail agents/results/batch.log` should show the sessions starting.
3. **Keep the machine awake until the games end.** Wait in a background command on the games
   (`while pgrep -f "playthrough.py .*--tag" > /dev/null; do sleep 60; done`, with the timeout set to 7200000 milliseconds (two hours, the longest allowed)).
   When it ends or times out, look at `tail -n 5 agents/results/batch.log`, whether the keeper runs
   (`pgrep -f keep.sh`), whether `agents/results/` holds `backup-failed.log` and what
   `grep 'NOT backed up' agents/results/batch.log` and `grep 'NOT PLAYED under this job' agents/results/batch.log`
   find, then wait again. `backup-failed.log` means a backup did not reach GitHub: report its line and go on; the
   keeper's next round that works removes it. A `NOT backed up` line means the launcher did not write a game over
   its saved copy: report the line and go on. Keeper gone while games run: look at
   `tail -n 5 agents/results/keep.log`. With `NO BACKUP` there, the checkout is on `dev`, on `master` or on no
   branch, and a new keeper refuses too: report the line, start none and go on looking after the games. Else start
   one: `ROUNDS=100 setsid nohup sh agents/players/keep.sh > agents/results/keep.log 2>&1 < /dev/null &`. Launcher
   dead with games unfinished (a game that `batch.log` calls `NOT PLAYED under this job` does not count: step 4):
   do not run the starting line again. A player's session that the launcher left may still run. A launcher in this
   checkout skips its game, but one in another checkout or on another machine does not see it, and a second session
   on a game is paid too. No command of the repository lists these sessions, so report it, with the last lines of
   `batch.log`, and wait. A log line saying a game waits for the plan's window is normal: leave it. Where the
   orchestrator's line says `INTERVIEW=1`, one interviewer a machine runs beside the keeper (`interview.py`; its
   log is `interview.log` beside `batch.log`): it asks the players questions and ends with the games. An
   interviewer that is gone while games run: report it, start nothing (it costs tokens) and go on looking after the
   games. While its launcher lives, the starting line brings no interviewer and no keeper back: it ends with
   `batch.sh`'s refusal. Never run `make` or anything else that rebuilds the ROM once games run. Keep your own
   turns short and few: do not read the players' talk or pictures.
4. **When every game has ended** (`done`, `stuck`, `spent` or `parked` in the table of
   `uv run agents/players/playthrough.py --report`; a game for which `agents/results/batch.log` says
   `NOT PLAYED under this job` counts as ended too, though the table leaves it as it was, usually `playing`: do not
   move it and do not start it, whatever the line proposes, for that is the orchestrator's to decide, and name it
   with that line in your last report): run that report and `uv run agents/players/backup.py save`, make the album
   sheets of the players' Pokémon and bosses
   (`uv run agents/players/album.py --kinds front,back,evolve,dex,boss,levelup`; the machine the orchestrator names
   makes every kind) and add them with `git add -f agents/results/album`, commit everything under
   `agents/saved_runs` and `agents/results` (author: the author of `origin/master`'s last commit) and push it to
   this session's branch. A `NOT saved` line of `backup.py save` (it then ends with 1) names a run that it did not
   write over its saved game; the other runs are saved. Go on with this step and give that line in your last
   report. Where the checkout holds saved games of an earlier round, name your own games to `backup.py save` and
   `album.py`. Then say how the games ended, here in your own session, sent to nobody, as the last words of your
   turn: for each game, type, starter, final state, Badges, hours of play, sessions, thousand tokens and dollars as
   the report shows them, and the branch's last commit. Then end your turn and wait. Do not start any game again.

Before the games end, report whatever is broken that you cannot put right. When the build fails, the smoke test
fails or no game starts, report the command and its last lines and stop: start no game. A message from the
orchestrator may ask you to take tool fixes from `master` (a checkout of named files, no rebuild, no stop of the
games): do that and nothing more. The repository is public: nothing private in commits.

## A machine with several start lines

How many cloud machines run at one time is in `agents/config/resources.yaml`: `pool` (`slots`) and `spending` (the
owner's approval and what it covers). A large round puts several games on a machine: the orchestrator gives a type
and several start lines, each with its own `TAG` (and its own `TRAVEL`, model or starters). Then:

- Step 1's smoke test is `uv run tests/play/smoke.py TYPE`.
- Step 2: run the lines one after the other. A line is refused only while a launcher with the same `TAG` runs; one
  keeper serves them all. `tail -n 30 agents/results/batch.log` should show one session starting for every game.
- A game's name is the type in lower case, `average`, the starter and its line's tag: `fire-average-1-r4e`.
- Step 3: a launcher that died with games unfinished is not started again: report it, with its line's `TAG`, and go
  on looking after the other lines' games.
- Step 4 waits for every game of every line and names them all to `backup.py save` and `album.py`; the commit's
  message is "Playtest: the games of TYPE". Saved games of earlier rounds in the checkout are left alone.
