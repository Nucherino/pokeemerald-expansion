# The orchestrator, the audit of Dec 30: follow-ups from the review of TLS-213 and from the comparison of round 4's players (Dec 30, 22:08 UTC)

## The `tools` check runs on every push that changes a tracked Python file outside `app/`
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the build and both code reviews of TLS-213 (Dec 30, at `5812461f` and `92176728`): `tests/tools_check.py` reads every tracked Python file outside `app/` for an import of `agents/sim/sim.py` (class `SimulatorImports`), but `agents/config/test-routing.yaml` runs the `tools` check only for some paths: a push that changes only a script under `agents/orchestrator/`, `agents/tickets/` or `showcase/`, or most of `tests/play/*.py`, does not run it; the builder's proposed rule (`**/*.py` except `app/**`) is untried and misses a Python file without the ending
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
depends_on: TLS-213, TLS-218
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/pre_push.py --list

### What
Since TLS-213 the `tools` check holds a rule about every tracked Python file outside `app/`: none imports the
simulator's file. The gate's table runs that check only when a push changes one of the paths it names for it.
A new import in a script outside those paths passes a push that changes only that script. It is caught at the
next landing, where all 19 checks run, and not before.

### Expected outcome
A push that changes a tracked Python file outside `app/` runs the `tools` check, so the rule speaks where the
change is made.

### Proposed change
`agents/config/test-routing.yaml`: one more rule that asks for `tools` when a `.py` file outside `app/`
changes, with its why. A test in `test_routing.py`: every tracked Python file the check reads asks for `tools`.
Say in the rule's why what it misses (a Python file without the ending, if that stays so). The generated page
follows from its script. It adds a check for more paths and takes none away.

### Accepted when
- A test that fails before: a changed script under `agents/orchestrator/`, `agents/tickets/` and `showcase/`
  each asks for `tools`.
- Over every tracked path, and over made-up ones, no path asks for fewer checks or guards than before.

## After a lost fight the play tools show 0 Badges and money far above the cap: find out why
team: tools
owner_team: engineering
priority: high
size: normal
seen: 7
needs_owner: no
evidence: seven reports of round 4's players, found by the QA agent of the audit's comparison of the two players' lines (Dec 30; the reports are in round 4's stored files, `bugs.md` of the games `steel-average-2-r4f`, `ground-average-2-r4f`, `grass-average-0-r4f`, `ghost-average-2-r4e`, `electric-average-2-r4e`, `grass-average-1-r4e`, `normal-average-1-r4e`): right after a lost fight the state the tools show reads Badges 0 (or 2, or 5 of 8), money such as 1,176,941,710 (the game's cap is 999,999), the place as the lobby of Verdanturf's Battle Tent and the story line back at the game's start; in four reports it read right again a moment later ("looks like a transient memory read during the whiteout screen"); in three the player took it for lost progress; all seven games went on to 8 Badges; no ticket and no line of `agents/teams/known_not_faults.md` names it; `agents/mcp/play/game.py` reads the save blocks through `gSaveBlock1Ptr` and `gSaveBlock2Ptr`
paths: agents/mcp/play/, tests/play/
depends_on: -
tests: uv run tests/play/smoke.py; python3 tests/tools_check.py

### What
Seven of round 4's 126 games reported that, right after a lost fight, the state the play tools show was
wrong: no Badges, money in the hundreds of millions, the wrong place, the story back at its start. Four say it
read right again a moment later. A player that believes its progress is lost spends sessions, and tokens, on
finding out, and may play on from a wrong idea of where it is.

### Expected outcome
The cause is known and written down: the tools reading the game's memory at a moment when it is not valid
(the screen after a lost fight), or a fault of the game. If it is the tools: the state they show is never the
wrong one, and a test shows it. If it is the game: a ticket of its own for the owner.

### Proposed change
Read the seven reports and the sessions around them in round 4's stored files. Read how the tools find the
save blocks and when the game moves or clears them around a lost fight. If the read is at fault: the tools
wait until the game's state is valid again before they show it, or say that it cannot be read now. A step in
a play check that loses a fight and reads the state on the screens that follow. No file of the game, no saved
game and no stored result changes; `agents/mcp/harness.lua` is held by the evidence check: if the fix needs it
or the game, stop and bring it to the owner.

### Accepted when
- The cause is written into this ticket's Log with the evidence that shows it.
- If the tools: a test or a play check's step that fails before and passes after; the seven games' reports
  are explained by it.
- If the game: a ticket for the owner, and a line in `agents/teams/known_not_faults.md` until it is fixed.
