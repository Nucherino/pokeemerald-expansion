---
id: DOC-025
team: docs
owner_team: art
title: Who builds an animation proposal before the owner picks, and where
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best practice: trial builds. Each proposal gets a trial build in a worktree of its own, by an agent the orchestrator starts; never merged; the picked one becomes a ticket with your yes. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: a follow-up from QA of DOC-020 (the animation brief)
evidence: QA of DOC-020 (its Log, Dec 30, commit ff024f0a): agents/teams/animation.md, "Before the pick", step 2 says "The change, then the build" and names nobody who makes the change and no place where it is made; the same brief speaks to the lead as "you" and says every change needs the owner's yes; agents/teams/README.md, "Who does what", says a lead never changes the game; CLAUDE.md says a ticket marked needs_owner is not built before the yes. The brief's last paragraph says of a proposal that is not picked "its files go back to the commit they came from": every move's animation is in the one file app/data/battle_anim_scripts.s.
depends_on: DOC-020
paths: agents/teams/animation.md, agents/teams/README.md
assignee: doc-keeper-159
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
The owner picks an animation from two sheets, one before the change and one after it. The sheet after the change
needs a ROM that holds the change, so somebody builds the change before the owner has said yes. The brief does not
say who, or where:
- It speaks to the team's lead, and a lead never changes the game.
- `CLAUDE.md` says a ticket that needs the owner is not built before the yes. The brief does not say whether a
  trial build that is never merged counts as building the ticket.
- All moves share one script file. With two proposals in one checkout, putting the file back for the one that was
  not picked also throws away the one that was, and a sheet "after" shows the earlier proposals too.
- The switch for the narrowed tests is in a header that most of the game includes: turning it on and back
  recompiles widely and leaves the header newer than the ROM, and `agents/teams/worktree.sh` then refuses that
  build for a new worktree until `make` has run again. The brief does not warn of it.
