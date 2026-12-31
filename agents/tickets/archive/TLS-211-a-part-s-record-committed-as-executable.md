---
id: TLS-211
team: tools
owner_team: engineering
title: A part's record committed as executable is skipped by collect without a line
status: complete
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from QA of TLS-177 (two notes older than that ticket)
evidence: QA of TLS-177 at `a02565ae` (its report of Dec 30; the note is in that ticket's Log): a made-up branch with `long.part-1-of-3.json` of file mode 100755 beside parts 2 and 3: `gate_parts.py collect`, old script and new, ends with 1 and "the gate would NOT count what is here", and no line names the skipped file
depends_on: -
paths: agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py
assignee: coder
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_gate_parts
tokens: 0
---

## What
`gate_parts.py collect` copies the records of a check's parts from the check machines' branches. A record
committed with the executable bit is skipped, and no line says so. The tool's own `publish` never writes
such a file, so only a branch made by hand can hold one. Collect still ends with 1 and says the gate would
not count what is here; the reader is not told which file was left out.

## Expected outcome
Every file collect leaves out is named in a line with the reason, this one too.

## Proposed change
Where collect lists a branch's records, a record with another file mode than the one `publish` writes is
named in the lines collect already prints for what it did not copy. What collect copies and its exit codes
do not change.

## Accepted when
- A new test in `test_gate_parts.py`, failing without the change: a made-up branch with one part's record
  of mode 100755: collect ends with 1 as before, and one of its lines names the file and says why it was
  not copied.
- Every other test of the file passes unchanged.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-an.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). For this ticket the readers did not agree (a repair of a script that the push gate uses); the stricter reading is taken. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. a coder starts in a worktree of its own
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit cccb93b162dd7774a6c7f780faa42dc48820ff2e: Meets both points: an executable record is now named with its reason. For all-100644 branches output and exit codes matched the old script in five calls. The new test fails without the change; 16 tests pass with it. Only the two allowed files changed. Notes only.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Left as it is: when a part's record has another mode, the same part's job record is still left out without a line (older than this change). The sentence in docs/WORKFLOWS.md was put in at the merge.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit cccb93b162dd7774a6c7f780faa42dc48820ff2e: Ready at cccb93b1: both points hold; the new test fails on the parent script; 16 and 889 tests pass; all-100644 branches give identical output, files and exit codes. gate_parts.py is under no guard; only test-folders needs a word.
- 2026-12-31, orchestrator: The line above: QA's own words. Two notes stay open, neither a fault of this change: a part record of another mode leaves its job's own record out without a line of its own (older behaviour); a job record of another mode is named whatever job it belongs to.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
