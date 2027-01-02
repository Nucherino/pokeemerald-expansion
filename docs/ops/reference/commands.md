# The scripts' commands

This page is written by `agents/orchestrator/reference.py` from `agents/orchestrator/`, `agents/tickets/ticket.py`, `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py` and `agents/teams/worktree.sh` and is not edited by hand: change the source, then run `python3 agents/orchestrator/reference.py`.

This page lists what the scripts accept and is not a list of things to run: a command may write, start a job or cost tokens.

## `agents/orchestrator/agent_cost.py`

```text
python3 agents/orchestrator/agent_cost.py [FOLDER ...] [--session FILE] [--by-ticket] [--json] [--marks]
```

Options: `--session`, `--by-ticket`, `--json`, `--marks`.

## `agents/orchestrator/aggregate.py`

```text
python3 agents/orchestrator/aggregate.py ROUND                       writes agents/results/rounds/ROUND/manifest.json, prints the summary
python3 agents/orchestrator/aggregate.py ROUND --check               writes nothing; exit 1 unless the round is complete and shown comparable
python3 agents/orchestrator/aggregate.py ROUND --from-branch REF ... first copies the round's job records out of those branches (a machine
                                                                     pushes its records to its own branch), and the result files the records'
                                                                     commands name; a file that is here already is never overwritten
```

Options: `--check`, `--from-branch`.

## `agents/orchestrator/build_parts.py`

```text
python3 agents/orchestrator/build_parts.py publish --branch claude/build-slot-N --report FILE [--remote NAME]     on a builder's machine, at the end
python3 agents/orchestrator/build_parts.py list [--remote NAME]     on the orchestrator's machine: what each fetched branch holds
python3 agents/orchestrator/build_parts.py merge --into BRANCH REF ...     there too: the accepted ones, in the order given, into the landing branch
```

Options: `--branch`, `--report`, `--remote`, `--into`.

## `agents/orchestrator/check_config.py`

```text
Checks the settings of the agents' roles: python3 agents/orchestrator/check_config.py [ROOT] [--only RULE]
```

Options: `--only`.

## `agents/orchestrator/digest.py`

```text
Counts a round's interview answers: python3 agents/orchestrator/digest.py ROUND [--check]
```

Options: `--check`.

## `agents/orchestrator/draw.py`

```text
Who plays what in a fleet of 54 games: python3 agents/orchestrator/draw.py ROUND [--seed TEXT] [--out FILE]
                                         python3 agents/orchestrator/draw.py --check FILE
```

Options: `--seed`, `--out`, `--check`.

## `agents/orchestrator/gate_parts.py`

```text
python3 agents/orchestrator/gate_parts.py plan NAME N --commit SHA --base SHA --yes-date DAY --yes-words "..."
                                  [--first-slot S] [--built FOLDER] [--out FILE]     a plan of N jobs for scheduler.py add
python3 agents/orchestrator/gate_parts.py publish --branch claude/check-slot-N [--job ID] [--remote NAME]     on a check machine, after its job
python3 agents/orchestrator/gate_parts.py collect NAME --from REF ... [--base REF] [--parts N] [--round ROUND]     on the orchestrator's machine
```

Options: `--commit`, `--base`, `--yes-date`, `--yes-words`, `--first-slot`, `--built`, `--out`, `--branch`, `--job`, `--remote`, `--from`, `--parts`, `--round`.

## `agents/orchestrator/job_auth.py`

```text
python3 agents/orchestrator/job_auth.py play ID     the job's settings as NAME=value lines, or one line that says why not (exit 3)
python3 agents/orchestrator/job_auth.py list        the jobs `dev` has, and for each whether it could start here
```

Options: none.

## `agents/orchestrator/level_curve.py`

```text
The level a party reaches, stretch by stretch, from the game's own files: python3 agents/orchestrator/level_curve.py
```

Options: `--plan`, `--need`, `--shape`, `--gives`, `--at`, `--levels`, `--share`, `--sent`, `--roster`, `--growth`, `--boost`, `--yield`.

## `agents/orchestrator/locks.py`

```text
python3 agents/orchestrator/locks.py status                       what holds what on this machine
python3 agents/orchestrator/locks.py busy                         one line if something plays this checkout's ROM (app/Makefile asks)
python3 agents/orchestrator/locks.py run --job ID --kind KIND [--wait MINUTES] -- COMMAND ...
                                                                  takes the kind's locks, runs the command, frees them
```

Options: `--checkout`, `--job`, `--kind`, `--wait`.

## `agents/orchestrator/map_check.py`

```text
A map's doors, edges and paths, checked from the files: python3 agents/orchestrator/map_check.py [MAP ...] [--known]
```

Options: `--known`.

## `agents/orchestrator/map_sketch.py`

