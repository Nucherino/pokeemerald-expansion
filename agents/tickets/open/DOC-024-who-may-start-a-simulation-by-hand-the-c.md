---
id: DOC-024
team: docs
owner_team: balance
title: Who may start a simulation by hand: the commands document says one thing and the queue another
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best for us: standing yes. Every simulation goes through the queue. You give a standing yes, with an end day, for simulations on the orchestrator's own machine; one on a cloud machine keeps its own yes. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the builds and reviews of DOC-019 (the balance brief)
evidence: both reviews of DOC-019 (its Log, Dec 30, commits ac37408d and 552ff494): docs/WORKFLOWS.md, "Balance", gives lines that start agents/sim/sim.py by hand and, under "Unattended", two scripts that start it outside the queue with OWNER_YES=1; agents/orchestrator/scheduler.py, `held()`, holds every simulator job for the owner's dated yes; agents/sim/README.md lists the two scripts without a word on the queue
depends_on: DOC-019, TLS-150
paths: docs/WORKFLOWS.md, agents/sim/README.md, agents/orchestrator/README.md
assignee: doc-keeper-224
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The queue starts no simulator job without the owner's dated yes, and counts its emulators with the locks. The
commands document's section "Balance" still gives the lines that start the simulator by hand, where it takes no
lock and asks for no yes, and names two unattended scripts that start it with 11 emulators and rebuild the ROM.
`CLAUDE.md` counts the simulator among the scripts that cost nothing. So a simulation has two ways to start, and
the documents do not say who may use which. A simulation costs no tokens; started by hand beside a build or a
story check it breaks rule 2 of `CLAUDE.md` without anything noticing.

## Expected outcome
The owner has said who may start a simulation and how, and the commands document, the simulator's guide and the
queue say the same.

## Proposed change
Three options; the owner picks one.
- A, best practice: one way. Every simulation is a job of the queue and starts on the owner's dated yes. The
  hand-run lines of "Balance" stay as what a job's command is made of, not as lines to type; the two unattended
  scripts are named as history.
- B, best for us: the queue for every simulation, and a standing yes of the owner, with an end day, for
  simulations that run on the orchestrator's own machine and cost no tokens. A simulation on a pool machine keeps
  its own yes. The documents say so; the hand-run lines go as in A.
- C: both ways stay. The documents say that a line typed by hand is the orchestrator's alone, takes no lock, and
  is never started beside a build, a story check or a player.

## Accepted when
- The owner's dated yes names the option.
- `docs/WORKFLOWS.md` "Balance" and "Jobs and locks", `agents/sim/README.md` and the orchestrator's guide agree
  with it and with each other; `python3 tests/docs_check.py` passes.
- No file of the simulator's code changes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-q.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: standing yes. Every simulation goes through the queue. You give a standing yes, with an end day, for simulations on the orchestrator's own machine; one on a cloud machine keeps its own yes. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: For this ticket's first writer, from QA N's one should-fix on DOC-035 (Dec 31, at f59783a3; a sentence of the same section of the same file, so it is put right here as point 8 of the notes): the standing list in docs/WORKFLOWS.md, 'Jobs and locks', renders the brief's 'Phase 7 paid validation' as 'a paid trial run of players or of the simulator'. The owner's Phase 7 (the ledger, section 4, row O12) had four steps, each on its own yes: the seat probe, one real pool machine with a test job, one simulator job, and players only after all three passed. QA: 'the gloss should name all four steps or none'.
- 2026-12-31, orchestrator: assignee set to 'doc-keeper-224' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
