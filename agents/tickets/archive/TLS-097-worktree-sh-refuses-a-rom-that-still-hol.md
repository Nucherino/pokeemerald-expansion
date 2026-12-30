---
id: TLS-097
team: tools
owner_team: engineering
title: worktree.sh refuses a ROM that still holds a deleted source
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: 2026-12-29: Ensure worktree.sh also detects deleted source files and refuses to copy a stale ROM.
size: small
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: unknown
paths: `agents/teams/worktree.sh`, `tests/tools_check.py`, `docs/WORKFLOWS.md`, `agents/teams/README.md`
assignee: orchestrator
reviewer: code-reviewer
tests: tests/tools_check.py (Worktree); a real worktree made and removed
tokens: 275789
---

## What
A commit that only deletes or moves a source under `app/` leaves no file newer than the ROM, so `worktree.sh` copies a ROM that is not of the commit (the audit's T11, left open by TLS-089). The owner asked for this to be closed.

## Proposed change
`worktree.sh` reads from HEAD's own log which commit this folder held when the ROM was written, and refuses when `app/` has lost a file since. It also refuses when that log does not reach back to the ROM.

## Accepted when
- A deletion or a move under `app/`, committed after the build, is refused with one line that names the file and the cure. A deletion that is not committed is refused as before.
- A ROM older than HEAD's log is refused.
- A build of the present commit still gets its worktree.
- Tests in `tests/tools_check.py` fail without the change.

## Paths
`agents/teams/worktree.sh`, `tests/tools_check.py`, `docs/WORKFLOWS.md`, `agents/teams/README.md`

## Decided
2026-12-29: complete. accepted by the reviewer at its second look; every step of the log since the build is read, 14 tests pass, and a real worktree was made and removed. Left as it is and said in the script: a ROM whose time was set by hand.

## Log
- Dec 29, orchestrator (built it; the owner's rule for script work: no coder agent): `worktree.sh` reads from HEAD's own log which commit the folder held when the ROM was written and refuses when `app/` has lost a file since, or when the log does not reach back to the ROM. Six new tests in `tests/tools_check.py`; three of them fail on the old script (a deletion and a move committed after the build, a ROM older than the log). Tried on this repository: a worktree of the present build is made in 7 s. Known limit, said in the script: the log takes its times from the committer's date, so a commit made with a set date can hide. Waits for the reviewer of the batch.
- Dec 29, reviewer (an agent that did not build it): accept with fixes. Must fix: a file added and deleted again after the build is missed, because only the difference between the build's commit and HEAD was read (tried: the worktree was made). Notes: a ROM touched without a rebuild and a deletion committed in the ROM's own second are accepted; the script's header and the guide left out the refusal of a ROM older than the log. Tried and right: a branch built and left, amend, reset, pull, a linked worktree, a log switched off or emptied, a branch round trip. Not tried: rebase.
- Dec 29, orchestrator: fixed: every step of HEAD's log since the build is read, so a file that came and went counts (a new test, and one for later commits that take nothing away); the header and the guide name all four refusals and say that the check goes by file times and git's log. 14 tests pass. Left as it is, said in the script: a ROM whose time was set by hand.
- Dec 29, reviewer (second look): accept. The file that came and went is found; the header and the guide are right. New note: after a visit to a branch that adds a file under `app/` and back, the script asks for a rebuild although the ROM never held the file; that costs one rebuild and errs on the safe side. Left as it is.
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Ensure worktree.sh also detects deleted source files and refuses to copy a stale ROM."
- 2026-12-29, the orchestrator: priority set to 'high' (it was 'unknown').
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, the orchestrator: tests set to 'tests/tools_check.py (Worktree); a real worktree made and removed' (it was 'unknown').
- 2026-12-29, the orchestrator: review to complete. accepted by the reviewer at its second look; every step of the log since the build is read, 14 tests pass, and a real worktree was made and removed. Left as it is and said in the script: a ROM whose time was set by hand.
- 2026-12-30, orchestrator: A correction, found by QA on Dec 30: this ticket was moved to complete on Dec 29 although its commit was only on the session's branch, not in dev (complete means merged into dev). Its code is unchanged since the reviewer's second look; it reaches dev with tickets TLS-098 to TLS-106 and DOC-006.
