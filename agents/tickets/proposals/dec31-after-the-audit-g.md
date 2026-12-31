# Two documents of the audit's second close-out (Dec 31, 2026)

The owner extended the close-out on Dec 31 at 12:12 UTC: a new master prompt and every file that belongs to the
audit's end, on `master` by 19:00 UTC. The first idea round, the play trial and today's tools change what these
pages say.

## The next session's prompt and the handoff say what is done and begin with the game

team: docs
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/ledger.md
paths: docs/NEXT_SESSION.md, docs/HANDOFF.md, docs/README.md, agents/orchestrator/workflows/README.md
tests: python3 tests/docs_check.py

### What

`docs/NEXT_SESSION.md` still asks the next session for the audits and the research that were done on Dec 31, and it
puts ten questions to the owner that are answered since 12:43 UTC. `docs/HANDOFF.md` describes the morning.

### Expected outcome

The next session reads for half an hour and then works on the campaign, with the findings, the answers and the tools
of Dec 31 in hand.

### Proposed change

The prompt written anew on the owner's own draft: its order and its rules kept, what is done taken out, the owner's
later answers built in, the findings team by team, and the way from three directions to the owner's choice. The
handoff's start block, its tools and its lists brought to the audit's end. The workflow guide says which steps ran for
real, and that a round's question for players must make sense at any point of the game.

### Accepted when

- Two readers who did not write it find no wrong path, command, number or quote left, and no sentence that allows more
  than the owner's words do.
- `python3 tests/docs_check.py` names no missing path.

## The guides for engineers and students know today's tools

team: docs
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/tickets/archive/TLS-130-a-players-job-runs-no-more-emulators-tha.md
paths: docs/ops/diagrams/3-who-may-start-what.md, docs/ops/reference/unsafe-paths.md, docs/ops/README.md, docs/learn/README.md
tests: python3 tests/docs_check.py

### What

Since the morning of Dec 31 a players' job counts its emulators rightly (TLS-130), the trial's launcher refuses what
it cannot tie to the job's commit, and five map and level tools exist. Two pages of `docs/ops/` still call TLS-130
open, and neither set of guides names the map tools.

### Expected outcome

A reader of either set is told what is so on Dec 31, 2026, 19:00 UTC.

### Proposed change

One pass of the documents' keeper over both sets, against today's changes, that corrects what is stale and adds a
pointer to the new tools where a reader looks for them.

### Accepted when

- No page of the two sets says something about the tools changed on Dec 31 that the code does not do.
- A reviewer who did not write the change has read every changed sentence against the code.
