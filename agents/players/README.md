# agents/players: AI players

Starts Claude sessions that play the game through the tools in `../mcp`, and looks after their games.
**Players cost tokens: none is started without the owner's word.**

| Script | What |
|---|---|
| `playthrough.py` | the launcher: starts a type's games, resumes them after a crash, collects reports (`--report`); `--draw FILE` takes each game's temper and way of travel from a draw; a start names `--model` and `--starters` |
| `batch.sh`, `fleet.sh`, `keep.sh` | many games on one machine, or one machine of a fleet (`batch.sh DRAW=FILE` is `--draw`); `batch.sh` starts nothing without `MODEL` and `STARTERS`, and `END_BADGE=N` (1 to 8) ends its games at N Badges; `keep.sh` commits and pushes the backup and the reports while the games run |
| `interview.py` | a third party that asks the running players one question at a time, on eight topics in turn (below), about a fight only if the running session played it (checked by `tests/play/check_play.py`, check_interview; `INTERVIEW=1` with `fleet.sh play`; `--once`: one round); answers in the run's `interview.md`, cost in `../results/interview_cost.csv` |
| `fleet_machine.md` | the brief of the cloud session that looks after one machine of a fleet |
| `backup.py save` / `restore` / `prune` | copy runs into `../saved_runs` (in git) and back onto a new machine; `save` leaves a saved game as it is when the run fails a check against it (which checks, and their limit: `docs/WORKFLOWS.md`, "Players"); `prune` drops the pictures and talk of runs whose round has been read |
| `move_run.sh NAME` | put a run on the current build of the ROM |
| `talk.py RUN [FIRST LAST]` | read what a player said, called and got back |
| `lab.py`, `try_play.py` | try a tool on a copy of a run |
| `album.py` | sheets of everything the players saw, each thing once |
| `grind.py` | what a loss costs: levels and tries at each boss. The tag must be given: `TAG=r4e python3 agents/players/grind.py` |
| `bosses.py` | a fleet as it plays: every boss try with both teams and levels, win rates, the training a loss cost, the players' scores out of 10, and the species their teams were made of. The tag must be given: `bosses.py TAG` |
| `moves.py` | the moves the players' Pokémon used, counted from the battle text of a round's sessions (for the animation team). The tag must be given: `moves.py TAG` |
| `watch_usage.sh` | not in use: it only watches a tmux session named `agents`, which no script here starts, so it ends at once. The launcher makes games wait by itself (`HOLD_FIVE`, `HOLD_WEEK` in `playthrough.py`) |

How a player is briefed (what it sees, its temper, how it reports) is in `playthrough.py`, `RULES` and `TEMPERS`.

