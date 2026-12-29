# Architecture audit, Dec 29: what exists, what the owner's new brief needs, in what order

For the owner and for the session that builds it. On Dec 29 the owner gave a new brief for how the project is run:
four teams (balance, player experience, art, engineering), a documentation specialist and an independent checker, one
queue of tickets, eighteen machines used as one pool, tests chosen by what a change touches, and one folder of
evidence per round. Its first step is this audit: look at everything that exists before anything is rebuilt.

**Nothing in the game or the tools was changed for this audit.** Touched: this new file; `docs/HANDOFF.md` (a note
on the audit, and one stale line put right, K18); `docs/README.md` (a row that points here).

How to read it. A plain sentence was read in the code or run on this machine. "Documented" means a document says
so and it was not measured again. "Not verified" means it could not be checked from here. Three words are kept
apart: the **brief** is the owner's text of Dec 29; the **plan of work** is section 15; the **allowance** is what
the subscription lets the project use in five hours and in a week.

## 1. The result on one screen

- **The base is sound and stays.** The ROM on this machine is the one the handoff names, and a build from clean in
  a second copy gave the same bytes. 5,833 unit tests pass and none fails; the smoke test passes 55 of 55; the
  calibration reports still say what their fights say (section 2). No simulator code touches accuracy, critical
  hits or damage rolls (section 5, question 9).
- **What exists is tools and briefs. What is missing is the machinery between them** (section 7): no scheduler, no
  queue of jobs, no lock, no gate before a push, no reviewer or tester besides the orchestrator (who also builds
  some changes itself), no folder per round, and no record of which game was played on which build by which model.
- **The rule files are behind the code.** `CLAUDE.md`, the role files and the team briefs have not changed since
  before the 27-band method. 24 places were found where a document and the code, or two documents, disagree, and
  seven where the brief and the standing rules disagree (section 8).
- **The eighteen machines are not standing machines, and nothing runs by itself.** They are cloud sessions that
  the orchestrator starts, four cores each. Machines start, get new work and are restarted only while a session of
  the orchestrator is awake, and every waking costs tokens. About 19 sessions run at once (section 13).
- **GitHub's checks have not run since Dec 25.** The last two runs failed at the documents check, which passes
  today. Since then the check set before a push to `master` has been run by hand, mostly on cloud sessions, which
  costs tokens each time.
- **Round 5's saved games are gone from GitHub.** The tables made from them are kept. If the owner has no copy,
  they are lost (T15, decision D8).
- **Five decisions are the owner's before the rebuild starts**, and four smaller ones can follow (section 17).

## 2. How the audit was made, and what was run

Eight areas were each read by one reader: roles and rules, players, the emulator tools, the simulator, the
calibration method, tickets and results, tests and the checks on GitHub, the documents. Each reader's findings then
went to a second agent that had not seen the reader's reasoning and was told to prove them wrong against the files.
A last agent looked for what all eight had missed, and six more answered its questions. Then this document itself
went to seven checkers and a critic with the same order; they returned 54 faults of fact and 69 points of design,
omission and wording on its first draft, which are put right here. Where a checker corrected a reader or the draft,
only the corrected version is used. 38 agents, about 5.8 million tokens.

Run on this machine at commit `68370714` (`dev` and `master` were both there), the working copy unchanged:

| Check | Result | Time |
|---|---|---|
| `python3 tests/docs_check.py` | passed: 33 documents, 0 missing paths | under 1 s |
| `python3 agents/sim/check_sets.py` | passed: no fault printed | under 1 s |
| `python3 -m unittest discover -s agents/sim/calibration/tests` | passed: 42 tests | 2 s |
| `python3 agents/sim/calibration/check.py` | passed: 6 report folders, 0 faults | 54 s |
| `make -j4` | nothing to rebuild; the ROM's sha1 begins `015f9ed3b7`, as the handoff says | 2 s |
| `make -j4` from clean, in a second copy of the repository | passed: the same ROM, byte for byte | 185 s |
| `uv run tests/play/smoke.py` | passed: 55 of 55 | 64 s |
| `make check -j4` | passed: 5,833 passed, 0 failed of 6,271 (18 known failing, 18 assumptions failed, 393 to do, 9 expected to fail) | 795 s, while eight readers also used the machine |

**Not run**, so nothing is claimed about them here: the story check, `check_harness.py`, `check_server.py`,
`check_play.py`, `check_double_ko.py`, the palette check, `screens.py`, the release build. The handoff records the
story check, the harness, server, play and double-KO checks and the palettes as passed on this same build earlier
on Dec 29; it records neither `screens.py` nor a release build for it.

Asked of GitHub: the repository is public, its main branch is `master`, neither `master` nor `dev` is protected
against a forced push, the workflow `ci.yml` is listed as active, 79 runs exist, the newest two (Dec 25, 22:36 and
23:22 UTC) failed at the step "Check that the documents name only files that exist". The branches there: `dev`,
`master` and one old machine branch (`claude/r5e-fighting`). The repository's Actions settings cannot be read from
here.

## 3. Map of the repository and the agent infrastructure

| Folder | Tracked files | What it is |
|---|---|---|
| `app/` | 27,608 | the game: source, data, graphics, the generator scripts in `app/dev_scripts/`, the hack's own code in `app/src/monotype/` |
| `tests/` | 1,054 | `unit/` runs inside the game (`make check`); `play/` plays the built ROM in the emulator; `docs_check.py` checks the paths documents name |
| `agents/mcp/` | 32 | the emulator tools: `mcp_server.py` (starts and addresses mGBA), `harness.lua` (runs inside mGBA), `play_tools.py` and `play/` (what a player may do), five saved games in `saves/`, `setup.sh`, `cloud_setup.sh` |
| `agents/players/` | 17 | the players' launcher `playthrough.py`, the machine scripts `fleet.sh`, `batch.sh`, `keep.sh`, the interviewer `interview.py`, the backup `backup.py`, the digests `bosses.py`, `moves.py`, `album.py`, `talk.py`, `grind.py`, and helpers |
| `agents/sim/` | 54 | the simulator `sim.py`, its team builder `real_teams.py`, the set check, the old tuning scripts, and `calibration/` (targets, statistics, plan, reports, levers, 18 profiles, 42 tests) |
| `agents/teams/` | 12 | nine team briefs, the team rules, the list of base-game behaviour that is no fault, `worktree.sh` |
| `agents/tickets/` | 254 | `ticket.py`, the board, 251 closed tickets in `archive/` (231 done, 20 dropped), none open |
| `agents/results/` | 377 (133 MB) | simulator results packed by run, six calibration report folders, the players' tables, `rounds.md` (cost per round) |
| `agents/saved_runs/` | 3,708 | round 4's 126 games: save, journal, bug notes with pictures and saves, interview, battle book. 125 MB in a checkout, about 12 MB as git stores it |
| `agents/runs/` | not in git (2.5 GB here) | every emulator job's working folder; nothing cleans it |
| `docs/` | 24 | design, story, architecture, every command, the handoff |
| `showcase/` | 6 | the page that presents the hack |
| `.claude/` | 6 | five role files and a settings file with one allowed command |
| `.github/` | 1 | `ci.yml`: build, unit tests, play checks, the story check for 18 types |

How work flows today:

```
owner ──word──> orchestrator (the main session)
                  │  starts, by hand, with its session tools
                  ├─ subagents on its own machine: team-lead, inspector, coder, senior-coder, doc-keeper
                  │     coders: one git worktree each (agents/teams/worktree.sh), at most three
                  ├─ cloud sessions ("machines"), one branch each, each told what to do by a brief:
                  │     players   agents/players/fleet_machine.md  -> fleet.sh play -> batch.sh -> playthrough.py
                  │                  -> one `claude -p` process per game session, tools: the emulator only
                  │                  keep.sh commits and pushes the games every 15 minutes
                  │     simulator agents/sim/calibration/MACHINE.md -> lines printed by calibration/plan.py -> sim.py
                  │     checks    told in a message (docs/HANDOFF.md): story check, make check, the small checks
                  └─ collects: fetches each branch, copies result files, packs them, runs the report scripts
tickets: agents/tickets/ticket.py   cost: agents/results/rounds.md   state between sessions: docs/HANDOFF.md
```

## 4. The agents that exist and the models they really use

| Role | Defined in | Model, effort (in the code) | Started by | What the documents say |
|---|---|---|---|---|
| Orchestrator | `CLAUDE.md` | the main session's own | the owner | the same |
| Team lead (one role for all nine teams) | `.claude/agents/team-lead.md` | Sonnet, medium, 60 turns | orchestrator, as a subagent | the same |
| Inspector | `.claude/agents/inspector.md` | Sonnet, low, 30 turns | meant: a lead. In fact: the orchestrator | the same model |
| Coder | `.claude/agents/coder.md` | Sonnet, high, 150 turns | orchestrator; some ran as cloud sessions | the same |
| Senior coder | `.claude/agents/senior-coder.md` | Opus, medium, 150 turns | orchestrator; once Opus at high on the owner's word | the same |
| Doc-keeper | `.claude/agents/doc-keeper.md` | Sonnet, medium, 60 turns | orchestrator | the same |
| Player | no role file; `agents/players/playthrough.py` | three defaults: `playthrough.py` Sonnet low, `fleet.sh` Sonnet medium, `batch.sh` Haiku high. Rounds were played by Haiku at high and, in round 4, 18 games by Sonnet at low | `playthrough.py`, one `claude -p` process per session of a game | "Haiku, high" |
| Interviewer | no role file; `agents/players/interview.py:131` | Sonnet (fixed in the code), low, no tools | `fleet.sh` with `INTERVIEW=1` | not in the role table |
| The session that looks after a machine (caretaker) | no role file; the two machine briefs | whatever the orchestrator gives it; round 5: Sonnet (documented) | orchestrator | not in the role table |
| Research agents | none | chosen each time | orchestrator | named in passing in `rounds.md` and the handoff |