```text
Sketches a map that does not exist yet with the game's own tiles:
    python3 agents/orchestrator/map_sketch.py --tiles PRIMARY SECONDARY --out FILE.png
    python3 agents/orchestrator/map_sketch.py --plan PLAN [--out FILE.png] [--layout DIR]
```

Options: `--tiles`, `--plan`, `--out`, `--layout`.

## `agents/orchestrator/map_table.py`

```text
Every map in one table, and a map as a picture: python3 agents/orchestrator/map_table.py [--round ROUND] [--out FILE]
and: python3 agents/orchestrator/map_table.py --draw MAP --out FILE.png [--with-events] [--scale N]
```

Options: `--round`, `--out`, `--draw`, `--with-events`, `--scale`.

## `agents/orchestrator/pre_push.py`

```text
python3 agents/orchestrator/pre_push.py --list [--base REF]        the checks this change needs, and which path asked for each
python3 agents/orchestrator/pre_push.py [--base REF] [--only NAME] runs them (the tree must be committed); one record per check
python3 agents/orchestrator/pre_push.py --only NAME --part K/N [--base REF]   one of N shares of a check that has `parts`, with a record of its own
python3 agents/orchestrator/pre_push.py --without NAME [--base REF]   every needed check but that one, whose parts run elsewhere
python3 agents/orchestrator/pre_push.py --skip NAME --by WHO --why "..."   a second party leaves one check out for this commit
python3 agents/orchestrator/pre_push.py --approve NAME --by WHO --why "..." [--base REF]   a second party's word for the guarded files changed
python3 agents/orchestrator/pre_push.py --gate BASE TIP --ref REF [--remote NAME]   what .githooks/pre-push asks: may TIP go to REF? (exit 1: no)
```

Options: `--base`, `--list`, `--only`, `--part`, `--without`, `--skip`, `--approve`, `--by`, `--why`, `--gate`, `--ref`, `--remote`.

## `agents/orchestrator/raise_stretch.py`

```text
python3 agents/orchestrator/raise_stretch.py BOSS --leader LEVEL --add N [--also NAME ...] [--write]
```

Options: `--leader`, `--add`, `--also`, `--write`.

## `agents/orchestrator/reference.py`

```text
python3 agents/orchestrator/reference.py [ROOT]           writes the six pages
python3 agents/orchestrator/reference.py [ROOT] --check   writes nothing; exit 1 names each page that differs or is missing
```

Options: `--check`.

## `agents/orchestrator/research_check.py`

```text
Checks a proposal round's two lists and what its proposals cite: python3 agents/orchestrator/research_check.py FOLDER
```

Options: none.

## `agents/orchestrator/run_job.py`

```text
python3 agents/orchestrator/run_job.py ID --slot N     on a pool machine: the queue as the branch `dev` has it on GitHub
python3 agents/orchestrator/run_job.py ID --here       on the orchestrator's machine: this checkout's own queue
```

Options: `--slot`, `--here`.

## `agents/orchestrator/scheduler.py`

```text
python3 agents/orchestrator/scheduler.py status
python3 agents/orchestrator/scheduler.py add PLAN.json            jobs into the queue; a job that may not be queued refuses the whole file
python3 agents/orchestrator/scheduler.py plan --dry-run [--now T] which waiting job would go where now, what is held and why; writes nothing
python3 agents/orchestrator/scheduler.py plan [--now T]           the same, and records each job it gives a slot as assigned
python3 agents/orchestrator/scheduler.py event started|heartbeat|done|failed|slot-lost --job ID [--at T] [--reason WHY] [--session-ended] [--record FILE]
python3 agents/orchestrator/scheduler.py event withdrawn --job ID --reason TEXT [--at T] [--session-ended]   takes a job out of the queue for good
python3 agents/orchestrator/scheduler.py replay FILE              a made-up queue and a made-up day, with a made-up clock: prints every decision, writes nothing
python3 agents/orchestrator/scheduler.py authorize ID --branch B --date D --words "..." --expires E [--round ROUND] NAME=value ...
                                                                  a play job for `fleet.sh play JOB=ID`, written into authorized_jobs.json
                                                                  with a digest of it: a change afterwards asks for a new yes (job_auth.py)
```

Options: `--queue`, `--dry-run`, `--job`, `--slot`, `--reason`, `--session-ended`, `--record`, `--branch`, `--date`, `--words`, `--expires`, `--round`, `--now`, `--at`.

## `agents/orchestrator/seat_probe.py`

```text
python3 agents/orchestrator/seat_probe.py plan [--json]
python3 agents/orchestrator/seat_probe.py collect FOLDER --out DIR [--newest SEAT]
python3 agents/orchestrator/seat_probe.py check DIR
```

Options: `--json`, `--out`, `--newest`.

## `agents/orchestrator/sim_jobs.py`

