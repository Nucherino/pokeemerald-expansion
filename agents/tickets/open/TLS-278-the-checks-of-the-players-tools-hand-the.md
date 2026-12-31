---
id: TLS-278
team: tools
owner_team: engineering
title: The checks of the players' tools hand their own network settings to the tool server they start
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: two small faults that QA found beside TLS-246
evidence: QA of TLS-246, Dec 31: in a fresh checkout on the audit's cloud machine the first whole run of `uv run tests/play/check_play.py` ended with exit code 1 at 08:57:54 UTC, before the part it was run for: `uv` could not fetch the package `mcp` from PyPI for the tool server ("invalid peer certificate: UnknownIssuer"), and the check said "Connection closed". `tests/play/check_play.py` and `tests/play/check_server.py` start the server with an environment that holds only `DISPLAY`, so the machine's proxy and certificate settings do not reach it. After `uv sync --script agents/mcp/mcp_server.py` in that checkout the same run passed. QA adds, as its inference: for the same reason the lock script once counted that server's emulator as one outside the locks.
depends_on: -
paths: tests/play/check_play.py, tests/play/check_server.py, agents/players/try_play.py
assignee: -
reviewer: -
tests: uv run tests/play/check_server.py; uv run tests/play/check_play.py
tokens: 0
---

## What
The two checks of the players' tools, and the small script that tries the tools by hand, start the tool server with an environment of one variable. On a machine whose network needs a proxy's certificate, the server's first start in a new checkout then cannot fetch its one package, and the check fails before it has tested anything. It passes after `uv sync --script agents/mcp/mcp_server.py` was run in that checkout, so it shows only in a new checkout, also on a machine whose other checkouts have started the server before.

## Expected outcome
The first run in a new checkout on a cloud machine starts the server as every later run does.

## Proposed change
The three scripts hand their own environment on (as `agents/players/playthrough.py` does) and set `DISPLAY` only
where it is missing. Nothing that is checked changes. The two checks are check scripts, so the change waits for the
owner's yes, and the push needs a second party's word.

## Accepted when
- In a new checkout, with uv's store of that script's packages emptied in a folder of its own, both checks start the
  server and pass; before the change they fail.
- `python3 agents/orchestrator/locks.py status` counts the server's emulator inside the job's lock while the check runs.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bq.md.
- 2026-12-31, orchestrator: section 'What' written.