Nine teams exist (balance, bugs, ui, text, animation, sprites, docs, tools, release). Each is one brief in
`agents/teams/`, and all nine are led by the same `team-lead` role. There is no art director, no architect, no code
reviewer, no QA role, no analyst roles. No role file limits which tools its agent may use.

**What the runtime accepts**, tried on this machine as subagents: Haiku at high and at medium, Sonnet at low and at
medium, Opus at medium, the top model at medium and at high. Each named the model of its own start-up instructions:
Haiku 5.5, Sonnet 5.6, Opus 5.6, Fable 5.2, the versions the brief names. Sonnet at high ran as the audit's
readers and checkers (they were not asked to name it). So every model and effort in the owner's table starts as a
subagent here. This is what the runtime told each agent, not a usage record; the
validation round reads the model from each run's own record (section 16). Not tried, because they start things
that cost tokens beyond this session: a cloud session with a chosen model and effort (the tool takes both), and a
player at each effort (`playthrough.py --effort` offers low, medium and high only).

**What a subagent can and cannot do** (tried today with a lead on the top model at high): it has no tool to start
another subagent, so a lead cannot give work to members. It does have the session tools that start cloud sessions
and scheduled tasks, the emulator tools and the web tools (T22).

## 5. The fifteen questions

1. **What agents exist?** Section 4: five role files, the players, the interviewer, the machines' caretakers.
2. **What models and efforts?** Section 4. The role files agree with the table in `agents/teams/README.md` and
   with what `CLAUDE.md` says of the two coders. The players' three launchers have three different defaults; only
   `batch.sh`'s (Haiku, high) matches the table (K5).
3. **How are they started?** Subagents by the orchestrator. Players by `playthrough.py` as `claude -p` processes
   that are given only the emulator tools and run in a folder outside the repository. Machines as cloud sessions
   that the orchestrator creates and briefs.
4. **How are they coordinated?** By files: ticket files and the board, branches, result digests, the handoff.
   A lead's last message is all the orchestrator reads of it. A lead and its members never talk (section 4).
5. **How are machines allotted?** By hand, one type per machine. No scheduler, queue, heartbeat or health check.
   `calibration/plan.py --machines N` prints a fixed split of simulator fights; nothing reassigns a share whose
   machine died. The only guards are local: one launcher per tag, one backup script and one interviewer a machine.
6. **How are emulator sessions managed?** `mcp_server.py` copies the build into `agents/runs/NAME`, starts mGBA
   on a free port and addresses it by name. Each player has its own server and emulator. There is no cap on
   emulators but each launcher's `-j`. **Starting a run deletes a folder of the same name, even one in use**
   (`mcp_server.py:271-273`), and the names are fixed, so two jobs of one kind in one checkout destroy each other
   (T1). Nothing stops a rebuild while emulators run.
7. **How are games saved and resumed?** Each game has its own save, two emulator snapshots written in turn, and
   its notes. The same command resumes every game that is not finished. A slim copy goes to `agents/saved_runs/`
   after every session of a game, and `keep.sh` commits and pushes it every 15 minutes; `backup.py restore` puts
   it on a new machine with the ROM built there. A new game always starts at the beginning (K8).
8. **How are players interviewed?** One call of the interviewer per machine every 20 minutes covers all its
   games. A game is asked after a new boss fight, a new Badge or 40 minutes of play, and only about fights its
   present session saw. The topics are fixed, the wording is free, one question of at most two sentences. The
   answers are kept with each game. There is no fixed list of questions, no scale, and no script that reads the
   answers together. The only number is the player's own score from 1 to 10 after each Badge.
9. **How are simulation results made?** `sim.py` asks the ROM for one fight at a time; both sides are played by
   the game's own battle AI inside the ROM (`app/src/monotype/sim.c`). In controlled mode a fight is repeatable:
   the seed is given, the random number that normally moves every frame stands still, the emulator starts every
   fight from one snapshot. **No hook was found in accuracy, critical-hit or damage code.** The what-if switches
   change only what a designer could change: teams, levels, advice, items, the boss's AI flags. A simulated fight
   still differs from a played one: an AI plays the player's side, no experience is gained during the fight, the
   clock stands at noon, nothing is drawn.
10. **How are the Monte Carlo experiments set up?** `calibration/targets.json` holds the 27 bands and which fights
    have one band. A **cell** is one boss against one kind of team: matchup (strong, neutral, weak), advice (full,
    partial, none) and level against the boss's ace. `plan.py` asks for 250 fights a cell, then 1,000 where the
    verdict is still open. `report.py` judges a cell only when its whole Wilson 95% interval is inside or outside
    the band. `levers.py` compares a switch with the baseline, on matched fights where enough match and otherwise
    as two samples, gives the change with its interval, and recommends nothing by design. Every controlled result
    file carries a settings file and a 12-character hash of what made the fight, and `sim.py` refuses to add
    controlled fights under another hash. The 38 earlier files of played fights (`r5b`, `r5t`, replay, shaped)
    have neither. The owner's first brief for this method (Dec 28) is not in the repository as text, only as these
    files, the design document and the handoff.
11. **How are tickets made and given out?** `ticket.py new` writes a file with ten fields; `set` changes one;
    every command rewrites the board. Leads file tickets; the orchestrator approves and starts a coder with the
    id. Who sets "building" and "review" depends on the document read (K4). Nothing in the tool checks an order of
    states, who may set what, or a dependency.
12. **How are test results stored?** No script stores a check's result. Every check prints to the terminal; the
    story check also writes sheets of text boxes that are not in git. The lasting record is a sentence in the
    handoff, which usually names the build, or in a ticket's log, which usually does not. Controlled simulator
    results are the exception: packed in `agents/results/` with their settings.
13. **How are commits and branches handled?** `dev` and `master` last; work happens on short branches and in
    worktrees; the briefs tell machines to push only their own branch. In the 50 commits this copy holds, all end
    with a co-author line and a link to the session that made them, and 49 are authored as the owner. No forced
    push was found in any script; nothing on GitHub would refuse one.
14. **What is tested before a push?** What the session remembers to run from the table in `docs/WORKFLOWS.md`
    ("Which checks for which change"). There is no hook, no script that picks the checks, and no linter (the C
    compiler runs with warnings as errors). Before `master`, the whole set is run by hand, lately on three cloud sessions.
15. **What is redundant, unfinished or unreliable?** Sections 8 and 9.

## 6. Existing capabilities

What works today and is built on, not replaced:

| Capability | Where | State |
|---|---|---|
| Build, 6,271 unit tests in the game | `app/`, `tests/unit/`, `make check -j4` | run here: passes |
| Play checks: smoke (54 starts), story check (every scene, 18 types), the tools' own checks | `tests/play/` | smoke run here; the rest passed earlier on this build (handoff) |
| A simulator that fights real boss teams with the game's own AI, repeatably | `agents/sim/sim.py`, `app/src/monotype/sim.c` | complete; 42 tests and a report check on the method |
| The balance method: 27 bands, Wilson intervals, matched pairs, 11 what-if switches in 18 profiles, a plan that asks only for the fights still needed | `agents/sim/calibration/` | complete |
| Players that play whole games through the emulator and report bugs, with six tempers, three skill levels, two ways of travel | `agents/players/playthrough.py`, `agents/mcp/` | proven in five rounds (the table holds the 285 games of the first four) |
| Resume after a crash; a backup to git every 15 minutes; restore on another machine | `playthrough.py`, `keep.sh`, `backup.py` | proven |
| An interviewer that asks only about fights the player saw | `agents/players/interview.py` | proven in round 4 (959 answers) |
| Digests of a round: bosses, teams, moves, attempts, picture sheets | `bosses.py`, `real_teams.py`, `moves.py`, `album.py`, `playthrough.py --report` | work; read fixed tags and branches |
| Picture sheets for eyes: every menu, a move's animation, text boxes | `tests/play/screens.py`, `anim_sheet.py`, the story check's sheets | work; nothing compares before and after |
| Tickets with a board | `agents/tickets/` | works; ten fields, six states |
| Briefs for a players' machine and a simulator machine, one branch each | `fleet_machine.md`, `calibration/MACHINE.md` | proven on 18 machines |
| One worktree per coder | `agents/teams/worktree.sh` | works; one trap (T11) |
| A workflow for GitHub with an 18-type story check | `.github/workflows/ci.yml` | not running since Dec 25 |
| Cost per round, by hand | `agents/results/rounds.md` | kept up to Dec 29 |
| A check that documents name only files that exist | `tests/docs_check.py` | run here: passes |

## 7. Missing capabilities

| Missing | Why it matters |
|---|---|
| A scheduler, a queue of jobs, health checks, timeouts, retries, reassignment | every machine is started, watched and restarted by hand |
| Locks: nothing protects a run folder, the build or the processor from a second job | T1, T2, T16 |
| A gate before a push, and a table of checks by path that a script can read | the checks run are the checks remembered |
| A stored result per check and commit | "passed" cannot be told from "not run" afterwards |
| A reviewer and a tester who did not build the change | today the orchestrator reviews, and also builds some changes itself |
| The facts of each game: commit, ROM, model, effort, temper, machine, start and end | no manifest can be filled game by game; rounds cannot be compared cleanly |
| One folder per round, a collector, a check that a round is complete and comparable | results are gathered by hand from 18 branches into shared tables (T7) |
| Saved games at known points of the story, with real teams | every test with a player starts at the beginning |
| Fixed interview questions with scales; a digest of answers | answers were read once, by hand |
| Roles for analysts, artists, an art director, an architect; briefs for four teams | section 14 |
| An experiment record: question, baseline, variant, what it means for players, the recommendation, what was decided | the numbers exist (`levers.py`); the record around them does not |
| One file that holds every seat's model and effort, and a check that the code agrees | three launchers, three defaults (K5) |
| Checks for agent settings, for the scheduler, for pictures before and after | none exist |
| Cleaning: old run folders, finished sessions, machine branches | 2.5 GB of run folders here; branches deleted by the owner by hand |
| A wake-up for the orchestrator while a round runs | nothing happens while no session is awake |

