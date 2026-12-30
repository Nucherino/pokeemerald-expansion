# The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-180 and TLS-215 (Dec 30, 21:35 UTC)

## `unyes` refuses a ticket with a damaged status in one line, and the page of the ticket states shows the way back from a yes
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the code review of TLS-180 at `efb5bdb2` (Dec 30), two notes: on a ticket whose head has a yes and a status the tool does not know (typed by hand), `unyes` ends in a traceback and not in a line that begins "refused:" (nothing is written); a ticket held from `implementing` whose paths another ticket is now building cannot be moved back, so its yes cannot be taken back until the other ticket leaves; the builder's note: the state table of `docs/ops/reference/ticket-states.md` shows `move` only, so the step from approved to proposed that `unyes` takes is not on it
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md
depends_on: TLS-180
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference; python3 agents/tickets/ticket.py check; python3 agents/orchestrator/reference.py --check

### What
Three small points left by TLS-180. `unyes` on a ticket with an unknown status ends in a traceback. A held
ticket whose way back is blocked by another ticket's paths keeps its yes until that ticket leaves, and the
refusal does not say so. The generated page of the ticket states does not show that `unyes` takes an approved
ticket back to proposed.

### Expected outcome
Each refusal of `unyes` is one line that says what to do, and the page shows the step.

### Proposed change
Test the status before the tool looks it up. Where the way back is refused for a shared path, say in the
refusal which ticket holds it. Add the step to the page through its script, with its pin in the script's test.
No refusal of the tool is taken away.

### Accepted when
- Tests in made-up ticket folders for the first two points that fail before.
- `reference.py --check`: 0 differ; the page names the step; `ticket.py check` on the repository: 0 faults.

## A file with a standard module's name beside a script the build runs is a fault of the settings check
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the code review of TLS-215 at `d0806baf` (Dec 30), its note: a new module such as `app/dev_scripts/struct.py` would be loaded by the build, because Python puts a script's own folder first, and is under no guard; the build's scripts import only standard modules (read by the builder and the reviewer); `agents/orchestrator/check_config.py` already faults a tracked Python file outside `app/` that has a standard module's name (TLS-196); the owner's O40: the guard names the scripts the build runs, and ordinary game work asks no second party's word
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
depends_on: TLS-212
tests: cd agents/orchestrator/tests && python3 -m unittest test_check_config test_routing; python3 agents/orchestrator/check_config.py

### What
A script that the build runs loads its modules from its own folder first. All of them load only standard
modules today, so the one way to make the build run other code without touching a guarded file is a new file
beside such a script that has a standard module's name. The settings check looks for such names only outside
`app/`.

### Expected outcome
The settings check faults a tracked file with a standard module's name in a folder of a script the build
runs. No guard changes and no file of the game is changed: ordinary game work asks no more than today.

### Proposed change
The check that reads the names of the tracked Python files also reads the folders of the scripts the build
runs (found from the make files as the test of TLS-215 finds them, or named in a short list that a test holds
against that finding). It reads names only.

### Accepted when
- Tests in made-up repositories: `struct.py` beside a build script is a fault; an ordinary new script there is
  none; the repository as it is: every line ends "0 faults".
- Old script against new: every older fault is still named.
