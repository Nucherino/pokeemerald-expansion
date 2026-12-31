# The orchestrator, the audit of Dec 31: two small faults that QA found beside TLS-246

## The checks of the players' tools hand their own network settings to the tool server they start
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: QA of TLS-246, Dec 31: in a fresh checkout on the audit's cloud machine the first whole run of `uv run tests/play/check_play.py` ended with exit code 1 at 08:57:54 UTC, before the part it was run for: `uv` could not fetch the package `mcp` from PyPI for the tool server ("invalid peer certificate: UnknownIssuer"), and the check said "Connection closed". `tests/play/check_play.py` and `tests/play/check_server.py` start the server with an environment that holds only `DISPLAY`, so the machine's proxy and certificate settings do not reach it. After `uv sync --script agents/mcp/mcp_server.py` in that checkout the same run passed. QA adds, as its inference: for the same reason the lock script once counted that server's emulator as one outside the locks.
paths: tests/play/check_play.py, tests/play/check_server.py, agents/players/try_play.py
tests: uv run tests/play/check_server.py; uv run tests/play/check_play.py

### What
The two checks of the players' tools, and the small script that tries the tools by hand, start the tool server
with an environment of one variable. On a machine whose network needs a proxy's certificate, the server's first
start in a new checkout then cannot fetch its one package, and the check fails before it has tested anything. It
passes once the package is in the machine's store, so it shows only on a new machine or in a new checkout.

### Expected outcome
The first run in a new checkout on a cloud machine starts the server as every later run does.

### Proposed change
The three scripts hand their own environment on (as `agents/players/playthrough.py` does) and set `DISPLAY` only
where it is missing. Nothing that is checked changes. The two checks are check scripts, so the change waits for the
owner's yes, and the push needs a second party's word.

### Accepted when
- In a new checkout, with uv's store of that script's packages emptied in a folder of its own, both checks start the
  server and pass; before the change they fail.
- `python3 agents/orchestrator/locks.py status` counts the server's emulator inside the job's lock while the check runs.

## `catch` names the Pokémon it caught when it is asked during the evolution after a catch
team: bugs
owner_team: player-experience
priority: low
size: small
seen: 2
needs_owner: no
evidence: QA and the reviewer of TLS-246, Dec 31, each in a run of its own: called while the evolution after a catch is still on the screen, `catch` answers "NONE Lv0: caught. Balls: 0 thrown, left 3 POKE_BALL. Party: QUILAVA:20 NUMEL:3." The Pokémon caught was the Numel. `agents/mcp/play/wild.py` reads the foe's name and level (`target = g.battler(1)`) when the call begins, and by then the game has emptied the foe's place.
paths: agents/mcp/play/wild.py, tests/play/check_play.py
tests: uv run tests/play/check_play.py --only check_bag

### What
A player that throws the Ball, decides on a new move and then calls `catch` again, as the tools' texts tell it to,
reads that "NONE Lv0" was caught. The outcome is right, the name and the level are not.

### Expected outcome
The reply names the Pokémon that was caught, or, where the game no longer holds it, says "caught" without a name.

### Proposed change
`catch` takes the name and the level from the enemy party's own record, or from the party's or the PC's newest
Pokémon, when the foe's place is empty. The part `check_bag` asserts the name in that reply (today it asserts only
what follows it).

### Accepted when
- The part fails on the tool as it is and passes on the changed one.
- A normal catch, a knock-out and a lost fight answer as before.
