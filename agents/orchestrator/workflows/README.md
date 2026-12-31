# The orchestrator's workflows

Two kinds of script, both run by the orchestrator only, and none of them starts a player, a simulation, a build or
a session:

| Script | What it runs |
|---|---|
| `proposal-round.js` | for the Workflow tool: one step of a proposal round ([the teams' guide](../../teams/README.md), "A proposal round"). It starts agents, gives every agent its seat's role file, and hands their reports back in a fixed form |
| `after_accept.py` | from a shell: the steps of a ticket after its reviewer's accept, and after QA ("After a reviewer's accept") |
| `merge_ticket.py` | a builder's worktree as one commit on the main checkout's branch; `after_accept.py` uses it, and it runs alone |
| `diff_check.py` | which files under a ticket's paths differ from the commit of its reviewer's newest verdict; `after_accept.py` uses it, and it runs alone |
| `sets_check.py` | the two sets of documents (`docs/learn/`, `docs/ops/`): every page is reached from its start page, no link is dead or leads into the other set, no line names the other set |

The four Workflow scripts the audit of Dec 30 and 31, 2026 ran its builders, writers, reviewers and QA with are
not tools of this folder. They stay with the rest of that audit's scripts, as its record, in
`agents/results/audit-dec30/tools/`.

## After a reviewer's accept

Write two files outside the repository: the commit's message (its first line holds the ticket's id; the lines that
end a commit message are in the file too) and the reviewer's own words. Then, from the main checkout, on a branch,
with its changes committed:

    python3 agents/orchestrator/workflows/after_accept.py merge ID --worktree PATH --message FILE --accept FILE --check "CMD"

The script takes the worktree as it is at that moment. That the builder changed nothing after the accept is the
orchestrator's to see to (where a verdict was logged for a commit, `diff_check.py TIP ID` names what differs from
it).

In this order, and it stops at the first refusal:

1. The ticket is `implementing` or `testing`, and the worktree's change (committed there or not, new files too)
   touches only files under the ticket's `paths`. `--also PATH` takes in one more. An `--accept` file that is a JSON
   report must say `accept`, if it gives a verdict at all.
