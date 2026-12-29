# The teams

Each team looks at one side of the game and files tickets in [`../tickets`](../tickets/BOARD.md). The orchestrator (the
Claude session the owner talks to) starts a team, reads its report, reviews what gets built and brings the owner the
decisions. A round starts only when the owner says so.

| Team | Looks for | Reads first (no tokens) | May cost tokens | Brief |
|---|---|---|---|---|
| balance | fights too hard or too easy against the win targets | the simulator, the tables of finished games | real first tries by players | [balance.md](balance.md) |
| bugs | things that break or block the game | test suite, smoke test, story check | players starting from saved games | [bugs.md](bugs.md) |
| ui | screens that are unclear, crowded or broken | sheets of screens from a saved game | an inspector per sheet | [ui.md](ui.md) |
| text | typos, lines that overflow, lines that say the wrong thing | the story check's sheets of text boxes | an inspector per sheet | [text.md](text.md) |
| animation | moves that should feel stronger | sheets of a move's frames | an inspector per sheet | [animation.md](animation.md) |
| sprites | sprites that are misplaced, clipped or the wrong colour | the players' album sheets | an inspector per sheet | [sprites.md](sprites.md) |
| docs | documents that no longer match the code | the diff since the last round | a doc-keeper | [docs.md](docs.md) |
| tools | faults of the players' own tools, so they are not taken for game bugs | the tools' checks, hint and stuck logs | a coder per fix | [tools.md](tools.md) |
| release | a patch people can play | release build, smoke test on it, showcase | none | [release.md](release.md) |

There is no team of coders: any approved ticket goes to a `coder`, whichever team filed it.

The whole setup in one picture: [`docs/team-setup.png`](../../docs/team-setup.png).

## Who does what

| Role | Runs as | Does | Never |
|---|---|---|---|
| Owner | the person | decides what the game should be; starts rounds; says yes to balance, story, wild lists, new art, redesigns | |
| Orchestrator | the main Claude session | starts leads and coders, reviews every change, merges, keeps the documents and the board current | builds a `needs_owner` ticket before the yes |
| Team lead | `team-lead`: Sonnet, medium effort | runs the team's scripts, reads digests, files and updates tickets | changes the game, starts players |
| Inspector | `inspector`: Sonnet, low effort | looks at pictures for a lead, returns a short list | files tickets itself |
| Coder | `coder`: Sonnet, high effort | builds one small or normal ticket and runs its checks | commits to `dev` or `master` |
| Senior coder | `senior-coder`: Opus, medium effort | builds a hard ticket, or one a coder could not finish | |
| Doc-keeper | `doc-keeper`: Sonnet, medium effort | fixes documents after a merge | changes the game |
| Player | Haiku, high effort, started by `agents/players/playthrough.py` | plays like a person and reports through the `bug` tool | reads the code |

The roles are defined in [`.claude/agents/`](../../.claude/agents). Claude Code reads them when a session starts; in a
session that does not list them, start a general-purpose agent with the role file's text as its brief and the role's
model and effort.

**Why Sonnet at high effort for code.** Opus costs twice as much per token, and medium effort does not halve the
tokens a change takes, so Sonnet at high effort is the default. Opus at medium effort is for tickets marked `hard` and
for second tries, where one right answer is cheaper than three wrong ones. This is a starting rule, not a measurement:
a ticket gets its tokens when the coder reports them (many have none: older ones, ones built in a batch, some the
orchestrator built), and the rule changes when the numbers say so.

## A round

1. The owner names the team (and the budget, if any).
2. The orchestrator starts one `team-lead` with the team's name and the round's question.
3. The lead works through its brief, cheapest source first, and files tickets. If it needs players, it says how many and why; the orchestrator asks the owner.
4. `python3 agents/tickets/ticket.py board`. The orchestrator checks the new tickets (real? a duplicate? already known not to be a fault?) and brings the owner those marked **Owner**.
5. Approved tickets go to coders, one ticket each, each in its own git worktree, at most three at once (the build needs the machine's four cores).
   `sh agents/teams/worktree.sh ID` makes the folder with the finished build in it. It refuses when that build is not of
   the commit (a change or a new file under `app/` not committed, or a file there newer than the ROM) and says what to do.
   Coders do not run `ticket.py` there (three boards would collide): they write to their ticket's Log, and the
   orchestrator sets the statuses.
6. The orchestrator reviews each change, merges it into `dev`, pushes `dev` to `master` once for the batch (GitHub then runs the full checks), and starts a `doc-keeper` if documents were not updated with the change.
7. The round's cost and yield go into [`../results/rounds.md`](../results/rounds.md): tokens, tickets filed, tickets that were real.

## Rules that keep the cost down

1. **Scripts before agents.** The simulator, the tests, the story check and the picture sheets cost nothing. An agent is for judgement only.
2. **One team at a time.** No round without the owner's word.
3. **No raw logs.** A lead reads tables and collected reports. One stretch of one game: `python3 agents/players/talk.py RUN FIRST LAST`.
4. **Pictures go to an inspector**, a sheet at a time, and come back as a list. A lead that opens sheets itself fills its context.
5. **Players start where the question is**: from one of the saved games in `agents/saved_runs` (`uv run agents/players/backup.py restore RUN`), not from the first step. Whole games only when the question is the whole game.
6. **One ticket per fault.** Search before filing; a repeat raises `seen`. A team whose round brings mostly repeats sleeps until the game changes.
7. **Caps.** Every role has a turn limit in its definition. A lead or coder that reaches it reports what it has; it is not restarted on the same question without a narrower one.
8. **Record it.** Tokens per ticket (`tokens` in the ticket) and per round (`rounds.md`), so the next decision has numbers.
