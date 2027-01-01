# The orchestrator's scripts

What each file is for, one line each. The commands, with what they print and refuse, are in
[`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md) ("Which checks for which change", "Jobs and locks"); each script's
first lines say the rest. None of them starts a cloud session; `run_job.py` runs
what the queue holds and the owner approved, players included. The settings they read are in `agents/config/`.

`gate_parts.py collect` copies a failed part's record too, but no record that the gate could not count. It never
deletes a file and never writes over one that differs.

A later record of the same name (`NAME.part-K-of-N.run-2.json`, `build.run-2.json`) is read as the gate reads it, the
highest number first: `publish` and `collect` take a part's, `plan` and `collect` read the newest build record, and
`collect --round` prints the events of each job's last try. Each of the gate's reasons says beside its text what it
is (the check, the part and a kind: `Problem` in `pre_push.py`), and `collect` sorts them by that, not by the wording.
Its last line names every record that was asked for and not copied.

A failed part is not run again on a check machine for the same merge commit. The orchestrator does one of two things:
- it runs that one part on its own machine for the same commit, with no change of the queue: it takes the failed
  record that `collect` copied out by hand, then runs
  `python3 agents/orchestrator/pre_push.py --base BASE --only NAME --part K/N`. The file is the part's newest record,
  the one the output names: `agents/results/checks/COMMIT/NAME.part-K-of-N.json`, or a numbered one
  (`NAME.part-K-of-N.run-2.json` and so on). Taking it out makes the record before it, when one lies beside it, the
  newest again: if that one is a pass the gate would count, it counts again and the failure is gone without a new run,
  and when that pass is committed the command answers `not run` and runs nothing. That is so at once when the failed
  record was never committed; when it was, only once its removal is committed, because the gate and `pre_push.py`
  read the commit. So the file is taken out only to run that part again, never to let an older record count. Where
  the record before it passed, it is not taken out: commit the failed record, then run the command, which writes the
  next number beside it (the note that `collect` prints says so);
- when the failure is a real fault of the candidate, it fixes the candidate: a new commit, a new plan, new jobs.
  Before that it gives the queue the records of the old jobs, or their slots stay in use (`docs/WORKFLOWS.md`,
  "When the candidate is given up").

The queue stops a failed part at once and does not offer it again (its kind has `retries: 0`). To have it run on a
check machine after all takes a new plan with new jobs, a new merge commit and every check again.

| File | What it is for |
|---|---|
| `pre_push.py` | the checks a change needs, their runs and records, and the gate the push hook asks |
| `gate_parts.py` | one check on several machines: plans the queue's jobs, publishes a machine's records, collects them |
| `build_parts.py` | builders on machines of their own: publishes a machine's commits with its report, lists what the machines' branches hold, merges the accepted ones into a landing branch and stops at a conflict |
| `scheduler.py` | the queue: which waiting job may go to which slot, what is held and why; it decides and records |
| `sim_jobs.py` | the planner's `sim.py` lines as a plan of `sim-share` jobs for `scheduler.py add`; it starts nothing. By the owner's rule every simulation is a job of the queue: `docs/WORKFLOWS.md`, "Balance" |
| `run_job.py` | runs one job of the queue on a machine, after checking that it is the queue's and of this commit and ROM |
| `locks.py` | one job a group of run folders, the machine's emulators counted, limits on waiting and on running |
| `job_auth.py` | whether a play job may start players here, and what the spending approval covers |
| `check_config.py` | the role files, the launchers and the teams guide say what `agents/config/models.yaml` says, and no project settings file, no head of a command or skill file under `.claude/` and no other tracked script it reads sets a model or an effort; and no tracked Python file or package outside `app/`, or directly in a folder of `app/` where the build runs a script, is named like a module of Python's standard library; and every role file and the teams guide hold the paragraph on commands that work through a folder |
| `conf.py` | reads the settings files (a small, strict part of YAML) |
| `aggregate.py` | one round's games and jobs into its `manifest.json`; what is missing is said, not guessed |
| `digest.py` | counts a round's stored interview answers and, for every round but `r4`, lists by theme those not marked second-hand |
| `team_digest.py` | what a round's players left, sorted by team, and what no game met; `--team TEAM` one team's entries, `--out FOLDER` writes `teams.json` |
| `map_table.py` | every map in one table (`--round ROUND` adds in how many games a player's call ended there), and `--draw MAP --out FILE.png` one map as a picture; it only reads |
| `map_sketch.py` | a map that does not exist yet: `--tiles PRIMARY SECONDARY --out FILE.png` shows the two tilesets' metatiles with their numbers, `--plan PLAN` draws a plan written as text (`--out`) and writes `map.bin` and `border.bin` outside `app/` (`--layout DIR`); it only reads the game |
| `map_check.py` | a map's doors, edges, people, things, items and paths, checked from the files: `[MAP ...]` for some maps (with what needs a field move, what is not judged and how its ways in are grouped), `--known` adds the base game's listed oddities; it only reads and is no check of the push gate |
| `style_kit.py` | the Art team's yardstick: `measure` writes [`art-measures.csv`](../teams/art-measures.csv) from the pictures of the game's Leaders, Elite Four and Champion (`--check`: does it still fit them), `score FILE --kind battle\|map` checks a new picture's format and names each measure outside the game's range, `sheet OUT FILE... --beside NAME...` draws it beside theirs; a picture can pass every measure and be dull: life, the right person and a prop that reads are not judged; it only reads the game |
| `sprite_parts.py` | `cut OUT [NAME...]` cuts the heads, eyes, hands and poses named in [`art-parts.csv`](../teams/art-parts.csv) out of the game's pictures, with one sheet of them all; `walk FIGURE --like PATTERN --out FILE` lays out the walking sheet of a map figure and says which frames are still to be drawn; it only reads the game |
| `level_curve.py` | the level a team of six and a roster reach at each boss, worked out from the game's files; `--plan FILE` adds stretches, `--need LEVEL` says how many more trainers before the League; a model, it only reads |
| `raise_stretch.py` | `BOSS --leader LEVEL --add N` prints one stretch's trainers (`level_curve.py`'s) with their old and new levels; `--write` changes those `Level:` lines of `trainers.party`; `--also NAME` adds one it leaves out; every real use is a balance change and needs the owner's yes |
| `research_check.py` | a proposal round's source and rights lists, and what its proposals cite and use; it only reads |
| `draw.py` | the seeded draw of temper and way of travel for a fleet's games |
| `agent_cost.py` | what a session and its agents cost, from the records the session leaves on the machine |
| `seat_probe.py` | plans and judges one probe of every seat |
| `reference.py` | writes the pages of `docs/ops/reference/` from the files that hold the facts; `--check` writes nothing and names a page that differs or is missing |
| `authorized_jobs.json` | the play jobs the owner approved (`scheduler.py authorize` writes it) |
| `WORKER.md` | the brief of a pool machine that runs one job |
| `CHECKER.md` | the brief of a check machine that is kept for several parts of a check |
| `BUILDER.md` | the brief of a builder's machine: one ticket, its tests, its reviewer, one branch |
| `workflows/` | `proposal-round.js`, for the orchestrator's Workflow tool, runs one step of a proposal round; `after_accept.py` (with `merge_ticket.py` and `diff_check.py`) takes a ticket from its reviewer's accept to `review`, and from QA's `ready` to `complete`; `sets_check.py` checks the two sets of documents ([its guide](workflows/README.md)) |
| `tests/` | their tests: `python3 -m unittest discover -s agents/orchestrator/tests` |
