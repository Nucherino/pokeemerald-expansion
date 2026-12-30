---
id: DOC-018
team: docs
owner_team: documentation
title: The two sets' start pages, the links between the pages of one set, and their rows in the index of documents
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: the two sets of documents are joined up last
evidence: agents/results/audit-dec30/plan.md, section 7; tests/docs_check.py fails a link to a page that is not in the checkout, so a page written in one worktree cannot link to a page written in another
depends_on: DOC-009, DOC-010, DOC-011, DOC-012, DOC-013, DOC-014, DOC-015, DOC-016, DOC-017, TLS-144
paths: docs/learn/, docs/ops/README.md, docs/ops/how-to/, docs/ops/diagrams/, docs/ops/reference/README.md, docs/README.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The pages of the two sets are written side by side, each ticket in a checkout of its own. A page cannot link to a
page that another ticket writes, because the documents' check fails a link whose target is not there. So the sets
have no start page yet, a guide names its neighbour in plain words instead of linking to it, and the index of
documents (`docs/README.md`) does not know the sets.

## Expected outcome
A reader of either set starts on one page, finds every page of that set from it, and never lands in the other
reader's set. The index of documents names both sets and who each is for.

## Proposed change
After every page of both sets is merged:
- `docs/learn/README.md`: who the set is for, what is needed (a clone, Python; no build, no emulator), the order
  of reading, and a link to every lesson, explanation and diagram of the set.
- `docs/ops/README.md`: who the set is for; first of all, what is never run without the owner's dated yes; then
  the sixteen guides by number, the reference pages and the four diagrams, each with a link.
- In the pages of each set: a neighbour named in plain words becomes a link, where the writers' reports listed
  one. Nothing else in those pages changes, unless a later merge made a sentence untrue: then that sentence is
  corrected and the report names it.
- `docs/README.md`: one row for each set in the index of documents, saying who it is for and that the two are
  kept apart.

## Accepted when
- Every page under `docs/learn/` can be reached from `docs/learn/README.md`, and every page under `docs/ops/`
  from `docs/ops/README.md`: a short script in the report lists the pages and shows none is left out.
- No page of `docs/learn/` links to `docs/ops/`, and none of `docs/ops/` to `docs/learn/`: the report shows the
  search that finds none.
- No page that a script writes (`docs/ops/reference/`, the pages `agents/orchestrator/reference.py` writes) was
  edited by hand: `python3 agents/orchestrator/reference.py --check` passes.
- Every command the two start pages show only reads, and was run.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-h.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking; no decision about the game or about paid work
- 2026-12-30, the orchestrator: depends_on set to 'DOC-009, DOC-010, DOC-011, DOC-012, DOC-013, DOC-014, DOC-015, DOC-016, DOC-017, TLS-144' (it was '-').
- 2026-12-30, orchestrator: For this ticket's writer, from the reviews and QA of the pages already merged (Dec 30). Lessons (DOC-009): lesson 4 calls the smoke check 'a quick test' beside the tier named quick; lesson 2 names 'authorize' as a word that writes without what must be true first; 'build' is not explained at first use in lessons 2 and 4. Explanation (DOC-010): 'job' is not explained on page 1, 'team' not on page 2. Pictures (DOC-011): page 4, 'When the locks are free, run prints nothing of its own' is too wide ('in the ordinary case'); labels are small at a phone's width. Guides (DOC-013): guide 16, step 3 shows the evidence check's line as it was before TLS-125 (run it again and copy what it prints); guide 10 does not say what to do when dev holds build.json for a commit, a ROM check is missing and this machine has no matching ROM (TLS-147: say that no way is defined yet). And agents/tickets/README.md, States, row 'review' says a ticket there 'waits for the reviewer and the orchestrator', while the review is done before the move to review (testing -> review needs the reviewer's name): say what the tool does. Every shown output of every page is run once more on the merged state, since scripts changed after the pages' base (TLS-113, TLS-121, TLS-125, TLS-142).
