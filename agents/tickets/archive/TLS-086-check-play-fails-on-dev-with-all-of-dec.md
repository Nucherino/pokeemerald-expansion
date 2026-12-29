---
id: TLS-086
team: tools
owner_team: engineering
title: check_play fails on dev with all of Dec 28's tool fixes together: three runs, three failures, each after a loaded state
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: the orchestrator, Dec 28
evidence: run 1 (machine loaded): check_faint, auto beat the foe in 1 turn with DRAGONAIR asleep instead of fainted; run 2 (quiet): check_switch, a flight failed and the reply went to the choice of who comes in (accepted since); run 3 (quiet): check_switch line 1887, after loadstate start.ss the reply of go is the earlier battle, SLIGGOO against the made-up BELDUM. Each coder's branch passed check_play whole alone.
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 223523
---

## What

All three failures, and a fourth found while proving the fix, are in the check. The tools' replies were true each time.

1. check_faint: the made-up foe (1 HP, Sandstorm) kept the types and Speed of the wild one met. A faster one that is not
   Rock, Ground or Steel falls to its own storm before DRAGONAIR does: won in one turn, DRAGONAIR asleep.
2. check_switch: whether the flight works is the game's roll. After a failed one BattleScript_HandleFaintedMon goes
   straight to the party screen and never asks "Use next Pokémon?" again, so the old check could not pass there. The
   widening was right; its reason (a fade waited out) was not: no question is pressed past.
3. check_switch: the commit that widened it (8d9a448a6a) dropped the `state("start.ss")` line above. The next `go` was
   made inside the first part's battle and said so. No state was loaded, so none was loaded wrongly.
4. check_faint, last part: a Lv100 Nuzzle knocks NOIBAT out in three hits. When paralysis costs it two turns it faints
   instead of being left paralyzed (1 of 50 tries).

## Proposed change

In tests/play/check_play.py only: Beldum's own types for 1, both flights forced by the Speeds for 2, the state loaded
again for 3, the foe's Attack at 1 for 4. And `--only NAME,NAME` to run named parts.

## Log

- senior-coder, Dec 28: done as above (tests/play/check_play.py, docs/WORKFLOWS.md); no tool changed. Each failure was
  forced and seen: 1 with a fast FIRE/DRAGON foe, 2 with yours at Speed 1 (3 of 3), 4 in round 25 of 50 (with Attack 1
  six Nuzzles take 8 HP, not 85). 3 is read from the commit's diff.
  Checks on the final version: check_faint and check_switch 10 times each, check_play whole twice (29 ok), check_server,
  check_harness, smoke 55/55, docs_check pass. Before it: whole runs 1 and 2 and one check_server stopped at the start,
  as `uv` could not fetch the server's packages in a new worktree (the checks start the server without the machine's
  certificate settings; `uv sync --script agents/mcp/mcp_server.py` once cures it), whole run 3 met failure 4, 4 passed.