```text
python3 agents/sim/calibration/plan.py … | python3 agents/orchestrator/sim_jobs.py - --round ROUND --commit SHA --rate N
python3 agents/orchestrator/sim_jobs.py FILE… --round ROUND --commit SHA --rate N [--minutes M] [--where pool|here]
                                        [--built FOLDER] [--yes-date DAY --yes-words "..." --yes-until DAY]
                                        [--out FILE] [--queue FILE] [--builds-on RESULT…]
python3 agents/orchestrator/sim_jobs.py --again --round ROUND --yes-date DAY --yes-words "..." --yes-until DAY
                                        [--out FILE] [--queue FILE]
```

Options: `--again`, `--round`, `--commit`, `--rate`, `--minutes`, `--where`, `--builds-on`, `--built`, `--yes-date`, `--yes-words`, `--yes-until`, `--out`, `--queue`.

## `agents/orchestrator/sprite_parts.py`

```text
Cuts named parts out of the game's pictures and lays out the sheet a map figure walks with:
    python3 agents/orchestrator/sprite_parts.py cut OUT [NAME...]
    python3 agents/orchestrator/sprite_parts.py walk FIGURE.png --like PATTERN --out FILE.png [--frames 3]
```

Options: `--like`, `--out`, `--frames`.

## `agents/orchestrator/style_kit.py`

```text
Measures the game's own pictures of people and holds a new one against them:
    python3 agents/orchestrator/style_kit.py measure [--check] [--out FILE.csv]
    python3 agents/orchestrator/style_kit.py score FILE --kind battle|map [--head X,Y,W,H] [--eyes X,Y,W,H]
    python3 agents/orchestrator/style_kit.py sheet OUT.png FILE... --beside NAME...
```

Options: `--check`, `--out`, `--kind`, `--head`, `--eyes`, `--beside`.

## `agents/orchestrator/team_digest.py`

```text
Sorts what a round's players left by team: python3 agents/orchestrator/team_digest.py ROUND [--team TEAM] [--out FOLDER]
```

Options: `--team`, `--out`.

## `agents/orchestrator/worktrees.py`

```text
python3 agents/orchestrator/worktrees.py [ROOT] [--no-size] [--limit-gb N]     every worktree and the free room
python3 agents/orchestrator/worktrees.py [ROOT] --dry-run [--with-runs]        what --remove-landed would do
python3 agents/orchestrator/worktrees.py [ROOT] --remove-landed [--with-runs]  removes the worktrees that can go
```

Options: `--remove-landed`, `--dry-run`, `--with-runs`, `--no-size`, `--limit-gb`.

## `agents/tickets/ticket.py`

```text
python3 agents/tickets/ticket.py new TEAM "Title" [--seen N] [--owner] [--size hard] [--priority high] [--by WHO]
python3 agents/tickets/ticket.py propose FILE          (files every proposal of one team's proposals file)
python3 agents/tickets/ticket.py set ID FIELD VALUE    (any field but id, team, status, resume, owner_yes; under a
                                                        recorded yes not title or tests, and paths only lose entries)
python3 agents/tickets/ticket.py yes ID DATE "WORDS"   (the owner's yes: its day and its words)
python3 agents/tickets/ticket.py unyes ID --why TEXT [--by WHO]   (takes a yes back: of a proposed or approved ticket,
                                                        which is proposed afterwards; the Log keeps the yes)
python3 agents/tickets/ticket.py move ID STATE [--by WHO] [--why TEXT] [--commit SHA]   (--commit: review, complete)
python3 agents/tickets/ticket.py log ID "TEXT" [--by WHO]   (one line in the ticket's Log: a builder's or a reviewer's report)
                                 [--verdict accept|fix|reject|ready|not-ready --commit SHA]   (a reviewer's or QA's word)
python3 agents/tickets/ticket.py section ID NAME "TEXT" [--by WHO]   (What, Expected outcome, Proposed change or
                                                        Accepted when of a ticket that is not yet approved;
                                                        refused under a recorded yes of the owner)
python3 agents/tickets/ticket.py check [--base COMMIT]   (tickets against the rules, board and closed list; changes nothing)
python3 agents/tickets/ticket.py board                 (check, then BOARD.md and CLOSED.md again)
```

Options: `--seen`, `--owner`, `--size`, `--priority`, `--by`, `--evidence`, `--why`, `--commit`, `--verdict`, `--base`.

## `tests/docs_check.py`

```text
Check that the documents name only files that exist, and commands that can run: python3 tests/docs_check.py
```

Options: `--since`.

## `tests/evidence_check.py`

```text
Check that stored evidence and the simulator's hashed files are unchanged: python3 tests/evidence_check.py
```

Options: none.

## `tests/tools_check.py`

```text
Checks of the tools that need no build and no emulator: python3 tests/tools_check.py
```

Options: none.

## `agents/teams/worktree.sh`

```text
A folder for one coder and one ticket:  sh agents/teams/worktree.sh UI-002  ->  ../wt/UI-002 on branch t/UI-002.
```

Options: none.
