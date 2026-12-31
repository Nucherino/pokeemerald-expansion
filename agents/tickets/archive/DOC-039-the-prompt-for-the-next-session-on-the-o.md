---
id: DOC-039
team: docs
owner_team: documentation
title: The prompt for the next session, on the owner's own draft
status: complete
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
assignee: orchestrator
reviewer: code-reviewer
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
2026-12-31: complete. QA's ready at 9f328bba (Dec 31) after the reviewer's accept at b6df0b9d; no must-fix; the should-fix points go to DOC-049 and to the records of DOC-008.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-be.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "I want your master prompt to be based off of this master prompt I have created. [...] I've attached the fable prompt for you to look at, improve, and integrate into the fable prompt you intend to give me when the orchestration tools are finished. [The owner's message of Dec 31, 03:06 UTC, in part.]"
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: depends_on set to '-' (it was 'TLS-257').
- 2026-12-31, orchestrator: depends_on TLS-257 is taken off. What it stood for is met another way: TLS-257 is merged on the audit branch (6b0b41b9) and in review, and this ticket's files are written on top of that commit, so the order is kept by the commits. The tool lets a ticket be built only when its dependency is complete, which needs QA's word; one QA pass reads the three tickets together at one commit, and none of them closes before that word.
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the owner asked on Dec 31 (03:06 UTC, row O87) for the next session's prompt built on their own draft; written by the orchestrator
- 2026-12-31, orchestrator: Written by the orchestrator: docs/NEXT_SESSION.md (712 lines) and its row in docs/README.md. It keeps the owner's draft in its order and its rules (the draft itself is not in the repository) and puts the repository's real paths, commands and seats in the place of the draft's; its last section lists where it differs from the draft and why (twelve points). Added after the owner's answers of Dec 31, 04:18 UTC (rows O92 to O95): where this phase stands in the cycle, the two tool tickets the owner approved for the next session (TLS-263, TLS-264), the team digest in the audits, opening question 7 (may simulator jobs on the own machine also run for the audits of an idea round, or only what is stored?), the standing yes for simulations with the planner's four options, the rules for play tests inside the cycle, and what follows this phase. `python3 tests/docs_check.py`: 91 documents checked, 0 missing paths, 0 stale commands. A search of the file for an exact model name, a session id, a machine path or a person's name finds none. A code-reviewer reads it against the owner's draft, the ledger's rows and the repository before it goes to review.
- 2026-12-31, code-reviewer: verdict fix for commit 892c8d5a9c328a0ad493d0171f1ae70987892586: Review of DOC-039 at 892c8d5a: fix; question 2 reopens O84, "the owner set the order" is untrue, the High effort and a spending limit of the draft are lost, and six smaller points.
- 2026-12-31, orchestrator: The line above is the reviewer's own (a code-reviewer that wrote none of it read the prompt against the owner's draft, the ledger and the repository: four must-fix, six should-fix, four notes and five places a fresh session would stumble). All are taken in by the orchestrator: opening question 2 no longer asks what the owner decided on Dec 30 (the three held tickets come first, before a player round is asked for; TLS-136 with the next change of the simulator) and asks only whether research may run beside them; the order of rounds is named as the orchestrator's, at the owner's request, and "no second play test before the teams have read the first" as the orchestrator's order of work; the launch line keeps the draft's high effort (the seat's line in agents/config/models.yaml leaves the effort to the session); the draft's limit on spending is back in the owner's words; the print of the bosses' real teams is the orchestrator's to run, after a build, never an agent's (it plays the game in an emulator); the sentence on TLS-181 cites that ticket's Log, which now says it; no simulator job is queued in this phase before opening question 7 is answered; the planning numbers name their source or are called a guess; the team digest's nine teams are listed; `dev` is said to hold everything only once the last landing is there; TLS-156 is the saving only; the audit's validation runs are named by their file; ROUND is explained at its first use and for a play round; a fresh checkout's missing build has its own sentence; the interviewer runs only in a round that asks for one. Two of its notes are answered by the audit's last steps, not by this file: the lines of CLAUDE.md the prompt leans on (teams side by side in a proposal round; makers credited) land with it (DOC-036), and docs/HANDOFF.md is rewritten at the end. `python3 tests/docs_check.py`: 91 documents checked, 0 missing paths, 0 stale commands.
- 2026-12-31, code-reviewer: verdict fix for commit e70815ea07fcc37a83e92e410616209284c98f1e: Second look at DOC-039 at e70815ea: fix; the earlier points are put right; one budget sentence is not the owner's wording, and the cited ledger counts are not yet in section 8.
- 2026-12-31, orchestrator: The line above is the reviewer's own (the same code-reviewer, its second look). Both points and its note are taken in by the orchestrator: the budget's limit is the draft's own ("do not spend without improving decision quality"), and the list of differences says that the draft's remark about the following week ended with that window; the ledger's section 8 now holds the counts the prompt cites (ten agents and runs of Dec 31, each by the tool's own figure), and the prompt's range for a reviewer is the ledger's (43,000 to 162,000 at its first look); the sentence on a fresh checkout names the emulator's setup command as well (`docs/WORKFLOWS.md`, "Set up a machine").
- 2026-12-31, code-reviewer: verdict accept for commit 2aab8dd53bc46d29da841160b618d882e8ef10c4: Third look at DOC-039 at 2aab8dd5: accept; the budget limit is the draft's own, the cited counts are in the ledger's section 8, the build sentence names the emulator's setup, and docs_check passes.
- 2026-12-31, orchestrator: The line above is the reviewer's own (the same code-reviewer, its third look). `python3 tests/docs_check.py` at 2aab8dd5, the orchestrator's run: 91 documents checked, 0 missing paths, 0 stale commands; `python3 tests/evidence_check.py`: 0 changed or missing (the ledger gained a table; nothing stored on `dev` changed). A slip of the orchestrator's, for the audit's list: the commit of the second corrections was first made with the ticket's lines alone, because the script that writes the corrections had stopped at its first replacement and the commands after it ran on; it was seen at once in the commit's list of files, the corrections were made, and the unpushed commit was made again with them (2aab8dd5 is that commit).
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. written by the orchestrator, read three times by a code-reviewer that wrote none of it; accepted at 2aab8dd5
- 2026-12-31, orchestrator: testing to review. accepted by its reviewer at this commit; QA reads it with the batch
- 2026-12-31, qa-release: verdict not-ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of DOC-039 at 2aab8dd5: not-ready; phase7.md holds no request for a measured players' run, though the prompt says so; the draft's bar on bypassing the team mapping is gone; the 7.4M figure, the model-name reason and the unsafe-paths pointer are untrue; the difference list is incomplete.
- 2026-12-31, orchestrator: The line above is QA's own at 7f5a8d94: not ready, two must-fix and seven should-fix points. All nine are corrected by the orchestrator in commit 1f760ae2d294a5fbc6b095806e9bd6f3f305c1c4: the pointer names agents/results/audit-dec30/player-round-request.md (written on Dec 31, after the prompt); the bar on bypassing the ticket tool's team mapping is back in Phase 1; one percent of the week is the ledger's range (7.3 to 11.3 million); the reason for naming no model; what the page of unsafe paths holds; a proposal round's order with the look; coders beside readers is the owner's to answer (question 2); a lead for documents is opening question 8 and the owner's point 62; the list of differences names the seven additions. Three of QA's notes too: the one-band rule beside the matrix, where the standing yes's words are kept, and that the quoted words are the option the owner picked. A reviewer that wrote none of it, and QA, read the corrected prompt with the audit's last documents, after the handoff's rewrite that the prompt leans on.
- 2026-12-31, code-reviewer: verdict fix for commit 1f760ae2d294a5fbc6b095806e9bd6f3f305c1c4: Review of DOC-039's corrections at 1f760ae2: fix; difference 10 puts Balance's Stage B after implementation (the body says after the owner's selection), and the unsafe-paths page is not today's status, as line 101 says it is; QA's other points are corrected.
- 2026-12-31, qa-release: verdict not-ready for commit 2cbe2bd72013f8805ca8eb4a6db4e0e85cb19336: QA of DOC-039 at 2cbe2bd7: not-ready; the nine earlier points hold, but the draft's order to read docs/WORKFLOWS.md whole became 'at least' some sections, and the list of differences does not name it.
- 2026-12-31, orchestrator: The two lines above are the agents' own: a code-reviewer's look at the corrections of 1f760ae2 and a second QA agent at 2cbe2bd7, neither of which wrote or read the page before. Put right in 2faf729125fa6b614046e2345f4fe31247030dd1 by the orchestrator: the commands document is read whole again (QA's must-fix); Balance's second stage follows the selected campaign, only Bugs' the build, and what the page of unsafe paths is (the reviewer's two must-fix); the session starts from dev; prior evidence where present and the sheets no clone can make; TLS-181 and DOC-038 in the handoff's order, with the default for every waiting tool ticket; a usage reading at each mark; a first team's audit before the rest; no sentence on which model serves a family. Outside the page: the open points page says eight questions, and the play test's request says what the spending approval covers once the landing is on dev. A second look and a third QA follow.
- 2026-12-31, code-reviewer: verdict fix for commit 2faf729125fa6b614046e2345f4fe31247030dd1: Second look at DOC-039's corrections at 2faf7291: fix; the pass's points are put right, but line 106 says risks.md gives each unsafe path at the audit's end. It stands at Dec 30 and reads TLS-127, 131, 132, 135 and 137 as unbuilt or proposed; all are closed.
- 2026-12-31, qa-release: verdict not-ready for commit 645e9a4e00a38ddf987b563afdf37fc8027b5f7b: QA of DOC-039 at 645e9a4e: not-ready; line 106 says risks.md shows where each unsafe path stands at the audit's end, but it is of Dec 30 and still calls TLS-131, 132, 135 and 137 only proposed; no rule of the draft found missing; the other earlier points hold; two should-fix.
- 2026-12-31, orchestrator: The two lines above are the reviewer's and QA's own words (Dec 31). Their must-fix is put right in b6df0b9d, written by the orchestrator: the sentence now says what the two pages hold and where a ticket's state is read today, and the register itself was brought up to date from the tickets on Dec 31 at 06:24 UTC. In the same commit, QA's two should-fix points (QA's own research is given by the orchestrator until TLS-273 is built; the waiting tool tickets are named in the handoff's order) and four notes (the text brief; a stored round is read with --check only; the agent's own worktree; the list of differences names the additions of Phase 2). The reviewer's point on TLS-250 and TLS-272 is settled in those tickets. A third look and QA follow.
- 2026-12-31, code-reviewer: verdict accept for commit b6df0b9d79f7527f048801a32f6a66098425a58c: Third look at DOC-039's corrections at b6df0b9d: accept; the unsafe-paths, QA research, ticket order and stored-round points are put right, no rule looser; closed tickets are in CLOSED.md, not on the board as line 108 implies.
- 2026-12-31, qa-release: verdict ready for commit 9f328bba83e0864e1b567d7aec7253136a38f0f8: QA of DOC-039 at 9f328bba: ready; second-pass points corrected, no rule dropped or weaker, register matches the ticket files (0 of 80 differ), checks pass. Should-fix: closed tickets are in CLOSED.md, not on BOARD; risks.md lists TLS-230 under still open; HANDOFF still lists TLS-250 as approvable.
- 2026-12-31, orchestrator: The two lines above are the reviewer's and QA's own words (Dec 31). No must-fix. Their should-fix points: the sentence that sends a reader to the board for a ticket's state leaves out CLOSED.md (goes to DOC-049, so that this ticket's file stays as it was read); one item of the register's path 10 stood under 'still open' although its ticket is complete, point 68 was not exact about which lines lean on which answer, and the handoff still listed TLS-250 as one the orchestrator may approve (all three are records of DOC-008 and are put right there before the landing).
- 2026-12-31, orchestrator: review to complete. QA's ready at 9f328bba (Dec 31) after the reviewer's accept at b6df0b9d; no must-fix; the should-fix points go to DOC-049 and to the records of DOC-008.
