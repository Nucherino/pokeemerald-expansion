# The orchestrator, Dec 31: what the owner's next round needs from the tools (the owner's message of Dec 31, 03:06 UTC, with the prompt for the next session)

## Story and Maps are teams, and a proposal round is run by owner team under its one lead
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: the owner's message of Dec 31, 2026, 03:06 UTC, with the prompt for the next session (nine teams asked to audit, research and propose, two of them new: Story and Maps); `agents/tickets/ticket.py`, `TEAMS` and `LENS` (read Dec 31): nine teams, so a proposal with `team: story` or `team: maps` is refused; `agents/config/models.yaml`: four leads' seats already stand, one for each of the owner's teams, while `agents/teams/README.md`, "A round", starts one lead for one of the nine teams and rule 2 there allows one team at a time; `agents/orchestrator/tests/test_tickets.py` uses `story` as its example of a name that is no team
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, .claude/agents/team-lead.md, .claude/agents/analyst.md, .claude/agents/artist.md, agents/tickets/README.md, agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/research.md, agents/work/README.md, agents/README.md, docs/team-setup.html, docs/team-setup.png, docs/ops/reference/teams.md, docs/ops/reference/ticket-states.md, docs/ops/reference/seats-and-models.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference test_check_config; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py; python3 agents/tickets/ticket.py check

### What
The owner's next round asks every team to audit its side of the game, research other hacks and propose, with
two teams that do not exist yet: Story and Maps. The ticket tool knows nine teams and refuses the two names,
so their proposals could only be filed under another team's name. The teams' guide starts one lead for one of
the nine teams and allows one team at a time, while the seats in force already hold one lead for each of the
owner's four teams. No guide says what a team's researcher may read on the web, how a source or a piece of
art from outside is recorded, or where a running round keeps papers that still change: a file under
`agents/results/` may not change once it is on `dev`.

### Expected outcome
`story` (ids `STY-...`, owner team `player-experience`) and `maps` (ids `MAP-...`, owner team `art`) are
teams of the ticket tool like the other nine, each with a brief. The teams' guide says how a proposal round
runs: by owner team, each under its one lead, side by side, with a researcher for each team from the seats
that exist, reviews, QA and the orchestrator's filing; nothing is built in it and nothing is approved by
anyone but the owner. One guide holds the rules of research: the source list, the rights list for art from
outside, how a page is read, and what is never done. A running round's papers have a folder of their own. No
model, effort, list of tools or limit of turns of any seat changes, and no existing ticket changes.

### Proposed change
- `agents/tickets/ticket.py`: `TEAMS` gains `story: STY` and `maps: MAP`; `LENS` gains `story` to
  `player-experience` and `maps` to `art`; the comment's count of lenses.
- `agents/orchestrator/tests/test_tickets.py`: tests for the two teams (the id's prefix, the owner team, a
  proposals file that names both), that no team's prefix is another's or its beginning, and that every team of
  `TEAMS` has a brief `agents/teams/TEAM.md` and a row in the table of `agents/teams/README.md`. The test that
  uses `story` as a name that is no team gets another made-up name and is as strict as before.
- The three role files: the lead's description and steps name the eleven teams and the owner's teams it may
  lead in a proposal round; the analyst's and the artist's gain one line each that points a researcher to
  `agents/teams/research.md`. No other key of a head changes.
- The documents, in the same commit: the two briefs, the research guide, the teams' guide (two rows, the
  owner's teams, "A proposal round", the row and rule 2 of "Rules that keep the cost down"), the tickets'
  guide (the prefixes and the owner teams), the working papers' folder with its row in `agents/README.md`, the
  operations set's table of lens teams, the setup picture taken again, and the two generated reference pages
  written by `agents/orchestrator/reference.py`.

### Accepted when
- The tests above pass, and the new tests fail without the change (shown for at least two of them).
- In a made-up ticket folder: `new story` makes `STY-001` with owner team `player-experience`, `new maps`
  makes `MAP-001` with owner team `art`, and `propose` files a file that names both teams.
- `python3 agents/tickets/ticket.py check` shows no fault and no existing ticket file differs
  (`git status --short agents/tickets` is empty after it).
