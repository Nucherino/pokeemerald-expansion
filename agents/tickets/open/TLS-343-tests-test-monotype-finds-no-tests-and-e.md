---
id: TLS-343
team: tools
owner_team: engineering
title: TESTS="test/monotype/*" finds no tests and ends 0: the tickets' test lines that use it check nothing
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: qa-release
evidence: QA of wave 2 (Jan 2, 2027): make check with TESTS="test/monotype/*" prints 'No tests found' and exits 0; TESTS="Monotype" is the pattern that runs them. Tickets' tests fields (BAL-055: TESTS="test/monotype/bosses.c") and documents may name the pattern that finds nothing; a run that finds no test should not end 0.
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What


## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
