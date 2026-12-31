---
id: DOC-024
team: docs
owner_team: balance
title: Who may start a simulation by hand: the commands document says one thing and the queue another
status: complete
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
reviewer: code-reviewer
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
2026-12-31: complete. QA's ready and a reviewer's look at 7f5a8d94 (Dec 31); nothing must be fixed; one sentence of a picture goes to DOC-046.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-q.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: standing yes. Every simulation goes through the queue. You give a standing yes, with an end day, for simulations on the orchestrator's own machine; one on a cloud machine keeps its own yes. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: For this ticket's first writer, from QA N's one should-fix on DOC-035 (Dec 31, at f59783a3; a sentence of the same section of the same file, so it is put right here as point 8 of the notes): the standing list in docs/WORKFLOWS.md, 'Jobs and locks', renders the brief's 'Phase 7 paid validation' as 'a paid trial run of players or of the simulator'. The owner's Phase 7 (the ledger, section 4, row O12) had four steps, each on its own yes: the seat probe, one real pool machine with a test job, one simulator job, and players only after all three passed. QA: 'the gloss should name all four steps or none'.
- 2026-12-31, orchestrator: assignee set to 'doc-keeper-224' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, doc-keeper-224: DOC-024 part 1: points 1-5 and 8 written in docs/WORKFLOWS.md; docs_check, reference, settings and evidence checks pass. No standing yes is recorded. Found: sim README's rival_shift row is untrue.
- 2026-12-31, doc-keeper-225: DOC-024 part 2: points 6 and 7 written in the simulator's and orchestrator's guides (99512406, 56985f6a, 8595c4f9); docs, reference, settings and evidence checks pass. Left: rival_shift row of agents/sim/README.md is untrue.
- 2026-12-31, code-reviewer: verdict fix for commit 8595c4f9a7cd750bdb3c5328c643d070fa312c39: Review of DOC-024 at 8595c4f9: fix. Rule and holds match the scripts; to fix: the fleet job command exceeds 120 min at the page's speed, "No arguments"/sim.csv still describe typed runs, "With none" lost its antecedent, the sim README's rival_shift row contradicts Balance.
- 2026-12-31, doc-keeper-226: Fix pass of DOC-024: all four findings put right (a full type's share is cut into jobs; where a job's rows go; "with none"; rival_shift.py's row); checks pass.
- 2026-12-31, code-reviewer: verdict accept for commit 194d658404087d4c370ad394634c2014a9e7f0b7: Second look at DOC-024 at 194d6584: accept; the four findings are put right, the fix broke no sentence, checks pass. Notes only: rival_shift.py's docstring and the sim.csv row under "Which checks".
- 2026-12-31, orchestrator: The lines above are the two writers', the reviewer's, the fixing writer's and the second look's own words (three doc-keepers one after another on one branch; a reviewer that wrote none of it; its four should-fix findings were all put right by doc-keeper-226 and looked at again). I read the whole change myself: it states no standing yes, keeps what a script holds apart from what is the orchestrator's duty by rule, and QA's should-fix on DOC-035 (the standing list's item on paid trial runs names all four steps of row O12) is in it as point 8. Left by the reviewers as notes, each passed on: (1) the docstring of agents/sim/rival_shift.py still names the rival and Wally (a simulator's file: not changed in this audit; a proposal follows); (2) the row 'teams, moves, stats, levels' under 'Which checks for which change' still says to delete agents/results/sim.csv (the same proposal); (3) the approvals page of the operations set says 'owner, each job' for a simulator job, which is true while no standing yes is recorded (the same proposal, for the day one is); (4) two questions for the owner go into the final report: how a standing yes for this machine and the words of row O83 fit together, and whether the short simulation of the fleet check counts as a simulation under the rule.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged onto the audit branch as one commit (b33b8b43); the three files are as at the reviewed tip 194d6584
- 2026-12-31, orchestrator: Checks on the merged state b33b8b43 (Dec 31, 03:47 UTC, this machine): python3 tests/docs_check.py: 85 documents checked, 0 missing paths, 0 stale commands; python3 agents/orchestrator/reference.py --check: 6 reference pages checked, 0 differ; python3 agents/orchestrator/check_config.py: five lines, each 0 faults; python3 tests/evidence_check.py: 0 changed or missing; the two sets' link check: 12 and 33 pages, 0 not reached, 0 links to missing files, 0 into the other set; python3 agents/tickets/ticket.py check: 461 tickets, 0 faults. Nothing that plays the game or starts a job was run: the ticket changes three documents.
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, code-reviewer: verdict accept for commit 7f5a8d94b389220280b983f45a2e4719b253691e: Look at the later changes under DOC-024's paths at 7f5a8d94: accept; DOC-040 records the standing yes (O95) without weakening the rule, the standing list agrees, the orchestrator guide's row stands, docs_check passes.
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of DOC-024 at b33b8b43: ready; no sentence read is wider than O44 and O95 or claims a hold no script has; made-up yes dates behave as written. It stands at 7f5a8d94 with DOC-040 rewriting the standing-yes text.
- 2026-12-31, orchestrator: The lines above are a reviewer's look and QA's own verdict at 7f5a8d94: ready. QA's note is a fact the handoff and the owner's page carry: no script keeps a standing yes to the orchestrator's own machine or ends the standing yes by itself; the documents say that these are rules the orchestrator keeps. The sentence 'its own dated yes' in the picture of who may start what is reworded with DOC-046.
- 2026-12-31, orchestrator: review to complete. QA's ready and a reviewer's look at 7f5a8d94 (Dec 31); nothing must be fixed; one sentence of a picture goes to DOC-046.
