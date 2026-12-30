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
| `recorded` | `commit`, `rom_sha1`, `build`, `simulator`, `models`, `dates`, `machines`; a key not there is `unknown` | `collect` |

## `manifest.json`: top keys

| Key | Holds | Made by |
|---|---|---|
| `round`, `about`, `recorded` | from `round.json` | `collect` |
| `written_by` | the script's name | `collect` |
| `complete` | `yes` or `no`: nothing missing or failed, no fault, and the round plans something | `collect` |
| `comparable` | `yes`, `no` or `unknown`: one commit and one ROM for every game and job, the recorded ones where recorded; never `yes` while a planned game or job is missing | `collect` |
| `counts` | `games_planned`, `games_found`, `games_missing`, `games_failed`, `jobs_planned`, `jobs_missing`, `jobs_failed`, `answers`, `pictures`, `states` | `collect` |
| `missing` | `games` and `jobs`: planned and not there | `collect` |
| `failed` | `games` and `jobs`: there and not done | `collect` |
| `faults` | what contradicts the plan or a game's folder; a commit or ROM's hash that is neither 40 hex digits nor `unknown`; a run of the round that the table of games names more than once | `collect`, `games_of` |
| `gaps` | the facts no file records, and why not comparable | `collect` |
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
| `results` | each result file there: `path`, `bytes`, `sha1` | `results_of` |
| `missing_results` | named by the command, and not there, empty or outside the job's folder | `results_of` |

A job is done when its newest record says `done` with exit code 0 and no result file is missing. The records are
`jobs/ID/record-tryN.json` in the round's folder ([Lock and job states](lock-states.md), "`run_job.py`: what it
returns and writes"). Round 4 has no job.

The third file of round 4's folder, `interviews.json`, is not part of the manifest
([`WORKFLOWS.md`](../../WORKFLOWS.md), "A round's evidence").
