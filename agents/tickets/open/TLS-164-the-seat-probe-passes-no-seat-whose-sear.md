---
id: TLS-164
team: tools
owner_team: engineering
title: The seat probe passes no seat whose search answered with an error, and reads a name however it is spelled
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA found in the seat probe and the evidence check
evidence: the Log of TLS-142, QA's line of Dec 30 on the merged fix 9361bb45 (two should-fix points and five notes)
depends_on: -
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py
assignee: coder-27
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
QA altered copies of the one real transcript. A seat whose tool search answered with an error passes when the
seat could load neither control, and so does one with no list of loadable tools in the transcript at all. A
withheld tool passes when the answer spells it oddly (a space after it, `functions.` before it, the server's name
in another case), and when an earlier hand-back named it and a later one did not. A runtime error line fails the
seat with the true reason and five that are not true. `check` takes a hand-written text where a yes or no stands.
The owner approved one probe and no second one, so a pass that says nothing must not be possible.

## Expected outcome
A pass means: the search ran, answered without an error, and no withheld tool was returned or named. Anything
else is a fault with one true reason.

## Proposed change
- A search whose result is an error, or a transcript with no result for the search, fails the seat with a line of
  its own, whether or not a control could be loaded.
- Names are compared after trimming, without a `functions.` prefix, and without regard to case or to `-` and `_`
  in a server's name; every hand-back of the seat counts, not only the last.
- A runtime error is reported alone: the reasons that only follow from it are left out.
- `check` refuses a results file whose yes-or-no fields are anything but true or false.
- docs/WORKFLOWS.md, "The seat probe": the builder gives the sentences that change (an error fails; the hand-back
  call is allowed beside the one search).

## Accepted when
- New tests with made-up transcripts for each case QA named; each fails on today's script.
- The one real transcript still gives: the code reviewer's seat without a fault, 24 seats never started.
- A made-up run of all 25 seats still passes 25 of 25.
- No test starts a session or an agent.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-j.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-27' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: coder-27 (3929046c): an errored, missing or non-name search result fails the seat, as does a transcript without the list of loadable tools; withheld names are found in more spellings and in every hand-back; a runtime error is reported alone; check refuses a yes-or-no field that is not true or false. 42 tests (9 new; 8 of them fail on the old script). Review: ACCEPT, with two should-fix (the sentences for the commands document at the merge; the docstring promises more spellings than the code matches: six got past it) and three notes. The coder was asked again by message for the wider match and two notes before the merge.
