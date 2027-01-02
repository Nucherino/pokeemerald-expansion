# Teams, seats and what each depends on

In short, to look things up. The whole: [`agents/teams/README.md`](../../../agents/teams/README.md) (the teams,
the roles, a round) and [the audit's registry](../../../agents/results/audit-dec30/registry.md), a record of
Dec 30, sections 2 to 5.

Two things are called a team:

- A **group of seats** (ids `G-...`): who works. A seat is one role with its model and effort.
- A **lens team** (ids `L-...`): one side of the game, one brief, the `team` field of a ticket.

Ids `S-...` are subsystems: scripts, checks and stores. A round of a team starts only on the owner's word.

## Look

Run at the repository's root. They only read.

```
python3 agents/orchestrator/check_config.py
ls agents/teams
grep -e "^- Seats planned" agents/results/audit-dec30/probe/README.md
ls agents/results/audit-dec30/audit
```

```
checked 9 role files (analyst, ...) for the session tools: ...: 0 faults
checked the settings files and 208 scripts for a model or an effort set elsewhere, and agents/config/models.yaml against the role files, the launchers and agents/teams/README.md: 0 faults
checked the .claude/ folders for a link, the heads of the role files for a permission mode and hooks and those of the command and skill files for allowed tools (by YAML's reader and its own), the tracked files for a second settings file, and .claude/settings.json for an empty permissions.allow and nothing else: 0 faults
checked the tracked Python files outside app/ and beside the build's scripts in 6 folders of app/ (app, app/dev_scripts, app/tools/learnset_helpers, app/tools/mining_minigame, app/tools/misc, app/tools/wild_encounters) for a name of a module of Python 3.13's standard library: 0 faults
checked 9 role files and agents/teams/README.md for the paragraph on commands that work through a folder: 0 faults
README.md
...
worktree.sh
- Seats planned: 25; pass: 25; do not pass: 0
engineering.json
groups.json
leads.json
```

(Cut at `...`. The number of scripts grows with the repository, so yours differs.)

## Groups of seats

Each seat's model, effort and role file: [Seats and models](seats-and-models.md).

| Id | Group | Seats | Depends on (registry, section 2) |
|---|---|---|---|
| `G-BAL` | balance | 5 | `S-SIM`, `S-CAL`, `S-ROUND`, `S-TICKETS`; `G-ORC` starts every member |
| `G-PX` | player-experience | 6 | `S-PLAYERS`, `S-MCP`, `S-ROUND`, `S-APPROVAL`, `S-TICKETS` |
| `G-ART` | art | 7 | `S-PLAY` (sheets), `S-GEN`, `S-TICKETS`; an inspector |
| `G-ENG` | engineering | 7 | `S-GATE`, `S-LOCKS`, `S-QUEUE`, `S-TICKETS`, `S-CONFIG`, every check |
| `G-DOC` | documentation | 2 | `S-DOCS`; every subsystem it describes |
| `G-QA` | qa-release | 1 | every check; `S-REL`, `S-SHOW` |
| `G-ORC` | orchestrator | 1 | every other row |
| `G-CARE` | caretaker | 1 | `S-QUEUE`, `S-LOCKS`, `S-APPROVAL`, `S-CLOUD` |

## Lens teams

The briefs are in `agents/teams/`.

| Id | Brief | Owner's team | Reads first (registry, section 3) |
|---|---|---|---|
| `L-BAL` | `balance.md` | balance | `check_sets.py`, calibration reports, the simulator |
| `L-BUG` | `bugs.md` | engineering | `make check`, smoke test, story check, `playthrough.py --report` |
| `L-UI` | `ui.md` | art | `screens.py`, `album.py --new` |
| `L-TXT` | `text.md` | player-experience | the story check's sheets of text boxes |
| `L-ANI` | `animation.md` | art | `anim_sheet.py` |
| `L-SPR` | `sprites.md` | art | `album.py` |
| `L-STY` | `story.md` | player-experience | `docs/STORY.md`, the story check's steps, `gym_attempts.md`, `agent_reports.md` |
| `L-MAP` | `maps.md` | art | the game's map files read as data (`map_table.py`, `map_sketch.py`, `map_check.py`), `album.py --new` |
| `L-DOC` | `docs.md` | documentation | the diff since the last round |
| `L-TLS` | `tools.md` | engineering | `check_harness.py`, `talk.py`, the tools' checks |
| `L-REL` | `release.md` | qa | `make release`, smoke test on it, the showcase |

`L-STY` and `L-MAP` were added on Dec 31, 2026, after the audit's registry was written: the registry does not
hold them, and their rows are from their briefs.

These say what a brief reads, not what you may run. Some of them play the ROM, and `make release` builds. Some
write under `agents/results/`: `playthrough.py --report` writes stored tables again (`agent_reports.md` and
`gym_attempts.md` may not change at all: `tests/evidence_check.py`, the comment above its `ALLOWED` list),
`album.py` deletes and writes again the sheets in `agents/results/album/`, and `agents/sim/sim.py` adds rows to
`agents/results/sim.csv` (`--out`) and writes its summary over `agents/results/summary.csv` (`--summary`). Read
[Frozen surfaces](frozen-surfaces.md) before you run one.

## Subsystems

| Id | What | Depends on (registry, section 4) |
|---|---|---|
| `S-GAME` | the game and its ROM, `app/` | the toolchain; `S-GEN` |
| `S-UNIT` | tests inside the game, `tests/unit/` | `S-GAME` |
| `S-PLAY` | play checks, `tests/play/` | the ROM, `S-MCP`, `S-LOCKS` |
| `S-GATE` | the push gate | `S-LOCKS`, every check |
| `S-LOCKS` | the locks | `/proc`, `agents/config/resources.yaml` |
| `S-QUEUE` | the queue and the job runner | `S-LOCKS`, `S-APPROVAL`, git |
| `S-APPROVAL` | approval of paid jobs | `S-QUEUE`, GitHub (`dev`) |
| `S-TICKETS` | the ticket tool | git worktrees |
| `S-EVIDENCE` | stored evidence and its check | git |
| `S-COST` | cost counting | the runtime's transcripts |
| `S-CONFIG` | seats and settings | none |
| `S-DOCS` | the documents and their check | every subsystem |
| `S-TOOLS` | the tools' own checks | `S-PLAYERS`, `S-APPROVAL` |
| `S-ROUND` | a round's evidence | `S-EVIDENCE`, the machines' branches |
| `S-SIM` | the simulator | the ROM, `S-LOCKS` |
| `S-CAL` | the calibration | `S-SIM`'s tables |
| `S-PLAYERS` | launchers and the fleet | `S-MCP`, `S-APPROVAL`, `S-LOCKS` |
| `S-MCP` | the play server | mGBA, the ROM |
| `S-GEN` | the generators, `app/dev_scripts/` | `S-GAME` |
| `S-SHOW` | the showcase | `S-REL` |
| `S-CI` | the checks on GitHub | GitHub Actions |
| `S-REL` | the release build | `S-GAME` |
| `S-WORKTREE` | a coder's own folder | the build of `S-GAME`, git |
| `S-CLOUD` | the cloud environment | the Claude Code product |

Each one's files, test method and tickets: the registry, section 4. Its state on Dec 30: section 5.

## Records of the seats and the audits

| Record | Holds |
|---|---|
| [The seat probe](../../../agents/results/audit-dec30/probe/README.md) | what each seat with a role file was served when started once on Dec 30 |
| `agents/results/audit-dec30/audit/engineering.json` | the audits of the gate, locks, queue, approval, launchers, tickets, evidence and cost |
| `agents/results/audit-dec30/audit/groups.json` | the audits of documentation, QA and release, orchestrator, caretaker |
| `agents/results/audit-dec30/audit/leads.json` | the audits of balance, player experience and art |

Four seats have no role file and were not probed: the orchestrator, the player, the interviewer, the caretaker.
`art.style-reviewer`, added on Jan 2, 2027, has one and is not in that result.
What a seat is offered in another kind of session, or after the runtime changes, is [UNVERIFIED]: the probe is
one day's result ([`WORKFLOWS.md`](../../WORKFLOWS.md), "The seat probe").
