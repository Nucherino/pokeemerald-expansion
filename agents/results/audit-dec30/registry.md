# The audit of Dec 30: the registry of teams, seats and subsystems

Everything here was found in the repository, not assumed. Labels: [V] verified in this session by reading the
file or running the command named; [E] estimated, not executed; [U] not verified, with the reason. The state of
each row is kept current in section 5; the test records are in `baseline/tests.md`.

## 1. What was found, and where

| Kind | How many | Where it is defined |
|---|---|---|
| Owner's teams and other groups of seats | 8 groups, 29 seats | `agents/config/models.yaml` (`seats`); `agents/teams/README.md`, "The seats" [V] |
| Role files | 9 | `.claude/agents/*.md`; four seats have none (orchestrator, player, interviewer, caretaker) [V] |
| Teams that look at one side of the game ("lens teams") | 9 | `agents/teams/README.md`, the first table, and one brief each in `agents/teams/` [V]; `agents/teams/known_not_faults.md` is the list all of them read so that a known thing is not reported again |
| Subsystems (scripts, checks, stores) | 24 | the folders and scripts named in section 4 [V] |

A ticket carries both names: `team` is the lens team, `owner_team` the owner's team. The two fit together as
`agents/tickets/` shows [V, counted from the 312 ticket files]: balance = balance; player-experience = text; art =
ui + animation + sprites; engineering = bugs + tools; documentation = docs; qa = release.

## 2. The groups of seats

`current_model` and `current_effort` are the settings in force on the audit's branch since TLS-109 (the owner's
decision of Dec 30); on `dev` the older settings stand until the first landing.

