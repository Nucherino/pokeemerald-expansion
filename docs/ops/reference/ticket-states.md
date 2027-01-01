# A ticket's states and fields

This page is written by `agents/orchestrator/reference.py` from `agents/tickets/ticket.py` and is not edited by hand: change the source, then run `python3 agents/orchestrator/reference.py`.

The live state: `python3 agents/tickets/ticket.py check`.

## States

A held state also moves back to the state in its `resume` field, and to `rejected` only where that state may be rejected.

Once a ticket's Log holds a verdict line, a move to `review` or `complete` names a commit (`--commit`) and is refused unless the newest verdict of the reviewer, and for `complete` also that of `qa-release` where there is one, is `accept` or `ready` for that commit, or for one with the same files under the ticket's paths; a verdict logged before `set ID paths` was last run counts only for the commit it names. A move to `complete` is also refused unless the newest verdict of `qa-release` is `ready`, except for a ticket whose paths are all documents or records: a file ending `.md`, or anything under `docs/`, `agents/results/` or `agents/tickets/proposals/`. Nothing in a `.claude/` folder is either, whatever its ending or letter case, and nor is a pattern that stops inside that name. Of a pattern (a path with `*`, `?` or `[`) the folders are read only from the text before the first such mark: a `.claude/` named after it is not seen, so `docs/*/.claude/a.py` counts as a record.

A move to `complete` that asks for QA's `ready` is also refused where the QA seat (`qa-release`, with or without a number) is the ticket's builder or reviewer, or was its builder as a line of its Log says.

| State | Kind | May move to | A move to it needs `--why` |
| --- | --- | --- | --- |
| `discovered` | step 1 | `analyzed`, `rejected`, `blocked`, `deferred` | yes |
| `analyzed` | step 2 | `proposed`, `rejected`, `blocked`, `deferred` | no |
| `proposed` | step 3 | `approved`, `rejected`, `blocked`, `deferred` | no |
| `approved` | step 4 | `implementing`, `rejected`, `blocked`, `deferred` | no |
| `implementing` | step 5 | `testing`, `approved`, `rejected`, `blocked`, `deferred` | no |
| `testing` | step 6 | `review`, `implementing`, `blocked`, `deferred` | no |
| `review` | step 7 | `complete`, `implementing`, `rejected`, `blocked`, `deferred` | no |
| `complete` | step 8, closed | `discovered` | yes |
| `rejected` | closed | `discovered` | yes |
| `blocked` | held | `rejected` | yes |
| `deferred` | held | `rejected` | yes |

`unyes ID --why TEXT` is not a `move` and is not in the table: it takes the owner's yes back from a `proposed` or `approved` ticket, and takes an `approved` one back to `proposed` in the same step.

## Fields

Under a recorded yes of the owner, `set` refuses `title` and `tests`, and takes `paths` only where every entry of the new list is an entry of the old one and the list is not empty; `unyes ID --why TEXT` takes the yes back.

`set` refuses the QA seat's name, with or without a number, as `assignee` or `reviewer`, and `check` names a ticket that is not closed and has that seat there, or had it as builder. The tool knows names, not agents: it cannot prove that QA was a third agent.

| Field | Changed with `ticket.py set` |
| --- | --- |
| `id` | no |
| `team` | no |
| `owner_team` | yes |
| `title` | yes |
| `status` | no |
| `resume` | no |
| `priority` | yes |
| `needs_owner` | yes |
| `owner_yes` | no |
| `size` | yes |
| `seen` | yes |
| `found_by` | yes |
| `evidence` | yes |
| `depends_on` | yes |
| `paths` | yes |
| `assignee` | yes |
| `reviewer` | yes |
| `tests` | yes |
| `tokens` | yes |

## Sizes and priorities

| Field | Values |
| --- | --- |
| `size` | `small`, `normal`, `hard` |
| `priority` | `blocker`, `high`, `normal`, `low` |

## Teams

| Team that finds it | Id prefix |
| --- | --- |
| `balance` | `BAL` |
| `bugs` | `BUG` |
| `ui` | `UI` |
| `text` | `TXT` |
| `animation` | `ANI` |
| `sprites` | `SPR` |
| `story` | `STY` |
| `maps` | `MAP` |
| `docs` | `DOC` |
| `tools` | `TLS` |
| `release` | `REL` |

| Owner teams |
| --- |
| `balance` |
| `player-experience` |
| `art` |
| `engineering` |
| `documentation` |
| `qa` |
