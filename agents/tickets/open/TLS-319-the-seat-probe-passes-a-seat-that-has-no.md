---
id: TLS-319
team: tools
owner_team: engineering
title: The seat probe passes a seat that has no tool search, and says so
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: yes build TLS-319 [the owner's own words, Jan 1, 2027, 21:59 UTC; recorded again after the tests field was filled in, nothing else changed]
size: small
seen: 1
found_by: orchestrator
evidence: agents/work/ideas-1/probe-jan01/README.md
depends_on: -
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py, .claude/agents/inspector.md, agents/teams/README.md, docs/WORKFLOWS.md
assignee: coder-47
reviewer: tools.reviewer-28
tests: python3 -m unittest agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/check_config.py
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
- 2027-01-01, the orchestrator: implementing to approved. The tests field was left empty before the yes was recorded
- 2027-01-01, the orchestrator: the owner's yes taken back, approved to proposed: "2027-01-01: yes build TLS-319 [the owner's own words, Jan 1, 2027, 21:59 UTC]". Reason: Only to fill in the tests field, left empty by the orchestrator; the owner's words are recorded again as they were
- 2027-01-01, the orchestrator: tests set to 'python3 -m unittest agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/check_config.py' (it was '-').
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "yes build TLS-319 [the owner's own words, Jan 1, 2027, 21:59 UTC; recorded again after the tests field was filled in, nothing else changed]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-47: Built on a machine (slot 2, from 48b15ac5, 13 minutes) and merged into the session branch; docs/ops/reference/commands.md remade at the merge. A seat with no tool search (no call of it, nothing to load later, none on the runtime's list of offered tools, an answer that reads and names none) passes and the result says 'no tool search'. A seat that had it and made no call stays a fault; collect --newest SEAT judges the agent started last; what an earlier agent showed of the withheld tools still fails the seat. A withheld name on the runtime's list of offered tools now fails any seat (stricter). The inspector's role file is unchanged; the teams guide says why it gets no search, as the likely reason. On the stored result of Jan 1: 24 of 25 pass, the routine doc-keeper the one fault. test_seat_probe 70 OK (the old script fails 26 of them); check_config 0 faults. Not run: the whole folder of the orchestrator's tests. The routine doc-keeper was not asked again.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-28' (it was '-').
- 2027-01-01, tools.reviewer-28: verdict accept for commit 07b731e3b4c20c726b3ee51fcc384e447be68a8d: Review on the machine at d4bbaf16: accept after one fix round (must-fix, fixed: --newest could pass a seat whose earlier agent showed it had the tool search and made no call). Open, none must-fix: the --newest paragraph of docs/WORKFLOWS.md promises a little more than the code does; an earlier agent whose only sign is prose is not recognised; an earlier answer in words such as 'no ToolSearch' counts as showing the search (errs on the safe side); the generated README's header leaves the list of offered tools out of its definition; a seat with nothing loadable passes with a callable list of only the hand-back tool.
- 2027-01-01, the orchestrator: testing to review.
