# agents/players: AI players

Starts Claude sessions that play the game through the tools in `../mcp`, and looks after their games.
**Players cost tokens: none is started without the owner's word.**

| Script | What |
|---|---|
| `playthrough.py` | the launcher: starts a type's games, resumes them after a crash, collects reports (`--report`) |
| `batch.sh`, `fleet.sh`, `keep.sh` | many games on one machine, or one machine of a fleet |
| `interview.py` | a third party that asks the running players about bosses, party and fun, about a fight only if the running session played it (checked by `tests/play/check_play.py`, check_interview; `INTERVIEW=1` with `fleet.sh play`; `--once`: one round); answers in the run's `interview.md`, cost in `../results/interview_cost.csv` |
| `fleet_machine.md` | the brief of the cloud session that looks after one machine of a fleet |
| `backup.py save` / `restore` / `prune` | copy runs into `../saved_runs` (in git) and back onto a new machine; `prune` drops the pictures and talk of runs whose round has been read |
| `move_run.sh NAME` | put a run on the current build of the ROM |
| `talk.py RUN [FIRST LAST]` | read what a player said, called and got back |
| `lab.py`, `try_play.py` | try a tool on a copy of a run |
| `album.py` | sheets of everything the players saw, each thing once |
| `grind.py` | what a loss costs: levels and tries at each boss. The tag must be given: `TAG=r4e python3 agents/players/grind.py` |
| `bosses.py` | a fleet as it plays: every boss try with both teams and levels, win rates, the training a loss cost, the players' scores out of 10, and the species their teams were made of. The tag must be given: `bosses.py TAG` |
| `moves.py` | the moves the players' Pokémon used, counted from the battle text of a round's sessions (for the animation team). The tag must be given: `moves.py TAG` |
| `watch_usage.sh` | not in use: it only watches a tmux session named `agents`, which no script here starts, so it ends at once. The launcher makes games wait by itself (`HOLD_FIVE`, `HOLD_WEEK` in `playthrough.py`) |

How a player is briefed (what it sees, its temper, how it reports) is in `playthrough.py`, `RULES` and `TEMPERS`.
Commands: `docs/WORKFLOWS.md`, "Players".
