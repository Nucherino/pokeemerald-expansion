---
id: DOC-029
team: docs
owner_team: documentation
title: The reviewer's role file says which verdict a change outside the ticket's paths gets
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by QA of TLS-137 and of DOC-027
evidence: QA of DOC-027, Dec 30, at `96c06d89`: the new sentence on `fix` in `.claude/agents/code-reviewer.md` covers what is to be put right inside the ticket's paths and what lies outside them as a note for the merge; step 3 of the same file calls a change the builder made outside the ticket's paths "a finding" and names no verdict for it
depends_on: -
paths: .claude/agents/code-reviewer.md
assignee: doc-keeper-53
reviewer: -
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py; python3 agents/tickets/ticket.py log --help
tokens: 0
---

## What
DOC-027 made the reviewer's file name the three verdict words the ticket tool takes. Two cases look alike and
get different answers in practice: a document or a generated page outside the ticket's paths that the change
makes untrue (a note for the merge, never `fix`), and a change the builder itself made to a file outside the
ticket's paths (the builder takes it out: `fix`). The file says the first and not the second.

## Expected outcome
A reviewer that finds a changed file outside the ticket's paths knows from its own role file which verdict to
give, without a brief having to say it.

## Proposed change
- One sentence in step 3 or step 6 of `.claude/agents/code-reviewer.md`: a file the builder changed outside the
  ticket's paths, which the ticket does not ask for, is `fix` (the builder takes the change out), unless the
  ticket's Log shows that the orchestrator allowed it.
- The head of the file (between the `---` lines) is not changed.

## Accepted when
- The sentence is there, in the file's own short words, and agrees with what `agents/tickets/README.md` says
  about `paths`.
- `python3 agents/orchestrator/check_config.py` prints three lines, each ending "0 faults"; the head of the role
  file is byte for byte what it was.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-y.md.
- 2026-12-30, orchestrator: proposed to approved. a correction of one sentence of a role file's text, found by QA of DOC-027; the file's head (its tools, model and effort) is not changed; approved under CLAUDE.md (documents are built without asking) and reported to the owner in the questions page, point 26, as outside the set that was put before them; its path names no frozen surface of the audit (not .claude/settings.json)
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-53' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
