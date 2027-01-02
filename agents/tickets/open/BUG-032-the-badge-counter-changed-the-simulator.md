---
id: BUG-032
team: bugs
owner_team: engineering
title: The Badge counter changed the simulator's watched file, and the evidence check fails
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: agents/results/checks/c49c46f8ec06faab4a97801ab6dbfe1b840abc49/evidence.json: 'changed: app/src/monotype/sim.c'; BUG-025 made FlagSet(FLAG_BADGE01_GET + i) and FlagClear(FLAG_BADGE01_GET + i) read gBadgeFlags[i]
depends_on: -
paths: app/src/monotype/sim.c, docs/ARCHITECTURE.md
assignee: coder-62
reviewer: -
tests: python3 tests/evidence_check.py; make check -j4 TESTS=Monotype; uv run tests/play/smoke.py -j 4
tokens: 0
---

## What
BUG-025 changed two lines of app/src/monotype/sim.c. tests/evidence_check.py watches that file: its bytes must be those of dev, so that stored simulator results belong to the simulator that made them. The push gate's check evidence failed for the sixteenth landing's first candidate, which was given up. Neither the builder nor QA had run that check.

## Expected outcome
The evidence check passes; the game behaves as before (the two forms do the same while there are eight Badges).

## Proposed change
app/src/monotype/sim.c is restored to dev's bytes and nothing else in it changes. The documents that say every count inside BUG-025's paths reads the list name this one exception and BUG-031, which moves the simulator to the list on the owner's yes.

## Accepted when
- git diff origin/dev -- app/src/monotype/sim.c app/include/monotype_sim.h prints nothing.
- python3 tests/evidence_check.py ends with '0 changed or missing'.
- make builds; the Monotype unit tests pass; smoke passes.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/monotype/sim.c, docs/ARCHITECTURE.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 tests/evidence_check.py; make check -j4 TESTS=Monotype; uv run tests/play/smoke.py -j 4' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. a bug fix that puts a red check right; it restores a file to dev's bytes and changes no rule
- 2027-01-02, the orchestrator: assignee set to 'coder-62' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-62: Built in a worktree of its own: app/src/monotype/sim.c is dev's bytes again (the diff with dev for sim.c and monotype_sim.h is empty) and docs/ARCHITECTURE.md names the exception. make builds (ROM sha1 f32374f2); Monotype tests 192 of 192; evidence check '0 changed or missing'; docs check clean; smoke 55 of 55. Nothing depended on the changed lines. Not run: the whole suite, the story check. Note: BUG-025's own grep for FLAG_BADGE01_GET + i now finds sim.c's two lines again.
