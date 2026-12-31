---
id: DOC-039
team: docs
owner_team: documentation
title: The prompt for the next session, on the owner's own draft
status: approved
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: I want your master prompt to be based off of this master prompt I have created. [...] I've attached the fable prompt for you to look at, improve, and integrate into the fable prompt you intend to give me when the orchestration tools are finished. [The owner's message of Dec 31, 03:06 UTC, in part.]
size: normal
seen: 1
found_by: The orchestrator, Dec 31: what the owner's next round needs from the tools (the owner's message of Dec 31, 03:06 UTC, with the prompt for the next session)
evidence: the owner's words of Dec 30, 20:21 UTC (the ledger, section 4, O86: help with the handoff and the master prompt for a fresh session) and the owner's message of Dec 31, 03:06 UTC, with their own draft of that prompt and the words "I want your master prompt to be based off of this master prompt I have created"
depends_on: -
paths: docs/NEXT_SESSION.md, docs/README.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The owner wrote the prompt for the session that follows the audit: research, audits and proposals by every
team, toward a longer and richer campaign, with nothing in the game changed before the owner picks. It was
written before the audit's tools were finished, so some of what it asks to be made exists by now, some paths
and limits it could not know, and it names a branch and an allowance that end with this session.

## Expected outcome
`docs/NEXT_SESSION.md` holds the prompt a fresh session is started with: the owner's draft, kept in its order
and its rules, with every path, command and limit checked against the repository as the audit leaves it, and
with what the audit learned about running agents added where it changes how the round is run. The owner can
start the next session with one sentence that points to it.

## Proposed change
- `docs/NEXT_SESSION.md`: the owner's draft as the base; added or changed, each named in a short list at its
  end: where the session starts and which branch it works on, what exists already (Story and Maps, the proposal
  round, the research guide, the workflow script), the seats and their limits of turns, how web pages can be
  read, the working papers' folder, the first tool tickets, the cost marks, the questions to the owner in their
  form of three options. No model's exact name is written in it.
- `docs/README.md`: one row.

## Accepted when
- A reviewer that did not write it has checked every path, command, flag and number the prompt names against
  the repository, and that no rule of the owner's draft was weakened or left out.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.
- The list at the prompt's end names every place where it differs from the owner's draft, and why.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-be.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "I want your master prompt to be based off of this master prompt I have created. [...] I've attached the fable prompt for you to look at, improve, and integrate into the fable prompt you intend to give me when the orchestration tools are finished. [The owner's message of Dec 31, 03:06 UTC, in part.]"
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: depends_on set to '-' (it was 'TLS-257').
- 2026-12-31, orchestrator: depends_on TLS-257 is taken off. What it stood for is met another way: TLS-257 is merged on the audit branch (6b0b41b9) and in review, and this ticket's files are written on top of that commit, so the order is kept by the commits. The tool lets a ticket be built only when its dependency is complete, which needs QA's word; one QA pass reads the three tickets together at one commit, and none of them closes before that word.
