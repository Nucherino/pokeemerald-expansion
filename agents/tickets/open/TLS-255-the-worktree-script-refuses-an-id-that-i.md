---
id: TLS-255
team: tools
owner_team: engineering
title: The worktree script refuses an id that is no ticket being built
status: approved
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups, from the reviews of TLS-218, TLS-219 and TLS-230, the writers and reviewers of DOC-018, and the audit's own way of working
evidence: a writer of DOC-018 (Dec 31; its Log), who read `agents/teams/worktree.sh` whole: `ID=$1` is never checked against a ticket, so a mistyped id makes a folder and a branch; the script's opening text gives a removal only "When the branch is merged". In the audit the orchestrator made the worktrees for documents branches and for QA's checkouts by hand with git, because the script takes a ticket's id alone
depends_on: -
paths: agents/teams/worktree.sh, tests/tools_check.py, agents/teams/README.md, docs/ops/how-to/04-assign-a-builder.md
assignee: -
reviewer: -
tests: python3 tests/tools_check.py; bash -n agents/teams/worktree.sh
tokens: 0
---

## What
A builder's worktree is made by a small script from a ticket's id. The script takes any word: a typing
mistake leaves a folder and a branch that belong to no ticket. It also knows only one kind of worktree,
where the audit needed three (a builder's, a documents branch, a checkout for QA).

## Expected outcome
The script makes a worktree only for a ticket that the ticket tool knows and that is being built, says what
it did not do otherwise, and can make the other two kinds by a named option.

## Proposed change
`agents/teams/worktree.sh`: read the ticket's state with the ticket tool (reading only); refuse an unknown
id or a ticket that is not `implementing`; options for a documents branch and for a detached checkout at a
commit. A test in the tools' check with a made-up repository. The teams' guide and guide 04 follow.

## Accepted when
- In a made-up repository: an unknown id and a ticket in `proposed` are refused with a line and leave no
  folder and no branch; a ticket in `implementing` gets its worktree as today.
- The new test fails on the script before.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bd.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
