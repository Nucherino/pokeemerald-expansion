---
id: TLS-164
team: tools
owner_team: engineering
title: The seat probe passes no seat whose search answered with an error, and reads a name however it is spelled
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. QA found the merged script ready for the probe, with no must-fix and no should-fix; its notes on contrived answer entries go to a follow-up ticket


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-j.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-27' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: coder-27 (3929046c): an errored, missing or non-name search result fails the seat, as does a transcript without the list of loadable tools; withheld names are found in more spellings and in every hand-back; a runtime error is reported alone; check refuses a yes-or-no field that is not true or false. 42 tests (9 new; 8 of them fail on the old script). Review: ACCEPT, with two should-fix (the sentences for the commands document at the merge; the docstring promises more spellings than the code matches: six got past it) and three notes. The coder was asked again by message for the wider match and two notes before the merge.
- 2026-12-30, orchestrator: coder-27 (e163a705, on top of 3929046c): names are compared by their letters and digits alone (lower case, a leading 'functions' dropped), so the reviewer's six spellings fail the seat; the built-in SendMessage, which every seat has, is let through by its exact name; each of the two marks of a runtime error is tested alone; check names the fields an older result lacks. 44 tests OK; the one real transcript: the code reviewer's seat without a fault, 24 never started.
- 2026-12-30, code-reviewer: review of 3929046c: ACCEPT (the new tests fail on the old script, 96 subtests; six altered copies of the real transcript fail as they should; clean variants pass; no transcript text, session id, machine path or exact model name in the diff). Review of e163a705: ACCEPT (all six spellings fail in the callable, loadable and search places; the exception is one name, case-exact; each runtime-error mark tested alone; 22 failures of the new tests on 3929046c). One should-fix left by decision of the orchestrator: a single list entry that holds punctuation before 'mcp__' and a withheld name beside it now passes; the runtime writes one tool name an entry, so it cannot come from a real transcript; it goes to a follow-up. Note: CreateTrigger, CreateSession and 'Cron List' would now fail a seat; none is among the 130 names of the real transcript.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as 6be0ba49 with the section 'The seat probe' of the commands document. On the merged state: test_seat_probe 44 OK; collect on the one real transcript: 1 of 25 planned seats pass, 24 faults (all never started), exit code 1; plan prints 34 lines, exit code 0; check_config 0 faults; docs check 0 and 0; reference pages 0 differ.
- 2026-12-30, qa-release: QA: READY FOR THE PROBE; no must-fix or should-fix; 44 tests OK, altered copies judged as stated, the real transcript and a made-up 25-seat run as before; the probe session notes its own withheld tools, other servers' tool names and any unaccepted, duplicate or misspelled seat before it ends.
- 2026-12-30, orchestrator: The line above is QA's own, on the merged 6be0ba49 read at 848e8a2b in a checkout of its own. Its notes, kept for a follow-up ticket: an answer entry that starts with another server's mcp__ name and has a withheld name after it passes (the answer lists are the seat's own words; the loadable list, the search result and the runtime's list are judged apart); SendMessage with a trailing space or a prefix passes too; shapes a real run may show and what the report then says (a seat without the tool search; a hand-back by another tool; an answer over two messages; a seat started twice; a misspelled description). Not checked by QA: the probe itself; what seats of other families than the one real record write.
- 2026-12-30, orchestrator: review to complete. QA found the merged script ready for the probe, with no must-fix and no should-fix; its notes on contrived answer entries go to a follow-up ticket
