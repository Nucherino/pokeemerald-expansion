---
id: DOC-004
team: docs
owner_team: documentation
title: Briefs and guides that still contradict the code or each other (K1, K3, K4, K7, K8, K13)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit section 8.1)
evidence: agents/results/architecture-audit.md, K1, K3, K4, K7, K8, K13
depends_on: unknown
paths: `agents/teams/` (all briefs and its README), `agents/tickets/README.md`, `docs/ARCHITECTURE.md`, `agents/README.md`. If your change makes a sentence untrue in a file outside these paths, do not edit that file: name the file and the sentence in your report, and the orchestrator puts it right after the merge. Never touch `agents/sim/sim.py`, `agents/sim/real_teams.py`, anything under `agents/sim/calibration/` but the one move TLS-091 names, `agents/saved_runs/`, `agents/results/`, `agents/mcp/harness.lua`, `agents/mcp/saves/`, `app/`, `CLAUDE.md`, `docs/HANDOFF.md`, the tickets or the board.
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 1308548
---

## What
Places where a brief or a guide still says what is not so (the audit's section 8.1), left over after DOC-003:
- K1 `docs/ARCHITECTURE.md` and `agents/teams/README.md` (a round's step 6) say a push to `master` runs every check
  on GitHub. No run has started since Dec 25; `docs/WORKFLOWS.md` ("The checks on GitHub") says the set is run by
  hand while GitHub's checks are off.
- K3 `agents/teams/balance.md` names the tuning scripts from before the 27 bands as the team's tools (`bands.py`,
  `gym_level.py`, `rival_shift.py`, `gym_round.py`) and never names `agents/sim/calibration/`, the method in use.
  Since TLS-088 those scripts refuse to write without the owner's yes.
- K4 `agents/tickets/README.md` says the coder sets its ticket's status; `agents/teams/README.md` says coders do
  not run `ticket.py` in a worktree.
- K7 the team briefs say a lead sends pictures to inspectors. A lead cannot start an agent: the orchestrator does.
- K8 `agents/teams/README.md` (rule 5) says players start from saved games. The launcher has no way to start a new
  game from a save, and the only saved games are finished ones: every game starts at the beginning.
- K13 one ticket per coder, but rounds gave one coder a batch of tickets on the same files.
- `agents/README.md`: the row for `results/` calls round 4's digests the last round's; round 5's tables are there too.


## Proposed change
Put each right where it stands, in plain words, changing as little as possible. This is not the rewrite of the
briefs for the four teams (a later step): keep every brief's shape.
- K1: both places say what is true today and point to `docs/WORKFLOWS.md`, "The checks on GitHub", for the facts.
- K3: `balance.md`'s tools are the calibration method (`agents/sim/calibration/`, its README, `targets.json`,
  `plan.py`, `report.py`, `levers.py`); the old scripts are named once as history that writes only with the
  owner's yes. Keep the brief's other text.
- K4: `agents/tickets/README.md` agrees with `agents/teams/README.md`: only the orchestrator, in the main
  checkout, runs `ticket.py`; a coder gives its log line in its report; a lead that does not work in the main
  checkout proposes tickets in its report.
- K7: in every brief that names inspectors: the lead names the sheets and what to look for; the orchestrator
  starts the inspector and hands the lead its list.
- K8: rule 5 says what happens today (every game starts at the beginning; a finished game can be restored and
  looked at) and that starting from a save at a Badge is planned, not built.
- K13: the rule as the owner gave it on Dec 29: one ticket per coder; several coders at once only when the paths
  their tickets name do not overlap, three at most on one machine.
- Check each against the code and the other documents first. Where the audit is wrong, say so in your report and
  leave the place alone.

## Accepted when
- `python3 tests/docs_check.py` ends with 0.
- No sentence in your paths says that GitHub checks a push today, that a coder runs `ticket.py`, that a lead
  starts an agent, or that a new game starts from a save.

## Paths
`agents/teams/` (all briefs and its README), `agents/tickets/README.md`, `docs/ARCHITECTURE.md`, `agents/README.md`.

If your change makes a sentence untrue in a file outside these paths, do not edit that file: name the file and the
sentence in your report, and the orchestrator puts it right after the merge. Never touch `agents/sim/sim.py`,
`agents/sim/real_teams.py`, anything under `agents/sim/calibration/` but the one move TLS-091 names,
`agents/saved_runs/`, `agents/results/`, `agents/mcp/harness.lua`, `agents/mcp/saves/`, `app/`, `CLAUDE.md`,
`docs/HANDOFF.md`, the tickets or the board.


## Log
- Dec 29, coder: cause: briefs and guides left behind by later changes (audit K1, K3, K4, K7, K8, K13). Changed: GitHub's checks said to be off and run by hand; balance.md on the calibration method and the 27 cells; who runs ticket.py; the orchestrator starts inspectors; every game starts at the beginning; several coders only on paths that do not overlap; agents/README.md results row names round 5. Commit 3539cb2d5b. Checks: docs_check 0; calibration check 0 faults; tools_check 15 of 16 (Screens.test_exit_code fails, from DOC-003, not this change); no build or emulator run.
- Dec 29, reviewer (an agent that did not build it): accept; 2 to fix, 5 notes. (1) `balance.md` sent the lead to the `calibration_*` reports without saying which one is the game as it is now (`calibration_bal034`; the others measured the game before BAL-034). (2) The handoff's list of what is not yet put right is partly untrue after this change (the documents on GitHub's checks, `balance.md`); the coder was asked to name such sentences.
- Dec 29, coder (the findings): (1) put right in `agents/teams/balance.md`: names `agents/results/calibration_bal034/` as the report on the game as it is; no ticket from the older folders. (2) not edited, outside the paths: named for the orchestrator the two entries in `docs/HANDOFF.md` that are now true only of `CLAUDE.md` rule 1, or not at all.
- Dec 29, reviewer, second look: accept; nothing new.
- Dec 29, orchestrator: read the diff. Changed after the merge, to agree with TLS-092 and the owner's rule: a lead never runs `ticket.py`, in any checkout (the coder's text let a lead in the main checkout file); "while GitHub's checks are off"; the orchestrator writes a ticket's Accepted when and Paths. Added "What an agent can really do" to the teams' guide (the directive's immediate fix 7). Left for the owner, and named in the handoff written at the end of this batch: `CLAUDE.md` rule 1 (GitHub), its "players start from saved games" and its coder rule without the paths condition: that file follows the owner's decisions. `docs_check.py` passes. Merged. The QA pass then found more sentences where a lead still files: DOC-005.