- The brief points to `tests/README.md` for the narrowed tests; that guide does not show `TESTS=` with a test's
  name (`docs/WORKFLOWS.md`, "Build", shows it with a file's name only).

## Expected outcome
The owner has said how an animation proposal reaches them, and the brief names who builds it, where, and what
happens to a build that is not picked.

## Proposed change
Three options; the owner picks one.
- A, best practice: a trial build in a worktree of its own, one for each proposal, made by an agent the
  orchestrator starts (the animation artist's seat), never merged and never pushed. The owner sees the two sheets.
  The picked proposal becomes a ticket with the owner's yes and is built again by a coder from the artist's
  change; the worktrees of the others are removed. The brief and the teams' guide say that a trial build is not
  the ticket's build and reaches no lasting branch.
- B, best for us: as A, and the trial builds of one round run one after another on the orchestrator's machine
  (each needs the whole build and four cores), at most ten moves a round, as the brief's "Cost" says. The round
  itself still starts only on the owner's word.
- C: nothing is built before the yes. The owner picks from the sheet before the change and the proposal's words
  (which command, how many frames); the sheet after the change comes with the built ticket, and the owner can
  still say no then.

## Accepted when
- The owner's dated yes names the option.
- `agents/teams/animation.md` says who makes the change, in which worktree, and what is done with a proposal that
  is not picked; with A or B it warns that the tests' switch leaves the header newer than the ROM.
- The teams' guide agrees with it; `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.
- No file of the game changes.

## Decided
2026-12-31: complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-r.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best practice: trial builds. Each proposal gets a trial build in a worktree of its own, by an agent the orchestrator starts; never merged; the picked one becomes a ticket with your yes. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, the orchestrator: assignee set to 'doc-keeper-159' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the owner's yes of Dec 30 names option A; a documents ticket, written by one writer in a worktree of its own beside the two builders (no file of theirs is its)
- 2026-12-31, doc-keeper-159: doc-keeper-159: points 1-5 written in animation.md and the teams' guide (trial builds, option A); checks pass (docs_check, check_config, tools_check OK, 4 skipped). Open: the guide's three-builder limit and artist.md say nothing of trial builds.
- 2026-12-31, code-reviewer: verdict fix for commit 9acda4e3ac7e965ee4b94648fef0bb885bddc082: Review of DOC-025 at 9acda4e3: fix. Checks pass. Should-fix: "a sheet" is attributed to CLAUDE.md rule 2, which does not name it; nothing says whether an artist's trial build takes one of the three build places. Notes on wording, artist.md, WORKFLOWS TESTS= row.
- 2026-12-31, doc-keeper-160: Fix pass of DOC-025: both should-fix findings written (the brief's sheet is apart from CLAUDE.md rule 2; an artist's trial build takes one of the three builders' places); 5cdf466b, bdc215c1; docs, config, reference, ticket and tools checks pass.
- 2026-12-31, code-reviewer: verdict fix for commit bdc215c12f63e20cb4fd3732ac5bf9f7bae0c80f: Second look at DOC-025 at bdc215c1: fix. Both findings put right, checks pass; but the new "Those three are the ones that build" (teams' guide, step 5) is untrue, as QA builds too and is not counted.
- 2026-12-31, orchestrator: The four lines above are the agents' own (one run on Dec 31: the writer, the reviewer, the fixer, the second look; 334,213 tokens by the workflow's own count). The second look says `fix` at bdc215c1 for one sentence of the fix (the guide's step 5 claimed that only the three counted agents build; QA builds too and is not counted). MY DECISIONS: (1) it is put right by a second fix pass (doc-keeper-161), read by a reviewer that wrote and reviewed none of it; no merge before its accept. (2) An artist's trial build takes one of the three builders' places: my rule for the machine (a build needs its four cores), written without the owner's name on it. (3) On the first reviewer's note that the guide files every team's proposals as tickets before the owner is asked while the brief said the picked proposal becomes a ticket: the guide holds for the animation team too; the pick is the owner's dated yes on the picked proposal's ticket, and the tickets of the others are rejected with that reason. It changes nothing of the owner's rule (the picked proposal is a ticket with the owner's dated yes; a trial build is not the ticket's build). Written into the brief in the second pass. (4) The second pass also names the branch a removed trial worktree leaves behind, and rewords the warning about the tests' switch (nobody runs the worktree script from a trial's worktree; the warning is for the main checkout). (5) Outside this ticket's paths, filed as DOC-038: the artist's role file ends "Engineering builds", the commands document lacks the test-name form of `TESTS=`, and the tests' guide gives the tools' check "a few seconds". (6) Left as it is: the brief's steps stay in the imperative after "It is not yours to make"; the first animation round's lead will say if that misleads. (7) Six of the writers' commit messages carry trailer lines against their brief; no commit of theirs is pushed: the merge is one commit of mine.
- 2026-12-31, doc-keeper-161: Second fix pass of DOC-025: four points written in the two files (557db245 to 3fe84a8f); point 4 narrowed to "-d would refuse a branch that has any"; listed checks pass; six earlier commits still carry attribution trailers.
- 2026-12-31, code-reviewer: verdict accept for commit 3fe84a8f38ab444d28923ebdf1ddf9a4d28a40d2: Look at the second fix of DOC-025 at 3fe84a8f: accept. The four points stand and are true (point 4 as the nearest true sentence); option A only; checks pass. Notes: two small wordings; six early commits carry attribution lines.
- 2026-12-31, orchestrator: The two lines above are the agents' own (the second fix pass and the look at it: two agents, 154,248 tokens by the workflow's own count; the reviewer wrote and reviewed none of the ticket before). Accept at 3fe84a8f, with notes only. The writer narrowed one of my sentences to the nearest true one (`git branch -d` refuses only a branch that has commits of its own), and the reviewer showed it in a made-up repository. Left as they are, by my decision: two small wordings the reviewer names as readable; the six early commit messages with trailer lines (no commit of the writers is pushed: the ticket reaches the audit's branch as one commit of mine).
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged as 9205655e: the two files are the blobs accepted at 3fe84a8f
- 2026-12-31, orchestrator: Tests on the merged state (9205655e, the main checkout, Dec 31): `python3 tests/docs_check.py`: "83 documents checked, 0 missing paths, 0 stale commands"; `python3 tests/tools_check.py`: "Ran 183 tests in 63.003s, OK (skipped=3)", exit 0 (ended 01:10:33 UTC). Also: the reference pages 0 differ, the settings check five lines with 0 faults, the tickets 0 faults, the evidence check 0 changed or missing.
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit f59783a36cb4391777c0878019cecd6c127fae93: QA of DOC-025 at 9205655e: ready; animation.md and the teams' guide say who builds a trial, where, never merged, what follows the pick, and the header warning, as row O46; no game file changed; nothing claims a trial or round ran; settings check 0 faults.
- 2026-12-31, orchestrator: The line above is QA's own. QA N ran at f59783a3 in checkouts of its own: five QA agents for fourteen tickets and two reviewers' looks at nine of them, 1,435,122 tokens by the workflow's own count. No note on this ticket.
- 2026-12-31, orchestrator: review to complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev
