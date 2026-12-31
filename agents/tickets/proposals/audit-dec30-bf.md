# The orchestrator, Dec 31: two follow-ups from QA of the fourteen tickets closed at f59783a3 (QA N)

## At the title screen `state` reads a game that is not loaded as no Badges and no money
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: `agents/saved_runs/ground-average-2-r4f/bugs.md`, line 13 (round 4, picture bug-13.png): after the Hall of Fame and the credits the game is back at the title screen and the `state` reading shows "Badges 0, ¥0" with a Littleroot next step, while the save holds 8 Badges and 12:18 played; QA of TLS-232 (Dec 31, at f59783a3) read the wait that ticket added (`agents/mcp/play/game.py`, `wait_for_save`) and found that its condition does not cover that screen (read, not run)
paths: agents/mcp/play/looking.py, agents/mcp/play/game.py, tests/play/check_play.py
tests: uv run tests/play/check_play.py

### What
TLS-232 made the play tools wait until the saved game can be read after a lost fight. One more screen shows
the same kind of wrong reading: at the title screen, for example after the credits, no saved game is loaded,
and `state` reports what it finds there as the player's own: no Badges, no money, and the first step of the
story as the next one. A player that reads this believes its game is lost, and a launcher that asks whether
the run is over reads the same numbers.

### Expected outcome
At the title screen `state` says that no game is loaded yet and gives no Badges, money or next step of a
game. Every other reading is as before.

### Proposed change
- `agents/mcp/play/looking.py`, `state`, and where needed `agents/mcp/play/game.py`: tell the title screen (no
  saved game loaded) from a game in play, and say so in place of the numbers.
- `tests/play/check_play.py`: one part that reads `state` at the title screen after the credits, or after a
  restart, and fails on a reading of no Badges and no money.

### Accepted when
- The new part passes and fails without the change (shown by taking the change out for a moment).
- `uv run tests/play/check_play.py` passes whole; the smoke test passes.
- The reading in a game in play is byte for byte as before (the other parts of the check hold it).

## A ticket whose paths hold a pattern that can reach a `.claude/` folder is not a documents-only ticket
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: `agents/tickets/ticket.py`, `documents_only()` (read Dec 31): a pattern counts by its fixed start alone, so `docs/*/.claude/a.py` counts as a record under `docs/`, and a ticket with only such paths closes without QA's word; the generated page `docs/ops/reference/ticket-states.md` says so since TLS-214; the review of TLS-214 named it (the ticket's Log, the orchestrator's note (3)) and QA of TLS-214 found the announced proposal not filed; no `.claude/` folder exists below `docs/`, `agents/results/` or `agents/tickets/proposals/` today
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, agents/tickets/README.md, docs/ops/reference/ticket-states.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference; python3 agents/orchestrator/reference.py --check; python3 agents/tickets/ticket.py check

### What
A ticket whose paths are all documents or records closes without QA's word. Nothing in a `.claude/` folder
counts as a document, because those files steer agents. The test reads a pattern only up to its first
wildcard: a pattern such as `docs/*/.claude/a.py` has the fixed start `docs/` and counts as a record, though
it can name a file in a `.claude/` folder below `docs/`. No such folder exists today, so nothing is open
now; the rule has a gap that a later folder would fall into. Closing it changes which tickets need QA's
word, which is the owner's rule, so the owner decides.

### Expected outcome
The owner has chosen one of: (a) a pattern that names `.claude` in any of its parts is never
documents-only (the strict reading: such a ticket needs QA's word); (b) the ticket tool refuses such a
pattern in `paths` outright; (c) it stays as it is, with the gap named on the reference page as today.
The tool, its tests and its reference page say what was chosen.

### Proposed change
- For (a): `documents_only()` reads every part of a pattern, not only its fixed start; tests for patterns
  with the folder's name after a wildcard, in capitals, and as a part's beginning; the fingerprints in
  `agents/orchestrator/reference.py` and the page written again.
- For (b): `paths_fault()` refuses the pattern, with the same tests; no ticket in the folder has such a path
  today (to be shown).
- For (c): nothing changes; this ticket is rejected with the owner's words.

### Accepted when
- The owner's choice is recorded on the ticket with its day.
- For (a) or (b): the new tests fail without the change; `reference.py --check`: 0 differ; `ticket.py check`:
  0 faults, and no existing ticket changes its answer (shown by a list before and after).
