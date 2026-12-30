# The orchestrator, the audit of Dec 30: a follow-up from the review of TLS-122 (the queue can withdraw a job)

## After a withdrawal the queue takes new jobs again, and a withdrawal it cannot do refuses in one line
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the review of TLS-122 (its Log, Dec 30, commit 9be46eec): one point to fix and three notes on agents/orchestrator/scheduler.py, each tried by the reviewer in a made-up queue; none is a fault of TLS-122's own acceptance lines
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
depends_on: TLS-122
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json

### What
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

### Expected outcome
After any withdrawal the command takes, `add` judges new jobs again. A withdrawal the script cannot do ends with
one line that starts `refused:`. A stored reason is one line. An entry that may still run is withdrawn only when
the caller says that it does not.

### Proposed change
- The check for the same work reads a command that is not a list as no command: it is the same work as nothing.
- `withdrawn` refuses in one line an entry whose history cannot be read, a reason that holds a line break, and
  `--slot`.
- An entry that is not whole and that may be a running job of this machine needs the same word a pool entry
  needs today (`--session-ended`: the caller has seen that it no longer runs). The script's opening text and the
  refusal say what the word means there.
- No change to what the queue starts or holds: it still starts nothing, and a simulator job still needs the
  owner's dated yes.

### Accepted when
- A test for each of the four, failing without the change; the existing tests pass unchanged.
- `python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json` prints what it
  prints today.
- The documents that describe a withdrawal (`docs/WORKFLOWS.md`, "Jobs and locks";
  `docs/ops/reference/lock-states.md`) say the same as the script.
