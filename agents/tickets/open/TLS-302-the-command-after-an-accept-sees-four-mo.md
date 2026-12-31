---
id: TLS-302
team: tools
owner_team: engineering
title: The command after an accept sees four more ways to go wrong
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: A follow-up of the last hours of Dec 31, 2026: what QA found in the command after an accept
evidence: QA of TLS-256 at cc3e7dfb (its Log, Dec 31), each point tried in a made-up repository; the guide of agents/orchestrator/workflows/ names the four until this is built
depends_on: -
paths: agents/orchestrator/workflows/, agents/orchestrator/tests/test_workflows.py
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_workflows
tokens: 0
---

## What
`after_accept.py` trusts what it is given in four places. A reviewer's or tester's report that says "fix" or "not-ready" is recorded as an
accept or a ready when it stands in a code fence or has a line before it, because the verdict is read only where the whole file is JSON. A file
taken in with `--also` is named nowhere in the ticket, so no later comparison sees it. A new file that `.gitignore` covers is left out of the
commit without a word. `close` takes a commit that is not on the branch. Beside it: `diff_check.py` calls paths that match no file "same",
`sets_check.py` passes a folder without documents, and eight refusals of the three scripts have no test.

## Expected outcome
None of these ends in a record that says more than was checked.

## Proposed change
Read the verdict also inside a code fence and after a line of text, and refuse what holds two; write the `--also` files into the ticket's line;
name ignored new files and stop; ask `git merge-base --is-ancestor` in `close`; refuse paths that match nothing and a root without pages; a test
for each refusal that has none. It adds refusals to a tool of the orchestrator's own and changes no check and no rule.

## Accepted when
- Each of the six cases of QA's report ends in a refusal or in a line that names it, and a test fails without the change.
- The eight refusals named in QA's report have a test that fails when the refusal is taken out.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-n.md.
