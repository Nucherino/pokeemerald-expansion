---
id: DOC-029
team: docs
owner_team: documentation
title: The reviewer's role file says which verdict a change outside the ticket's paths gets
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as 52073610, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-y.md.
- 2026-12-30, orchestrator: proposed to approved. a correction of one sentence of a role file's text, found by QA of DOC-027; the file's head (its tools, model and effort) is not changed; approved under CLAUDE.md (documents are built without asking) and reported to the owner in the questions page, point 26, as outside the set that was put before them; its path names no frozen surface of the audit (not .claude/settings.json)
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-53' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-53: built: the reviewer's role file (step 6) says a builder's change outside the ticket's paths is fix unless the Log shows the orchestrator allowed it; the DOC-027 note case is unchanged; check_config 0 faults, docs_check 0 faults, head byte-identical; commit 278c0579
- 2026-12-30, code-reviewer: verdict accept for commit 278c057965c92bf9f33d0daa779f4942573675df: reviewed at 278c0579: accept. One sentence in step 6, head byte-identical, check_config 3 lines 0 faults, docs_check 0 missing paths; the sentence agrees with the tickets' README; no check tests the sentence itself (note).
- 2026-12-30, orchestrator: The two lines above are the writer's (doc-keeper-53, `278c0579`) and its reviewer's own. Merged on the audit's branch as `52073610`, the file the same as at the reviewed tip; check_config 0 faults on three lines and docs_check 0 missing before the commit. Decided on the reviewer's three notes: (1) an allowance written in the main checkout after the reviewer's branch was cut is not in the reviewer's copy: the orchestrator's brief to a reviewer names every file it allowed outside the paths, as it already carries the ticket's notes; no change to the sentence. (2) A file outside the paths that the ticket's own text asks for stays a finding under step 3, as the ticket asked. (3) No check tests the sentence; a role file's prose is held by reading, and the file's head by check_config.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged as 52073610; QA follows in a checkout of its own
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0f5d5bf5cbea9ac17d53831ba782b66552bcf91e: QA of DOC-029 at 52073610: ready; one sentence in step 6, head byte-identical, agrees with 'paths: what the builder may change' in the tickets' README and with coder.md; check_config 0 faults, docs_check 0 missing.
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d1, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. No finding.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as 52073610, and found ready by QA on the merged state 0f5d5bf5
