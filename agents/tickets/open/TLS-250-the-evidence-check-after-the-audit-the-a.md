---
id: TLS-250
team: tools
owner_team: engineering
title: The evidence check after the audit: the audit's five lines go, and a file that may differ is still a file
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups, from the reviews of TLS-218, TLS-219 and TLS-230, the writers and reviewers of DOC-018, and the audit's own way of working
evidence: `tests/evidence_check.py`, `ALLOWED` (read Dec 31): five files of `agents/results/audit-dec30/` (ledger.md, plan.md, registry.md, risks.md, baseline/tests.md) may differ "while the audit of Dec 30 is still writing" them, and the comment above them says "These lines go when that audit ends"; the audit ends with its last landing. The review of TLS-219 (Dec 31; its Log): the kind "differs" lets a file be deleted or replaced by a link without a line, where "grows" does not (the builder: "a deleted brief would not be flagged"; the reviewer tried a deleted and a linked `agents/sim/calibration/MACHINE.md` in a made-up repository)
depends_on: -
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md
assignee: -
reviewer: -
tests: python3 tests/tools_check.py Evidence; python3 tests/tools_check.py; python3 tests/evidence_check.py
tokens: 0
---

## What
The evidence check holds stored files to their bytes. Three things in its list of exceptions are now out of
date or wider than meant. The audit's five records were allowed to change while the audit wrote them; after
its last landing they are stored results like any other. A file whose kind is "differs" may also vanish
or become a link, which no exception was written to allow. And one file of the calibration folder,
`agents/sim/calibration/MACHINE.md`, got one corrected sentence on the owner's yes (O65); its exception has no
end, so any later edit of it passes too.

## Expected outcome
After the audit's last landing its five records are held to their bytes like every stored result. A file
that may differ must still be there as a plain file: a deleted one, or a link in its place, is named. The
corrected calibration file is held to its corrected bytes.

## Proposed change
`tests/evidence_check.py`: the five lines of the audit leave `ALLOWED` (first make sure that `dev` holds the
audit's last versions, so that the check has something to hold them to); the kind "differs" keeps meaning
"other bytes" and no longer covers a missing file or a link; the corrected bytes of
`agents/sim/calibration/MACHINE.md` are held (for example by an entry in `PINNED` beside its line in `ALLOWED`).
The tests of the class Evidence in `tests/tools_check.py` that hold the list (written by TLS-219) follow, each as
strict as before or stricter, and gain a deleted and a linked file. One sentence of the tests guide if its row
names the list.

## Accepted when
- On a made-up repository as the class Evidence builds one: a changed audit record is named; a deleted and a
  linked file of kind "differs" are named; `agents/sim/calibration/MACHINE.md` with its corrected bytes is no
  fault, and with any other bytes it is named.
- The new tests fail on the script before; no older test is removed or weakened.
- On the repository after the audit's last landing: `0 changed or missing`.
- A second party's word is recorded for the guard over check scripts at the push.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bd.md.
- 2026-12-31, orchestrator: From QA N (Dec 31, at f59783a3), on TLS-219's entry: 'The brief is now not held at all: any later edit passes, not only deletion, a link or another mode. A PINNED entry would hold the corrected bytes.' (made-up repositories: the brief changed, deleted, linked, mode 755, renamed or made a folder gave exit 1 before and exit 0 now.) For this ticket's builder: whether the corrected file is held to its bytes again is inside what this ticket decides for a file that may differ.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: Dec 31: marked as needing the owner. It changes a check script (tests/evidence_check.py), and a follow-up that changes a check waits for the owner (CLAUDE.md, 'Who decides'). A reviewer found (second look of Dec 31) that TLS-272, filed on Dec 31 as needing the owner, asks for the first half of this ticket again while this one said no owner was needed: a slip of the orchestrator's, which filed TLS-272 without finding this ticket. TLS-272 is rejected as the same change; the owner's point 66 names this ticket.
- 2026-12-31, orchestrator: Passed on from the second reader of the guard check-scripts at the audit's last landing (Dec 31, range 531e5929..d0984785; QA), in its own words: 'The allowance is wider than the one correction needs and does not end with the audit: the file may later be rewritten, deleted or replaced by a link unnoticed. A PINNED entry with the corrected bytes would keep it watched. This does not block: the owner's words were to allow it for that one file.' (on agents/sim/calibration/MACHINE.md in ALLOWED of tests/evidence_check.py). The same point as QA N's above.
- 2026-12-31, orchestrator: section 'What' written.
- 2026-12-31, orchestrator: section 'Expected outcome' written.
- 2026-12-31, orchestrator: section 'Proposed change' written.
- 2026-12-31, orchestrator: section 'Accepted when' written.
- 2026-12-31, orchestrator: Its text now also holds the corrected calibration file to its corrected bytes, as QA N and the landing's second reader proposed (the two entries above); before, it left the file free to differ for good. The change is stricter, the ticket is still proposed, and the owner's point 66 says it.
