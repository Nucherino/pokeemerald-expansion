---
id: TLS-092
team: tools
title: Role files: no agent but the orchestrator starts sessions or scheduled tasks; who sets a ticket's status; who starts inspectors
status: approved
needs_owner: no
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit T22, K4, K7)
evidence: agents/results/architecture-audit.md, T22, K4, K7
tokens: 0
---

## What
1. T22: a subagent of this project is offered the session's tools that start cloud sessions and scheduled tasks
   (the `claude-code-remote` server: `create_session`, `create_trigger`, `fire_trigger`, `send_later` and the
   rest), and no role file forbids them. The owner's rule (Dec 29): only the orchestrator starts cloud sessions or
   scheduled tasks. A lead or a coder could spend beyond the session without anyone's yes.
2. K4: `.claude/agents/coder.md` and `senior-coder.md` tell the coder to set its ticket's status with `ticket.py`.
   `agents/teams/README.md` says coders do not run `ticket.py` in a worktree: every call rewrites the board, and
   several worktrees would collide. The owner's rule (Dec 29): only the orchestrator's central process writes
   tickets and the board.
3. K7: `.claude/agents/inspector.md` and `team-lead.md` assume a lead starts inspectors. A subagent has no tool to
   start another agent: the orchestrator starts every inspector.


## Proposed change
1. Every file in `.claude/agents/` gets a `disallowedTools` line in its header that withholds the whole
   `claude-code-remote` server (`mcp__claude-code-remote`) and the session's own scheduling tools (`CronCreate`,
   `CronDelete`, `CronList`, `ScheduleWakeup`, `RemoteTrigger`), and one plain sentence in its text: it starts no
   sessions and schedules nothing; if more work is needed it says so in its report. The documented form: a
   comma-separated string; a server is withheld by `mcp__SERVER`. Leave `model`, `effort` and `maxTurns` as they are.
2. New `agents/orchestrator/check_config.py` (plain `python3`): fails, naming the file, when a role file lacks one
   of those entries, or has a `tools` line that names one of them. It prints what it checked. This is its first
   rule; more are added in a later step, so keep the rules as a small list.
3. `coder.md` and `senior-coder.md`: the coder does not run `ticket.py` and does not edit tickets or the board; it
   works only inside the paths its ticket names, and gives its log line in its report. The orchestrator sets
   `building`, `review` and `done`.
4. `team-lead.md` and `inspector.md`: the orchestrator starts inspectors and every other member; a lead that needs
   pictures looked at names the sheets and what to look for in its report. A lead proposes tickets in its report
   in one fixed form (id of an existing ticket or "new", team, title, evidence, proposed change, needs the owner:
   yes or no); it does not run `ticket.py new` when it works in a checkout that is not the main one.
- Say in `check_config.py`'s own text and in your report that the header line is a setting, not yet a proof: whether
  the runtime really withholds the tools (also the ones loaded later through a search) is proven only by starting
  each role once, which waits for the owner's yes.

## Accepted when
- `python3 agents/orchestrator/check_config.py` ends with 0 on the repository and with 1 on a made-up role file
  without the line (a test in `agents/orchestrator/tests/`, run with `python3 -m unittest discover -s
  agents/orchestrator/tests`); the test fails without the change.
- The five role files agree with `agents/teams/README.md` on who runs `ticket.py` and who starts inspectors.

## Paths
`.claude/agents/`, `agents/orchestrator/check_config.py`, `agents/orchestrator/tests/test_check_config.py`.

If your change makes a sentence untrue in a file outside these paths, do not edit that file: name the file and the
sentence in your report, and the orchestrator puts it right after the merge. Never touch `agents/sim/sim.py`,
`agents/sim/real_teams.py`, anything under `agents/sim/calibration/` but the one move TLS-091 names,
`agents/saved_runs/`, `agents/results/`, `agents/mcp/harness.lua`, `agents/mcp/saves/`, `app/`, `CLAUDE.md`,
`docs/HANDOFF.md`, the tickets or the board.


## Log
