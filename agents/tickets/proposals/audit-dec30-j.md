# The orchestrator, the audit of Dec 30: what QA found in the seat probe and the evidence check

## The seat probe passes no seat whose search answered with an error, and reads a name however it is spelled
team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: no
evidence: the Log of TLS-142, QA's line of Dec 30 on the merged fix 9361bb45 (two should-fix points and five notes)
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py
tests: python3 -m unittest agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py

### What
QA altered copies of the one real transcript. A seat whose tool search answered with an error passes when the
seat could load neither control, and so does one with no list of loadable tools in the transcript at all. A
withheld tool passes when the answer spells it oddly (a space after it, `functions.` before it, the server's name
in another case), and when an earlier hand-back named it and a later one did not. A runtime error line fails the
seat with the true reason and five that are not true. `check` takes a hand-written text where a yes or no stands.
The owner approved one probe and no second one, so a pass that says nothing must not be possible.

### Expected outcome
A pass means: the search ran, answered without an error, and no withheld tool was returned or named. Anything
else is a fault with one true reason.

### Proposed change
- A search whose result is an error, or a transcript with no result for the search, fails the seat with a line of
  its own, whether or not a control could be loaded.
- Names are compared after trimming, without a `functions.` prefix, and without regard to case or to `-` and `_`
  in a server's name; every hand-back of the seat counts, not only the last.
- A runtime error is reported alone: the reasons that only follow from it are left out.
- `check` refuses a results file whose yes-or-no fields are anything but true or false.
- docs/WORKFLOWS.md, "The seat probe": the builder gives the sentences that change (an error fails; the hand-back
  call is allowed beside the one search).

### Accepted when
- New tests with made-up transcripts for each case QA named; each fails on today's script.
- The one real transcript still gives: the code reviewer's seat without a fault, 24 seats never started.
- A made-up run of all 25 seats still passes 25 of 25.
- No test starts a session or an agent.

## The evidence check says "not run" for a dev commit whose tree is missing, and reads only a real branch as dev
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the Log of TLS-125, the reviewer's and QA's notes of Dec 30 (three edge cases, none of them a pass that hides a change)
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 tests/docs_check.py

### What
Three edge cases of the comparison with `origin/dev`. A `dev` commit whose tree is missing ends in a traceback
with exit code 1 where one "not run" line and exit code 3 is meant. A ref that is a link to nowhere, a link
loop or a folder, or a bad line in `packed-refs`, reads as "no origin/dev" and the check passes on the audit's
commit alone. With no such ref, a tag named `refs/remotes/origin/dev` is taken as `dev`.

### Expected outcome
Whatever stands where `origin/dev` should be and cannot be read as that branch's commit with its files gives
"not run", exit code 3; only a clone that truly has no such ref is compared with the audit's commit alone.

### Proposed change
The three cases get the "not run" line; the reading of the ref says which of them it met. Nothing that fails
today passes.

### Accepted when
- New tests in a made-up clone for each of the three cases; each fails on today's script.
- The existing tests are unchanged and pass; `python3 tests/evidence_check.py` gives the same line on the
  repository as before.
