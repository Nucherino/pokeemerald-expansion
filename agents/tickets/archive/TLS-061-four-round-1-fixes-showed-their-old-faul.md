---
id: TLS-061
team: tools
owner_team: engineering
title: Four round-1 fixes showed their old fault again late in round 2: Bought 0 TM, heal flies far, a wandering grunt, go(MAY) to her house
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 5
found_by: bugs-lead
evidence: reports of r2x54 after 2 h of play, when every fix had arrived: TLS-031 'Bought 0 TM12' (fairy-1 3:34); TLS-012 heal flies to a far Center (fire-0 4:10, fairy-1 4:06); TLS-033 wandering Magma grunt not reached (dark-1 6:25); TLS-034 go MAY goes to her house (dark-2 2:33). Reproduce each from the game's states before changing anything: one game each may be a different cause.
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 244737
---

## What


## Proposed change


## Log

2026-12-26, builder, branch t/TLS-061. Lab games were copies (`-lab`) of the r2x54 runs.

- TLS-031 ("Bought 0 TMxx"): already gone. The current code cannot print "Bought 0"; in the four runs named, the new
  wording first shows at 7:29 to 8:19 play time, after the reported calls (sessions 5 to 18). "Every fix had arrived
  after 2 h" took play time for wall time. Live: `buy` of an owned TM says "Nothing bought: you already have TM06...".
- TLS-012 (`heal` to a far Center): real, fixed. fire-average-0 bug-8, from the Weather Institute: "Healed ... in
  Dewford Town" and no word of a flight. Fortree (chosen) is shut by a grunt; the fallback ranked the Centers the
  search had not walked to by name. It now ranks the visited ones alone each time, and says it flew: Mauville.
  fairy-average-1's report is the same case. check_tools fails without it.
- TLS-033 (grunt who walks): already gone. dark-average-1 bug-9: `go GRUNT_MAGMA_HIDEOUT_5` beats it.
- TLS-034 (`go MAY`): already gone. dark-average-2 bug-4, from Slateport: walks to her on Route 110 and the fight starts.
- Checks on the branch: check_play.py (whole, exit 0, first run), check_server.py, check_harness.py, docs_check.py all passed.
