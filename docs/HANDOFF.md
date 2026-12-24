# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.


**Dec 24, late.** The repository was reorganised (owner, Dec 24): `app/` the game, `tests/` the checks, `agents/` the AI
teams and their tools, `docs/` every document. `CLAUDE.md` holds the rules, `docs/WORKFLOWS.md` every command,
`docs/ARCHITECTURE.md` how the parts fit. The base is frozen at pokeemerald-expansion 1.18.1 (owner: no more updates
from it). **No game has been played on the current build.**

## How work is organised now

- Findings are tickets in `agents/tickets` (board: `agents/tickets/BOARD.md`), filed by teams (`agents/teams/README.md`):
  balance, bugs, ui, text, animation, sprites, docs, tools, release. 21 tickets were seeded from the open list.
- The owner decided (Dec 24): the orchestrator builds bug, visual, text, tool and document fixes without asking;
  balance, story, wild lists, new art and redesigns wait for the owner's yes. No fixed budget yet: teams are to be as
  cheap as they can, and each round's cost is recorded in `agents/results/rounds.md`. **The owner starts every round.**
- Code is written by `coder` (Sonnet, high effort), hard tickets by `senior-coder` (Opus, medium effort):
  `.claude/agents/`.
- First team to run, on the owner's word: **balance**, with `BAL-001` (18 fresh average games, one per type, on the
  current build; they use the plan's weekly limit). Watch Route 103, Winona, Juan and the League against
  `DESIGN.md`, "Win targets".

## Where things are

- `master` is the only lasting branch; every commit has the owner as author. No pull request unless the owner asks.
  Other branches on GitHub are the owner's to delete (a session may not: 403).
- No machine plays now. The twelve cloud sessions of Dec 24 are archived; their games, tables and simulator logs are
  (saves and books, without pictures and talk) are in `agents/saved_runs`. The old diaries, the fleets' result files,
  the runs' pictures and talk, and the base project's tutorials were removed from the tree on Dec 24: they are in
  git at commit `79a0751049`.
- The cloud environment's setup script must name the new paths (`agents/mcp/cloud_setup.sh` is the copy to compare).
- How a fleet of machines is run: `agents/players/fleet.sh`, `batch.sh`, one branch a machine. Keep a machine awake
  by waiting on the process id.

## The goal (user, Dec 23)

Play every type with every starter through the whole game (18 x 3 = 54 runs). Report every bug, **visual ones too**, to
a file, and suggestions that would make the game more enjoyable. Agents as close to a human player as possible for the
fewest tokens. The user asked whether to rent more machines and whether Sonnet at medium effort is the right player.

## Traps

- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`); `playthrough.py` raises it.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 5 minutes, `check_server.py` 1. Run both after changing `play_tools.py` or `mcp_server.py`.
- To try a tool: `agents/players/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.
- The two pilot runs began before runs got their own hour of the day: all their outdoor pictures are at night.

## Open with the owner

- `BAL-001`: start 18 fresh average games on the current build?
- `BAL-005`: leave Bloodmoon Ursaluna and Eternal Floette in the exchange list?
- Every other ticket marked **Owner** on the board.
- Known gap: battle animations are off in agent runs, so nobody sees those. Medicine inside the League sometimes fails
  for the agents' tool.
