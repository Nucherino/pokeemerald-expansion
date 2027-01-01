# agents/: the AI teams and their tools

The game is tested, tuned and partly built by AI agents. This folder holds what they work with and what they produce.

| Folder | What |
|---|---|
| [`teams/`](teams/README.md) | the teams, their briefs, who does what, and the rules that keep the cost down. **Start here** |
| [`tickets/`](tickets/BOARD.md) | what the teams found: one file per ticket, and the board |
| `mcp/` | how an agent plays: `mcp_server.py` starts mGBA and offers the game as tools (look, walk, battle, buy...); `play_tools.py` and `play/` hold the tools of a whole game; `harness.lua` runs inside the emulator; `setup.sh` downloads mGBA |
| `players/` | starts and looks after players: `playthrough.py` (the launcher), `backup.py` (saves runs into git), `talk.py` (read what a player did), `lab.py` (try a tool on a copy of a run), `album.py` (sheets of everything players saw) |
| `sim/` | the balance simulator and tuning scripts: `sim.py` fights boss battles inside the ROM with no AI involved, `calibration/` sets the results against the owner's bands, `bands.py` against the targets before those, the rest move levels and teams |
| `orchestrator/` | the orchestrator's own scripts, with their tests in `tests/`: `check_config.py` (every role file in `.claude/agents/` withholds the tools that start cloud sessions and scheduled tasks; the line in a role file is a setting, and whether the runtime keeps to it is shown only by starting the role; and the role files, the launchers' own defaults and the role table agree with `agents/config/models.yaml`; and no project settings file, no head of a command or skill file under `.claude/` and no other tracked script it reads sets a model or an effort; and no tracked Python file or package outside `app/`, or directly in a folder of `app/` where the build runs a script, is named like a module of Python's standard library; and every role file and the teams guide hold the paragraph on commands that work through a folder), `seat_probe.py` (plans one probe of every seat that has a role file, turns the transcripts of the session that started them into a result with no id, path or exact model name in it, and judges a stored result against the day's settings; it starts no agent itself), `conf.py` (reads the settings files in `agents/config/`), `job_auth.py` (whether a play job may start its players here: only a job that `dev` authorizes, while `dev` also records an owner's spending approval that covers players), `pre_push.py` (the checks a change needs by its paths, from `agents/config/test-routing.yaml`; runs them and keeps a record of each; the hook `.githooks/pre-push` asks it before a push to `dev` or `master`), `gate_parts.py` (one check shared out over several machines: plans the queue's jobs, publishes a machine's records on its own branch, collects those the gate could count; it starts nothing) with `CHECKER.md` (the brief for a check machine), `build_parts.py` (publishes a builder's machine's commits with its report on its own branch, lists what those branches hold, and merges the accepted ones into a landing branch; it starts nothing) with `BUILDER.md` (the brief for a builder's machine), `aggregate.py` (one round's games and jobs into `agents/results/rounds/ROUND/manifest.json`: what is missing, failed or unknown is said, never guessed), `scheduler.py` (the queue: which waiting job would go to which slot, what is held and why; it decides and records, and starts nothing), `run_job.py` (runs one job of the queue on a machine after checking it is the queue's, whole, approved, of this commit and this ROM) with `WORKER.md` (the brief for a pool machine), `locks.py` (one job a group of run folders, the machine's emulators counted as each kind of job declares them, a time limit on waiting and on running, and a players job that lasts until its players have ended; `agents/config/resources.yaml` has the numbers), `digest.py` (counts a round's stored interview answers by Badge, type and theme, by the questions' words), `draw.py` (a seeded, balanced draw of temper and way of travel for a fleet's 54 games; `playthrough.py --draw FILE` plays from it), `agent_cost.py` (what a session cost, its own turns and each agent's, by agent or by ticket, read from the records the session leaves on the machine), `reference.py` (writes the six pages in `docs/ops/reference/` from the files that hold the facts, which it reads as text and never runs; a source whose tables it cannot read as it expects, such as a path heading of the risk register or a table of `ticket.py` that could be changed after its assignment, ends it with one line and no page; a script whose text alone cannot be read is only listed as such on the page of commands, and the pages are written, unless a page takes a table or a sentence from that script (`ticket.py`, `pre_push.py`, `locks.py`); with `--check` it writes nothing and names a page that differs or is missing); the folder's own list is `agents/orchestrator/README.md` |
| `config/` | the settings the orchestrator's scripts read: `models.yaml` (the seats in force: each one's model, effort and role file), `resources.yaml` (the pool, the kinds of job with the commands each may run, the locks' limits, the spending approval and what it covers), `test-routing.yaml` (which checks a changed path needs). Not in force, and read by no script: `questions.proposed.yaml` (twelve interview questions with a scale) |
| `saved_runs/` | the games of one round of players: round 4 (126 games). Round 5's games are not in it, only the tables made from them in `results/`. Earlier rounds' games and tables are in git history; what each brought stays in `results/rounds.md`. Per game: its save, the saves of its reports' moments, its notes, reports and battles. A new machine restores them with `backup.py restore` |
| `results/` | what rounds and simulations left: `agent_reports.md` (what players filed) and `gym_attempts.md` (team and level at every boss), up to round 4; `bosses_r4`, `teams_r4` and `moves_r4` (win rates, teams and moves of round 4) and `bosses_r5b` and `teams_r5b` (of round 5); the simulator's results and reports (`sim/README.md`); and `rounds.md` (what every round cost and brought) |
| `work/` | a running round's working papers (the campaign brief, the source and rights lists, audits, research, reviews); the orchestrator moves them to `results/` when the round ends (`agents/teams/README.md`, "A proposal round") |
| `runs/`, `mcp/mgba/` | working folders, not in git |

The agents' roles (model, effort, limits) are defined in [`../.claude/agents/`](../.claude/agents); the project's own
MCP server is declared in [`../.mcp.json`](../.mcp.json).

## How an agent plays

```
player (Claude, started by players/playthrough.py)
   │  MCP tools: state, look, go, battle, catch, buy, bug ...
mcp/mcp_server.py + play_tools.py, play/   one per player; keeps the run's books in runs/NAME/
   │  a socket, text commands
mcp/harness.lua                        inside mGBA: reads memory, presses buttons
   │
app/pokeemerald.gba                    each run keeps its own copy of the ROM
```

A player sees what a person would: a picture of each new place, the quest log's line, its own notes. It reports with
the `bug` tool (bug, issue, idea, ui, review); `playthrough.py --report` collects the reports, a team lead proposes
tickets from them, and the orchestrator files those.

Commands for all of this: [`docs/WORKFLOWS.md`](../docs/WORKFLOWS.md).
