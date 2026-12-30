---
id: TLS-182
team: tools
owner_team: engineering
title: After a withdrawal the queue takes new jobs again, and a withdrawal it cannot do refuses in one line
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: a follow-up from the review of TLS-122 (the queue can withdraw a job)
evidence: the review of TLS-122 (its Log, Dec 30, commit 9be46eec): one point to fix and three notes on agents/orchestrator/scheduler.py, each tried by the reviewer in a made-up queue; none is a fault of TLS-122's own acceptance lines
depends_on: TLS-122
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
assignee: coder-69
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
`event withdrawn` is the way out for an entry of the queue that is not whole. The reviewer of TLS-122 found four
places where that way out is not finished:
- An entry whose `command` is not a list (the number 5, say) can be withdrawn, and the plan works again. Every
  later `add` still fails, in the check for the same work, and the entry now stays in the file for good. The
  fault was there before TLS-122; the withdrawal is what the documents now give as the way out.
- An entry whose `history` is not a list ends the command in a traceback, not in a line that starts `refused:`.
  Nothing is written.
- A reason with a line break is stored and printed by `status` as it is given. `--slot` given with `withdrawn`
  is ignored without a word.
- A job of this machine that was running and whose state was then damaged (written `Running`, say) is withdrawn
  without anybody saying that it no longer runs, and the next job for this machine is offered at once. The
  machine's locks still count its programs.

## Expected outcome
After any withdrawal the command takes, `add` judges new jobs again. A withdrawal the script cannot do ends with
one line that starts `refused:`. A stored reason is one line. An entry that may still run is withdrawn only when
the caller says that it does not.

## Proposed change
- The check for the same work reads a command that is not a list as no command: it is the same work as nothing.
- `withdrawn` refuses in one line an entry whose history cannot be read, a reason that holds a line break, and
  `--slot`.
- An entry that is not whole and that may be a running job of this machine needs the same word a pool entry
  needs today (`--session-ended`: the caller has seen that it no longer runs). The script's opening text and the
  refusal say what the word means there.
- No change to what the queue starts or holds: it still starts nothing, and a simulator job still needs the
  owner's dated yes.

## Accepted when
- A test for each of the four, failing without the change; the existing tests pass unchanged.
- `python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json` prints what it
  prints today.
- The documents that describe a withdrawal (`docs/WORKFLOWS.md`, "Jobs and locks";
  `docs/ops/reference/lock-states.md`) say the same as the script.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-s.md.
- 2026-12-30, orchestrator: proposed to approved. a fix of the queue's script that the review of TLS-122 asks for; no decision about the game, the story or paid work; filed after the owner's answer O27 and approved under CLAUDE.md (bug fixes and tool fixes are built without asking); its paths name no frozen surface; it waits for TLS-122 and for the other tickets of the queue's script, one after another
- 2026-12-30, orchestrator: From QA of TLS-122 (Dec 30, at `6438eb65`): QA found two of this ticket's points on its own, by runs in made-up queues: a `history` damaged by hand (a string or null) gives an AttributeError traceback from `withdraw` and nothing is written; a line break in `--reason` adds a line to `status` that reads like one of the tool's.
- 2026-12-30, orchestrator: assignee set to 'coder-69' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
