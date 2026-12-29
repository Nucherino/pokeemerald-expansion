---
id: TLS-092
team: tools
owner_team: engineering
title: Role files: no agent but the orchestrator starts sessions or scheduled tasks; who sets a ticket's status; who starts inspectors
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit T22, K4, K7)
evidence: agents/results/architecture-audit.md, T22, K4, K7
depends_on: unknown
paths: `.claude/agents/`, `agents/orchestrator/check_config.py`, `agents/orchestrator/tests/test_check_config.py`. If your change makes a sentence untrue in a file outside these paths, do not edit that file: name the file and the sentence in your report, and the orchestrator puts it right after the merge. Never touch `agents/sim/sim.py`, `agents/sim/real_teams.py`, anything under `agents/sim/calibration/` but the one move TLS-091 names, `agents/saved_runs/`, `agents/results/`, `agents/mcp/harness.lua`, `agents/mcp/saves/`, `app/`, `CLAUDE.md`, `docs/HANDOFF.md`, the tickets or the board.
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 922610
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
- Dec 29, T22, K4, K7: no role file withheld the session tools, coders were told to run ticket.py, and leads were assumed to start inspectors. All five role files now have a disallowedTools line (claude-code-remote server and the scheduling tools) and a plain sentence; coders give their log line in the report; the orchestrator starts inspectors; leads propose tickets in one fixed line. New check_config.py with 8 tests. check_config exit 0, tests OK, docs_check OK; tools_check has 1 failure that was there before (Screens.test_exit_code). The header line is not yet proven to withhold the tools: that needs each role started once, on the owner's yes.
- Dec 29, reviewer (an agent that did not build it): accept; 3 to fix, 3 notes. (1) In the main checkout the lead's role file still let it run `ticket.py`, against the owner's rule that only the orchestrator's process writes tickets. (2) Outside the ticket's paths, for the orchestrator after the merge: the teams' guide still said coders write to their ticket's Log and move its status, and the briefs still sent leads to inspectors. (3) Nothing runs `check_config.py` or the orchestrator's tests by itself, so a later role file without the line would go unnoticed: a follow-up.
- Dec 29, coder (the findings): (1) put right in `.claude/agents/team-lead.md`: a lead runs `ticket.py` in no checkout; it puts TICKET lines in its report and the orchestrator files them. (2) not changed, outside the paths: listed the sentences in `agents/teams/README.md` for the orchestrator (the roles' table, a round's steps 3 and 5). (3) not changed, outside the paths: proposed a step in the build job of `.github/workflows/ci.yml` as a follow-up.
- Dec 29, reviewer, second look: accept. The fixes break nothing; only the five role files, `check_config.py` and its test changed, all inside the ticket's paths. Follow-up, not a fault of this change: DOC-004's wording ("a lead that does not work in the main checkout proposes tickets") would leave a lead in the main checkout free to file, against the new role file.
- Dec 29, orchestrator: read the diff; `check_config.py` 0 faults on 5 role files, its 8 tests pass. Added the rows for it in `docs/WORKFLOWS.md` and `agents/README.md`. Merged. Then measured what the line does. (1) An `inspector` started in this session was still offered the session tools and had the old role text: the session read the role files when it began, before this change. (2) On a scratch project, in a new headless session: a role whose header withholds a tool server and the scheduling tools is offered neither, not on its list of tools to load later and not through a search; the same role without the line is offered both. So the line works in a session that starts after it; the probe with the real server is the first act of the next session. Two holes stay: an agent started without a role file, and an agent with a shell (it could run the `claude` program or the players' launcher). The QA pass found that the guide did not say the second plainly: put right in DOC-005.