- `check_config.py`: five lines, each "0 faults"; of the three role files only `description` and lines of the
  body differ (`git diff` shown); `reference.py --check`: 0 differ; `tests/docs_check.py`: 0 missing paths, 0
  stale commands.
- Every path and command the new guides name exists; the setup picture was taken again and looked at.

## A workflow script for the steps of a proposal round
team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: no
evidence: the audit of Dec 30 and 31 ran its agents through workflow scripts the orchestrator wrote in its scratch folder (copies: `agents/results/audit-dec30/tools/`); none of them runs the steps of a proposal round (audit in parts, research, a lead's proposals, reviews, QA), and the next session starts with a scratch folder that is empty
depends_on: TLS-257
paths: agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/orchestrator/README.md
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py

### What
The teams' guide says how a proposal round runs, step by step. The orchestrator of the next session would have
to write the script that starts those agents from nothing, as the audit's orchestrator did for its own work,
and would make the same first mistakes: an agent given too much for its limit of turns, a report without a
fixed form, a reviewer that reads a summary where it should read the evidence.

### Expected outcome
One script in the repository runs any one step of a proposal round for the teams it is given: every agent with
its seat's role file, its model and effort handed in by the orchestrator from `agents/config/models.yaml`, a
fixed form for its report, and the rules of the teams' and the research guide in its brief. Its guide says what
each step takes and returns, and what the orchestrator does between two steps.

### Proposed change
- `agents/orchestrator/workflows/proposal-round.js`: one step a run (`audit`, `research`, `proposals`,
  `review`, `qa`), named in its arguments with the teams, the seats and the files; no model's name and no
  effort is written in the script; a run with `dry: true` starts every agent with a brief that asks only for a
  made-up report in the fixed form, to try the script's plumbing for a few thousand tokens.
- `agents/orchestrator/workflows/README.md`: the arguments, what comes back, what the orchestrator does between
  steps, what was tried and what was not.
- `agents/orchestrator/README.md`: one row.

### Accepted when
- A run with `dry: true` of each of the five steps ends with every agent's report in the fixed form (the
  orchestrator's record of the run, with its count of agents and tokens).
- A reviewer that did not write it finds each step of "A proposal round" of `agents/teams/README.md` in the
  script, and no step that starts a player, a simulation, a build or a session.
- `check_config.py`: five lines, each "0 faults"; `tests/docs_check.py`: 0 missing paths, 0 stale commands.
- The guide says plainly that no real round was run with the script.

## The prompt for the next session, on the owner's own draft
team: docs
owner_team: documentation
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: the owner's words of Dec 30, 20:21 UTC (the ledger, section 4, O86: help with the handoff and the master prompt for a fresh session) and the owner's message of Dec 31, 03:06 UTC, with their own draft of that prompt and the words "I want your master prompt to be based off of this master prompt I have created"
depends_on: TLS-257
paths: docs/NEXT_SESSION.md, docs/README.md
tests: python3 tests/docs_check.py

### What
The owner wrote the prompt for the session that follows the audit: research, audits and proposals by every
team, toward a longer and richer campaign, with nothing in the game changed before the owner picks. It was
written before the audit's tools were finished, so some of what it asks to be made exists by now, some paths
and limits it could not know, and it names a branch and an allowance that end with this session.

### Expected outcome
`docs/NEXT_SESSION.md` holds the prompt a fresh session is started with: the owner's draft, kept in its order
and its rules, with every path, command and limit checked against the repository as the audit leaves it, and
with what the audit learned about running agents added where it changes how the round is run. The owner can
start the next session with one sentence that points to it.

### Proposed change
- `docs/NEXT_SESSION.md`: the owner's draft as the base; added or changed, each named in a short list at its
  end: where the session starts and which branch it works on, what exists already (Story and Maps, the proposal
  round, the research guide, the workflow script), the seats and their limits of turns, how web pages can be
  read, the working papers' folder, the first tool tickets, the cost marks, the questions to the owner in their
  form of three options. No model's exact name is written in it.
- `docs/README.md`: one row.

### Accepted when
- A reviewer that did not write it has checked every path, command, flag and number the prompt names against
  the repository, and that no rule of the owner's draft was weakened or left out.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.
- The list at the prompt's end names every place where it differs from the owner's draft, and why.