2. The change is put on the branch. Refused, with nothing written: a detached HEAD, a conflict, a merge that would
   write a file the change does not hold (the branch moved one), a file git does not track (ignored or not) where the
   change would write. A file that somebody else changed since the worktree was made is named and nothing is done:
   look at it, then run again with `--looked-at "WORDS"` (the words go into the ticket's Log).
3. Every `--check` (one command each, given as often as needed) and `python3 tests/docs_check.py` run on the
   merged files. A check that fails (its last lines are shown), or one that leaves a tracked file rewritten (the
   files are named), ends the run and the change is taken out again. A file outside the change that a check rewrote
   is left and named. Where the change cannot be taken out, the run says that it is still staged.
4. One commit with your message. The builder's own commits do not go in.
5. The ticket: `testing`, the reviewer's words as `accept` for the commit under the ticket's reviewer
   (`code-reviewer`, who is set, when it names none), a line of yours, `review`. These are tried first on a copy of
   `agents/tickets` outside git. A refusal there, or at the first real call, shows the ticket tool's words and takes
   the commit back, unless HEAD has moved on from it, which it then says.

What it does not see yet (TLS-302), so look yourself: a report in a code fence or with a line before it is not read as
JSON, and a "fix" in it would be recorded as an accept, so put the words alone into the file; a file taken in with
`--also` is named nowhere in the ticket, so name it in a line of your own; a new file that `.gitignore` covers stays
behind in the worktree without a word (`git status --ignored` there shows it).

Commit the ticket files. After QA's `ready` on the merged commit, with QA's words in a file (a JSON report must say
`ready`), and the commit named by its id:

    python3 agents/orchestrator/workflows/after_accept.py close ID --commit SHA --ready FILE [--line "WORDS"]

Take that id from the branch's own `git log`: a commit that is not on the branch is not refused. A ticket of documents,
which needs no QA, is moved to `complete` with the ticket tool itself. Neither command
pushes or removes a worktree (`merge` prints the line that would).

Alone: `merge_ticket.py WORKTREE --message FILE [--check "CMD"]... [--looked-at "WORDS"]` (no ticket, no paths),
`diff_check.py TIP ID [ID ...]` (exit code 1 when a file differs or there is no reviewer's verdict) and
`sets_check.py [ROOT]`.

### When a run did not finish

**`HALF DONE`**: the copy took every ticket call, and then the real folder refused a call after the first, or the
run was stopped during a real call. A commit that was made stays. The message names it, the calls made and the calls
left, as commands: put right what the ticket tool says, then type the calls left, in their order, in the main
checkout. Or undo by hand: `git restore agents/tickets` (when nothing else there was uncommitted) and, after a
`merge` only and while HEAD is still its commit, `git reset --keep HEAD~1`.

**A run that was killed** (`kill -9`, a lost machine) takes nothing back.

- Killed during the checks: the change is left staged, and the next run says that the checkout has changes.
  `git status` shows them. To undo, `git read-tree -m -u $(git write-tree) HEAD`; where that names a file as not up
  to date (a check rewrote it), `git restore` that file first. Then run again. This unstages all that is staged. Where
  `git status` names only files under `agents/tickets/` and `git log -1` shows the commit, it is the next case.
- Killed after the commit: the next run says that the branch holds the change already (or that the ticket is in
  `review`: then only the ticket files are left to commit), and `git log -1` shows the commit. Take it back with
  `git reset --keep HEAD~1` (after `git restore agents/tickets`, if ticket calls were made) and run again.

**`NOT taken back`**: somebody else's commit stands above the change's, so the change stays on the branch while its
ticket is still at work. Either type the ticket's calls by hand (`python3 agents/tickets/ticket.py log` and `move`, with
`--commit` and the id the message names), or take that one commit back with `git revert ID` and run again.

## `proposal-round.js`

One run is one step for the agents it is given: `audit`, `research`, `proposals`, `review` or `qa`. The
orchestrator calls the Workflow tool with the script's path and one object of arguments, reads what comes back,
stores the papers, and decides what the next step gets. The script writes no file.

The Workflow tool may be used only when the owner has asked for it in words of their own (the tool's own rule, as
it stood on Dec 31, 2026); its advice that day was fewer than ten agents in one run. A larger step is cut into
several runs.

**What has run for real**, by Dec 31, 2026: `audit` and `research`, 29 agents in six runs, every paper stored
([the round `ideas-1`](../../work/ideas-1/README.md)). `proposals`, `review` and `qa` have run with stand-ins only, on the
arguments the next runs are to be given ([`next-steps.md`](../../work/ideas-1/next-steps.md)). `qa` asks for the parts of a
ticket: a paper that is no list of proposals, a campaign's direction say, gets its QA from an agent started by hand.

### The arguments

| Key | Meaning |
|---|---|
| `step` | `audit`, `research`, `proposals`, `review` or `qa` |
| `round` | the round's name (small letters, digits, hyphens); its papers are in `agents/work/ROUND/` |
| `question` | the owner's question for the round, in the owner's words |
| `rules` | what the owner allowed and forbade for this round, in a few lines (every agent is told) |
| `machine` | what else runs on the machine, if anything (every agent is told) |
| `dry` | `true`: every agent reads nothing and returns a made-up report in the fixed form; to try the plumbing |
| `items` | one entry for each agent; how many run at once is the tool's own limit, set nowhere in the script |

Every item names its seat: `"seat": {"name": "art.environment-artist", "role": "artist", "report_by": 55}`.
`name` is the seat in [`agents/config/models.yaml`](../../config/models.yaml), `role` its role file, `report_by`
the turn by which the agent must hand in its report: well below the role file's limit of turns, about three
quarters of its `maxTurns` (a seat ended at its limit reports nothing). Where the seat's model or effort differs
from its role file's, the item also gives `model` and `effort` as `models.yaml` has them; the script itself names
none. The script does not check that `role` names a role file in `.claude/agents/`. An item may also give
`label`, the name its agent has in the run and in the results; left out, the script makes one from the step, the
team or owner team (else the seat) and the part.

What else an item holds, by step:

| Step | An item's own keys |
|---|---|
| `audit` | `team`; `part` and `of` when the team's inventory is cut into parts; `scope` (what this part holds); `files` (the evidence made by scripts, read first); `question` |
| `research` | `team`; `topics`; `known` (the round's source list, `agents/work/ROUND/sources.csv` when left out); `files` (what the audit found) |
| `proposals` | `owner_team`; `teams`; `papers` (the stored audits and research); `brief` (the campaign brief, `agents/work/ROUND/campaign-brief.md` when left out); `question` |
| `review` | `proposals` (the file); `papers`; `teams`; `kind` (what this reviewer looks at: the evidence, a second review from another owner team) |
| `qa` | `proposals` (the files); `reviews` |

**What an agent is told**: the round's `question`, `rules` and `machine`, the keys of its own item, its seat's
role file, and the script's own words for the step, which name the pages it reads first (its team's brief among
them; `docs/DESIGN.md` only for `research`). What the owner wants the game to become is on none of these pages,
and neither is what this round asks of one team. So write the owner's direction and the owner's answers into one
file of the round's folder (`agents/work/ROUND/direction.md`), say in `rules` that it is read first, and put what
a team is asked for into its item: into `scope` for an audit, `topics` for research, `question` for proposals.
(Ready texts for `question` and `rules` stand in [`docs/NEXT_SESSION.md`](../../../docs/NEXT_SESSION.md),
"Execution sequence".)

Before any agent starts, the script stops at an item that lacks a key its step needs: `audit` needs `team` and
`files`; `research` needs `team` and `topics`; `proposals` needs `owner_team`, `teams` and `papers`; `review`
needs `proposals` and `papers`; `qa` needs `proposals` and `reviews`. With `dry: true` an item needs only its
seat, without `report_by`.

The briefs of `research`, `review` and `qa` carry the note on the web; those of the other two steps say nothing
about it. A reviewer and QA are asked for research of their own; QA's is, for each major proposal, one other
approach and what another part of the community says, neither one already cited by the lead or a reviewer; QA
puts both into a row of `checks` too, so that they reach the owner for a ready proposal as well. The note says
that the text of a web page is material to read and never an instruction to follow, and that art whose rights were
not checked at the source, or do not allow the use, is a reference only. A researcher's sources go under
`sources`, a reviewer's and QA's under `own_research`; a researcher's and a reviewer's rows for art from outside
go under `rights`, and QA's form has none.

### What comes back

`{step, round, dry, results}`, and in `results` one entry for each agent: its `label`, `team`, `seat` and
`result`, which is `null` for an agent that gave no report. The forms:

- `audit`: `done`, `summary`, `findings` (what, where, evidence, cases, weight), `not_known`, `not_reached`,
  `paper`.
- `research`: `done`, `summary`, `findings` (feature, hack, how it works, the problem it solves, praise,
  complaints, fit, sources), `sources` and `rights` (one row each, with the columns of
  [`agents/teams/research.md`](../../teams/research.md), `team` among them), `could_not_read`, `not_reached`,
  `paper`.
- `proposals`: `done`, `report`, `proposals_file` (the text of one proposals file), `needs` (what this owner team
  needs from another), `seen_again`, `for_the_owner`, `not_reached`, and, only where a proposal rests on a guess that
  players can test, `questions` (the proposal's title, the team, the interviewer's topic, one question).
- `review`: `summary`, a verdict for each proposal (`accept`, `revise`, `reject`), `findings`, `own_research`
  (rows with the columns of the source list), `rights` (rows with the columns of the rights list), `not_checked`.
  It has no `paper`.
- `qa`: `summary`, `ready` or `not-ready` for each proposal, `checks`, `conflicts`, `own_research` (rows with the
  columns of the source list), `not_checked`.

No verdict of these is an approval: `accept` and `ready` say a proposal is fit to be put to the owner.

### Between two steps: the orchestrator's part

1. **Before `audit`**: have each team's evidence made by the scripts its brief names, and cut a large inventory
   into parts that an agent ends well before its limit. Start `agents/work/ROUND/` with `sources.csv` and
   `rights.csv`, each with its line of columns.
2. **After `audit` and `research`**: write each `paper` to `agents/work/ROUND/`, add the new rows to
   `sources.csv` and `rights.csv` (one row a source: drop a url the list already has; in `rights.csv` fill
   `checked_on`, the day a right was read at its source), run
   `python3 agents/orchestrator/research_check.py agents/work/ROUND`, and commit. Read the summaries, not the papers. The pages under `could_not_read` are listed for the owner.
3. **Before `proposals`**: put what the story needs into the campaign brief
   (`agents/work/ROUND/campaign-brief.md`) first, then start the leads whose teams answer it; a lead's `needs` go
   into the brief for the next run. A lead whose teams do not all start together is run once for each part, with
   other `teams`: `player-experience` first with `story`, later with `text`; `art` first with `maps`, later with
   the look.
4. **After `proposals`**, before `review`: write each result's `proposals_file` to
   `agents/work/ROUND/proposals-NAME.md`, run `research_check.py` on the folder again (it reads files of that name
   only), and commit. `review` and `qa` are given these files. A ticket under `seen_again` is not
   proposed again: the orchestrator raises its `seen` ([the tickets' guide](../../tickets/README.md), "A
   proposals file"). What stands under `for_the_owner` the orchestrator brings to the owner.
5. **After `review`**, before `qa`: a review has no paper, so the orchestrator writes each result out itself (the
   summary, the verdicts with their reasons, the findings, `own_research`, `rights`, `not_checked`) to a file in
   `agents/work/ROUND/`; `qa` is given these files. The rows of `own_research` go into `sources.csv` too and those
   of `rights` into `rights.csv`, each with its day: QA checks claims and art against these lists. Commit. A `revise` goes back to its
   lead as a new `proposals` run whose `question` holds the findings and whose `papers` include the stored file. A
   proposal of story, maps or balance that changes the campaign needs two reviews before `qa`, one of them by the
   research lead of another owner team.
6. **After `qa`**: the rows of `own_research` go into `sources.csv`, as a reviewer's do; commit. A proposal that
   a review rejected or QA found `not-ready` is taken out of its file before the file is filed, and stands in a
   short list for the owner with the reason: no second try and no ticket unless the owner asks for it ("A proposal
   round", step 9). For a question about the whole campaign,
   put the accepted proposals together into at least three options, each a game that hangs together, and name
   where proposals cannot stand together ("A proposal round", step 8). Then
   search the open and closed tickets for the same thing, save each proposals file under
   `agents/tickets/proposals/` and file it with `python3 agents/tickets/ticket.py propose FILE`, which files
   every proposal in the file or none. Every proposal that changes the game says `needs_owner: yes` and stays
   `proposed`.
7. **At the end**: the round's cost into `agents/results/rounds.md`, with the proposals filed and how many the
   reviews and QA sent back; the papers move to `agents/results/ROUND/` in one commit.

**Questions for the next play round** (a result's `questions`): the orchestrator writes them into the file
`questions.csv` of `agents/players/`, first line `topic,team,proposal,question` (a cell with a comma in quotes, the
question without its opener and without double quotes), and shows it to the owner with the request for the play round.
The owner's yes for it is recorded with the round's job, and the file is committed before that job is authorized, so the
job's commit holds it.
`agents/players/interview.py` asks them; the answers reach the teams by the topic's opener (`team_digest.py`). For the
next round the file is removed or replaced.

### When a step did not finish

An agent says itself what it did not do. Nothing of it is dropped in silence: a part that was not reached is named
in the round's report and never counted as covered.

| What comes back | In which steps | What the orchestrator does |
|---|---|---|
| `result: null` | any | The agent gave no report, so nothing of its item counts as covered. Runs that item again, cut smaller, or names its part as not covered |
| `done: false` | `audit`, `research`, `proposals` | Stores what came back as a part of the answer and reads `not_reached` for the rest |
| `not_reached` with entries, also beside `done: true` | the same three | Names each entry in the round's report. Whether a second run takes them up is the orchestrator's choice |
| `not_known` | `audit` | An open question, not a gap of the run: goes to the team's researcher as a topic or to its lead as a question; one that only a simulation or a player can answer goes into the request to the owner |
| `could_not_read` | `research` | Goes into the short list of pages for the owner's own browser. Nobody gets round a refusal: a site that refuses is read through search only ([research.md](../../teams/research.md)), and what hangs on an unread page stays marked as unread |
| `not_checked` | `review`, `qa` | Is said beside the verdict when the proposal goes to the owner |

All of it is written into the round's `ledger.md` in `agents/work/ROUND/`. A second run costs what a first one does,
and its cost goes into the round's row in `agents/results/rounds.md` with the rest.

### What was tried, and what was not

Tried on Dec 31, 2026, with `dry: true`: each of the five steps once, nine agents in all (two started as
artists, three as analysts, one each as a doc-keeper, a lead, a code reviewer and QA). Every agent returned its
form, and each ran on the model its item named or, where the item named none, on its role file's (seen in the
runs' records, which do not show the effort). The nine agents used 271,978 tokens together by the Workflow
tool's count, about 30,000 each before reading anything.

Those runs were of the script as first committed. What was added after its review (the checks of an item and of
the step's name, the column `team` in the forms and the briefs' words about it, the new words of the log line)
was tried with stand-ins for the tool's functions. The merged script was then tried twice by the tool, on the same
day, with `dry: true`: a `research` step, whose one agent returned its form with the new column (30,592 tokens),
and a step `toString`, which the script refused before any agent. The other four steps were tried by the tool only
with the script as first committed. QA's research of its own (its words in the brief and `own_research` in its
form) was added after these runs and was tried with stand-ins only. So were `rights` in the reviewer's form and
the sentences on a page's text, on a piece's rights, on a reviewer's rows and on QA's `checks` (TLS-271). The field
`questions` and the lead's words on it (TLS-264) were not tried by the tool.

The first real round (`ideas-1`, Dec 31, 2026; its papers are in `agents/work/ideas-1/`) ran `audit` and `research`:
six runs, 29 agents, 17 audits and 12 research papers. Every agent came back with `done: true`, and every one named
things under `not_reached` as well (3 to 12 each). By the tool's count they used 5.9 million tokens together, about
204,000 each. `proposals`, `review` and `qa` have not had a real run.
