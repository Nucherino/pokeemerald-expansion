# Seats and models

This page is written by `agents/orchestrator/reference.py` from `agents/config/models.yaml` and the headers of the role files it names and is not edited by hand: change the source, then run `python3 agents/orchestrator/reference.py`.

The live state: `python3 agents/orchestrator/check_config.py`.

The table is in force: yes, as of 2027-01-01.

## Seats

An effort of `session` is the main session's own.

| Seat | Model family | Effort | Role file |
| --- | --- | --- | --- |
| `balance.lead` | opus | high | `.claude/agents/team-lead.md` |
| `balance.research-lead` | fable | high | `.claude/agents/analyst.md` |
| `balance.simulation-analyst` | fable | medium | `.claude/agents/analyst.md` |
| `balance.encounter-analyst` | sonnet | high | `.claude/agents/analyst.md` |
| `balance.experiment-analyst` | sonnet | high | `.claude/agents/analyst.md` |
| `player-experience.lead` | fable | high | `.claude/agents/team-lead.md` |
| `player-experience.research-lead` | fable | high | `.claude/agents/analyst.md` |
| `player-experience.playtest-coordinator` | sonnet | high | `.claude/agents/analyst.md` |
| `player-experience.interviewer` | haiku | medium | none |
| `player-experience.research-analyst` | sonnet | high | `.claude/agents/analyst.md` |
| `player-experience.player` | haiku | high | none |
| `art.lead` | fable | high | `.claude/agents/team-lead.md` |
| `art.art-director` | fable | high | `.claude/agents/artist.md` |
| `art.sprite-artist` | sonnet | high | `.claude/agents/artist.md` |
| `art.animation-artist` | sonnet | high | `.claude/agents/artist.md` |
| `art.environment-artist` | sonnet | high | `.claude/agents/artist.md` |
| `art.visual-qa` | sonnet | low | `.claude/agents/inspector.md` |
| `art.style-reviewer` | opus | medium | `.claude/agents/inspector.md` |
| `engineering.lead` | opus | high | `.claude/agents/team-lead.md` |
| `engineering.architect` | fable | high | `.claude/agents/analyst.md` |
| `engineering.gameplay-programmer` | sonnet | high | `.claude/agents/coder.md` |
| `engineering.infrastructure-programmer` | sonnet | high | `.claude/agents/coder.md` |
| `engineering.graphics-programmer` | sonnet | high | `.claude/agents/coder.md` |
| `engineering.senior-coder` | opus | medium | `.claude/agents/senior-coder.md` |
| `engineering.code-reviewer` | sonnet | medium | `.claude/agents/code-reviewer.md` |
| `documentation-routine` | haiku | medium | `.claude/agents/doc-keeper.md` |
| `documentation-architectural` | sonnet | high | `.claude/agents/doc-keeper.md` |
| `qa-release` | sonnet | high | `.claude/agents/qa-release.md` |
| `orchestrator` | fable | session | none |
| `caretaker` | haiku | medium | none |

## Role files

Each row is the role file's own header.

| Role file | name | description | model | effort | maxTurns | tools | disallowedTools |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `.claude/agents/team-lead.md` | team-lead | Leads one team (balance, bugs, ui, text, animation, sprites, story, maps, docs, tools, release) for one round, or in a proposal round one of the owner's teams (balance, player-experience, art, engineering) with all its teams. Give it the team's name and what the round is for. It runs the team's scripts, reads digests, and proposes tickets. It does not change the game. | opus | high | 60 | Read, Grep, Glob, Bash, WebSearch, WebFetch, ToolSearch | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |
| `.claude/agents/analyst.md` | analyst | Analyses stored evidence for one team (a round's folder, simulator tables, interview digests) and returns findings and proposals in the team's fixed form. It changes nothing. Give it its seat, and the seat's own model and effort where `agents/config/models.yaml` differs from this file. | sonnet | high | 80 | Read, Grep, Glob, Bash, WebSearch, WebFetch, ToolSearch | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |
| `.claude/agents/artist.md` | artist | Proposes and technically validates art for one seat of the Art team (direction, sprites, animation, environments). It cannot authorize new game art. Give it its seat, and the seat's own model and effort where `agents/config/models.yaml` differs from this file. | sonnet | high | 80 | Read, Grep, Glob, Bash, Edit, Write, WebSearch, WebFetch, ToolSearch | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |
| `.claude/agents/inspector.md` | inspector | Looks at pictures (screen sheets, album sheets, animation sheets, sheets of text boxes) for one team and lists the faults. The orchestrator starts it. Give it the files to look at and what to look for. It keeps the pictures out of the caller's context. | sonnet | low | 30 | Read, Glob, ToolSearch | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |
| `.claude/agents/coder.md` | coder | Builds one approved ticket (give it the ticket's id). Use for tickets of size small or normal. It changes the code, runs the checks the change needs and reports; it does not commit to dev or master. | sonnet | high | 150 | - | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |
| `.claude/agents/senior-coder.md` | senior-coder | Builds one approved ticket of size hard, or one a coder could not finish (give it the ticket id and what went wrong). Costs about twice a coder per token, so use it only for those. | opus | medium | 150 | - | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |
| `.claude/agents/code-reviewer.md` | code-reviewer | Reviews one change it did not build (give it the ticket's id or ids and the commits). It reads the diff against the ticket, tries to make the change fail, and reports findings. It changes nothing and approves nothing. | sonnet | medium | 150 | Read, Grep, Glob, Bash, Monitor, TaskStop, WebSearch, WebFetch, ToolSearch | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |
| `.claude/agents/doc-keeper.md` | doc-keeper | Checks that the documents still match the code after a merge, and fixes those that do not. Give it the commits or folders that changed; for a change to the architecture's documents, give it the seat's model and effort (`documentation-architectural` in `agents/config/models.yaml`). | haiku | medium | 60 | Read, Grep, Glob, Bash, Edit, Write, WebSearch, WebFetch, ToolSearch | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |
| `.claude/agents/qa-release.md` | qa-release | Checks merged work it neither built nor reviewed (give it the commits or tickets and what was claimed about them). It runs the checks again in a checkout of its own, compares the results with what was reported, and writes what is ready and what is not. It changes nothing. | sonnet | high | 150 | Read, Grep, Glob, Bash, Monitor, TaskStop, WebSearch, WebFetch, ToolSearch | mcp__claude-code-remote, CronCreate, CronDelete, CronList, ScheduleWakeup, RemoteTrigger |

## Seats without a role file

| Seat | Started by | Launcher |
| --- | --- | --- |
| `orchestrator` | the owner | - |
| `player-experience.player` | agents/players/playthrough.py, one process a session of a game. By rule only for a job the owner authorized; the script itself starts for whoever runs it | `agents/players/batch.sh` |
| `player-experience.interviewer` | agents/players/fleet.sh play, when the job says INTERVIEW=1 | `agents/players/interview.py` |
| `caretaker` | the orchestrator | - |
