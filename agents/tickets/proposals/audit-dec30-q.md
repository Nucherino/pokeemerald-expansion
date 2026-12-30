# The orchestrator, the audit of Dec 30: follow-ups from the builds and reviews of DOC-019 (the balance brief)

## The teams' guide and the lead's role file say that a lead starts no simulator run
team: docs
owner_team: balance
priority: low
size: small
seen: 2
needs_owner: no
evidence: the build and the first review of DOC-019 (its Log, Dec 30, commit ac37408d): the balance brief now says that the lead does not start a simulation; agents/teams/README.md ("Who does what", the row Team lead, column "Never") and .claude/agents/team-lead.md do not
paths: agents/teams/README.md, .claude/agents/team-lead.md
depends_on: DOC-019
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py

### What
Since DOC-019 the balance team's brief says that its lead names the fights and does not start the simulator. The
teams' guide still lists for a lead, under "Never": "changes the game, starts players or other agents, runs
`ticket.py`". A simulator run is not in the list, and the lead's role file does not forbid one either. The same
guide forbids an analyst to start one. A lead of another round reads the guide and the role file, not the balance
brief.

### Expected outcome
The three texts a lead works by say the same: a lead starts no simulator run.

### Proposed change
- `agents/teams/README.md`, the row Team lead, column "Never": "changes the game, starts players, a simulator run
  or other agents, runs `ticket.py`".
- `.claude/agents/team-lead.md`: its line of what the seat never does names a simulator run too. No model, effort
  or tool of the seat changes.

### Accepted when
- Both texts name a simulator run among what a lead never starts.
- `python3 tests/docs_check.py` and `python3 agents/orchestrator/check_config.py` pass (the settings check reads
  the role file against the guide's table).

## Who may start a simulation by hand: the commands document says one thing and the queue another
team: docs
owner_team: balance
priority: normal
size: small
seen: 2
needs_owner: yes
evidence: both reviews of DOC-019 (its Log, Dec 30, commits ac37408d and 552ff494): docs/WORKFLOWS.md, "Balance", gives lines that start agents/sim/sim.py by hand and, under "Unattended", two scripts that start it outside the queue with OWNER_YES=1; agents/orchestrator/scheduler.py, `held()`, holds every simulator job for the owner's dated yes; agents/sim/README.md lists the two scripts without a word on the queue
paths: docs/WORKFLOWS.md, agents/sim/README.md, agents/orchestrator/README.md
depends_on: DOC-019, TLS-150
tests: python3 tests/docs_check.py

### What
The queue starts no simulator job without the owner's dated yes, and counts its emulators with the locks. The
commands document's section "Balance" still gives the lines that start the simulator by hand, where it takes no
lock and asks for no yes, and names two unattended scripts that start it with 11 emulators and rebuild the ROM.
`CLAUDE.md` counts the simulator among the scripts that cost nothing. So a simulation has two ways to start, and
the documents do not say who may use which. A simulation costs no tokens; started by hand beside a build or a
story check it breaks rule 2 of `CLAUDE.md` without anything noticing.

### Expected outcome
The owner has said who may start a simulation and how, and the commands document, the simulator's guide and the
queue say the same.

### Proposed change
Three options; the owner picks one.
- A, best practice: one way. Every simulation is a job of the queue and starts on the owner's dated yes. The
  hand-run lines of "Balance" stay as what a job's command is made of, not as lines to type; the two unattended
  scripts are named as history.
- B, best for us: the queue for every simulation, and a standing yes of the owner, with an end day, for
  simulations that run on the orchestrator's own machine and cost no tokens. A simulation on a pool machine keeps
  its own yes. The documents say so; the hand-run lines go as in A.
- C: both ways stay. The documents say that a line typed by hand is the orchestrator's alone, takes no lock, and
  is never started beside a build, a story check or a player.

### Accepted when
- The owner's dated yes names the option.
- `docs/WORKFLOWS.md` "Balance" and "Jobs and locks", `agents/sim/README.md` and the orchestrator's guide agree
  with it and with each other; `python3 tests/docs_check.py` passes.
- No file of the simulator's code changes.
