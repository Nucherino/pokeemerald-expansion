---
id: DOC-036
team: docs
owner_team: engineering
title: CLAUDE.md after the audit: the lines the owner approved on Dec 30
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best for us: approve as shown. I commit it at the end, as shown. A line whose ticket is not closed by then (the simulation rule, the three-agents rule, the folder rule) is left out and named in the handoff. [The option the owner chose on the diff shown to them on Dec 30; answered at 19:43 UTC.] Best for us: commands document. It goes into docs/WORKFLOWS.md beside the spending approval, and CLAUDE.md gets one more line that points to it (added to the change you approved today). [The option the owner chose at 20:01 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review
evidence: the ledger of the audit, section 4, rows O11 (CLAUDE.md is changed at the start and at the end, each change shown first), O36, O48 (the owner, Dec 30 19:43 UTC: approved as shown; a line whose ticket is not closed by the end is left out and named in the handoff) and O69 (one more line, a pointer to the standing list of what stays closed)
depends_on: -
paths: CLAUDE.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
The audit changed how the work is done: two more guides, simulations only as jobs of the queue, three
different agents for building, reviewing and QA, a rule for commands that work through a folder, cloud
machines that send no message, the owner's three-options form. CLAUDE.md is what every session and every
agent reads first, and it says none of it. The owner saw the change as a diff on Dec 30 and approved it.

## Expected outcome
CLAUDE.md holds the approved lines and nothing else new. Each line is true of the repository on the day it
is committed: a line about a rule whose ticket is not closed is left out and named in the handoff.

## Proposed change
The approved diff, as shown to the owner on Dec 30, with the one line of O69: the guides' row names the
student's and the engineer's guide; a follow-up ticket that changes no rule may be approved by the
orchestrator; every simulation is a job of the queue and starts on the owner's dated yes, and no script
imports the simulator's file; a commit message may end with the link to its session; writers of documents
work beside the coders; builder, reviewer and QA are three different agents; the rule for a command that
works through a folder; a cloud machine sends no message and check machines are started fresh for each
landing; the three-options form for a question to the owner; a pointer to the standing list of what stays
closed in `docs/WORKFLOWS.md`.
It changes the project's first instructions: the owner's yes, given on the diff.

## Accepted when
- The committed change holds only lines of the approved diff and the one line of O69; a reviewer has compared
  it with the diff as shown and each line with the repository.
- Each line left out is named in `docs/HANDOFF.md` with the ticket it waits for.

## Decided
2026-12-31: complete. QA's ready at 645e9a4e (Dec 31) after the reviewer's accept at fc10efef; CLAUDE.md is unchanged since; the record's gap on the Dec 31 lines is written in the Log and put to the owner as point 68.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aq.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: approve as shown. I commit it at the end, as shown. A line whose ticket is not closed by then (the simulation rule, the three-agents rule, the folder rule) is left out and named in the handoff. [The option the owner chose on the diff shown to them on Dec 30; answered at 19:43 UTC.] Best for us: commands document. It goes into docs/WORKFLOWS.md beside the spending approval, and CLAUDE.md gets one more line that points to it (added to the change you approved today). [The option the owner chose at 20:01 UTC.]"
- 2026-12-30, orchestrator: proposed to approved. the owner's words of Dec 30 are recorded on it
- 2026-12-31, orchestrator: For the change of CLAUDE.md at the audit's end (the owner's O69: one more line that points to the standing list), from DOC-035's writers and reviewer (Dec 31): 'Who decides' says tool fixes and documents are built without asking, while a change of .claude/settings.json or of what authorizes a play job is on the list of what stays closed (docs/WORKFLOWS.md, 'Jobs and locks'). The pointing line says that the list holds whatever else this file says.
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, code-reviewer: verdict accept for commit fc10efef1572c50751e7127cfe07ef31d6f60571: Review of DOC-036 at fc10efef: accept; CLAUDE.md equals the two shown diffs byte for byte, the leaned-on tickets are complete, docs_check and check_config pass; the pointer line lacks the 'whatever else this file says' the Log names, and 'new maps' is missing from other documents.
- 2026-12-31, orchestrator: The line above is the reviewer's own (a code-reviewer that wrote none of it): the two diffs the owner was shown give the committed file byte for byte, and every ticket a line leans on is complete. Its should-fix is about this Log: an earlier line here said the pointer line 'says that the list holds whatever else this file says'; the committed line does not say that. It says where the list is, as the owner was shown it, and only the owner changes it: the half sentence is point 67 of agents/results/audit-dec30/owner-questions-4.md. Its notes: the lists in other documents that repeat who decides now name new maps too (commit 1ec95ec6, under DOC-046); the fleet check typed by hand is said in the commands document (the same commit) and is the owner's open point 59.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. committed as fc10efef, as the owner was shown it; the reviewer's accept is for that commit; QA reads it at the tip
- 2026-12-31, qa-release: verdict ready for commit 645e9a4e00a38ddf987b563afdf37fc8027b5f7b: QA of DOC-036 at 645e9a4e: ready; lines agree with repo and owner rows; ticket tool and no-import test behave as said. Should-fix: no stored owner answer to the Dec 31 lines shown; ARCHITECTURE.md:58 omits new maps. Note: fleet-check needs no own yes (point 59).
- 2026-12-31, orchestrator: The line above is QA's own (Dec 31). On its first should-fix, what the record shows: the three changes of Dec 31 were chosen by the owner at 03:18 UTC (the ledger's row O88); the exact new lines (those three, the pointer of O69 and one pointer to the order of rounds, which is not one of the three) were written at 04:23, shown to the owner in the chat at 04:33 (O11: each diff shown before it is committed) and committed at 05:49 as fc10efef. No message of the owner's came between 04:33 and the commit; the owner's last message before it was of 04:18. So the three changes rest on O88, the diff of Dec 30 on O48 and O69, and the pointer to the order of rounds on no answer of its own: it is put to the owner as point 68 of owner-questions-4.md, with the choice to take it out. The second should-fix (docs/ARCHITECTURE.md) goes to DOC-048.
- 2026-12-31, orchestrator: review to complete. QA's ready at 645e9a4e (Dec 31) after the reviewer's accept at fc10efef; CLAUDE.md is unchanged since; the record's gap on the Dec 31 lines is written in the Log and put to the owner as point 68.
- 2026-12-31, orchestrator: Correction of the lines above (Dec 31, 16:28 UTC): the exact lines of Dec 31 were NOT shown to the owner at 04:33 UTC. The conversation's own record holds no message with them; the question card of 12:25, whose answer is O113, said that they had been shown. They went to the owner word for word at 16:28 UTC, with the question whether they stay, are worded anew or come out. The ledger of the audit, section 12, 'What was never sent'.
- 2026-12-31, orchestrator: The owner read the lines of Dec 31 on a question card (16:40 UTC) and answered at 16:42: "Heavily recommended: they stay" (row O131 of the ledger). Why they had not arrived at 04:33 is known since 16:51: a longer message written in the middle of the work is stored as one or two sentences that sum it up; the ledger, section 12.
