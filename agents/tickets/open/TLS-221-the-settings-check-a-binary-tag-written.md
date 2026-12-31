---
id: TLS-221
team: tools
owner_team: engineering
title: The settings check: a binary tag written with a percent escape, and ways to hide the folder rule's paragraph
status: approved
resume: -
priority: low
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: QA of batch K, its note on TLS-193 (a tag written `!!%62inary` is the binary tag to YAML's reader and is not matched by the check's own search); the code review of TLS-212 at `119afde3` (Dec 30), its notes on `paragraphs()`: an HTML block such as `<div hidden>`, a code fence with a closer Markdown does not accept, and an indent of two spaces and a tab still count as holding the paragraph; "begins with your own scratch folder" can be read as a prefix of a name
depends_on: TLS-212
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_check_config; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Two narrow gaps of `agents/orchestrator/check_config.py`. A head of a role file that carries the binary tag
with a percent escape (`!!%62inary`) is read by YAML as binary, and the check's own search for the tag does
not see it. And the rule that every role file holds the paragraph on commands that work through a folder
counts a paragraph that an agent would not be shown as such: inside an HTML block, inside a code fence that
stays open, or behind an indent of spaces and a tab.

## Expected outcome
The check faults both. Nothing it faults today passes.

## Proposed change
Normalise a tag's percent escapes before the search for the binary tag. In `paragraphs()`, do not count text
inside an HTML block or after a fence that was never closed, and treat a tab in an indent as Markdown does.
The paragraph's own words stay as the owner approved them (TLS-212).

## Accepted when
- Tests in made-up repositories: each of the four forms is a fault; the repository as it is gives five lines
  that end "0 faults".
- Old script against new over one case of each older kind of fault: the same lines and exit codes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
