# Tickets

What the teams found, one small file each. This folder holds the tickets still to do; those done or dropped are in
`archive/`. [`BOARD.md`](BOARD.md) lists them all by status.

```
python3 agents/tickets/ticket.py new ui "The clock overlaps the money" --seen 3
python3 agents/tickets/ticket.py set UI-009 status approved
python3 agents/tickets/ticket.py board
```

## A ticket

| Field | Meaning |
|---|---|
| `id`, `team` | `BAL` balance, `BUG` bugs, `UI`, `TXT` text, `ANI` animation, `SPR` sprites, `DOC` docs, `TLS` tools, `REL` release |
| `status` | see below |
| `needs_owner` | `yes`: not built before the owner says so (balance, story, wild lists, new art, redesigns, anything public or that costs tokens) |
| `size` | `small` (one place), `normal`, `hard` (crosses systems: goes to the senior coder) |
| `seen` | how many games or checks showed it. A repeat raises this; it does not get a new ticket |
| `found_by`, `evidence` | who, and a file, line, picture or table row that shows it |
| `tokens` | what building it cost, written by the orchestrator when the coder reports |

Below the fields: **What** (what a player sees, or what is wrong), **Proposed change** (the smallest one), **Log** (one
line per step: who did what, which checks ran).

## Statuses

| Status | Means | Who moves it on |
|---|---|---|
| `open` | filed, not yet decided | the orchestrator: checks it is real and new, then approves it, or asks the owner if `needs_owner` |
| `approved` | may be built | a coder takes it |
| `building` | a coder is on it | the coder, when its checks pass |
| `review` | built, waiting for the orchestrator | the orchestrator: reviews, runs the batch's checks, merges |
| `done` | on `master`, documents updated | |
| `dropped` | not a fault, a duplicate, or the owner said no. The Log says which | |

`ticket.py` moves a ticket into `archive/` when it becomes `done` or `dropped`, and back out if it is reopened. Do not
move the files by hand.

## Rules

1. Search before filing, `archive/` too: a dropped ticket says why it was dropped. One fault, one ticket.
2. A ticket must be clear to someone who has not played today: say where, what was expected and what happened.
3. No names, addresses, ids or raw logs in a ticket: the repository is public.
4. Things that are the base game's own go in [`../teams/known_not_faults.md`](../teams/known_not_faults.md), not on the board.
