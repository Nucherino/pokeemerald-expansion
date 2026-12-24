# docs/: what is written down, and where

A fact lives in one document; the others point to it.

| Document | Holds | Changes when |
|---|---|---|
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | how the repository's parts fit together, and how a change travels from an idea to `master` | a folder, a tool or the way of working changes |
| [`WORKFLOWS.md`](WORKFLOWS.md) | every command: build, test, simulate, run players, redraw screens, update the showcase, release | a command or a script changes |
| [`DESIGN.md`](DESIGN.md) | what the game does and what was decided, with the win targets | the game's rules, numbers or systems change |
| [`STORY.md`](STORY.md) | every story change against Emerald, in play order (spoilers) | a scene or a line changes |
| [`HANDOFF.md`](HANDOFF.md) | the work in progress: what runs, what is approved, what comes next | every working session |
| [`IDEAS.md`](IDEAS.md) | ideas not yet turned into tickets | someone has one |
| [`FINDINGS.md`](FINDINGS.md) | the diary of test rounds up to Dec 24 2026. New findings are tickets in [`agents/tickets`](../agents/tickets/BOARD.md) | no longer |
| [`expansion/`](expansion/README.md) | pokeemerald-expansion's own documentation: install guide, tutorials, changelogs, credits | never (the base is frozen at 1.18.1) |

Elsewhere: [`/README.md`](../README.md) presents the hack; [`/CLAUDE.md`](../CLAUDE.md) holds the rules the AI
orchestrator works by; each top folder has a README of its own; the teams' rules are in
[`agents/teams/README.md`](../agents/teams/README.md).