## 8. Conflicting instructions

### 8.1 Inside the repository

"High" means following the wrong side could change the game without a yes, lose results or publish something.

| # | Level | One side | The other side |
|---|---|---|---|
| K1 | high | `CLAUDE.md` rule 1, `docs/ARCHITECTURE.md` and `agents/teams/README.md` (round step 6): a push to `master` runs every check on GitHub | `docs/HANDOFF.md` and `docs/WORKFLOWS.md:53`: the checks are off and run by hand. GitHub: no run since Dec 25 |
| K2 | high | `agents/sim/README.md` lists `gym_round.py`, `gym_level.py`, `rival_shift.py`, `floor.py`, `tune_loop.sh`, `overnight.sh` as ordinary commands, and `docs/WORKFLOWS.md` all but `floor.py` | they rewrite boss teams or levels with no question asked (the two shell scripts also rebuild); five of the six aim at targets older than the 27 bands. The handoff: nothing about a boss changes without the owner's yes |
| K3 | high | `agents/teams/balance.md`: the old targets and tools (`bands.py`, `gym_level.py`, `rival_shift.py`) | the method in use is `agents/sim/calibration/`, which the brief never names. `bands.py` reads nothing from a controlled result file |
| K4 | medium | `.claude/agents/coder.md`, `senior-coder.md` and `agents/tickets/README.md`: the coder sets its ticket's status | `agents/teams/README.md`: coders do not run `ticket.py` in a worktree, three boards would collide |
| K5 | medium | `agents/teams/README.md`: players are Haiku at high effort | defaults: `playthrough.py` Sonnet low, `fleet.sh` Sonnet medium, `batch.sh` Haiku high. Players pause when a share of the five-hour allowance is used: the handoff says 85%, `fleet.sh` says 90% |
| K6 | medium | `agents/players/keep.sh:13-14`: every machine's backup commits end with one old session's link and a fixed co-author line | the link is written into a tracked file, and it is not the session that made the commit. (Every commit carries a link to its own session, question 13; whether rule 9 means those too is the owner's to say) |
| K7 | medium | Team briefs and the inspector's role: leads send pictures to inspectors | a lead cannot start a subagent (section 4): leads looked at the sheets themselves |
| K8 | medium | `CLAUDE.md` and `agents/teams/README.md` (rule 5): players start from saved games | the only saved games are finished ones (all 126 at 8 Badges), and the launcher has no option to start a new game from a given save: every game starts at the beginning |
| K9 | medium | `compare.py` and `real_levels.py` take matchup classes from the old grid | `report.py`, `plan.py`, `levers.py` use the measured classes. `agents/sim/README.md` and `targets.json` still name the grid |
| K10 | medium | `agents/sim/README.md:239`: the hash covers the commit | it covers the ROM, the save, the team shapes, the emulator and two scripts, not the commit (`sim.py:463-475`) |
| K11 | medium | `ci.yml`: "every boss's moves" | `check_sets.py` covers 13 trainers (8 Leaders, the Elite Four, the Champion). Its exit code says success even when it prints a fault; `ci.yml` catches that by testing for output, a gate that reads the exit code would not |
| K12 | medium | the owner's brief of Dec 28 (ticket BAL-029, `calibration/pacing.py`, the handoff): five levers, with the mentor's advice and the TMs as one and "how levels come" as the fifth | the owner's brief of Dec 29: five lever families, with moves and TMs as their own family, the boss's AI as the fifth, and levels no longer a lever (decision D7) |
| K13 | medium | `CLAUDE.md`: one ticket per coder | several rounds gave one coder a batch of tickets that touched the same files |
| K14 | low | `agents/teams/README.md`: every ticket records its tokens | 65 of 251 have none (13 of them dropped, some built by the orchestrator) |
| K15 | low | `agents/mcp/play_tools.py:9`: "nothing here writes the game's memory" | the tools write it: a boss at 1 HP after five losses, options, the clock, boulders |
| K16 | low | players are told to call `stop` when their run is over | `stop` is a tool they are not allowed |
| K17 | low | `agents/README.md` and the handoff: saved games are the last round's only (the handoff adds: without pictures) | round 4 with 2,186 pictures; round 5 not there at all |
| K18 | low | `docs/HANDOFF.md` at `68370714` said ANI-031 was open on the board | the ticket is done; no ticket is open (put right with this audit's note) |
| K19 | low | `docs/HANDOFF.md`: `check_double_ko.py` is not in the workflow; `docs/WORKFLOWS.md:64` leaves it out of the list of GitHub's checks | it is in `ci.yml` |
| K20 | low | `docs/DESIGN.md:369-372`: the simulator's teams as before BAL-024; line 190: "within 5 points" | real-shaped teams, as line 189 itself says; the report's mean gap is 6 |
| K21 | low | `docs/WORKFLOWS.md`: `screens.py OUT` | its default saved run (`water-average-0-r3x54`) is not in the repository; `bosses.py`, `moves.py`, `grind.py` default to old round tags too |
| K22 | low | `agents/players/README.md` lists `watch_usage.sh` as live | it only watches a tmux session named `agents`, which nothing creates: it ends at once and stops nothing |
| K23 | low | the story check's `--bosses` | type names written after it are read as bosses |
| K24 | low | `agents/sim/sim.py:141`: "the League is still vanilla" | the League's teams are the hack's own since BAL-008 |

### 8.2 The brief of Dec 29 against the standing rules

| # | The brief | The standing rule | Proposed |
|---|---|---|---|
| N1 | four teams analyse side by side; idle machines simulate; a full test every night | `CLAUDE.md`: a round starts only on the owner's word, one team at a time; anything that costs tokens beyond the session needs a yes | decision D1 |
| N2 | the art director approves artistic proposals; the owner keeps "major game-design decisions" | `CLAUDE.md`: the owner says yes first to all new art and to every balance change (levels, teams, moves, stats) | decision D2 |
| N3 | only Engineering implements; a reviewer and QA check every change | `CLAUDE.md`: the orchestrator builds bug, tool and document fixes without asking, and reviews every change | the orchestrator still decides what is built and merges; its own changes go to the reviewer and QA like anyone's |
| N4 | documentation is updated after a change and "should not block unrelated bug fixes" | `CLAUDE.md` rule 6: documents change in the same commit as what they describe | rule 6 stays for the documents a change makes untrue; the specialist's wider sweeps follow and block nothing |
| N5 | tier 1 runs "on every push" | `CLAUDE.md` rule 8: commit often and push; machines push backups every 15 minutes | the gate is for pushes to `dev` and `master`; short branches and machine branches are not gated |
| N6 | a machine is a member of a pool that takes any job | `fleet_machine.md`, `MACHINE.md`: one type, one branch, no partial results; `.claude/settings.json` allows one command, by the owner's rule of Dec 28 | decision D6 |
| N7 | lever families | K12 | decision D7 |

## 9. Technical debt and traps a scheduler must respect

| # | What | Why it matters |
|---|---|---|
| T1 | Run folders have fixed names and are deleted at start: `sim-N`, `story-TYPE`, `smoke-TYPE-N`, `check-play`, `screens`, `anim-SIDE`, `boss-teams`. `check_harness.py`, `check_double_ko.py` and the story check for Fire share `story-fire`; `fleet.sh check` runs the story check and then the simulator | two jobs of one group in one checkout destroy each other. One group at a time: {story check, harness, double KO, lag survey, `fleet.sh check`}, {simulator, `fleet.sh check`}, and each other tool with itself |
| T2 | A rebuild is never refused. The simulator opens a fresh emulator every 150 fights and copies the ROM again each time, but takes its hash once at the start | a rebuild in the middle puts new fights under the old hash. Rule 2 of `CLAUDE.md` is kept by memory only |
| T3 | The hash includes `sim.py` and `real_teams.py` byte for byte, and the emulator binary. `setup.sh` downloads whatever mGBA built last (a development build, no version in its name); two different binaries have been seen | any edit to those two files, or a machine set up on another day, starts a new hash and ends all top-ups of old results. Wrap these two tools; do not edit them for the scheduler |
| T4 | The `commit` in a simulator settings file is the machine branch's head, mostly marked uncommitted (1,093 of 1,201 runs in the first measurement) | it does not name the build. The ROM's sha1 does: one per run on all 18 machines. Clean runs give the source commit for each (`bb14ed4e6a`, `26d8f2c7d8`, `328af6745b`) |
| T5 | No game records its commit, ROM, model, effort, temper, machine or start and end; the backup strips model names from the logs | the manifest cannot be filled game by game for any past round (only per round, from the handoff and `rounds.md`), and not for a new one until the launcher writes it |
| T6 | Players' tempers are `(3 × type + starter) mod 6`, and with `TRAVEL=mixed` the way of travel is `(type + starter) mod 2` | temper is tied to travel and to the starter: every explorer is one of three tempers. All 285 games in the table played the `average` level: there is no data for novice or expert players |
| T7 | `playthrough.py --report` writes the shared tables new from the games on that machine alone | the tables of 18 branches cannot be merged; collection goes path by path, by hand |
| T8 | Ticket numbers are "highest here plus one"; every command rewrites the board; `set` saves before it checks; the check demands exactly today's ten fields in all 251 files | two checkouts filing at once collide, and so would four leads; a new field breaks the check until all files are migrated |
| T9 | Exit codes cannot be trusted alike: `check_sets.py`, `fleet.sh check`, `screens.py`, `lag_survey.py` end with success on a fault | a gate that reads exit codes would report passes that are not |
| T10 | No check leaves a record tied to a commit (question 12) | "passed" cannot be told from "not run" afterwards |
| T11 | `worktree.sh` copies the build without checking which commit built it | a stale ROM and false test results (already in the handoff) |
| T12 | The backup script ends with the launcher or after its rounds (100 quarter-hours from `fleet.sh`, 7 when started by hand), and it only prints a failed push. Nothing restarts a dead launcher but the machine's caretaker, which looks only when it is woken | a machine can sit idle, or play without backups, unseen |
| T13 | "In the band" has two meanings. Proven by the whole interval (`report.py`): 14 of 569 cells inside, 95 outside, 460 with too few fights to say. By the measured rate alone (`levers.py`, the handoff): 276 of 569 inside | reports must say which; the handoff's 276 is the second kind |
| T14 | The matchup classes were measured on the game before the 17 boss changes (180 of 378 unsure) and are frozen in `matchups_measured.csv` | a class can be out of date for a changed boss; K9's fix would spread it further unless the classes are measured again first |
| T15 | Round 5's games themselves (tag `r5b`: saves, journals, bug notes) are in no branch on GitHub: `agents/saved_runs/` holds round 4, and `agents/results/playthrough_runs.csv` holds the games of rounds 1 to 4. What was worked out from them is kept (`bosses_r5b.*`, `levels_r5b.csv`, `teams_r5b.md`, `real_teams_r5b.*`, the simulator runs built on them), and `sim.py` reads `real_teams_r5b.csv` by default. `bosses.py r5b` and `real_teams.py r5b` read the machines' branches and cannot be run again | historical data the brief says to keep (decision D8) |
| T16 | Four cores per machine. Three coders' emulators beside the orchestrator's checks have crashed mGBA (handoff). Each worktree is its own checkout, so a count per checkout sees nothing. Defaults are for a larger computer: story check `-j 12`, smoke and simulator `-j 6` | every job must be given its `-j`; emulators are counted per machine, not per checkout |
| T17 | Five separate brakes on spending with two different marks (K5): the five-hour hold, the weekly hold, `--budget`, `STOP_AT`, `watch_usage.sh` (dead) | one place must hold the marks |
| T18 | `combined_1` and `combined_2` are history: used on today's build they change the bosses a second time | a scheduler must refuse them |
| T19 | Helped wins are counted two ways; a battle book before TLS-083 misses one-turn fights | old rounds' rates carry a known error (handoff): no past round is a clean baseline |
| T20 | A coder in a worktree may be shown the main checkout's ROM by the session's emulator tools (not verified; a subagent is offered those tools) | a screen check could show the unchanged game |
| T21 | Past rounds cannot be made again: digests read fixed round tags and branches that are deleted (T15, K21) | "compare with the round before" needs every round kept in one form |
| T22 | A subagent is offered the tools that start cloud sessions and scheduled tasks, and no role file forbids them | a lead or a coder could spend beyond the session without anyone's yes |

## 10. The brief against what exists

| The brief asks for | Today | What it takes |
|---|---|---|
| Four teams, each a lead and members | nine briefs, one lead role, no members | new briefs and four roles. A lead cannot give work to members: the orchestrator starts each member, then hands their findings to the lead |
| Balance: a research lead, a simulation analyst, an encounter analyst, an experiment agent | the tools are complete; the brief is stale (K3); no roles | a brief on the calibration method; the roles; the experiment record |
| Player experience: a research lead, a coordinator, an interviewer, a research analyst; twelve things to track | players and interviewer exist; research was done once, ad hoc; one score per Badge | fixed questions with a scale for each of the twelve (enjoyment, difficulty, fairness, frustration, satisfaction, freedom to build a team, variety, pacing, grinding, clarity, engagement, wish to replay) beside the free question; a digest; the roles. The coordinator plans and watches a fleet through the scheduler's files; only the orchestrator can start machines |
| Art: a director, three artists, visual QA; assets verified, not only looked at | coders drew options; the inspector is the visual QA. Exists: the palette check, the build's own refusal of a bad picture, the sheets. Does not exist: a comparison before and after, a check of an animation's timing other than by eye | the roles; a before-and-after sheet made by script |
| Engineering: an architect, three programmers, a reviewer | coder, senior coder; the orchestrator reviews | a reviewer who did not build the change |
| Documentation specialist; seven outputs every round; documents audited against the code | doc-keeper (Sonnet, medium), the docs brief, `docs_check.py` | the brief moved; the seven outputs come out of the round's folder (below); `docs_check.py` reads more; the specialist's changes are reviewed by the code reviewer |
| QA and release manager who runs the tests again | none | a new role and brief. QA owns the table of checks by path and writes the release-readiness report: the commit, each check with its record, what was not run, open tickets by weight, its recommendation |
| One queue: 13 fields, 11 states | 10 fields, 6 states, no order enforced | below |
| A pool of 18 machines with a scheduler | sessions started by hand; a fixed split | section 13 |
| Locks; builds kept apart | none; worktrees for coders | section 13 |
| Tests in three tiers, chosen by the paths changed | a table in prose; nothing enforces it | below |
| Targeted play tests from saved points | every game starts at the beginning | a save and the notes kept at every Badge of every game from the next fleet on; a "start from this save" option; a rule for when a save is too old |
| One evidence folder per round with a manifest | results spread over two folders; no manifest | below |
| The Monte Carlo method kept | complete and checked by its own tests | untouched; one default changes after the classes are measured again (K9, T14) |
| Five lever families, tested alone before together, the whole spread of outcomes judged | every family has switches; single-switch runs and two combined runs exist | the numbering settled (D7); the experiment record |
| Models per role, verified in the runtime | section 4 | one settings file; a check that role files and launchers agree with it |
| Tokens, time and cost per ticket and round | `rounds.md` by hand; tokens on 186 of 251 tickets | each job's record carries them; what only the orchestrator's session knows is typed in, and "not recorded" is written where it is not known |
| Central logs; cleaning up; comparison with earlier rounds | each tool logs for itself; nothing is cleaned; comparisons by hand | each job's record and log lines in the round's folder; `run_job.py` empties its run folder once the results are saved, and the collector lists finished sessions and branches to close; `run_round.py compare` reads two rounds' folders. No past round is a clean baseline (T5, T19): the first round under the new form is |
| No two agents on the same files; no unrelated changes; no forced push | worktrees; batches by hand (K13) | a ticket names the paths it may touch; two tickets with a path in common are not built at once; the gate lists changed files outside the ticket's paths; the hook refuses a push to `dev` or `master` that is not a fast-forward; GitHub's own protection is the owner's setting (D3) |
| A round in ten phases; a report in eight parts | by hand each time | below |

**The checks the brief names, and whether they exist:**

| The brief names | Exists today | Missing |
|---|---|---|
| build validation, unit tests | `make -j4`, `make check -j4` | |
| static checks | the C compiler's warnings as errors | for scripts: nothing. To add: Python and shell syntax, JSON and YAML that parse, stray whitespace and conflict marks, a scan for ids and addresses (rule 9) |
| the 54-case smoke test | `tests/play/smoke.py` | |
| documentation validation | `tests/docs_check.py` (paths) | commands and tables (section 11) |
| battle simulation, targeted boss encounters | `sim.py --bosses --types`, `story_check.py --bosses` | which bosses a changed file means: a table |
| encounter checks (which Pokémon can be caught) | the hack's unit tests; the story check's systems scenes | a check of the wild lists as data, type by type |
| team validation | `check_sets.py`: 13 trainers | rivals, Wally, admins, rematches |
| script and map checks, story progression | the build (maps and scripts compile); the story check by scenes | which scenes a changed map means: a table made from the story check's own list |
| asset validation, palette checks | the build's picture conversion; `monotype_rich_palettes.py --check` | |
| animation checks, visual regression | `anim_sheet.py`, `screens.py`: sheets for eyes | a stored sheet to compare with |
| agent configuration validation, scheduler tests | none | section 11 |
| harness and emulator tests | `check_harness.py`, `check_server.py`, `check_play.py` | |

Tier 3 has two parts. The part that needs no model (all 18 types of the story check, unit tests, smoke, the tool
checks, a simulator confirmation) can run every night on `dev`'s newest commit when that commit has no full record
yet. The part that needs models (54 games, interviews, picture inspection) runs only on the owner's word.

**Tickets: today's fields and states against the brief's:**

| The brief | Today | In the new form |
|---|---|---|
| unique id | `id` | kept |
| team ownership | `team` (one of nine) | `team` kept as the lens and the id's prefix; new `owner_team` (one of four, or a specialist) |
| priority | none (`seen` and `size` give a hint) | new `priority`; `seen` and `size` kept |
| description, expected outcome, acceptance criteria | the body's "What" and "Proposed change"; 29 old tickets have both empty | body sections "What", "Expected outcome", "Accepted when" |
| evidence | `evidence`, `found_by` | kept |
| dependencies | none | new `depends_on`; new `paths` (what the ticket may touch) |
| implementation status | `status`: open, approved, building, review, done, dropped | discovered, analyzed, proposed, approved, implementing, testing, review, complete; rejected, blocked, deferred. Old files: open → discovered, building → implementing, done → complete, dropped → rejected |
| assigned agent, reviewer | none | new `assignee`, `reviewer`; the tool refuses the same name in both |
| testing requirements | none | new `tests`, filled from the table of checks by path |
| final disposition | the body's log | body section "Decided" |
| (the owner's yes) | `needs_owner` | kept; a ticket with `needs_owner: yes` cannot pass "proposed" without a dated `owner_yes` |
| (cost) | `tokens` | kept |

**The round's folder and its manifest:**

| The brief's manifest | Where it comes from |
|---|---|
| git commit, ROM hash | written by the launcher at a game's start; checked by `run_job.py` before every job |
| build configuration | the make target and the compiler's version, written at the build |
| simulator version | the 12-character hash and the sha1 of `sim.py` and `real_teams.py`, from the settings file |
| test configuration | the launcher's arguments: turns, pictures, hints, the Badge to stop at, the tag |
| date | start and end of every game and job (never recorded until now) |
| VM | the slot's number and the session's title (no ids in a public repository) |
| type, starter, persona | type, starter, skill level, temper, way of travel, from the round's draw |
| model, effort | from the run's own usage record, not from the settings |
| completion status | `status.json`: state, why, Badges |

The eleven steps after a play test: (1) collect: `aggregate.py`. (2) complete and comparable: every planned game
has its files, and all share one commit, one ROM and the planned models; what is not so is listed. (3) the same
package to all four leads: one folder, one summary; each lead also gets its members' findings on its own part.
(4, 5) each team's analysis, returned in one fixed form. (6) the orchestrator writes the disagreement report where
teams differ: each side, its evidence, benefits, risks, the proposed way. (7) tickets filed from the proposals by
one script. (8) the documentation specialist. (9) Engineering, after the approvals. (10) QA. (11) `run_round.py`
proposes the next play test from what changed; it starts on the owner's word.

**The ten phases of a round and the report:**

| Phase | Who | With what |
|---|---|---|
| 1 Discover | a script | the last round's folder, open tickets, the check records, regressions between two rounds |
| 2 Analyze | the four teams, side by side | each team's fixed pipeline |
| 3 Prioritize | the orchestrator | the proposals, the disagreement report; the owner's yes where a ticket needs it |
| 4 Implement | Engineering | one ticket, one worktree; no two tickets on the same paths at once |
| 5 Document | the documentation specialist | the merged changes and closed tickets |
| 6 Verify | the code reviewer, then QA | the diff against the ticket; the checks run again |
| 7 Playtest | the pool, on the owner's word for players | targeted where a save fits, else simulated, else a fleet |
| 8 Evaluate | a script, then the leads | this round's folder against the last one's |
| 9 Decide | the orchestrator; the owner for game design | accept, revise, revert, look further, defer: written on each ticket |
| 10 Report | a script drafts, the orchestrator edits | health, balance, player experience, art, engineering, documentation, QA, and the five recommendations with their evidence; the specialist's seven outputs are the same folder's files |

## 11. Recommended changes: files

### To create

| File | What it is | Phase |
|---|---|---|
| `agents/config/models.yaml` | every seat's role, model, effort and turn limit, the players, the interviewer and the caretakers included | 2 |
| `agents/config/resources.yaml` | the pool: slots, cores, how many emulators each job kind starts, which jobs exclude each other, time limits, retries, the order of priorities, the spending marks, the profiles a job may not use (T18) | 3 |
| `agents/config/test-routing.yaml` | which paths need which checks, in three tiers; today's table plus the paths it leaves out; a path with no rule gets the whole set | 4 |
| `agents/orchestrator/check_config.py` | fails when a role file, a launcher's default or a table in a document disagrees with `models.yaml`, when a role file allows the session tools (T22), or when the hook is not installed | 2 |
| `agents/orchestrator/check_seats.py` | starts every seat once and reads the model from the run's own record | 2 |
| `agents/orchestrator/locks.py` | locks kept in one folder per machine, outside the checkouts: the build of each checkout, each run-name group, a count of emulators against the cores | 3 |
| `agents/orchestrator/scheduler.py` | the queue: which job goes to which slot, in what order; reads heartbeats, times out, retries, reassigns; can be run dry with a made-up clock | 3 |
| `agents/orchestrator/run_job.py` | runs one job on a machine: checks that the source and the ROM are the job's, takes the locks, starts the existing tool unchanged, pushes results so far with a small "still running" file, writes the job's record, empties its run folder when the results are saved | 3 |
| `agents/orchestrator/WORKER.md` | the one brief for a pool machine; it points to `fleet_machine.md` or `MACHINE.md` for the job in hand and says where the pool's rules replace theirs | 3 |
| `agents/orchestrator/aggregate.py` | fetches a round's branches, takes each machine's own files and the newest try of each job, checks that the round is complete and comparable, packs it, writes the manifest | 3, 5 |
| `agents/orchestrator/pre_push.py` | lists and runs the checks a change needs, from `dev`'s copy of the table; writes one record per check | 4 |
| `agents/orchestrator/run_round.py` | plans a round (jobs, slots, the draw of players); after collection makes each team's digests, the comparison with the round before and the report's draft | 5 |
| `agents/orchestrator/tests/` | unit tests for all of the above; they need no emulator and no machine | 3 to 5 |
| `.githooks/pre-push` | calls `pre_push.py` for pushes to `dev` and `master`; refuses one that is not a fast-forward | 4 |
| `agents/teams/player-experience.md`, `art.md`, `engineering.md` | three of the four team briefs (`balance.md` exists and is rewritten) | 2 |
| `agents/specialists/documentation.md`, `qa-release.md` | the two specialists' briefs, made from `agents/teams/docs.md` and `release.md` | 2 |
| `.claude/agents/analyst.md`, `artist.md`, `code-reviewer.md`, `qa-release.md` | four new roles (section 14 says why not one per seat) | 2 |
| `agents/tickets/open/` | open tickets, apart from the tool and the board | 3 |
| `agents/results/rounds/ROUND/` | one folder per round: `manifest.json`, `executive-summary.md`, `balance/`, `experience/`, `art/`, `engineering/`, `interviews/`, `screenshots/`, `logs/` (slim, as today), `recommendations/`, and the queue's last state | 5 |
| `agents/results/checks/COMMIT/` | one small file per check run: check, result, counts, seconds, ROM hash, where it ran, who ran it. Committed right after, never in the commit it describes | 4 |
| `agents/results/experiments/` | one record per balance experiment: question, baseline, variant, sample, change with its interval, by type and by boss, what it means for players, the recommendation, what was decided | 5 |

### To change

| File | Change |
|---|---|
| `CLAUDE.md` | the team rules and "who decides" as the owner settles them (D1, D2, D4); where things are |
| `agents/teams/README.md`, `agents/README.md` | four teams, the specialists, the seats, a round's steps |
| `agents/teams/balance.md` | rewritten on the calibration method; the old tuning scripts named as history |
| `agents/teams/bugs.md`, `ui.md`, `text.md`, `animation.md`, `sprites.md`, `tools.md` | kept as the teams' checklists; the line about inspectors put right (K7) |
| `agents/teams/docs.md`, `release.md` | become the two specialists' briefs |
| `.claude/agents/team-lead.md` | the four leads: model and effort from the settings file, the lead's place after its members |
| `.claude/agents/coder.md`, `senior-coder.md` | no `ticket.py` in a worktree (K4); the reviewer step |
| `.claude/agents/inspector.md`, `doc-keeper.md` | started by the orchestrator (K7); the doc-keeper's two settings |
| every role file | a line that leaves out the tools that start sessions and scheduled tasks (T22) |
| `.claude/settings.json` | only if the owner allows the worker's command (D6) |
| `agents/tickets/ticket.py`, `agents/tickets/README.md` | the fields and states of section 10, the order of states, the `open/` folder; a command that files a team's proposals from one file (so only one checkout numbers tickets, T8); one script migrates the 251 files |
| `agents/mcp/mcp_server.py` | a start refuses to delete a run folder whose emulator is still alive (T1). The file is not part of the simulator's hash |
| `agents/players/playthrough.py` | write each game's facts at its start; take temper and travel from a round's plan; a "start from this save" option; defaults from the settings file. Its session loop stays |
| `agents/players/fleet.sh`, `batch.sh` | defaults from the settings file (K5); `fleet.sh check` ends with a failure on a fault (T9) |
| `agents/players/interview.py` | model from the settings file; fixed questions with scales beside the free one |
| `agents/players/keep.sh` | no fixed link (K6): the link given at the start by the session that runs it, or none; a failed push is reported, not only printed (T12); writes the "still running" file |
| `agents/players/backup.py` | also keeps the game's facts file and the Badge saves with their notes |
| `agents/mcp/play/books.py` | also keeps a copy of the save and the notes at every Badge |
| `agents/mcp/play_tools.py` | the comment about the game's memory (K15) |
| `agents/mcp/setup.sh` | one fixed mGBA build in place of "whatever was built last" (T3, D9); installs the hook |
| `agents/teams/worktree.sh` | refuses a build that is not of the commit it copies (T11) |
| `agents/sim/check_sets.py`, `tests/play/screens.py`, `tests/play/lag_survey.py` | end with a failure on a fault (T9) |
| `agents/sim/gym_level.py`, `rival_shift.py`, `floor.py`, `gym_round.py`, `tune_loop.sh`, `overnight.sh` | refuse to write without an explicit "the owner said yes" switch (K2) |
| `agents/sim/calibration/compare.py`, `real_levels.py` | the measured matchup classes by default (K9), after the classes are measured again on the present game (T14) |
| `app/Makefile` | a small, commented guard on the ROM's target: no rebuild while an emulator of this checkout is alive (T2) |
| `.github/workflows/ci.yml` | add the calibration tests, `check.py` and the showcase data; a nightly run on `dev`; only if the owner switches the checks on (D3) |
| `tests/docs_check.py` | two checks more: commands named in documents exist; the model table agrees with the settings file |
| `tests/play/check_server.py` | a case for the refusal in `mcp_server.py` |
| `tests/play/story_check.py` | only the `--bosses` reading (K23) |
| `docs/WORKFLOWS.md`, `ARCHITECTURE.md`, `README.md`, `HANDOFF.md`, `DESIGN.md`; `tests/README.md`; the folders' READMEs | each conflict of section 8 put right in the commit that settles it |

## 12. What stays

**Untouched entirely.** The plan of work changes not one byte of these:

- The game: everything in `app/` but the one guard in `app/Makefile`; all of `tests/unit/`.
- The simulator: `app/src/monotype/sim.c`, `app/include/monotype_sim.h`, the team builders, `agents/sim/sim.py`,
  `agents/sim/real_teams.py` (both are in the hash, T3; the stale comment K24 waits for the next change that needs
  a new hash anyway).
- The balance method: `targets.json`, `stats.py`, `cells.py`, `matchup.py`, `plan.py`, `report.py`, `levers.py`,
  `effects.py`, `pacing.py`, the 18 profiles, `check.py`, the 42 tests, the two baseline tables,
  `matchups_measured.csv` (until it is measured again).
- The stored results: every file in `agents/results/` and `agents/saved_runs/` keeps its path and its bytes;
  scripts and documents read them by name.
- The emulator's core: `agents/mcp/harness.lua`, the five saved games (`route101-bag.sav` is part of the
  simulator's hash, and the start of five checks and of every new player's game), all of `agents/mcp/play/` but
  `books.py`.
- The checks: `smoke.py`, `check_play.py`, `check_save.py`, `check_harness.py`, `check_double_ko.py`.
- The records: the 251 tickets' text (their fields are renamed by script, nothing is lost), `rounds.md`,
  `known_not_faults.md`, the rule that a fact lives in one document, `app/dev_scripts/` and the rule that
  generated files are changed in their script.

**Kept, with the one small change section 11 names:** `playthrough.py` (its session loop, its isolation from the
code and its holds stay), `backup.py`, `interview.py` (its rule for which fights it may ask about stays),
`fleet.sh` (the form `fleet.sh play NAME=value` stays), `keep.sh`, `mcp_server.py` (its start and addressing
stay), `books.py`, `story_check.py`, `check_server.py`, `docs_check.py`, `check_sets.py` (its rules stay),
`compare.py`, `real_levels.py`, `ticket.py`, `worktree.sh`, `ci.yml`, six of the nine briefs.

**Kept as briefs for their job, with the pool's rules on top:** `fleet_machine.md` and `MACHINE.md`. Where
`WORKER.md` differs (results pushed while a job runs, any job on any slot), it says so.

## 13. The eighteen machines: a scheduling strategy

**What the pool really is.** A slot is a cloud session: a fresh four-core machine with the repository at a named
commit, and a small session that follows a brief. About 19 sessions run at once (documented: the twentieth start
was refused); whether the orchestrator's own session counts among them is not recorded. If it does, a full fleet
of 18 leaves no spare slot. A command that a session starts in the background is stopped after two hours at the
most, which is why the launchers detach themselves and something must look in on them. The orchestrator's own
machine has four cores for tests. GitHub's machines, if the owner switches them on, are a second pool for jobs
that need no model.

**Nothing is automatic while no session of the orchestrator is awake.** The scheduler is a plain script with a
file for the queue: it decides, it starts nothing. The orchestrator's session reads its next orders and starts or
messages the machines. It is woken by a machine's message (a job ended or broke) and by a timed message to itself
every 30 minutes while a round runs. Each waking costs tokens of the dearest model; how many is not measured
(section 14). The queue and the job records live in the round's folder on the orchestrator's working branch,
committed and pushed at every change, so a new session can take a round over.

Each machine runs one job at a time through `run_job.py`, pushes its results so far and a small "still running"
file to its own branch at least every 15 minutes, and reports once. No machine writes anything another machine
reads, and only the orchestrator writes the queue.

| The brief asks | How |
|---|---|
| Dynamic allotment | slots are numbered, not owned by a type. A job names what it needs (cores, emulators, a commit); the scheduler gives it the first free slot. Only the full fleet binds slots to types, in the owner's order: 01 Normal … 18 Fairy |
| Priorities | the owner's seven, in that order: blocking tests, tests for open tickets, targeted play tests, balance experiments, the full fleet, picture inspection, research. Below all seven: the standing list of simulator top-ups, which only fills slots nothing else wants |
| Tests never starve | blocking tests have their own place: the orchestrator's machine, GitHub's machines, and two slots that simulation never takes. During a full fleet, which fills all 18, they run on the first two. A test never takes over a machine that is in the middle of another commit's job |
| Health | two missed "still running" files: the orchestrator looks at that session. A failed push looks the same as a dead machine, so the old session is ended before its job is given to another slot; with all slots in use that is also the only way to get one |
| Timeouts and retries | each job kind has a time limit and a number of retries in `resources.yaml`. A failed or lost job goes back in the queue with its number of tries; every record carries the number and the collector takes the newest; a second failure stops the job and opens a ticket |
| Recovery, checkpoints | simulator: results are pushed while the job runs, so another slot with the same ROM and the same emulator binary goes on where the files end. Players: `backup.py restore`, then the same start line; lost are the session under way and what was played since the last push. Checks: run again from the start |
| Results brought together | `aggregate.py`, path by path from each branch (T7). A round is complete only when every planned job has a record; a missing one is reported as missing |
| Locks | on one machine: a start refuses to delete a run folder in use (`mcp_server.py`); the build lock (no rebuild while an emulator of that checkout is alive); one lock per run-name group (T1); one count of emulators for the whole machine, worktrees included (T16). Between machines: nothing is shared, so nothing is locked |
| Builds kept apart | every job carries the commit and the ROM's sha1. `run_job.py` checks that the source folders equal the job's commit (results pushed to the machine's branch move its head, so the head is not compared) and that the ROM has the job's sha1. A machine never rebuilds during a job. Coders stay in worktrees |
| No fight twice | a simulator job's key is its hash and its lines. The queue refuses a second one unless it is marked as a repeat on purpose |

**The standard jobs**, with the numbers recorded so far:

| Job | Slots | Per slot | How long | Costs |
|---|---|---|---|---|
| Full fleet: 54 games | 18, one type each | 3 games at once, the backup script, the interviewer | about 3.5 hours (round 5: 11:49 to 15:25 UTC) | about 5.1 million weighted tokens of Haiku a game (section 14) |
| Targeted play test (once Badge saves exist) | 1 to 6 | 3 games | to the next Badge or two | a fraction of a game |
| Simulation, first pass (60 fights for every boss, type, advice and level step) | 18, one type each | 4 emulators | about 1.5 hours for 197,640 fights | the caretaker only |
| Simulation, a confirmation (65,880 fights) | 18 | 4 emulators | about half an hour (an estimate from the rate) | the caretaker only |
| The whole check set | 3 | six types of the story check each; the unit tests beside them on one, the play checks on another | about 25 minutes for the story check (documented) | the caretaker only |
| The same on one machine | 1 | `-j 4` | story check: 7 to 15 minutes a type on a machine of its own (documented), all 18 on one machine not recorded; unit tests 13 minutes, smoke 1 | none |

**Who plays what in a fleet.** Today a game's temper follows from its type and starter (T6). Proposed: each round
gets a seeded, balanced draw, written into the manifest: each of the six tempers nine times, each starter with
each temper three times, each type with three different tempers, the two ways of travel 27 and 27 over the round
and four and five inside every temper, and a new draw each round so that no type keeps a temper. Novice and expert
players have never been played; whether they should be is a later question for the owner, since it multiplies a
fleet's cost.

**Targeted play tests** cannot exist before the next full fleet: every stored game is finished. From then on each
game keeps a save and its notes at every Badge. A Badge save holds a team built under the game of that day, so the
manifest records its build, and a save is used only while nothing that shapes a team before that point (wild
lists, earlier bosses, levels) has changed since. Otherwise: the simulator, or a game from the start.

**When the fleet is not running.** Free slots take simulator jobs only from a list the owner has approved (for
example: top up every cell whose verdict is still open, which `plan.py` already works out), and only up to the
limit the owner names (D1). An idle slot costs nothing; a machine started for nothing does.

**GitHub's machines** can carry builds, unit tests, the play checks and the story check today. Simulator shares
there are not proven: every run sets the machine up anew, so until one emulator build is fixed (T3) its results
would carry a new hash, and the workflow may not push results back. They are left out until one stored share has
been repeated there with the same hash.

**A leaner fleet** (54 games on nine machines, which round 4's seven games on one machine suggests) would leave
nine slots free during a round. One machine per type is the owner's standard; a measurement would bring a
proposal to the owner, not a change.

## 14. Models, cost and use of the machines

**Seats and roles.** The brief names 22 seats and the orchestrator. A role file is needed only where the
instructions or the tools differ, so nine role files carry them: the five that exist and four new ones. Each
seat's model and effort is a line in `models.yaml`, given at the start.

| Team | Seat | Role file | Model, effort (the owner's table) | Today |
|---|---|---|---|---|
| | orchestrator | `CLAUDE.md` | Fable, high | the main session; this one runs one step above high |
| Balance | research lead | `team-lead` | Fable, high | Sonnet, medium |
| | simulation analyst | `analyst` (new) | Fable, medium | none |
| | encounter analyst, experiment agent | `analyst` | Sonnet, high | none |
| Player experience | research lead | `team-lead` | Fable, high | none |
| | playtest coordinator, research analyst | `analyst` | Sonnet, high | ad hoc |
| | interviewer | `interview.py` | Haiku, medium | Sonnet, low |
| | players | `playthrough.py` | Haiku, high | Haiku, high in the rounds |
| Art | director | `team-lead` | Fable, high | none |
| | sprite, animation, environment artists | `artist` (new) | Sonnet, high | coders |
| | visual QA | `inspector` | Sonnet, low | the same |
| Engineering | architect | `team-lead` | Fable, high | the orchestrator |
| | gameplay, infrastructure, graphics programmers | `coder` | Sonnet, high | the same |
| | code reviewer | `code-reviewer` (new) | Sonnet, medium | the orchestrator |
| Specialists | documentation | `doc-keeper` | Haiku, medium; Sonnet, high for architecture documents | Sonnet, medium |
| | QA and release | `qa-release` (new) | Sonnet, high | none |
| Machines | caretaker | `WORKER.md` | not in the table; proposed Haiku, medium (D4) | Sonnet |
| | senior coder | `senior-coder` | not in the table; Opus, medium today (D4) | the same |

The nine briefs become the teams' checklists: balance → Balance; text → Player experience; ui, animation, sprites
→ Art; bugs, tools → Engineering; docs → the documentation specialist; release → QA.

**How a team works when a lead cannot give work to members.** The orchestrator starts each member on the digests
the scripts made; each returns findings in one fixed form; the lead, on the top model, reads only those and
judges. Four teams side by side are four such runs. Only Engineering changes the game. The reviewer and QA have no
right to commit to a ticket's branch: QA works in a checkout of its own and writes only check records. No tool
list can make a role with a shell unable to edit, so this is a rule of the brief and of the review, not a lock.
"The reviewer is not the builder" is two names in a ticket that the tool compares; what makes it true is that the
orchestrator starts a different agent for each, for its own changes too.

**Prices** (list prices per million tokens, in and out, as of Dec 10; not checked against a second source): Fable
8 and 40 dollars, Opus 4 and 20, Sonnet 2 and 10, Haiku 0.10 and 0.50. In short 80 : 40 : 20 : 1. The project is
limited by the allowance, not by dollars, so these only rank the seats.

**What the history says a thing costs.** Rounds from `agents/results/rounds.md`; games from
`agents/results/playthrough_runs.csv`, whose tokens are weighted as the allowance counts them (input 1, a cache
write 1.25, a cache read 0.1, output 5).

| Thing | Recorded |
|---|---|
| One game by Haiku at high | about 5.1 million weighted tokens, about $0.51 (median of 267 games; lowest 2.9, highest 9.4 million) |
| One game by Sonnet at low | about 2.4 million, about $3.40 (18 games); 3 lost trainer fights against 9 or 10 |
| A full fleet of 54 by Haiku | 275 to 304 million, $27 to $31 (four rounds of 54; the round of 51 games: 264 million, $26) |
| Interviewers (Sonnet, low) for 126 games | about $6 |
| Caretakers of 18 machines | a fleet round: $9.50 (round 5, Sonnet) to $23 (round 4); round 5's two simulator runs of 26,100 and 33,300 fights: $5 and $10; the larger runs since are not totalled; the whole check set, run twice: $1.30 to $2 |
| One lead's run (Sonnet, medium) | about 0.2 million tokens |
| One ticket built by a coder | mostly 0.12 to 0.5 million tokens, as the coders reported |
| One hard ticket by Opus | $9 to $20 by the session's own estimate |
| This audit | 38 agents, about 5.8 million tokens as their runs reported. The whole session with them: about $68 by the session's own estimate at 17:00 UTC (an estimate, not a bill) |
| The orchestrator's own session in a round | never recorded |

**What the brief changes in cost, as estimates to be measured in the first round:**

| Change | Effect |
|---|---|
| Four leads on Fable at high in place of Sonnet at medium | about four times per token; a lead's run from under $1 to a few dollars. Small beside the players, if leads keep reading digests only |
| Interviewer on Haiku in place of Sonnet | about a twentieth; the risk is weaker follow-up questions, so the fixed questions carry the comparison |
| Documentation on Haiku for routine work | about a twentieth; the risk is the plain-words style, checked on the first batches |
| Caretakers on Haiku | about a twentieth of $5 to $23 a round |
| A reviewer and a QA run per change | about one more coder-sized job per batch; QA's clean build takes about 10 minutes of four cores, so it runs on a slot or on GitHub, not beside coders |
| The orchestrator woken every 30 minutes through a round | not measured; it is the dearest model, so the tick's output is kept to a few lines |
| Checks on GitHub's machines | no tokens, in place of $1 to $2 a set (GitHub documents its machines as free for a public repository; not checked) |

A whole round as the brief describes it, at list prices and as a guess: players $28; four teams' analysis $10 to
$20; about ten tickets built $5 to $15; reviews and QA $5 to $10; caretakers, interviews and documents under $5.
Roughly $55 to $80 if it were paid by the token, without the orchestrator's own session. What share of a week's
allowance that is, is not known: the first round measures it.

**Rules for spending:**

1. A script before an agent, always: digests, statistics, routing, scheduling, collection, the manifest and the
   report's tables are scripts.
2. The top model reads digests and decides; it does not read logs, look at pictures or run long jobs.
3. Pictures go to the inspector on the cheapest setting that sees them.
4. One place holds the spending marks (T17); the scheduler stops giving out jobs that cost tokens at the mark.
5. Each job's record carries tokens and seconds. Players' and interviewers' come from their own logs; a
   subagent's and a caretaker's are known only to the session that started it and are typed in; where a number is
   not known the record says "not recorded", never nothing.
6. No seat's model or effort changes without the owner: a measurement brings a proposal.

**Use of the machines.** Count cores, not machines: 18 slots are 72 cores. Simulator and story check use all four
cores of a slot. Players probably use little of the processor (not verified; round 4 ran up to seven games on a
machine, and the handoff says two emulators and one test are what four cores carry well). Recorded rates: 130 to
220 controlled fights a minute on four cores (documented), 795 seconds for the unit tests on a busy machine, 64
seconds for the smoke test.

## 15. The plan of work, with what depends on what

The owner's eight phases keep their numbers. "Needs" names decisions of section 17 and earlier steps. "Costs" says
where a step spends tokens beyond scripts and briefs; those wait for the owner's word.

| Step | What | Needs | Costs | Done when |
|---|---|---|---|---|
| **1** | **The audit** | | | this file |
| **1b** | **Faults that need no decision**, as three tickets: the guard on the old tuning scripts (K2: TLS-088); checks that end with a failure on a fault, the story check's `--bosses`, `worktree.sh`'s commit check (T9, K11, K23, T11: TLS-089); the document faults K10, K14 to K17, K19 to K22 (DOC-003) | | | each with its test or its `docs_check.py` run; reviewed by an agent that did not build it |
| **2 Agent architecture** | | | | |
| 2.1 | `models.yaml`, `check_config.py`; the session tools left out of every role (T22) | D4 | | the check passes; it fails when one role file is changed by hand |
| 2.2 | the four new role files; the five old ones brought up to date (K4, K7) | 2.1 | starts each seat once: small | `check_seats.py`: every seat's run record names its model |
| 2.3 | the four team briefs and two specialist briefs; `balance.md` on the calibration method (K3) | D1, D2, D7 | | `docs_check.py` passes; the orchestrator has run every command a brief names |
| 2.4 | `CLAUDE.md`, the team rules and the folder guides say the same as 2.1 to 2.3 | D1, D2, D4 | | no conflict of section 8 about roles is left |
| **3 Orchestration** | | | | |
| 3.1 | tickets: fields, states, order, the `open/` folder, filing from a proposals file, the migration | | | `ticket.py check` passes on all 251; the same name as builder and reviewer is refused |
| 3.2 | `resources.yaml`, `locks.py`, the refusal to delete a run folder in use (T1), the guard in `app/Makefile` | | | two jobs of one group: the second waits; a rebuild beside a live emulator is refused; a fourth emulator job on one machine waits |
| 3.3 | `scheduler.py` with its dry run | 3.2 | | its tests: priorities, the filler class, a lost slot, a timeout, a retry, no fight twice, a retired profile refused |
| 3.4 | one fixed emulator build (T3) | D9 | | one stored simulator share fought again here gives the same rows under the same hash |
| 3.5 | `run_job.py`, `WORKER.md`, the "still running" file, `keep.sh` (K6, T12) | 3.2, 3.4, D6 | a machine: small | written and tested on this machine; then one real machine runs one simulator share and one check share |
| 3.6 | `aggregate.py` | 3.2 | | round 4 goes through it with exactly the expected gaps listed (T5); a made-up round of three small branches is collected with one job left out, and that job is reported missing |
| **4 Automated testing** | | | | |
| 4.1 | `test-routing.yaml`, `pre_push.py`, the hook, the check records | 3.2 | | for 12 made-up changes it names the checks the table names; an unknown path gets the whole set; a failed check stops the push; a skip needs a second party's recorded reason |
| 4.2 | GitHub's workflow brought up to date; the nightly run on `dev`; the documents say what is true of GitHub's checks (K1) | D3 | | a green run on `dev`'s head |
| 4.3 | Badge saves with notes; "start from a save" | | a few games: small | written with its unit test; proven in phase 7 or the next fleet |
| **5 Feedback** | | | | |
| 5.1 | each game writes its facts; the backup keeps them | | | a stub game on this machine (no model) writes every field; a real game proves it in phase 7 |
| 5.2 | the balanced draw of players | | | the draw's tests: every count as in section 13 |
| 5.3 | fixed interview questions with scales; a digest of answers | D4 | | round 4's 959 answers go through the digest |
| 5.4 | `run_round.py`: the round's folder, the teams' digests, the comparison, the report's draft | 3.6, 5.1 | | built from round 4's stored data, with every gap named as a gap |
| 5.5 | the four teams' runs, the disagreement report, the experiment record | 2.2, 3.1, 5.4, D1 | four teams on stored data: a round of teams, the owner's word | run once on round 4's data: tickets proposed in the new form |
| **6 Documentation** | the specialist's routine; `docs_check.py` reads more; every conflict of section 8 closed | 2 to 5 | | section 8 read again: nothing left |
| **7 Validation** | one small controlled round through everything | all | machines and a few players: the owner's word | section 16's list, every line with a result |
| **8 Optimization** | measure; bring proposals (a leaner fleet, cheaper seats, fewer wakings) | 7 | | numbers in `rounds.md`; proposals to the owner |

Steps 1b, 3.1, 3.2, 3.3, 3.6, 4.1, 5.1, 5.2 and 5.4 need no decision, no machine and no player: they are scripts
and fixes with tests, proven on stored data. Every one of them, and each script of this plan, gets a ticket and
goes to a reviewer that did not build it, the orchestrator's own work included.

**Priorities, inside the phases' order.** First what can do harm today: K2's guard, the folder that is deleted in
use (T1), checks that pass on a fault (T9), the documents that say GitHub checks every push (K1). Then what makes
results trustworthy: a record per check, each game's facts, the ROM check, the locks. Then what removes hand work:
collection, routing, the queue. Then the new seats. Then the round that proves it.

## 16. Commands that validate it

**Run for this audit** (results in section 2):

```
python3 tests/docs_check.py
python3 agents/sim/check_sets.py
python3 -m unittest discover -s agents/sim/calibration/tests
python3 agents/sim/calibration/check.py
make -j4 && sha1sum app/pokeemerald.gba
make check -j4
uv run tests/play/smoke.py
```

**They exist and were not run for this audit** (the rest of today's check set):

```
uv run tests/play/story_check.py -j 4
uv run tests/play/check_harness.py
uv run tests/play/check_server.py
uv run tests/play/check_play.py
uv run tests/play/check_double_ko.py
python3 app/dev_scripts/monotype_rich_palettes.py --check
python3 agents/tickets/ticket.py board        # also rewrites BOARD.md
```

**What the new pieces must answer to.** These do not exist yet. Each is the test its piece is built against; a
name may still change when the piece lands, and this list changes with it.

```
python3 agents/orchestrator/check_config.py                   # roles, launchers, tables agree with models.yaml; hook installed
python3 agents/orchestrator/check_seats.py                    # every seat starts; its run record names its model
python3 -m unittest discover -s agents/orchestrator/tests     # scheduler, locks, routing, collection, manifest, the draw
python3 agents/tickets/ticket.py check                        # all tickets in the new form
python3 agents/orchestrator/scheduler.py plan fleet --dry-run        # 18 slots, 54 games, the balanced draw
python3 agents/orchestrator/scheduler.py plan sim --dry-run          # no fight asked twice, one hash
python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json   # a lost slot's job moves
python3 agents/orchestrator/locks.py status                   # what holds what on this machine
make -j4                                                      # with an emulator of this checkout alive: refused
sh agents/teams/worktree.sh ID                                # with a build of another commit: refused
git config core.hooksPath .githooks                           # installs the hook (setup.sh does it)
python3 agents/orchestrator/pre_push.py --list                # the checks this change needs, and why
python3 agents/orchestrator/pre_push.py                       # runs them; one record per check
python3 agents/orchestrator/aggregate.py ROUND --check        # every planned job has its files; gaps are named
python3 agents/orchestrator/run_round.py draw ROUND --seed N  # who plays what; the counts of section 13
python3 agents/orchestrator/run_round.py report ROUND         # the round's folder and the report's draft
python3 agents/orchestrator/run_round.py compare ROUND EARLIER
```

**What the validation round must show** (phase 7), each with its evidence:

1. Every seat starts, and its run's own record names the model and effort it was given.
2. A cloud session starts with the model and effort asked for (one Haiku caretaker; the session's details name
   the model that served it).
3. A slot is given a job, loses it on purpose, and the job finishes on another slot.
4. One simulator share run twice gives the same rows, compared file against file.
5. A player plays to the first Badge; its folder holds every fact of the manifest and a Badge save; a second
   game starts from that save.
6. The round's folder is built and its report generated; a job left out on purpose appears as missing.
7. A ticket goes through every state; the same name as builder and reviewer is refused.
8. QA runs the checks again in a checkout of its own, and its records agree with the builder's.
9. The documentation specialist's change passes `docs_check.py` and the reviewer.
10. With the owner's switch on: a push to `dev` gives a green run on GitHub.

## 17. For the owner to decide

Five come first; nothing of phases 2 to 8 that depends on them is built before the answers.

| # | Decision | Recommended |
|---|---|---|
| **D1** | **Rounds and cost.** `CLAUDE.md` says: a round only on your word, one team at a time, a yes for anything that costs tokens beyond the session. The brief has four teams at once, idle machines simulating, a full test every night. Four yes-or-no lines: (a) four teams side by side inside one round; (b) a round with players still only on your word; (c) idle machines simulate from a list you approved, up to a limit you name; (d) a nightly test on GitHub's machines only, without players, interviews and pictures | (a) yes. (b) yes. (c) yes, and the limit is yours to name. (d) yes |
| **D2** | **Who approves what.** The brief lets the art director approve art and keeps "major" design decisions for you. `CLAUDE.md` wants your yes for all new art and every balance change | `CLAUDE.md` stays: directors and leads recommend, you say yes. Say which small things, if any, you no longer want to be asked about |
| **D3** | **GitHub's checks.** I cannot see the repository's settings. No run since Dec 25; the last two failed at the documents check, which passes today. Also: nothing on GitHub refuses a forced push to `master` or `dev` | Please open Settings, Actions, and say what it shows; if it is off, switch it on. Protect `master` and `dev` against forced pushes |
| **D4** | **The models.** Your table, with two seats it does not name: the senior coder (Opus) and the sessions that look after machines | Your table as written. Keep the senior coder for hard tickets and second tries. Caretakers on Haiku at medium. (You asked for the orchestrator at high; this session runs one step above, at "xhigh". That is your setting when you start a session) |
| **D5** | **When to start, and what a yes covers.** This week's allowance is nearly used up and starts again on Dec 31, 19:00 UTC. Steps 1b, 3.1 to 3.3, 3.6, 4.1, 5.1, 5.2, 5.4 are scripts and fixes. Three steps spend a little on agents: starting each seat once (2.2), one machine for one share (3.5), the four teams once on round 4's stored data (5.5). Phase 7 needs machines and a few players | Scripts and fixes now. The three small spends with your yes here. Phase 7 after the allowance starts again, on your word |

Four smaller ones can follow:

| # | Decision | Recommended |
|---|---|---|
| **D6** | **What a machine may run unasked.** Today one command (`fleet.sh play`), by your rule of Dec 28. A pool machine needs one more (`run_job.py` with a job's name), which is wider | Allow it for jobs named in the queue only |
| **D7** | **The five levers.** Your brief of Dec 28 had the mentor's advice and the TMs as one lever and "how levels come" as the fifth. Your brief of Dec 29 has moves and TMs as their own family and the boss's AI as the fifth. Every family of both lists can be measured today | The Dec 29 list in every document; "how levels come" stays the level step of every measurement |
| **D8** | **Round 5's saved games.** They are in no branch on GitHub. Do you have a copy on your PC? | If yes, I put them into the repository in round 4's form. If no, they are lost and the handoff says so |
| **D9** | **A fixed copy of the emulator.** Machines download "whatever mGBA built last", which changes and breaks the adding-up of simulator results. A fixed copy must be kept somewhere machines can fetch it; a public place is yours to allow | A file on a GitHub release of this repository named for tools, after its licence is checked |

Said plainly, so you can object: the nine teams become checklists under the four (section 14); one role file
serves several seats where only the model differs; novice and expert players and a leaner fleet are left as later
questions.

## 18. Assumptions still to verify

| # | Assumed | How to verify |
|---|---|---|
| V1 | a cloud session takes a model and an effort; about 19 run at once; the orchestrator counts among them | start one Haiku caretaker (phase 7); the limit is from the handoff |
| V2 | GitHub's checks are off by a repository setting; its machines are free for a public repository | the owner's settings page (D3). Seen from here: listed as active, no run since Dec 25 |
| V3 | the ROM builds to the same bytes on every machine | seen: one hash per run on 18 machines; here from clean (section 2). The compiler comes from the machine's package list and is not fixed |
| V4 | the emulator build the 18 machines used can still be had, and fixing it does not change fights | find the build by its sha1 (in every settings file); repeat one stored share and compare (step 3.4) |
| V5 | Haiku is good enough as interviewer, doc-keeper and caretaker | measure on the first round against Sonnet on the same games |
| V6 | leads on the top model are worth four times the price | count real tickets per lead run before and after |
| V7 | a timed message wakes the orchestrator's session while a round runs, and a waking is cheap enough | try in phase 7; measure the tokens of one waking |
| V8 | a coder's emulator tools show its own worktree's ROM | try once with a ROM that differs (T20) |
| V9 | a push whose commits lack the session's two last lines is accepted | try on a machine's branch before `keep.sh` changes (K6) |
| V10 | how long an idle machine is kept before it is taken back | time one |
| V11 | a save made on one build loads on a later one | the launcher resumes after rebuilds today; try a Badge save across a change to wild lists |
| V12 | a single game's start and end | recorded nowhere; a fleet's are in the handoff; the game's facts file records them from now on |
| V13 | the list prices of Dec 10 | they rank the seats; the allowance is what limits |
| V14 | the checks not run for this audit still pass | run them before the first change that touches what they cover |
| V15 | a subagent may search the web for the research seat | the tools are offered to a subagent (section 4); not used here |
| V16 | a workflow on GitHub can hand results back | today it may only read the repository; needed only for simulator shares there |
| V17 | earlier rounds than the 285 games in the table had no novice or expert games | this copy holds 50 commits; the older history was not read |
