---
id: DOC-010
team: docs
owner_team: documentation
title: Why the work is arranged this way: ten rules and the reason for each
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; the rules are stated in CLAUDE.md, agents/teams/README.md and agents/tickets/README.md without their reasons
depends_on: -
paths: docs/learn/explanation/
assignee: doc-keeper-2
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The rules of this project are written down as rules. Why each exists, what goes wrong without it and how far it
is really enforced is in no document a newcomer could read.

## Expected outcome
A student understands ten rules well enough to say what each protects against, which script enforces it, and
where it is held only by a brief or by a person.

## Proposed change
Three new pages for the student:
- `docs/learn/explanation/1-who-may-start-and-decide.md`: why there is one orchestrator; why agents cannot start
  agents; why the owner's yes is a different thing from a change being ready to build.
- `docs/learn/explanation/2-how-a-change-earns-trust.md`: why a ticket moves only along allowed steps; why a
  builder cannot review their own change; why QA is a third party; why a check cannot approve a change to its own
  script.
- `docs/learn/explanation/3-machines-that-fail.md`: why a lock needs a time limit; why a running emulator stops a
  build; why a hook on your own machine is not the same as protection on the server.

For each of the ten: the rule as the repository states it, with the file that states or enforces it; what goes
wrong without it, with a failure the repository has on record where there is one (a ticket or a finding of an
audit); how it is enforced today, and where it is only a rule in a brief; its limits. A comparison from everyday
life is allowed, at most one a rule, after the technical account, marked as a comparison, with one sentence on
where it stops fitting. Every technical word is explained at first use.

## Accepted when
- Each of the ten rules has a heading of its own and can be found from `docs/learn/README.md`.
- Every statement about what a script enforces names the script and was checked by reading it or by a command
  that only reads.
- No control is claimed that is not there: where a rule is held only by a brief or a person, the page says so.
- What GitHub itself does is taken from `docs/WORKFLOWS.md`, "The checks on GitHub"; what cannot be read from the
  repository is marked `[UNVERIFIED]`.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. written, reviewed by an agent that wrote none of it, fixed after QA's first look, and found ready by QA on the merged state (ead676b1)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, orchestrator: Decision: 'can be found from docs/learn/README.md' is met by DOC-018, which writes that page after every page of the set is merged. This ticket's three pages carry the ten headings.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-2' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: doc-keeper-2 (dfc5f088): three pages in docs/learn/explanation/ with the ten rules. doc-keeper-8 (0e3ffb89): the review's four findings fixed.
- 2026-12-30, code-reviewer: Review: FIX asked at dfc5f088 (2 must-fix, 2 should-fix: players and the interviewer have no shell; an example about TLS-143 said more than its Log), then ACCEPT at 0e3ffb89: 75 statements read against their source, 22 links opened; two notes ('job' not explained on page 1, 'team' on page 2).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as ac594dd1; in the main checkout the documents' check reads 52 documents with 0 missing paths and 0 stale commands. Not yet done, and DOC-018's: the reviewer's notes, and every shown output run again on the merged state (scripts changed after these pages' base: TLS-113, TLS-121, TLS-125).
- 2026-12-30, qa-release: QA of the merged commit ac594dd1, read at 8f6f667d in a checkout of its own: no must-fix. The ten rules each have a heading with the rule, the harm and the enforcement; about 85 statements on what enforces a rule were read against the scripts on this commit, none false or overstated; no control is claimed that is not there; 3 of 4 shown commands run and match (ticket.py check not run by QA). Should-fix: words used without an explanation (path as a listed risk, probe, audit, Log, job, second party, default branch, detaches). Notes: a 'written rule' with no file named; the sentence on what is not a yes names no source; page 2 does not say that the guards are not on dev yet; page 3 states what GitHub lets through without its mark.
- 2026-12-30, orchestrator: review to implementing. QA's findings on the merged pages go to another writer for one fix round, then to the reviewer and back to QA
- 2026-12-30, orchestrator: doc-keeper-16 (a46df092): QA's should-fix points and notes put right on the three pages: words explained at first use, the rule files and the owner's list of what is not an approval named, the guards said to be not yet on dev (Dec 30), the GitHub sentence names its stored ruleset file; docs check 0 and 0.
- 2026-12-30, code-reviewer: review of a46df092: ACCEPT. The four findings are fixed and each new statement was read against the file it names (the ledger's seven items, dev's table without guards, the stored ruleset); no enforcement statement became wider. Two notes on page 1: 'the audit's register' unexplained; the cited row lists merging among the orchestrator's duties but does not say 'only'.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as f334e39d. At the merge the orchestrator applied both notes: the sentence names risks.md with its link, and says that the row does not say 'only', so that nobody else merges is practice. For DOC-007's last diff of CLAUDE.md (the owner sees it first): no guide says who may push dev; a sentence could.
- 2026-12-30, qa-release: QA of the merged pages, read at ead676b1 in a checkout of its own (second look): READY. The earlier points are fixed and the new sentences hold against the files they name: the rule files, the ledger's seven items quoted exactly and given as the owner's brief, no guards on origin/dev, the GitHub sentence matches the stored ruleset.
- 2026-12-30, orchestrator: review to complete. written, reviewed by an agent that wrote none of it, fixed after QA's first look, and found ready by QA on the merged state (ead676b1)
