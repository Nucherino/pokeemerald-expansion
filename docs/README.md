# docs/: how this game is made

This game is built by one person and teams of AI agents. The person (the **owner**) decides what the game should be.
One AI session (the **orchestrator**) runs the project: it starts teams of other agents that play the game, measure
it, look at its screens and propose tickets for what they find; it files those, hands approved tickets to coding agents, reviews what
they build, and keeps these documents true.

## If you are curious how that works, read in this order

1. [`ARCHITECTURE.md`](ARCHITECTURE.md): the parts of the repository, the layers of checking, and how a change travels from a finding to `master`.
2. [`../agents/teams/README.md`](../agents/teams/README.md): the teams, the roles and their models, the steps of a round, and the rules that keep the cost down.
3. [`../agents/tickets/BOARD.md`](../agents/tickets/BOARD.md): the open tickets and where each stands, with a count of
   the closed ones; their rows are in [`../agents/tickets/CLOSED.md`](../agents/tickets/CLOSED.md).
4. [`../agents/results/rounds.md`](../agents/results/rounds.md): what each round cost and what it brought.
5. [`../CLAUDE.md`](../CLAUDE.md): the rules the orchestrator works by. [`../.claude/agents/`](../.claude/agents): the briefs of the other roles.

## The documents

A fact lives in one document; the others point to it.

To change the game, start at [`app/README.md`](../app/README.md#changing-the-game-where-each-thing-is): where each
thing is, what limits it and whether the owner says yes first.

| Document | Holds | Changes when |
|---|---|---|
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | how the parts fit together and how work flows | a folder, a tool or the way of working changes |
| [`team-setup.png`](team-setup.png) | one picture of how rounds work: the cycle of idea rounds, builds and play tests, an idea round and a play test from the inside, what each team reads from a play test, and the way a change travels | the cycle, the fleet's shape or the teams change (edit `team-setup.html`, then take the picture again: `WORKFLOWS.md`, "The setup picture") |
| [`WORKFLOWS.md`](WORKFLOWS.md) | every command: build, test, simulate, run players, redraw screens, update the showcase, release | a command or a script changes |
| [`DESIGN.md`](DESIGN.md) | what the game does and why: the rules and the numbers, with the win targets | the game's rules, numbers or systems change |
| [`STORY.md`](STORY.md) | every story change against Emerald: the order of the scenes and who says what (spoilers); it links to `DESIGN.md` for the rules and the numbers | a scene or a line changes |
| [`HANDOFF.md`](HANDOFF.md) | the work in progress, for the next session | every working session |
| [`NEXT_SESSION.md`](NEXT_SESSION.md) | the prompt for the session after Dec 31, 2026: from the first idea round's audits and research to three directions for a longer campaign, the owner's picks and the first chapter. It is the owner's own draft with the repository's real paths, the owner's later answers and what was found; its last section says where it differs from the draft | the owner changes what the next session is for; once that session has run it is a dated record |
| [`../agents/results/architecture-audit.md`](../agents/results/architecture-audit.md) | the audit of Dec 29 for the owner's new way of working (four teams, a pool of machines, tests by change, evidence per round): what exists, what is missing, where documents and code disagree, the plan of work | never (a dated record; the plan's progress is in `HANDOFF.md`) |
| [`../agents/results/audit-delta.md`](../agents/results/audit-delta.md) | what changed since that audit (Dec 29, evening): which of its findings are put right and by which ticket, what the owner's directive changes in its plan, what can be built without a decision, the decisions still open | never (a dated record; the plan's progress is in HANDOFF.md) |
| [`../agents/results/rounds/`](../agents/results/rounds/) | one folder per round. A planned round's folder holds `round.json` (what was planned and what is recorded) and, once collected, `manifest.json` (every game and job, with what is missing, failed or unknown; written by `agents/orchestrator/aggregate.py`); the `landing-*` folders hold only job records. Round 4 is there, described after the fact | a round is planned, run or collected |
| [`learn/`](learn/README.md) | the learning set, for a first-year computer science student: lessons, explanation pages and pictures about how work is checked here. It is kept apart from the operations set: neither links into the other | what it explains changes |
| [`ops/`](ops/README.md) | the operations set, for an engineer who knows Git and a shell and is new to this repository: its start page lists the how-to guides, reference pages and pictures. It is kept apart from the learning set: neither links into the other | a command, a rule or a script it describes changes |
| [`ops/reference/`](ops/reference/README.md) | the operations set's look-up pages: where each fact is; `agents/orchestrator/reference.py` writes some of them, which are not edited by hand | what a page is read from changes |
| [`ops/diagrams/`](ops/diagrams/) | the operations set's four pictures: the push gate, locks in time, who may start what, when something fails | a script or a table that a picture draws changes |
| [`expansion/`](expansion/README.md) | the base project's install guide, credits and style guide | never (the base is frozen at 1.18.1) |

Each top folder has a README of its own: [`app`](../app/README.md), [`tests`](../tests/README.md),
[`agents`](../agents/README.md). [`/README.md`](../README.md) is for players.

## Words used here

| Word | Meaning |
|---|---|
| Owner | the person. Decides what the game should be and starts every round |
| Orchestrator | the main AI session. Starts and reviews the other agents, merges, keeps documents and board current |
| Team | agents that look at one side of the game (balance, bugs, screens, text, ...) under one lead |
| Round | one piece of work by one team (except a proposal round, which only reads and proposes and covers several, with a lead for each owner team that has one), started by the owner, with its cost recorded |
| Ticket | one finding or wish, as a small file with evidence, a proposed change and a state |
| Player | an AI agent that plays the game like a person, through an emulator, and reports what it meets |
| Run | one player's game: its save, notes, reports and battles |
| Fleet | several cloud machines running players at once |
| Simulator | boss battles fought inside the ROM by the game itself: thousands of fights, no AI, no tokens |
| Win target | how often a first try at a boss should succeed, for a type with a good, even or bad matchup |
| Stretch | the part of the game between two Badges; wild Pokémon and levels are set per stretch |
| Smoke test | every type and starter through the first battle: the check that the game still starts, run when the game or the play tools change |
| Story check | a script that plays every scene of the hack for all 18 types and prints its text boxes |
| Inspector | an agent that looks at pictures for a team lead and returns a short list of faults |
