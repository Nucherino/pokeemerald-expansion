---
id: TLS-326
team: tools
owner_team: engineering
title: The builder's brief says that a refusal covers every address of the host's repository, and that a site's robots file is read before any of its pages
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: agents/results/builds/TLS-317.from-12433f12.json on claude/build-slot-2: a release file of another GitHub repository was downloaded by its direct address after that repository's release page had answered 403 in the session; three pages of a maker's site were fetched before its robots file was read
depends_on: -
paths: agents/orchestrator/BUILDER.md, agents/teams/README.md, agents/teams/research.md
assignee: coder-67
reviewer: tools.reviewer-33
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 -m unittest agents.orchestrator.tests.test_build_parts
tokens: 0
---

## What
TLS-317's builder downloaded a release file of another GitHub repository by its direct address after that repository's page had answered 403 in the session, and fetched three pages of a maker's site before reading the site's robots file. The brief's rule on refusals did not say either case in so many words.

## Expected outcome
A builder reads the rule the way the owner means it: a refusal is not passed by another address, and a site's robots file comes first.

## Proposed change
In agents/orchestrator/BUILDER.md, in the rules on reading the web: (1) a refusal (403, a login wall, a robots file's Disallow, a denied host) covers every address of that repository or site, also a direct address of a file, a mirror and a cache; the builder stops, writes in its report what it could not read, and goes on without it; (2) before the first page of a site that is not GitHub, its robots file is read, and a page it disallows is not fetched; (3) nothing is installed or downloaded that the ticket does not name. The same three sentences in the artist's and the analyst's research rules if they have that paragraph (agents/teams/README.md names where the rule lives; one home, the others point to it).

## Accepted when
The three sentences are in the brief; the docs check and the config check pass; a reviewer reads TLS-317's two cases against the new text and finds each clearly forbidden.

## Decided
2027-01-02: complete. documents only; the reviewer's accept


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/orchestrator/BUILDER.md, agents/teams/README.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 -m unittest agents.orchestrator.tests.test_build_parts' (it was '-').
- 2027-01-02, the orchestrator: size set to 'small' (it was 'small').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool ticket that makes a rule's wording stricter (the owner's words, Jan 2, 2027: keep the result with the note; the brief is made stricter); nothing passes that fails today.
- 2027-01-02, the orchestrator: assignee set to 'coder-67' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-67: Built in a worktree of its own (901a2d68, cherry-picked). BUILDER.md had no rules for the web: a new block 'Reading the web, at every step' with the three sentences; the third says that what the brief's commands and the ticket's tests fetch by themselves is not meant. agents/teams/research.md points there. Both cases of TLS-317 are forbidden by it. docs check, config check, test_build_parts (16) and reference check pass. Unsure, for the reviewer: read strictly, one Disallow line closes a whole site. Not done: .claude/agents unchanged (the team lead's role file has web tools and no web rules: the owner's).
- 2027-01-02, the orchestrator: paths set to 'agents/orchestrator/BUILDER.md, agents/teams/README.md, agents/teams/research.md' (it was 'agents/orchestrator/BUILDER.md, agents/teams/README.md').
- 2027-01-02, tools.reviewer-33: verdict fix for commit 2393dba3bfddc0470b0ef0d0db1444364fb63322: First read at 2393dba3: fix. Must-fix: (1) the first case can still be read as allowed: the 403 was recorded in the ticket on an earlier day, so the builder 'was not refused', and rule 3 allows the download because the ticket names the program; (2) one Disallow line closes a whole site under the first rule and only a page under the second. Not must-fix: the exception for what tests fetch lets a builder add a download to a test. Held: the second case is forbidden; research.md points without repeating; the checks pass.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-33' (it was '-').
- 2027-01-02, tools.reviewer-33: verdict accept for commit 535ad0b8ea880287e90b209d4ec2fe5c5fb41d24: Second read at 535ad0b8: accept, no findings. The block reads as proposed, and both real cases are forbidden under every reading tried before; docs check, test_build_parts (16) and reference check pass.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, orchestrator: review to complete. documents only; the reviewer's accept
