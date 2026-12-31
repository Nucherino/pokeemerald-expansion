# Workflow scripts

Scripts for the orchestrator's Workflow tool. Each starts agents for one kind of step, gives every agent its
seat's role file, and hands their reports back in a fixed form. Only the orchestrator runs them; an agent never
starts one, and none of them starts a player, a simulation, a build or a session.

| Script | What it runs |
|---|---|
| `proposal-round.js` | one step of a proposal round ([the teams' guide](../../teams/README.md), "A proposal round") |

The scripts the audit of Dec 30 and 31, 2026 ran its builders, writers, reviewers and QA with are kept as that
audit's record in `agents/results/audit-dec30/tools/`, with a guide of their own; they were written for that
audit's scratch folder and are not tools of this folder.

## `proposal-round.js`

One run is one step for the agents it is given: `audit`, `research`, `proposals`, `review` or `qa`. The
orchestrator calls the Workflow tool with the script's path and one object of arguments, reads what comes back,
stores the papers, and decides what the next step gets. The script writes no file.

### The arguments

| Key | Meaning |
|---|---|
| `step` | `audit`, `research`, `proposals`, `review` or `qa` |
| `round` | the round's name (small letters, digits, hyphens); its papers are in `agents/work/ROUND/` |
| `question` | the owner's question for the round, in the owner's words |
| `rules` | what the owner allowed and forbade for this round, in a few lines (every agent is told) |
| `machine` | what else runs on the machine, if anything (every agent is told) |
| `dry` | `true`: every agent reads nothing and returns a made-up report in the fixed form; to try the plumbing |
| `items` | one entry for each agent; at most eight run at once, the rest wait |

Every item names its seat:
`"seat": {"name": "art.environment-artist", "role": "artist", "report_by": 55}`. `name` is the seat in
[`agents/config/models.yaml`](../../config/models.yaml), `role` its role file, `report_by` the turn by which the
agent must hand in its report: well below the role file's limit of turns (a seat ended at its limit reports
nothing). Where the seat's model or effort differs from its role file's, the item also gives `model` and `effort`
as `models.yaml` has them; the script itself names none.

What else an item holds, by step:

| Step | An item's own keys |
|---|---|
| `audit` | `team`; `part` and `of` when the team's inventory is cut into parts; `scope` (what this part holds); `files` (the evidence made by scripts, read first); `question` |
| `research` | `team`; `topics`; `known` (the round's source list, `agents/work/ROUND/sources.csv` when left out); `files` (what the audit found) |
| `proposals` | `owner_team`; `teams`; `papers` (the stored audits and research); `brief` (the campaign brief, `agents/work/ROUND/campaign-brief.md` when left out); `question` |
| `review` | `proposals` (the file); `papers`; `teams`; `kind` (what this reviewer looks at: the evidence, a second review from another owner team) |
| `qa` | `proposals` (the files); `reviews` |

### What comes back

`{step, round, dry, results}`, and in `results` one entry for each agent: its `label`, `team`, `seat` and
`result`, which is `null` for an agent that gave no report. The forms:

- `audit`: `done`, `summary`, `findings` (what, where, evidence, cases, weight), `not_known`, `not_reached`,
  `paper`.
- `research`: `done`, `summary`, `findings` (feature, hack, how it works, the problem it solves, praise,
  complaints, fit, sources), `sources` and `rights` (one row each, with the columns of
  [`agents/teams/research.md`](../../teams/research.md)), `could_not_read`, `not_reached`, `paper`.
- `proposals`: `done`, `report`, `proposals_file` (the text of one proposals file), `needs` (what this owner team
  needs from another), `seen_again`, `for_the_owner`, `not_reached`.
- `review`: `summary`, a verdict for each proposal (`accept`, `revise`, `reject`), `findings`, `own_research`,
  `not_checked`.
- `qa`: `summary`, `ready` or `not-ready` for each proposal, `checks`, `conflicts`, `not_checked`.

No verdict of these is an approval: `accept` and `ready` say a proposal is fit to be put to the owner.

### Between two steps: the orchestrator's part

1. **Before `audit`**: have each team's evidence made by the scripts its brief names, and cut a large inventory
   into parts that an agent ends well before its limit.
2. **After `audit` and `research`**: write each `paper` to `agents/work/ROUND/`, add the new rows to
   `sources.csv` and `rights.csv` (one row a source: drop a url the list already has), and commit. Read the
   summaries, not the papers. The pages under `could_not_read` are listed for the owner.
3. **Before `proposals`**: put what the story needs into the campaign brief first, then start the leads whose
   teams answer it; a lead's `needs` go into the brief for the next run.
4. **After `review`**: a `revise` goes back to its lead as a new `proposals` run whose `question` holds the
   findings; a proposal of story, maps or balance that changes the campaign needs two reviews before `qa`.
5. **After `qa`**: search the open and closed tickets for the same thing, then file each proposals file with
   `python3 agents/tickets/ticket.py propose FILE`. Every proposal that changes the game says `needs_owner: yes`
   and stays `proposed`.
6. **At the end**: the round's cost into `agents/results/rounds.md`; the papers move to `agents/results/ROUND/`
   in one commit.

### What was tried, and what was not

Tried on Dec 31, 2026, with `dry: true`: each of the five steps once, nine agents in all (two started as
artists, three as analysts, one each as a doc-keeper, a lead, a code reviewer and QA). Every agent returned its
form, and each ran on the model its item named or, where the item named none, on its role file's (seen in the
runs' records, which do not show the effort). The nine agents used 271,978 tokens together by the Workflow
tool's count, about 30,000 each before reading anything.

Not tried: a real step. No agent has read one of the script's real briefs, so what a seat does with them, how
many turns a part of an audit takes and what a round costs are not known from this script. The first real round
finds that out; its orchestrator starts with one team's audit before it starts all of them.