| team_id | team_name | source | responsibility | dependencies | current_model | current_effort | baseline_status | ticket_refs | frozen_surfaces | test_method | owner_gate |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G-BAL | balance | `models.yaml` `balance.*` (5 seats); `agents/teams/balance.md` | finds fights too hard or too easy against the owner's bands, from the simulator's tables and finished games; proposes, never changes the game | S-SIM, S-CAL, S-ROUND, S-TICKETS; G-ORC starts every member | lead and research lead Fable; simulation analyst Fable; encounter and experiment analysts Sonnet | high; medium for the simulation analyst | 34 tickets (29 complete, 5 rejected) [V]; four of the five seats (the research lead and the three analysts) have no stored work [V, the lead's audit]; the lead's audit: section 5 | BAL-001 to BAL-034; TLS-111, TLS-134, TLS-136, TLS-137, TLS-150 to TLS-153, DOC-019 | `agents/sim/sim.py`, `real_teams.py`, `agents/sim/calibration/` data, stored results | the checks `sets` (0.3 s; it needs a built checkout), `sim-tests` (0.7 s; four tests of the tuning guard, none of `sim.py`), `calibration-tests` (1.9 s), `calibration-check` (41 to 48 s) [V]; a simulator run is not a test this audit may start | every balance change; a simulator job on a machine; players |
| G-PX | player-experience | `models.yaml` `player-experience.*` (6 seats); `agents/teams/text.md`; `agents/players/` | play testers play the game like a person and report; an interviewer asks them; the lead reads digests and proposes | S-PLAYERS, S-MCP, S-ROUND, S-APPROVAL, S-TICKETS | lead and research lead Fable; coordinator and analyst Sonnet; player Haiku; interviewer Haiku | high; interviewer medium | 33 tickets, all complete [V]; six player rounds (357 games) in `agents/results/rounds.md`, of which 285 games have a row in `playthrough_runs.csv`, 126 have stored files, and round 5 has neither [V, the lead's audit]; the team has no brief of its own (`text.md` is a lens brief) and three of its seats have no stored work; round 4's interviewers ran on Sonnet at low effort, not on the setting named here; nothing run in this audit | TXT-001 to TXT-033; TLS-110, TLS-129 to TLS-134, TLS-137, TLS-146, TLS-154 to TLS-159 | `agents/saved_runs/`, `agents/mcp/saves/`, stored results | `tests/tools_check.py` (21 to 36 s on this machine), the checks `server` (48.4 s) and `play-tools` (565.1 s), `fleet.sh play` refusing without its approvals (a test of `tools_check.py`) [V]; a real player is a paid run | every player and interviewer; story and text changes |
| G-ART | art | `models.yaml` `art.*` (6 seats); `agents/teams/ui.md`, `animation.md`, `sprites.md` | finds unclear screens, weak animations, wrong sprites, from sheets of pictures; proposes and validates art | S-PLAY (sheets), S-GEN, S-TICKETS; an inspector looks at the pictures | lead and art director Fable; three artists Sonnet; visual QA Sonnet | high; visual QA low | 76 tickets (63 complete, 13 rejected) [V]; of its six seats only the lead and visual QA have stored work, and the artists' role file is of Dec 30 (TLS-109) [V, the lead's audit] | UI-001 to UI-031, ANI-001 to ANI-033, SPR-001 to SPR-012; TLS-160 to TLS-163, DOC-020 | `app/` and its generators (`app/dev_scripts/`) | the check `palettes` (5.0 s in the audit's own run; the record `dev` holds for that commit is a skip) [V]; screen and animation sheets need the emulator, the album needs pictures a played game left on its machine, and each sheet needs an inspector | new art; a screen drawn again (three options as pictures) |
| G-ENG | engineering | `models.yaml` `engineering.*` (7 seats); `.claude/agents/coder.md`, `senior-coder.md`, `code-reviewer.md` | builds approved tickets, one coder a ticket in its own worktree; a reviewer that did not build it tries to make it fail | S-GATE, S-LOCKS, S-QUEUE, S-TICKETS, S-CONFIG and every check | lead and architect Fable; three programmers Sonnet; senior coder Opus; code reviewer Sonnet | high; senior coder and reviewer medium | 160 tickets: bugs 18 (16 complete, 2 rejected), tools 142 [V]; its seats as measured in this audit: section 6 | TLS-107 to TLS-142 | everything frozen is outside its paths in this audit | the 19 checks of the gate; each ticket's own tests | none for tool fixes; the owner's yes for a ticket marked so |
| G-DOC | documentation | `models.yaml` `documentation-routine`, `documentation-architectural`; `.claude/agents/doc-keeper.md`; `agents/teams/docs.md` | keeps the documents true after a merge | S-DOCS; every subsystem it describes | Haiku (routine); Sonnet (architecture) | medium; high | 8 tickets (7 complete, 1 open in this audit) [V] | DOC-001 to DOC-008 | none | the check `docs` (0.2 s): `tests/docs_check.py` [V] | the showcase's wording; `CLAUDE.md` (the owner sees each diff) |
| G-QA | qa-release | `models.yaml` `qa-release`; `.claude/agents/qa-release.md`; `agents/teams/release.md` | checks merged work it neither built nor reviewed, in a checkout of its own; a release people can play | every check; S-REL, S-SHOW | Sonnet | high | 3 runs in this audit before 04:30, all "ready" with findings [V]; 1 ticket (REL) complete | REL-001; each ticket's QA line | none | its own re-runs; `make release` is not run in this audit (it builds another ROM) | a release; anything public |
| G-ORC | orchestrator | `CLAUDE.md`; `models.yaml` `orchestrator` | starts every agent, writes tickets, reads every diff, merges, keeps ledger and documents, brings the owner the decisions | every other row | Fable | the session's | 9.65M of the session's 19.82M weighted tokens at 04:27 UTC [V] | DOC-007, DOC-008; TLS-117 | none | this ledger and the tickets' Logs, read by QA | every decision that is the owner's |
| G-CARE | caretaker | `models.yaml` `caretaker`; `agents/orchestrator/WORKER.md`; `agents/players/fleet_machine.md` | the cloud session that looks after one machine: runs the job it is given and writes its record | S-QUEUE, S-LOCKS, S-APPROVAL, S-CLOUD | Haiku | medium | never started in this form [V: no cloud session of this audit yet] | TLS-113, TLS-114, TLS-121 | none | `run_job.py` tests; the first check machine is the real test (the owner's yes O19) | every machine: O16 and O19, script-only, five at most, until Dec 31 19:00 UTC |

## 3. The nine lens teams

Each is one brief that a team lead (Fable, high effort since TLS-109) follows for one round; a round starts only
on the owner's word. "Reads first" costs no tokens.

| team_id | team_name | source | responsibility | dependencies (reads first) | may cost tokens | tickets [V] | owner team | test_method | owner_gate |
|---|---|---|---|---|---|---|---|---|---|
| L-BAL | balance | `agents/teams/balance.md` (32 lines) | fights against the win targets | `check_sets.py`, calibration reports, the simulator (no tokens; the cloud machines of a big run cost money: about $5.2 and $9.7 in `rounds.md`) | players' first tries | 29 complete, 5 rejected | G-BAL | as G-BAL | balance; simulator jobs |
| L-BUG | bugs | `agents/teams/bugs.md` (16) | things that break or block the game | `make check`, smoke, story check, `playthrough.py --report` | players | 16 complete, 2 rejected | G-ENG | the checks `unit-tests`, `smoke`, `story` | players |
| L-UI | ui | `agents/teams/ui.md` (19) | unclear, crowded or broken screens | `tests/play/screens.py`, `album.py --new` | an inspector a sheet | 25 complete, 6 rejected | G-ART | a sheet that was looked at | a screen drawn again |
| L-TXT | text | `agents/teams/text.md` (16) | typos, overflowing lines, wrong lines | the story check's sheets of text boxes | an inspector a sheet | 33 complete | G-PX | the check `story`; a sheet | story and wording |
| L-ANI | animation | `agents/teams/animation.md` (17) | moves that should feel stronger | `tests/play/anim_sheet.py` (it keeps no picture from before a change: TLS-162) | an inspector a sheet | 29 complete, 4 rejected | G-ART | a sheet that was looked at; the animation tests inside the game are compiled out unless switched on by hand (TLS-163) | every animation change (the brief asks for the owner's yes before each) |
| L-SPR | sprites | `agents/teams/sprites.md` (13) | sprites misplaced, clipped, wrong colour | `agents/players/album.py` (it draws from pictures a played game left on its machine; no clone holds them: TLS-160) | an inspector a sheet | 9 complete, 3 rejected | G-ART | the check `palettes`; a sheet | new art |
| L-DOC | docs | `agents/teams/docs.md` (14) | documents that no longer match the code | the diff since the last round | a doc-keeper | 7 complete, 1 open | G-DOC | the check `docs` | `CLAUDE.md`, the showcase |
| L-TLS | tools | `agents/teams/tools.md` (14) | faults of the players' own tools and the orchestrator's scripts | `check_harness.py`, `talk.py`, the tools' checks | a coder a fix | 108 complete, 34 open in this audit | G-ENG | the checks `tools`, `orchestrator-tests`, `harness`, `play-tools` | none for tool fixes |
| L-REL | release | `agents/teams/release.md` (11) | a patch people can play | `make release`, smoke on it, the showcase | none | 1 complete | G-QA | not run in this audit | a release |

## 4. The subsystems

Times are the passing records of the commit on `master` (`agents/results/checks/239fcb8f…/` and the audit's
`baseline/`), on this 4-core machine [V]. "Frozen" means this audit changes nothing there.

| team_id | team_name | source | responsibility | dependencies | test_method (time) | frozen_surfaces | ticket_refs | owner_gate |
|---|---|---|---|---|---|---|---|---|
| S-GAME | the game and its ROM | `app/` | everything compiled into the ROM and the patch | the toolchain; S-GEN | the checks `build` (1.3 s when nothing changed), `unit-tests` (541.4 s), `palettes` (5.0 s) | all of it; ROM sha1 `015f9ed3…` [V, unchanged] | none in this audit | every change |
| S-UNIT | the tests inside the game | `tests/unit/` | `make check`: a gameplay change's test | S-GAME | `unit-tests` (541.4 s) | guarded (`unit-tests`); not changed | none | with the game |
| S-PLAY | the play checks | `tests/play/` | smoke, server, play tools, harness, double knock-out, story check; sheets of screens and animations | S-GAME's ROM, S-MCP, S-LOCKS | `smoke` 54.5 s, `server` 48.4 s, `play-tools` 565.1 s, `harness` 8.2 s, `double-ko` 17.6 s, `story` 5,569.2 s (93 minutes; one part of nine, two types, took 709.1 s here) [V]; the sheets are the queue's kind `picture-sheets`, for which no time is stored, and `anim_sheet.py` has no test | guarded (`check-scripts`) | TLS-112 (in parts), TLS-162 | none |
| S-GATE | the push gate | `agents/orchestrator/pre_push.py`, `agents/config/test-routing.yaml`, `.githooks/pre-push` | which checks a change needs; one record a check; refuses a push to `dev` or `master` without them | S-LOCKS, every check | `orchestrator-tests` (58.7 s for the folder at the baseline); 44 gate tests since TLS-112 | guarded (`gate`) | TLS-107, TLS-112, TLS-116, TLS-119, TLS-120, TLS-140, TLS-141, TLS-147 | the owner's rule for `master` (O1) |
| S-LOCKS | the locks | `agents/orchestrator/locks.py` | at most four emulators, one build, one job a group on a machine | `/proc`, `agents/config/resources.yaml` | `test_locks.py`; four of its tests depend on the machine's load [V] | none | TLS-102, TLS-127, TLS-128 | none |
| S-QUEUE | the queue and the job runner | `scheduler.py`, `run_job.py`, `WORKER.md`, `resources.yaml` | which job a machine runs next; a job's record | S-LOCKS, S-APPROVAL, git | `test_scheduler.py` (53 tests), `test_run_job.py`; a replay file | none | TLS-108, TLS-113, TLS-114, TLS-121, TLS-122, TLS-137, TLS-138, TLS-148, TLS-149 | every machine (O16) |
| S-APPROVAL | approval of paid jobs | `job_auth.py`, `authorized_jobs.json`, `resources.yaml` (`spending`), `.claude/settings.json`, `agents/players/fleet.sh` | no player and no pool job without the owner's dated yes and a spending approval that covers it | S-QUEUE, GitHub (`dev`) | `tests/tools_check.py` (74 tests at the baseline, 97 since TLS-110 and TLS-125; 21 to 36 s) | `.claude/settings.json` (changed only by TLS-115, the owner's O4) | TLS-108, TLS-115, TLS-129 to TLS-132, TLS-141 | all of it |
| S-TICKETS | the ticket tool | `agents/tickets/ticket.py`, `BOARD.md`, `CLOSED.md` | one writer; legal moves; the board | git worktrees | the check `tickets` (0.1 s); `test_tickets.py` (42 tests since TLS-124) | closed tickets are stored evidence | TLS-123, TLS-124, TLS-139, TLS-145 | none |
| S-EVIDENCE | stored evidence | `tests/evidence_check.py`; `agents/results/`, `agents/saved_runs/`, `agents/sim/calibration/`, `agents/mcp/saves/` | what rounds and simulations left is not changed | git | the check `evidence` (3.1 s): 4,135 files, 0 changed [V]; since TLS-125 also against `origin/dev` (4,191 files, 274 closed tickets) | all of it | TLS-125, TLS-147 | none |
| S-COST | cost counting | `agent_cost.py`, `agents/results/rounds.md` | what a session, an agent and a ticket cost | the runtime's transcripts | `test_agent_cost.py` (59 tests since TLS-126) | `rounds.md` only grows | TLS-117, TLS-126 | none |
| S-CONFIG | seats and settings | `check_config.py`, `conf.py`, `models.yaml`, `.claude/agents/` | role files, launchers and guides say what the settings say; role files withhold the session tools | none | the check `config` (1.7 s); 20 tests | none | TLS-109, TLS-135, TLS-142 | the seats (O8) |
| S-DOCS | the documents | `docs/`, the guides in each folder, `tests/docs_check.py` | every path and command a document names exists | every subsystem | the check `docs` (0.2 s) | none | DOC-007, DOC-008 | `CLAUDE.md`, the showcase |
| S-TOOLS | the tools' own checks | `tests/tools_check.py` | the players' launchers and the fleet's lines refuse what they must | S-PLAYERS, S-APPROVAL | the check `tools` (23.2 s) | guarded (`check-scripts`) | TLS-108, TLS-110, TLS-125 | none |
| S-ROUND | a round's evidence | `aggregate.py`, `draw.py`, `digest.py` | a round's manifest; a draw of games; digests for the leads | S-EVIDENCE, git branches of machines | `test_aggregate.py` (18), `test_draw.py`, `test_digest.py` | stored rounds are read only | TLS-110, TLS-111, TLS-134, TLS-143, TLS-152, TLS-154, TLS-155 | none |
| S-SIM | the simulator | `agents/sim/` (`sim.py`, `real_teams.py`, `check_sets.py`) | boss fights inside the ROM with no model involved | S-GAME's ROM, S-LOCKS | the checks `sets` (0.3 s; in a checkout without a build it ends in a traceback, exit 1: TLS-153), `sim-tests` (0.7 s; four tests of the tuning guard, no test fights a battle through `sim.py`) | `sim.py`, `real_teams.py`, `harness.lua`, `sim.c`, `monotype_sim.h` (the files the evidence check fingerprints; the simulator's own configuration hash is another thing) [V, unchanged] | TLS-136, TLS-150 to TLS-153 | every run on a machine; every change |
| S-CAL | the calibration | `agents/sim/calibration/` | sets simulator results against the owner's bands | S-SIM's tables | the checks `calibration-tests` (1.9 s), `calibration-check` (47.7 s in the baseline, 41.3 s in the lead's run) | its data | none | the bands |
| S-PLAYERS | the launchers and the fleet | `agents/players/` | starts and looks after players and interviewers; backs games up | S-MCP, S-APPROVAL, S-LOCKS | `tests/tools_check.py`; no player is started | saved games | TLS-110, TLS-129 to TLS-133 | every start |
| S-MCP | the play server | `agents/mcp/` (`mcp_server.py`, `play_tools.py`, `play/`, `harness.lua`, `setup.sh`, `cloud_setup.sh`) | offers the game to an agent as tools; runs inside the emulator | mGBA, S-GAME's ROM | the checks `server`, `play-tools`, `harness` | `harness.lua` (hashed); `saves/` | TLS-116 | none |
| S-GEN | the generators | `app/dev_scripts/` | dialogue headers, redrawn screens, exchange lists, Gym TMs are made by script | S-GAME | the check `palettes` covers one of the 19 `monotype_*` scripts; the story check reads `monotype_boss_text`; the ten scripts that draw screens have no check (TLS-161) | all of it (a generator changes the game) | TLS-161 | with the game |
| S-SHOW | the showcase | `showcase/` | the page that presents the hack | S-REL | not checked by the gate [V: no rule names it beyond documents] | none | none | its wording; every update |
| S-CI | the checks on GitHub | `.github/workflows/ci.yml` | the same checks on GitHub's machines | GitHub Actions | last run Dec 25 [V, `gh api`]; off since | none | TLS-119 | turning them on |
| S-REL | the release build | `make release`, `agents/teams/release.md` | the patch people download | S-GAME | not run in this audit | the ROM | none | a release |
| S-WORKTREE | a coder's own folder | `agents/teams/worktree.sh` | makes a worktree and a branch for one ticket from this folder's finished build, and refuses when that build is not of the commit: uncommitted changes under `app/`, a source newer than the ROM, a source a later commit took away, a ROM older than the folder's own log | S-GAME's build, git | the class `Worktree` of `tests/tools_check.py` runs it on a small made-up repository (inside the check `tools`, 23.2 s); the script itself was read in full. The audit's own worktrees were made with `git worktree add`, because the script needs a built main folder and no ticket here builds the game [V] | none | none in this audit | none |
| S-CLOUD | the cloud environment | the session's environment; `agents/mcp/cloud_setup.sh` | what a cloud machine has when it starts: tools, network, the hook | the Claude Code product | read with the product's own tool [V]; the hook is not installed by it yet | none | TLS-116 | its settings (the owner approves each change in a prompt) |

## 5. Where each row stands

The brief's steps: PENDING, AUDITED (its responsibilities, dependencies and faults read from the files, with
evidence), BASELINED (its numbers measured or marked as not measurable, with the reason), OPTIMIZED (the approved
changes built, or "none warranted" with the reason), REVIEWED (by someone who did not do the work), QA_ACCEPTED,
VERIFIED (the orchestrator recorded the final evidence). BLOCKED names what is missing.

A row's state is that of its slowest approved ticket. Tickets that stay proposed (they wait for the owner or for a
later round) do not hold a row back; they are named. "Closed" means built by one agent, reviewed by another, found
ready by QA and complete in the ticket tool.

| team_id | State (Dec 30, 05:50 UTC) | Evidence | What moves it on |
|---|---|---|---|
| S-COST | QA_ACCEPTED | TLS-117 and TLS-126 closed; nothing else is approved for it | the final evidence at the end of the audit |
| S-EVIDENCE, S-TOOLS | REVIEWED | TLS-125 merged after a review and a fix by another coder (`e860f212`); TLS-108 and TLS-110 closed | QA of TLS-125 (running); TLS-147 (approved) |
| S-TICKETS | BASELINED; three of four approved tickets closed | TLS-123, TLS-124, TLS-139 closed | TLS-145 (approved, from QA's findings) |
| S-GATE | BASELINED; two of eight approved tickets closed | TLS-107 and TLS-112 closed; one real part of the story check passed (`baseline/trial/`) | TLS-119 (being built), TLS-116, TLS-120, TLS-140, TLS-141, TLS-147 |
| S-QUEUE, S-APPROVAL | BASELINED; two closed | TLS-108 and TLS-113 closed | TLS-121 (a second fix), TLS-114 (the senior coder), then TLS-115; TLS-122, TLS-141, TLS-148, TLS-149 approved; TLS-129 to TLS-132, TLS-137, TLS-138 proposed (three need the owner) |
| S-LOCKS | BASELINED; the lock test's correction reviewed and accepted by QA | ledger, section 6 | TLS-127 (approved, hard); TLS-128 proposed |
| S-CONFIG | BASELINED; TLS-109 closed | the seats in force; the probe's script merged and its fix reviewed (`9361bb45`) | QA of the fix (running), then the one probe the owner approved (O18); TLS-135 proposed |
| S-ROUND, S-PLAYERS | BASELINED; TLS-110 and TLS-111 closed | with stand-ins only: no game was played | TLS-152, TLS-154, TLS-155 approved; TLS-129 to TLS-134, TLS-143, TLS-146 proposed; a real player stays closed (O12) |
| G-ENG, L-TLS, L-BUG | BASELINED; 15 of the audit's tickets closed | `audit/engineering.json` (45 findings confirmed); the ledger, section 5 | the open tickets above |
| S-GAME, S-UNIT, S-PLAY, S-SIM, S-CAL, S-GEN, S-MCP | BASELINED (frozen: no change is allowed, so "optimized" will read "none allowed") | fingerprints unchanged (ledger, section 3); all 19 checks have passing records for the commit on `master` (`baseline/tests.md`, section 1) | QA at the end; what the leads found about them is in tickets that wait (TLS-153, TLS-161, TLS-163) |
| G-BAL, L-BAL | BASELINED | the lead's audit, verified (`audit/leads.json`): 7 of 10 findings confirmed in full; of its 10 baseline numbers 3 confirmed and 7 corrected. Its evidence is older than the game as it is now: no stored game of the last round, and the fit of simulator and real games predates BAL-034 | TLS-150, TLS-152 and DOC-019 approved; TLS-151, TLS-153 proposed; a simulator job and a round are the owner's |
| G-PX, L-TXT | BASELINED | the lead's audit, verified: 5 of 8 findings confirmed in full; of 10 baseline numbers 7 confirmed, 2 corrected, 1 not checkable | TLS-154 and TLS-155 approved; TLS-156 to TLS-159 need the owner; a round is the owner's |
| G-ART, L-UI, L-ANI, L-SPR | BASELINED | the lead's audit, verified: 6 of 9 findings confirmed in full; of 8 baseline numbers 7 confirmed, 1 corrected | TLS-161, TLS-162 and DOC-020 approved; TLS-160 needs the owner; TLS-163 touches the game's tests (frozen in this audit) |
| G-DOC, L-DOC, S-DOCS | BASELINED; DOC-007 closed | the documents' check: 38 documents, 0 faults | DOC-009 to DOC-018 and TLS-144 (six being written), DOC-019, DOC-020 |
| G-QA, L-REL, S-REL, S-SHOW | AUDITED | seven QA runs so far, each in a checkout of its own; the release and the showcase are not touched in this audit | the final QA; a release stays the owner's |
| G-ORC | BASELINED | its own cost counted four times (ledger, section 8) | the final report |
| G-CARE, S-CLOUD | AUDITED; its numbers are [U]: no cloud machine has been started | the worker's brief and `run_job.py` read and tested by TLS-113's and TLS-121's reviewers and QA | TLS-114, TLS-116, the landing on `dev`, then the first check machine (O19) |
| S-CI | BLOCKED for running; AUDITED as a file | GitHub's checks are off since Dec 25; turning them on is the owner's (ledger, O3: no check of GitHub's is asked for) | TLS-119 corrects the file (being built); a run needs the owner |
| S-WORKTREE | BASELINED; nothing to change was found | read in full (53 lines); tested by the class `Worktree` in `tests/tools_check.py`, which passed in every run of the check `tools` today | the final QA |

## 6. What this session measured of its own seats [V]

From the records the session keeps of its agents (read by script: role, model, effort, what the runtime
withholds, which tools can be loaded later), for the 32 agents started from a role file before 04:15 UTC:

| Role file | Agents | Model served | Effort | The six session tools |
|---|---|---|---|---|
| `coder` | 9 | Sonnet | high | withheld by the runtime; none among the tools that can be loaded later |
| `code-reviewer` | 17 | Sonnet | medium | the same |
| `qa-release` | 6 | Sonnet | high | the same |

These three role files serve five seats. The other twenty seats are shown by the probe the owner approved
(TLS-142): this session read its role files before TLS-109 changed them.
