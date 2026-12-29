---
id: TLS-035
team: tools
owner_team: engineering
title: A drawn boss fight is not counted as a loss in the run's books
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder of TLS-026
evidence: agents/mcp/play/books.py (losses, journal, five-loss rule); catch says 'NOT caught, drew'
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 155741
---

## What


## Proposed change


## Log
Cause: `books.py` compared the battle's outcome with "lost" only, so a draw (outcome "drew", which whites you out all
the same) added nothing to `status.json`'s losses, wrote no journal line and gave no five-losses help.

Changed:
- `agents/mcp/play/books.py`: a draw counts as a loss (losses, journal "Lost to X (a draw)", notes, five-losses help).
  `battles.csv` still says "drew".
- `agents/mcp/play/wild.py`: `catch` says the player lost and was taken to a Pokémon Center, with the money, after a
  loss or a draw.
- `agents/players/bosses.py`: before, a drawn boss fight was a try not won, but it did not count to the five losses
  ("won with help"), a drawn first try was left out of the after-a-loss medians, and a drawn WALLACE fight was turned
  into "won" (run finished) or "unfinished". All three are put right.
- `tests/play/check_play.py`, `check_lost`: a draw by `catch`; a real draw in the emulator with the books told the
  trainer was ROXANNE_1 (a real trainer draw is not staged); `bosses.tries` on made-up rows.

Saved games (52 with a `battles.csv`): 3 drawn trainer fights, 2 of them bosses (WINONA, dark-average-0 and
water-average-2, both won at the next try). Rerunning the tracker on them changes only WINONA's medians (wild 7 to 6,
minutes 16 to 15). The result files in `agents/results/` were not rewritten. An old run with a draw among five or more
tries at one boss would now be labelled "won with help" although the game then gave none; no saved game has that.

Not changed: `agents/players/playthrough.py` (its gym report and `trainer_losses`) and `grind.py` still count only "lost".

Checks: `check_play.py` passed (all steps); `check_server.py` "all checks passed"; the new step fails with any one of
the three fixes taken out. No `make` (no change under `app/`).
