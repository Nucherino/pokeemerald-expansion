---
id: DOC-027
team: docs
owner_team: documentation
title: The reviewer's role file names the verdicts the ticket tool takes
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from QA of DOC-022 and from the documents' pass of TLS-171
evidence: the documents' pass of TLS-171 (its Log, Dec 30: the writer's note and the reviewer's note): `.claude/agents/code-reviewer.md` line 18 says "a verdict (accept, accept with fixes, reject)"; `python3 agents/tickets/ticket.py log --help` takes `--verdict` accept, fix, reject, ready or not-ready
depends_on: -
paths: .claude/agents/code-reviewer.md, .claude/agents/qa-release.md
assignee: doc-keeper-49
reviewer: -
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
Since TLS-171 the ticket tool writes a reviewer's verdict in a fixed form with one of three words: `accept`,
`fix`, `reject`; QA's are `ready` and `not-ready`. The reviewer's role file still asks for "accept, accept with
fixes, reject". A reviewer that answers "accept with fixes" gives a verdict the tool has no word for, and the
orchestrator has to decide which of the two it meant.

## Expected outcome
A reviewer and QA answer in the tool's words, and a finding outside the ticket's paths (a document, a page that
a script writes) is named without making the verdict `fix`.

## Proposed change
- `.claude/agents/code-reviewer.md`: the verdict is `accept`, `fix` or `reject`, as the ticket tool names them;
  `fix` is for something inside the ticket's paths, and what lies outside them is named as a note for the merge.
- `.claude/agents/qa-release.md`: the verdict is `ready` or `not-ready`, if the file names other words today.
- Only sentences of the files' text change: no line of their heads (name, tools, model, effort).

## Accepted when
- Both files name the tool's words, and `python3 agents/tickets/ticket.py log --help` shows the same words.
- `python3 agents/orchestrator/check_config.py` prints three lines that end `0 faults`.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-v.md.
- 2026-12-30, orchestrator: proposed to approved. A document fix: two role files name the verdict words the ticket tool takes since TLS-171. No line of a role file's head changes (name, tools, model, effort). O27.
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-49' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
