---
id: TLS-086
team: tools
title: check_play fails on dev with all of Dec 28's tool fixes together: three runs, three failures, each after a loaded state
status: building
needs_owner: no
size: hard
seen: 1
found_by: the orchestrator, Dec 28
evidence: run 1 (machine loaded): check_faint, auto beat the foe in 1 turn with DRAGONAIR asleep instead of fainted; run 2 (quiet): check_switch, a flight failed and the reply went to the choice of who comes in (accepted since); run 3 (quiet): check_switch line 1887, after loadstate start.ss the reply of go is the earlier battle, SLIGGOO against the made-up BELDUM. Each coder's branch passed check_play whole alone.
tokens: 0
---

## What


## Proposed change


## Log
