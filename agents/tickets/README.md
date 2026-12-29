# Tickets

What the teams found, one small file each. This folder holds the tickets still to do; those done or dropped are in
`archive/`. [`BOARD.md`](BOARD.md) lists them all by status.

```
python3 agents/tickets/ticket.py new ui "The clock overlaps the money" --seen 3
python3 agents/tickets/ticket.py set UI-009 status approved
python3 agents/tickets/ticket.py board
```

Only the orchestrator runs `ticket.py`, and only in the main checkout: every call rewrites the board and gives out
the next number, and copies would collide. A team lead proposes its tickets in its report, in the form its role file
gives, and the orchestrator files them. A coder gives its log line in its report.

## A ticket

| Field | Meaning |
|---|---|
| `id`, `team` | `BAL` balance, `BUG` bugs, `UI`, `TXT` text, `ANI` animation, `SPR` sprites, `DOC` docs, `TLS` tools, `REL` release |
| `status` | see below |
| `needs_owner` | `yes`: not built before the owner says so (balance, story, wild lists, new art, redesigns, anything public or that costs tokens) |
| `size` | `small` (one place), `normal`, `hard` (crosses systems: goes to the senior coder) |
| `seen` | how many games or checks showed it. A repeat raises this; it does not get a new ticket |
| `found_by`, `evidence` | who, and a file, line, picture or table row that shows it |
| `tokens` | what its agents cost (builder, reviewer, fixer; the orchestrator's own work on a ticket is not in an agent's record, so not in the number), as the allowance counts tokens (input 1, cache write 1.25, cache read 0.1, output 5); the orchestrator reads it from the agents' records with `agents/orchestrator/agent_cost.py`. Tickets from before Dec 29 hold a coder's own number or none |

Below the fields: **What** (what a player sees, or what is wrong), **Proposed change** (the smallest one), **Log** (one
line per step: who did what, which checks ran). Before it is built, the orchestrator adds
**Accepted when** (what must be true, and which checks must pass) and **Paths** (what the coder may change): two
tickets are built at once only when their paths do not overlap.

## Statuses

| Status | Means | Who moves it on |
|---|---|---|
| `open` | filed, not yet decided | the orchestrator: checks it is real and new, then approves it, or asks the owner if `needs_owner` |
| `approved` | may be built | the orchestrator, when it gives it to a coder |
| `building` | a coder is on it | the orchestrator, when the coder reports that its checks pass |
| `review` | built, waiting for the orchestrator | the orchestrator: reviews, runs the batch's checks, merges |
| `done` | merged into `dev`, documents updated. `dev` reaches `master` in batches; `docs/HANDOFF.md` says which tickets are not there yet | |
| `dropped` | not a fault, a duplicate, or the owner said no. The Log says which | |

`ticket.py` moves a ticket into `archive/` when it becomes `done` or `dropped`, and back out if it is reopened. Do not
move the files by hand.

## Rules

1. Search before filing, `archive/` too: a dropped ticket says why it was dropped. One fault, one ticket.
2. A ticket must be clear to someone who has not played today: say where, what was expected and what happened.
3. No names, addresses, ids or raw logs in a ticket: the repository is public.
4. Things that are the base game's own go in [`../teams/known_not_faults.md`](../teams/known_not_faults.md), not on the board.
