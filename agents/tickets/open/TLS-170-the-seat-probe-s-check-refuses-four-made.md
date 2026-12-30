---
id: TLS-170
team: tools
owner_team: engineering
title: The seat probe's check refuses four made-up answers that pass today
status: review
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: the Log of TLS-142 (QA's notes of Dec 30 on the probe's script); agents/results/audit-dec30/probe/README.md (the one real probe passed 25 of 25, so none of the four happened in it)
depends_on: -
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py
assignee: coder-52
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/seat_probe.py check agents/results/audit-dec30/probe
tokens: 0
---

## What
QA built four answers by hand that `seat_probe.py check` passes and should not: an entry that starts with another
server's `mcp__` name and holds a withheld tool's name; `SendMessage` written with a space or a prefix around it;
a seat started twice, where the second answer replaces the first without a word; and an answer the script did not
accept, whose list of tools is not stored, so nobody can read what the seat said. None of them happened in the
probe of Dec 30. They matter the next time the probe is run, after a change of the product or of a role file.

## Expected outcome
Each of the four ends as a fault with the seat's name, and the stored result of Dec 30 still passes.

## Proposed change
- Names are compared whole, after spaces are taken off; an entry that holds a withheld name inside another name
  is a fault.
- A seat with two answers, or an answer for a seat the plan does not hold, is a fault.
- An answer that is not accepted is stored with what it said.

## Accepted when
- Four new tests, each failing without the change.
- `python3 agents/orchestrator/seat_probe.py check agents/results/audit-dec30/probe` still prints 25 of 25
  planned seats pass, 0 faults; the existing tests pass unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-52' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-52: coder-52 (86b039ea): the probe reads an entry that holds more than one other server's tool name, lets SendMessage through only by its exact spelling, fails a seat that answered twice in words, keeps a refused answer's tool names under 'refused' in seats.json, and fails on an answer from an agent naming no planned seat; 49 tests OK (the 5 new ones fail on the old script), stored result 25 of 25, check_config, docs_check and reference --check 0; open: two hand-backs are still not a 'twice' fault, and nothing was tried on a real transcript.
- 2026-12-30, code-reviewer: code-reviewer: TLS-170 at 86b039ea: ACCEPT. 49 tests OK (the five new ones fail on the old script), stored probe 25 of 25 with 0 faults, only the two ticket files changed. Open, should-fix: two hand-backs still pass, and an unplanned agent's answer is a fault only when it is the exact object.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `86b039ea`, verdict accept). The reviewer found that the Log of TLS-142 does not hold QA's four made-up answers word for word, and built them from this ticket's own text. Its two points are narrower cases than the ticket's four and are decided so: they go to TLS-178, the next ticket on this script, with the reviewer's words (a seat with two hand-backs still passes, though every name of both is judged; an answer from an agent that names no planned seat is a fault only when it is the exact object). Its note on a withheld name written inside a longer word (`CronCreateTool`, `my_CronCreate`) goes there too. The documents (`docs/WORKFLOWS.md`, "The seat probe": four sentences) are written at the merge by a writer and read by another reviewer. Nobody started a seat: the one stored probe was only read.
- 2026-12-30, doc-keeper-40: TLS-170: 'The seat probe' states the second-answer rule, the unplanned agent and `refused`, each with its limit.
- 2026-12-30, code-reviewer: Review of the documents of TLS-170 at d3d94019: accept. The seat probe section held in made-up probes; one older sentence (every handed-back answer counts) is too wide when another answer is not the object, and the seat fails anyway; 49 tests pass.
- 2026-12-30, orchestrator: The two lines above are the documents' writer's own words for this ticket, from its report, and the documents' reviewer's own line. Merged on the audit's branch as `5eaf2eb0`: the code as its reviewer accepted it (`86b039ea`; each file compared, the same), the documents (`d3d94019`) and the generated page of commands, in one commit; the merged tree is the integration branch's tree outside the ticket files and the records. Not put right here, and added to TLS-178's Log: the documents' reviewer showed that the older sentence 'Every answer the seat handed back counts, not only the last' is too wide (when one of several answers is not the object, the other answer's names are neither judged nor stored; the seat still fails), that the underscore may be left out of two more withheld names than the page says, and that the script's own opening text promises more than the code.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
