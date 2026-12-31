---
id: DOC-058
team: docs
owner_team: engineering
title: The next session's prompt and the handoff say what is done and begin with the game
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: Two documents of the audit's second close-out (Dec 31, 2026)
evidence: agents/results/audit-dec30/ledger.md
depends_on: -
paths: docs/NEXT_SESSION.md, docs/HANDOFF.md, docs/README.md, agents/orchestrator/workflows/README.md, agents/work/ideas-1/campaign-brief.md, agents/work/ideas-1/next-steps.md
assignee: the orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
`docs/NEXT_SESSION.md` still asks the next session for the audits and the research that were done on Dec 31, and it
puts ten questions to the owner that are answered since 12:43 UTC. `docs/HANDOFF.md` describes the morning.

## Expected outcome
The next session reads for half an hour and then works on the campaign, with the findings, the answers and the tools
of Dec 31 in hand.

## Proposed change
The prompt written anew on the owner's own draft: its order and its rules kept, what is done taken out, the owner's
later answers built in, the findings team by team, and the way from three directions to the owner's choice. The
handoff's start block, its tools and its lists brought to the audit's end. The workflow guide says which steps ran for
real, and that a round's question for players must make sense at any point of the game.

## Accepted when
- Two readers who did not write it find no wrong path, command, number or quote left, and no sentence that allows more
  than the owner's words do.
- `python3 tests/docs_check.py` names no missing path.

## Decided
2026-12-31: complete. a ticket of documents closes on the reviewer's word; the tester of the start and the counter of the League's fights say ready too


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-g.md.
- 2026-12-31, orchestrator: proposed to approved. a ticket of documents that changes no rule; the owner's word of Dec 31, 12:12 UTC asks for these files
- 2026-12-31, orchestrator: assignee set to 'the orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the prompt's draft is written; the handoff follows
- 2026-12-31, orchestrator: paths set to 'docs/NEXT_SESSION.md, docs/HANDOFF.md, docs/README.md, agents/orchestrator/workflows/README.md, agents/work/ideas-1/campaign-brief.md, agents/work/ideas-1/next-steps.md' (it was 'docs/NEXT_SESSION.md, docs/HANDOFF.md, docs/README.md, agents/orchestrator/workflows/README.md').
- 2026-12-31, orchestrator: implementing to testing. the points of its reader's second look are in; the last numbers and a third look come
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. its reader looks a third time when the last numbers are in
- 2026-12-31, code-reviewer: verdict fix for commit 997595909a29250629625688d1797e1abdaa68dc: Read the prompt against the draft, ledger, papers and scripts. Fix: building before the owner sets a building share; play-test side work widened; a backwards claim about re-asking agents; unrecorded opening questions; a misread text count; dropped simulator-study, measurement and campaign-brief items.
- 2026-12-31, qa-release: verdict not-ready for commit 997595909a29250629625688d1797e1abdaa68dc: DOC-058 at 99759590: not-ready. A master start lacks the round's papers and fails the evidence check; the script's QA step would fail direction papers; the writers never get the A/B/C definitions; the paper form cannot feed the level curve; sketches and lists trigger every check. The script accepts the Track 2 arguments.
- 2026-12-31, code-reviewer: verdict fix for commit 5d9bb6a48292c09b314589067b5a3745677a0010: Second look at 5d9bb6a4: 14 of my 15 must-fix and should-fix points are settled. Still to fix: a ledger section that does not exist for the usage figures, the BUG-021 paragraph against the page's own building rules, the handoff sentence on answered questions, and 'every move was looked at'.
- 2026-12-31, qa-release: verdict not-ready for commit 6a25adaae37c8d3573de2fd8cdc5028563894fd0: First hour acted on paper: scripts clean, track 2 arguments hold. Not ready: HANDOFF.md, which the prompt ranks above itself, is stale (old question numbers, tool-ticket order, landed work shown unlanded, no idea round). Should-fix: writer brief contradicts itself, question 3 is needless, BUG-021's checks and the owner's picture page undecided.
- 2026-12-31, orchestrator: The four points of the reader's second look were put in with f0c9755f. The findings of the tester who acted out the first hour (qa-release, at 6a25adaa) are in with 05e1cf55, but for the handoff page, which is written anew for the landing; question 3 stays and now says why it is asked. The tester looks once more when the handoff stands.
- 2026-12-31, code-reviewer: verdict fix for commit 05e1cf55329fb79dbd19913fd1bd6b7565277cac: Read again at 05e1cf55: The prompt's four second-look points are settled and the tester's fixes hold. The handoff copy still states things not shown or not true: questions put to the owner, direction text shown, trial branch disposable, new week already begun, a wider play-test rule.
- 2026-12-31, code-reviewer: verdict fix for commit 258a4ff45afe1d67801bc2bad9d1f4d458243450: Read again at 258a4ff4: All ten points are settled and the 16:28 message is in the record. One row of the never-sent list is false, 'word for word' says slightly too much, and one owner-was-told sentence reads unmarked.
- 2026-12-31, qa-release: verdict ready for commit 258a4ff45afe1d67801bc2bad9d1f4d458243450: At 258a4ff4 the must-fix is gone and the session begins with the game. Left: the handoff cites a ledger section 12 that does not exist yet and lists answered points as open; the answerers' role files still order another report form.
- 2026-12-31, orchestrator: The findings of both looks went in with 4abdca3a and into the handoff's text; section 12 of the ledger is written before the landing. After these looks the owner answered all seven opening questions (O130 to O136), so the prompt, the brief and the steps changed once more: both read them again before this ticket closes.
- 2026-12-31, code-reviewer: verdict fix for commit cd03affc0c558ca41f037fe89f5f7a91f175cd43: The cards are recorded faithfully. The League sentences read as whole-League wins though each is one boss fight, the brief still asks for the roster goal, and the gate passage fails if the two changes do not land.
- 2026-12-31, qa-release: verdict ready for commit cd03affc0c558ca41f037fe89f5f7a91f175cd43: The next session reaches the game within its first hour and waits for no reply. No must-fix. Four should-fix: frozen ticket paths for TXT-035, and three sentences or lines that are stale or not yet true.
- 2026-12-31, qa-release: verdict not-ready for commit cd03affc0c558ca41f037fe89f5f7a91f175cd43: Every per-fight number matches my own count. Four pages turn single-member win rates into 'the League falls at first try'; five in a row was never fought and multiplies out far lower. Queue records agree with their files and the owner's words.
- 2026-12-31, orchestrator: The last two lines are of two agents: the first acted out the next session's start, the second counted the League's 4,140 fights again. Both also named smaller points; all are taken up in the commit after this line, but for the ones that ask for nothing.
- 2026-12-31, code-reviewer: verdict accept for commit 671d7674d007725d2bcae3778bf2b963c88afa01: My accept holds for commit 671d7674: both notes are in and I found nothing new that is wrong. (Before, at 049b6c92: The points are settled, the rates read as single fights everywhere I looked, and no page contradicts another.)
- 2026-12-31, qa-release: verdict ready for commit 671d7674d007725d2bcae3778bf2b963c88afa01: The ready holds for 671d7674 for the files of DOC-058 and DOC-061: the four-file diff is true (each of the five fights had a different team and dice), docs_check finds nothing. The handoff's pushed-branch sentence is true only once that push and both Log lines are done.
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word; the tester of the start and the counter of the League's fights say ready too
