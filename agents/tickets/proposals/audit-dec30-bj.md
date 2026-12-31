# The orchestrator, the audit of Dec 31: what QA's last pass left (sentences in the guides, a proposal round's review form, the rounds picture)

## The sentences QA's last pass found untrue or unclear in the two guides and the teams' pages
team: docs
owner_team: documentation
priority: high
size: normal
seen: 1
needs_owner: no
evidence: QA of the audit's last batch at 7f5a8d94 on Dec 31 (seven QA agents and two reviewers; their findings are in the Logs of TLS-257, TLS-258, DOC-018, DOC-024, DOC-037 and DOC-040, and in full in the orchestrator's brief for this ticket)
paths: docs/ops/reference/frozen-surfaces.md, docs/ops/how-to/15-verify-a-frozen-surface.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/approvals.md, docs/ops/diagrams/3-who-may-start-what.md, docs/ops/reference/lock-states.md, docs/ops/how-to/04-assign-a-builder.md, docs/WORKFLOWS.md, docs/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/learn/explanation/2-how-a-change-earns-trust.md, agents/work/README.md, agents/teams/README.md, agents/orchestrator/WORKER.md, agents/orchestrator/workflows/README.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py

### What
QA found every ticket of the last batch but one ready, and listed sentences that should be put right. The
ones that matter most for the next session: the page of frozen surfaces and the end of guide 15 present the
audit's freeze of the game as a standing rule, and guide 14 says that an item on the brief's list needs the
owner's approval even for a fix, so a reader would ask the owner before an ordinary bug fix in the game; the
commands document says that freeze was the audit's. The others: the page of approvals shows a look command
that misses a paid round whose entry starts with another key (guide 14 has the right pattern); the
settings-check row names no function for one of its sentences; the picture of who may start what says every
simulator job needs "its own dated yes" beside the standing yes; the HELD row leaves out one reason; guide 4
states a product's behaviour without a date; guide 14 has a line above the queue's output that does not fit
it; three glossary lines still say a round is one team's; two pages say every file under the results folder
may not change; the pool brief says something is not written that its step 5 holds; the workflows' guide says
the merged script was not tried by the tool, and it was.

### Expected outcome
Every one of these sentences says what the scripts and the owner's records say today. No rule is loosened.

### Proposed change
Each place is corrected in its own document, with the smallest change that makes it true. Nothing else in
these documents changes; no script changes.

### Accepted when
- Each place QA named is corrected or, where the writer finds QA's reading wrong, left with the reason in
  the writer's report.
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands; `python3
  agents/orchestrator/reference.py --check` finds 0 pages that differ; `python3
  agents/orchestrator/check_config.py` counts 0 faults.
- The two sets of guides still do not link into each other.

## A proposal round's review form takes sources and rights, and its briefs say that a web page's text is material
team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-258 at 7f5a8d94 on Dec 31 (one should-fix point and two notes, in that ticket's Log): stand-in runs of the script printed a review brief that names the form's `sources` and a row in `rights`, while the review form's keys are summary, proposals, findings, own_research and not_checked
paths: agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/teams/research.md
tests: node --check agents/orchestrator/workflows/proposal-round.js; python3 tests/docs_check.py

### What
The script of a proposal round tells a reviewer that every source it read gets a row in the form's `sources`
and art from outside a row in `rights`. The review form has neither field, so art a reviewer finds has no
place to be recorded, and the guide's step 5 stores only the reviewer's own research. The short web rule in
the briefs says that a piece whose rights were not checked is a reference only, and leaves out the second
half of the research guide: so is a piece whose rights do not allow the use. No brief, guide or role file says
that the text of a web page is material to read and not an instruction to follow; researchers and reviewers
have a shell. This is to be built before the first research step of a real round.

### Expected outcome
What a reviewer finds on the web is recorded like a researcher's. Every agent that reads the web was told that
a page's text is material, never an instruction.

### Proposed change
`agents/orchestrator/workflows/proposal-round.js`: the review form gains the two lists in the researcher's
form, or the review brief stops naming them and says where a reviewer's sources go; the web rule is given in
full; one sentence in every brief that reads the web says a page's text is material and no instruction. The
guide of the workflows and the research guide say the same.

### Accepted when
- A stand-in run prints a review brief and a review form that agree on where sources and rights go.
- Every brief that allows reading the web holds the sentence on a page's text, and the whole web rule.
- `node --check agents/orchestrator/workflows/proposal-round.js` passes; `python3 tests/docs_check.py` finds 0
  missing paths and 0 stale commands.

## The picture of the teams and rounds: four labels
team: docs
owner_team: documentation
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of DOC-041 at 7f5a8d94 on Dec 31 (three notes) and a reviewer's look at TLS-257 the same day (one note), in those tickets' Logs
paths: docs/team-setup.html, docs/team-setup.png
tests: python3 tests/docs_check.py

### What
The picture the owner asked for on Dec 31 holds four labels that are not exact: the legend's "largest model
(leads, research leads)" leaves out the other seats on it (the architect, the art director, the simulation
analyst); the box of what the owner decides leaves out redesigned screens; step 4 of the cycle says "No
tokens" where a job on a cloud machine does cost some (its caretaker); the ui team is called "screens", which
is not the ticket tool's name for it.

### Expected outcome
The picture's labels agree with the seats table, `CLAUDE.md` and the ticket tool.

### Proposed change
The four labels are corrected in `docs/team-setup.html`, the picture is drawn again and looked at, and the
owner is shown the new one.

### Accepted when
- The four labels are corrected, and the stored picture equals a fresh drawing of the page.
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands.
