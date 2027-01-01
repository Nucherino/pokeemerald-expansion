---
id: TLS-319
team: tools
owner_team: engineering
title: The seat probe passes a seat that has no tool search, and says so
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: yes build TLS-319 [the owner's own words, Jan 1, 2027, 21:59 UTC]
size: small
seen: 1
found_by: orchestrator
evidence: agents/work/ideas-1/probe-jan01/README.md
depends_on: -
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py, .claude/agents/inspector.md, agents/teams/README.md, docs/WORKFLOWS.md
assignee: coder-47
reviewer: -
tests: -
tokens: 0
---

## What
The probe of Jan 1, 2027 (agents/work/ideas-1/probe-jan01/) fails two seats for reasons that are not a tool outside the seat's list. The inspector (art.visual-qa) is offered Read and Glob alone: no tool search and nothing to load, though its role file's line names ToolSearch; the probe asks every seat for one search, so it cannot pass. The routine doc-keeper had the tool search and made no call; its lists were as they should be.

## Expected outcome


## Proposed change
seat_probe.py check passes a seat whose transcript shows no tool search among its tools and nothing loadable, and the stored result says 'no tool search' for it in place of a fault. A seat that had the tool search and made no call stays a fault (the question is asked again of that seat alone, and collect takes the newest answer of a seat when told so). The inspector's role file either drops ToolSearch from its line or the guide says why the runtime gives none. Tests for both cases.

## Accepted when
seat_probe.py check on the stored result of Jan 1 names the inspector as passing without a search and the routine doc-keeper as the one fault; a made-up transcript with a withheld tool still fails; the tests fail on the old script.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py, .claude/agents/inspector.md, agents/teams/README.md, docs/WORKFLOWS.md' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "yes build TLS-319 [the owner's own words, Jan 1, 2027, 21:59 UTC]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-47' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