**The interviewer's topics** (`interview.py`, `TOPICS`). A question is on one topic and begins with its opener.
The owner saw this list on Dec 31, 2026 and chose all eight in turn
([the audit's ledger](../results/audit-dec30/ledger.md), row O90).

| Topic | A question begins with | Teams that read the answers |
|---|---|---|
| `fight` | "About the fight:" | balance |
| `team` | "About your team:" | balance |
| `training` | "About training:" | balance |
| `story` | "About the story:" | story |
| `words` | "About the words:" | text |
| `places` | "About the places:" | maps |
| `pace` | "About the pace:" | balance, story |
| `looks` | "About what you saw:" | sprites, ui, maps |

**How often a game is asked.** While a launcher runs, the script looks at the runs every minute; a look reads files and
costs nothing. A call is paid only for the runs that are due: a session runs, no question waits, there is a boss fight, a
Badge or 40 minutes of play since the last question, and `EVERY` minutes (20 unless named) have gone since the last call
that held the run, whatever came of it. So a game's first question comes at the look after it has something to tell, and
a long game is asked at most three times an hour at 20 minutes. A script started again goes by the time of
`ask.last.json`; where there is none (no question was written, or the launcher removed it) the run has no pause. The pause
holds with `--once` too: a run asked less than `EVERY` minutes ago is not asked. Between two sessions a run is not asked
at all.

The script chooses the topic, the interviewer only the words, except where the round's `questions.csv` holds a question on
that topic that the run has not answered: then that one is asked, word for word after the opener. It takes the topic
the run has been asked least often: the answered questions in `interview.md`, plus those skipped while the script runs.
A tie goes to the first from a start row that each run has by its name. `fight` can be asked only of a boss fight the
running session played since the last question, `looks` only when it was shown pictures since then. A question that does
not begin with its topic's opener, or asks nothing after it, is not asked, and an answer
that leaves a run out, gives it no text or holds no JSON counts as a skipped question too.

A question is for the session it was asked for: one that has ended when the answer arrives gets none, and the launcher
removes a question still waiting when the next session begins, so that the run is due again (when the `EVERY` minutes are
over). The pictures shown are
listed in the run's `shown.csv` (`../mcp/play_tools.py` writes it, `interview.py` reads it; a stored game does not keep
it). It is written before the reply that carries them, the last the server can do: a reply that is lost leaves at most its
own pictures of a session that has ended, and a question on looks never passes to another session.

**A draw** (`python3 agents/orchestrator/draw.py ROUND --out FILE`) names every game's temper and way of travel; a game
it does not name (another type, starter or level) is refused before any player starts. Without one they follow from type
and starter, and `TRAVEL`. A game resumed without its draw is played by that rule again, and its temper is then `unknown`.
`batch.sh` takes a draw as a word of its line (`agents/players/batch.sh DRAW=FILE`) and never from the environment.
It has the launcher read the draw before it starts anything, so a refused draw is said where the line was typed.

**A game's facts** are in its `status.json`, for games started from now on: `commit` (the checkout's at its start;
`unknown` with uncommitted changes in the game or the tools), `rom_sha1` (of the game's own copy), `model`, `effort`,
`temper`, `slot` and `session_title` (`SLOT`, `SESSION_TITLE`: one line of letters, digits, spaces and `. _ -`; a value
with a slash or an `@`, or with what looks like a session's id, is `unknown`), `started` and, once it is done,
stuck or spent (its sessions used the tokens one game may use), `ended` (UTC). A resumed game keeps its `started`;
a model, effort, temper or ROM that changed since becomes `unknown`. The facts reach `status.json` when the first
session ends.
For a changed ROM, `rom_sha1_begun` and `rom_sha1_playing` hold the two sha1s, and the report (`--report`) names
the game: while they differ, and apart from those once it is back on the ROM it began on. Where the ROM a game began
with was never written down, as in a game from before these facts, `rom_sha1_begun` is `unknown` and the report does
not name the game.

**Under a job** a game plays on the job's ROM or not at all. `fleet.sh play` hands the launcher the sha1 of the ROM
that the job names (`JOB_ROM`), and before it plays a game that has begun it looks at the game's own copy, `game.gba`,
and at the ROM the game began with, where that was written down. Where the launcher has no facts file of the game (a
game put back from `saved_runs/`, or one from before these facts), the ROM it was last played on counts too: a
restored game has a fresh copy of the built ROM whatever it was played on. A game with no ROM written down is judged by
its copy alone, and the launcher's line says so. A refused game gets no session: one line says `NOT PLAYED under this
job` with both sha1s, the other games go on, and the launcher says the line again when it ends. Where only the copy is
on another ROM, `sh agents/players/move_run.sh NAME` moves it (only while nobody plays it). Where the record names
another ROM, moving changes nothing: the game starts again as a new game under a new `--tag`, or is left out of the
round. A game that is over (done, stuck, spent, parked) is not looked at. A start by hand has no `JOB_ROM` and plays
on as before.

**After a restore** the facts are the restored game's: `backup.py restore` removes what a start by mistake left of them
in `agents/runs/NAME.sessions/facts`, and the launcher takes them from the restored `status.json`. It leaves the logs
and the token total there. A saved game whose `status.json` has no facts yet gets none.

**A save from after each Badge** is kept in the run's `badges/`, and `backup.py` stores it with the game. The launcher
looks every 30 seconds and when a session ends; when the game's save holds a Badge that no kept one holds, it copies
the save. It reads the Badges and the play time in the save itself, by the game's own ROM, and leaves a save that is
being written for the next look. The file's name says how many Badges are in it, its play time in seconds and the
sha1 of the ROM the game played when it was kept. A kept save is never written over. `badges/list.json` names for
each Badge the first save that holds it: two Badges won between two saves in the game have the same one, and a Badge
after which the game was not saved has `null` (as can be the last one of a game its job ends at a Badge). A copy that
fails is one line in the launcher's output, and the session goes on. **The saves are only kept: no script starts a
game from one.** Whether one ever may is the owner's decision after the next play round.

Commands: `docs/WORKFLOWS.md`, "Players".
