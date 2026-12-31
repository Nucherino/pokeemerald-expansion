# The scripts the audit of Dec 30 ran its tickets with

These are records, not tools: copies of the workflow scripts and small helpers the orchestrator of the audit
kept in its session's scratch folder, stored here on Dec 31 so that they are not lost with that machine. The
session's own paths are replaced by `/path/to/scratch` and `/path/to/this/session`, and the session's link in
the merge helper's commit lines by `SESSION`. Nothing here is run by a check, and nothing reads it.

Why they are kept: they are the way of working the owner confirmed on Dec 30 (the ledger of the audit,
[`../ledger.md`](../ledger.md), section 4, O71 to O78), written down as scripts. A later session that builds
tickets can start from them instead of from nothing. Making them tools of the repository (a folder of their
own, tests, a rule in the push gate's table) is a ticket for that session; the audit's last report proposes
it.

| File | What it did in the audit |
|---|---|
| `ticket-line.js` | one ticket from its builder to its documents: it starts `ticket-wave.js` for the build and, where asked, `merge-documents.js` for the documents |
| `ticket-wave.js` | the build of a ticket: a coder in the ticket's own worktree, a reviewer that did not build it, one fix by another coder where the review asks, a second look |
| `merge-documents.js` | the documents of built tickets on an integration branch: one writer, one commit a ticket; a reviewer that wrote none of it; one fix by another writer, a second look |
| `doc-parts.js` | a documents ticket in parts, for writers one after another on one branch (a writer ends at its turn bound without a report, so a big ticket is split); then one reviewer that wrote none of it, one fix by another writer, a second look |
| `doc-lanes.js` | a big documents ticket in lanes side by side, each lane in a worktree of its own with its own files: writers one after another inside a lane, a reviewer for each share of the lane's parts, one fix round, a second look that gives the lane its verdict (the lanes are then put on one branch by hand and read once more as a whole) |
| `qa-batch.js` | QA of a batch of merged tickets: one QA agent for each group, each in a checkout of its own, and beside them one reviewer or more that look at what later merges changed under earlier tickets' paths |
| `merge_ticket.py` | puts a ticket's reviewed commits onto the working branch as ONE commit with the orchestrator's own message, and compares every file with the reviewed tip (an agent's own commit is never pushed) |
| `diff_check.py` | for each ticket: the files under its paths that differ between its reviewer's newest verdict commit and a given tip (run before every QA batch) |
| `tk.py` | calls of the ticket tool from a script: `t(...)` stops at the first refusal; `own(...)` writes an agent's own words as a Log line of its own |
| `sets_check.py` | the two sets of documents (`docs/learn/`, `docs/ops/`): every page is reached from its set's start page, no link leads to a missing file or into the other set, and no line names the other set; one line a set, exit code 1 on a fault |
| `lane_blobs.py` | after the lanes of a documents ticket are put on one branch: compares each file with the one its lane's second look accepted, from a list of `BLOB LANE TIP PATH` lines, and prints what changed since |

How a ticket went through them, in the order the orchestrator kept by hand: the ticket gets its builder and
moves to `implementing`; a worktree of its own; a notes file with the owner's decision behind it, its checks,
its limits and "a rule for every command you run"; `ticket-line.js`; the agents' own lines into the ticket's
Log, the reviewer's with its verdict and commit; the documents on an integration branch; `merge_ticket.py`;
the checks on the merged state; `review` with the merged commit; `diff_check.py`; `qa-batch.js`; QA's own
line; `complete`. The moves and their rules are in [`../../../tickets/README.md`](../../../tickets/README.md);
who may build, review and check is in [`../../../teams/README.md`](../../../teams/README.md).

What they do not do: they start no cloud session, no player and no simulation, and they write no ticket; only
the orchestrator does those, by hand, with the ticket tool. They hold no approval: a workflow's result is an
agent's report, never the owner's yes. The texts inside them that describe the machine ("other agents work
beside you ...") are the audit's and must be written anew for another day.
