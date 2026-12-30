# A round's evidence manifest

The keys of a round's two files, `round.json` and `manifest.json`, in `agents/results/rounds/ROUND/`. They are
read from `agents/orchestrator/aggregate.py` and round 4's files (`r4`). What a round's evidence is and how it is
collected: [`WORKFLOWS.md`](../../WORKFLOWS.md), "A round's evidence". To check one:
[guide 13, verify a round's evidence](../how-to/13-verify-a-rounds-evidence.md).

## Look

Run at the repository's root. Both only read.

```
grep -e '"games"' -e '"jobs"' agents/results/rounds/r4/round.json
grep -e '^ "[a-z_]*":' agents/results/rounds/r4/manifest.json
```

The first prints the round's plan:

```
 "games": {"r4e": "every type with every starter", "r4f": "every type with every starter", "r4s": "one game a type"},
 "jobs": [],
```

The second prints one line for each top key (long lines cut at `...`):

```
 "round": "r4",
 "about": "Round 4 (Dec 27): ...",
 "written_by": "agents/orchestrator/aggregate.py, from the stored files; nothing here is a guess",
 "recorded": {
 "complete": "yes",
 "comparable": "unknown",
 "counts": {
 "missing": {
 "failed": {
 "faults": [],
 "gaps": [
 "games": [
 "jobs": []
```

`aggregate.py ROUND` without `--check` writes `manifest.json`, a stored result: collecting is the orchestrator's
step.

## `round.json`: the plan

The orchestrator writes it. "Read by" names functions of `aggregate.py`.

| Key | Holds | Read by |
|---|---|---|
| `round` | the round's name; it must be the folder's | `collect` |
| `about` | one text about the round | `collect` |
| `games` | for each tag: `every type with every starter`, `one game a type`, or a list of names | `planned_names` |
| `jobs` | the ids of the planned jobs | `jobs_of` |
| `machines` | the branches the round's players ran on; may be left out; anything but a list of names is refused (`recorded` has a key of the same name, a fact about the round) | `collect`, `tokens_of`, `tokens_from_branch` |
| `recorded` | `commit`, `rom_sha1`, `build`, `simulator`, `models`, `dates`, `machines`; a key not there is `unknown` | `collect` |

## `manifest.json`: top keys

| Key | Holds | Made by |
|---|---|---|
| `round`, `about`, `recorded` | from `round.json` | `collect` |
| `written_by` | the script's name | `collect` |
| `complete` | `yes` or `no`: nothing missing or failed, no fault, and the round plans something | `collect` |
| `comparable` | `yes`, `no` or `unknown`: one commit and one ROM for every game and job, the recorded ones where recorded; never `yes` while a planned game or job is missing, a simulator job's settings file names another ROM than its record, or such a file is a link or, by the record's `results`, swapped or gone | `collect` |
| `counts` | `games_planned`, `games_found`, `games_missing`, `games_failed`, `jobs_planned`, `jobs_missing`, `jobs_failed`, `answers`, `pictures`, `states` | `collect` |
| `missing` | `games` and `jobs`: planned and not there | `collect` |
| `failed` | `games` and `jobs`: there and not done | `collect` |
| `faults` | what contradicts the plan or a game's folder; a commit or ROM's hash that is neither 40 hex digits (the letters small) nor `unknown`; a run of the round that the table of games names more than once; a job's result file that is a link or reached through one, is not the one its record names, is not here though the record's `results` names it, or differs from the branch's under `--from-branch` ([`WORKFLOWS.md`](../../WORKFLOWS.md), "A round's evidence") | `collect`, `games_of`, `jobs_of`, `results_from_branch` |
| `gaps` | the facts no file records; why not comparable; each settings file that names another ROM than its job's record; simulator jobs of one setting that differ in configuration or ROM, or whose `sim` is `unknown`; the result files of a job whose newest record holds no `results`; what the token totals lack (machines, games and rows); about the caretakers: no file, a file that is no list or holds no row, a row that is not whole, is there twice, is of no family or names a machine the round's files do not, a machine without a row or that cannot be named | `collect`, `jobs_of`, `other_roms`, `setting_gaps`, `tokens_of`, `caretaker_rows` |
| `tokens` | `unit`; `players` and `interviewers`: weighted tokens by model family, or `unknown`; `caretakers`: the same from `caretakers.json`, or `unknown`; `total_without_caretakers`; `total_with_caretakers`, a number or `unknown` (there only with that file); `machines`: `players`, `interviewers` and, with the file, `caretakers` of each (a name can be `unknown`, or several joined with `and`); not there for a round stored before token rows were collected, unless it has a `caretakers.json` | `tokens_of`, `caretaker_rows` |
| `games` | one entry a game (below) | `game` |
| `jobs` | one entry a job (below) | `jobs_of` |

## A game in `games`

| Key | Holds | Taken from |
|---|---|---|
| `name`, `type`, `skill`, `starter`, `tag` | which game | the folder's name in `agents/saved_runs/` |
| `state`, `why`, `badges`, `travel` | where the game stands | the game's `status.json` |
| `type_in_status` | there only when `status.json` names another type | `status.json` |
| `commit`, `rom_sha1`, `model`, `effort`, `temper`, `slot`, `session_title`, `started`, `ended` | the game's facts, or `unknown`; `commit` and `rom_sha1` are kept as the file writes them, a fault or not | `status.json` |
| `report` | `play_hours`, `sessions`, `calls`, `ktokens`, `dollars`, `bugs`, `hints`, `trainer_losses`, or `unknown` | `agents/results/playthrough_runs.csv` |
| `report_lines` | there only when the table names the run more than once: the lines that name it; `report` is then `unknown` | `agents/results/playthrough_runs.csv` |
| `files.missing` | of `status.json`, `game.sav`, `journal.md`, `battles.csv`: not there or empty | the folder |
| `files.also` | which of `interview.md`, `bugs.md`, `hints.md`, `stops.log` are there | the folder |
| `files.pictures`, `files.answers` | how many | `shots/`, `interview.md` |

A game is done when its status says `done` and `files.missing` is empty.

## A job in `jobs`

| Key | Holds | Made by |
|---|---|---|
| `id` | the job's id | `jobs_of` |
| `state` | the newest try's state, or `missing`, or `not planned` | `jobs_of` |
| `tries` | each try: `try`, `state`, `exit_code`, `commit`, `rom_sha1`, `kind`, `slot`, `started`, `ended`, `minutes` | `tries_of` |
| `results` | each result file that is there and not in `missing_results`: `path`, `bytes`, `sha1` | `results_of` |
| `missing_results` | named by the command (or the settings file beside its `--out`), and not there, empty, unreadable, not a file of the job's own folder or not the file its record names | `results_of` |
| `sim` | there only when the newest record's command runs `sim.py`: for each run of its settings file `config`, `rom_sha1` and `setting` (of `mode`, `seed`, `skill`, `healed`, `teams`, `replay`, `after_loss`, `levels`, `levers` those the file holds); or `unknown` | `runs_in` |

A job is done when its newest record says `done` with exit code 0 and `missing_results` is empty. The records are
`jobs/ID/record-tryN.json` in the round's folder ([Lock and job states](lock-states.md), "`run_job.py`: what it
returns and writes"). Round 4 has no job.

`--from-branch` keeps the token rows of one branch in `tokens/NAME.json`: `branch`, `players` (rows of its table
of games, by column), `interviewers` (rows of its interviewer's table) and `unreadable` (where each row that is
not whole stands). Round 4 has no such file, and its stored manifest has no `tokens`.

The third file of round 4's folder, `interviews.json`, is not part of the manifest
([`WORKFLOWS.md`](../../WORKFLOWS.md), "A round's evidence").
