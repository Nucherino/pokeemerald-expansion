# The orchestrator, the audit of Dec 31: what the last look and QA of the documents left

## Two sentences and one picture that the last readers found incomplete
team: docs
owner_team: documentation
priority: normal
size: small
seen: 1
needs_owner: no
evidence: The second look and QA of DOC-046 and DOC-036 (Dec 31; their lines in those tickets' Logs), three should-fix points. `docs/ops/reference/approvals.md`, the row "Change a stored file or one of the simulator's hashed files": it says "that is the owner" only of a stored file, while `tests/evidence_check.py` holds the five hashed files (`FILES`) by the same list `ALLOWED` and `docs/WORKFLOWS.md`, "Jobs and locks", names them among what stays closed. `docs/ops/diagrams/3-who-may-start-what.md`, the paragraph "Today": it puts a players' job's dated yes in the authorized jobs file only, while the same page says lower down that the queue holds such a job without a dated yes in its queue entry (`agents/orchestrator/scheduler.py`, `held()`). `docs/ARCHITECTURE.md`, the picture "How a change travels": its list of what the owner decides leaves out new maps (`CLAUDE.md`, "Who decides", names them since Dec 31), and it shows no reviewer and no QA between the coder and the orchestrator.
paths: docs/ops/reference/approvals.md, docs/ops/diagrams/3-who-may-start-what.md, docs/ARCHITECTURE.md
tests: python3 tests/docs_check.py; python3 agents/results/audit-dec30/tools/sets_check.py

### What
Three places in the documents say less than the repository does. None makes a rule looser: each is said in full
elsewhere. A reader who meets only that place could still take the wrong thing from it.

### Expected outcome
The approvals row says of both kinds of file that the owner decides. The picture's paragraph names both places
of a queued players' job's yes. The architecture picture names new maps, and shows the reviewer and QA.

### Proposed change
One clause in the approvals row; one clause in the paragraph "Today" under the third picture of the engineer's
set (its Mermaid block is not touched); in `docs/ARCHITECTURE.md` one label of the picture gains "new maps" and
one box is added between the coder and the orchestrator.

### Accepted when
- The three places read as said, and each new sentence is true to the script or the rule it names.
- The picture of `docs/ARCHITECTURE.md` still draws.
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands, and the check of the two sets finds
  no link from one set into the other.

## A proposal round's QA is asked for research of its own, and its form takes it
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: QA of DOC-039 (Dec 31; its line in that ticket's Log), a should-fix. `agents/orchestrator/workflows/proposal-round.js`: the brief of the step `qa` asks whether a proposal is true to the repository, sourced, in its form and free of conflicts, and names no search; the form `FORMS.qa` has no field for research, while `FORMS.review` has `own_research`. `agents/teams/README.md`, "A proposal round", step 7, asks no research of QA either. `docs/NEXT_SESSION.md`, "Research": "Reviewers and QA must independently research alternatives and a different community perspective", the owner's own rule for the next phase.
paths: agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/teams/README.md
tests: node --check agents/orchestrator/workflows/proposal-round.js; python3 tests/docs_check.py

### What
The owner's rule for the rounds of ideas asks reviewers and QA to research on their own. The script that runs
those rounds asks it of a reviewer only: its QA step has no such task and its form no place for what QA found.
A session that runs the rounds with the script as its guide says would skip the rule for QA without noticing.

### Expected outcome
The QA step of a proposal round asks QA for research of its own on each major proposal (another approach, and
what another part of the community says), with the same web rule as a reviewer, and its form holds the sources.

### Proposed change
`agents/orchestrator/workflows/proposal-round.js`: the brief of the step `qa` gains the task and the web rule;
`FORMS.qa` gains the field the review form has. The workflows' guide and step 7 of "A proposal round" in the
teams' guide say the same. It shares its script with TLS-271: build the two one after the other.

### Accepted when
- `node --check` passes, and a dry run of the step `qa` fills the new field.
- The two guides name QA's research, and `python3 tests/docs_check.py` finds 0 missing paths and 0 stale
  commands.
- Until it is built, `docs/NEXT_SESSION.md` tells the orchestrator to give QA that task itself.
