---
id: TLS-341
team: tools
owner_team: engineering
title: After the trainer limit is raised: the five converted saved games in place, with their lines in the evidence check
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: I already said all needed tools are auto approved for your autonomy with in the next 12 hours [the owner's answer, Jan 2, 2027, about 15:14 UTC, to the question 'May I replace the five guarded saved games with the converter's output once its proof has passed review and QA?'; agents/work/ideas-1/ledger.md]
size: small
seen: 1
found_by: orchestrator
evidence: The evidence check holds agents/mcp/saves to its bytes (tests/evidence_check.py, FOLDERS); route101-bag.sav is part of the simulator's hash. A changed file there needs a dated ALLOWED line; the lines there so far each carry the owner's yes.
depends_on: BAL-055, TLS-340
paths: agents/mcp/saves/cable-car.sav, agents/mcp/saves/league.sav, agents/mcp/saves/route101-bag.sav, agents/mcp/saves/victory-road.sav, agents/mcp/saves/wally.sav, tests/evidence_check.py, docs/ops/reference/evidence-manifest.md, agents/sim/README.md
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
After BAL-055 the five saved games under agents/mcp/saves are of the old layout and the new game misreads them; the play tools' checks and the simulator start from them. The evidence check holds that folder to its bytes, and route101-bag.sav is part of the simulator's hash.

## Expected outcome
The five saved games are the same games in the new layout, the evidence check knows the new files by their ids and goes on watching them, and the checks that start from them pass on the new game.

## Proposed change
The five files are replaced by TLS-340's converter's output (made again by its one command and compared byte for byte with the ones TLS-340 proved). tests/evidence_check.py gets, for each of the five, a dated ALLOWED line ('differs', with the reason: the save's layout changed with BAL-055, converted by agents/mcp/convert_saves.py) and a PINNED line with the new file's id, so that a later change is reported again. Nothing else in the check changes. The documents that name the simulator's hash say that results from before and after are from different saved games.

## Accepted when
The evidence check passes with the five new files and fails again when one byte of one of them is changed (undone). check_play, the harness check, the double-KO check, smoke and the story check for four types pass on BAL-055's game. The converter's --check says for each file that nothing differs but the layout. The orchestrator's tests that read the evidence check pass.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/mcp/saves/cable-car.sav, agents/mcp/saves/league.sav, agents/mcp/saves/route101-bag.sav, agents/mcp/saves/victory-road.sav, agents/mcp/saves/wally.sav, tests/evidence_check.py, docs/ops/reference/evidence-manifest.md, agents/sim/README.md' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BAL-055, TLS-340' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "I already said all needed tools are auto approved for your autonomy with in the next 12 hours [the owner's answer, Jan 2, 2027, about 15:14 UTC, to the question 'May I replace the five guarded saved games with the converter's output once its proof has passed review and QA?'; agents/work/ideas-1/ledger.md]"
- 2027-01-02, orchestrator: proposed to approved. The owner's yes of Jan 2, 2027 (recorded on the ticket and in agents/work/ideas-1/ledger.md). Built after TLS-340 has passed review and QA.
- 2027-01-02, orchestrator: Order: shares tests/evidence_check.py with BUG-031, which is being built; TLS-341 is built after BUG-031's commit, on a branch that holds BAL-055 (56d9d6cc), TLS-340 (7d6e8210) and BUG-031. QA then checks BAL-055, TLS-340 and TLS-341 together: the converter's proof first (its own conversion against the recorded sums), then the play tools' checks on the tree with the five files in place.
