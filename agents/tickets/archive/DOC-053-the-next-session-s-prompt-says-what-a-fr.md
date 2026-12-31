---
id: DOC-053
team: docs
owner_team: documentation
title: The next session's prompt says what a fresh copy needs, and its opening questions carry their options
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: what a rehearsal of the next session's first hour stumbled over
evidence: an analyst that knew only the repository went through the first hour of `docs/NEXT_SESSION.md` at `f44f3ff9` in a fresh shallow clone (Dec 31, 10:09 to 10:14 UTC) and reported 21 stumbles: its evidence check could not run (a cut-short history), `git config core.hooksPath` was empty, the round's script hands an agent only `question`, `rules`, `machine` and its own item's keys, no page says who writes a long paper or who audits, the opening questions have no options although the page asks for three each, and `agents/teams/README.md` says role files are read when a session starts, which the product's documentation (`code.claude.com/docs/en/sub-agents`, read the same day) and this session (types `analyst` and `artist` started by name in a process older than their files) contradict
depends_on: -
paths: docs/NEXT_SESSION.md, agents/orchestrator/workflows/README.md, agents/teams/README.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The next session starts with nothing but the repository. Its prompt is the owner's draft with the audit's
additions, and nobody had walked through it in a fresh copy. The walk showed that a session could begin, and where it
would lose time or start agents that do not know what the owner wants: the owner's direction for the game never
reaches the round's agents unless somebody hands it on, and the script does not say so.

## Expected outcome
A session that knows only the repository gets through its first hour without a guess: it knows when a start makes
sense, which commands bring the history and the two branches, what to read first, what it may do before the owner's
answers, and which text to give the round's agents. The owner gets the opening questions with three options each, one
decision a question.

## Proposed change
- `docs/NEXT_SESSION.md`: the hour before which a start is useless; the order of the reading (its list is not cut);
  the first commands of a cut-short copy, tried in one; what the environment's set-up has built; the round's
  `direction.md` and a ready text for its `rules`; a suggested auditor for each team; who writes the campaign
  directions, voice guides, map concepts and visual options; the sample of the animations; where the maps' table
  comes from; what may start before the owner's answers; ten opening questions with three options each; where a
  session's tokens are counted from; the list of what differs from the owner's draft.
- `agents/orchestrator/workflows/README.md`: that a step hands on only `question`, `rules`, `machine` and the item's
  keys, and what to put where.
- `agents/teams/README.md`: a new or changed role file is picked up in a running session (the product's
  documentation), with the one exception it names.

## Accepted when
- Each command the page gives was run in a fresh shallow clone, and what it printed is in the Log.
- A second walk by an agent that has not read this ticket finds no must-fix point.
- No rule changes: nothing of the owner's draft is taken away, and each added limit is one that a page of the
  repository already holds.
- The documents check, the configuration check and the reference pages show no fault.

## Decided
2026-12-31: complete. the reviewer accepted the page as it stands and QA said ready; its condition, that each command of the page was run or named with its reason, is met


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bs.md.
- 2026-12-31, orchestrator: proposed to approved. documents only: it brings a page in line with what the repository and the product already hold, gives the owner's questions their options, and changes no rule, no check and no tool
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. DOC-051, which held two of its files, is closed
- 2026-12-31, code-reviewer: verdict fix for commit c2aebf379cf12ccff7bc798565b84e0f5892ae02: Reviewer at c2aebf37: fix. One must-fix: opening question 2 no longer says that the owner already put the held tickets first (O84), and its option C goes against that and O94. Script facts, seats, simulation standing yes and limits held.
- 2026-12-31, qa-release: verdict ready for commit c2aebf379cf12ccff7bc798565b84e0f5892ae02: QA of c2aebf37: ready, no must-fix; five light checks clean. Accepted-when 1 and 2 have no result in the Log yet, so do not close. Should-fix: scripts are 1.1 million characters, not 900,000; ticket cost and inspector figure mislabelled; 09:58 unsourced; questions 2 and 4 cut across the owner's words.
- 2026-12-31, code-reviewer: verdict fix for commit 5a12dded0c975ac916be7816bfa43111fa259caf: Reviewer at 5a12dded: fix. Question 2 now keeps O84 and O94. Two new must-fixes: the prompt's 'five' leaves out TLS-245 and TLS-269 while forbidding any other ticket before the answers; TLS-156's new Log line calls the unapproved start-from-save half approved.
- 2026-12-31, qa-release: verdict ready for commit 5a12dded0c975ac916be7816bfa43111fa259caf: QA at 5a12dded: ready, no must-fix; five light checks clean. Accepted-when 1 and 2 still have no result here, so do not close. Should-fix: TLS-181's place is called the owner's answer; leads are to get mockup pictures; the new bug-fix exception sits against 'no gameplay mutation in proposal phase'.
- 2026-12-31, orchestrator: The second rehearsal (an analyst that had not read this ticket, in a fresh shallow clone at 5a12dded, 10:44:51 to 10:49:48 UTC), in its own words: 'it can, with the must-fix points put right'. Its one must-fix is the reviewer's as well (five tool tickets were named and two more belonged to them); ten should-fix, seven notes. All are answered in the next commit but one that only the landing can answer (the handoff's sentence on the two branches).
- 2026-12-31, orchestrator: Each command the page gives, run in fresh clones of depth 50 with one branch (Dec 31). In one at 5a12dded, 10:46 UTC: 'git rev-parse --is-shallow-repository': true. 'git fetch --shallow-since=2026-12-28 origin dev:refs/remotes/origin/dev master:refs/remotes/origin/master': 3.3 seconds, .git from 136 to 163 MB, both branches new. 'git config core.hooksPath': nothing printed; after 'git config core.hooksPath .githooks' it prints .githooks. 'git status': clean. 'ticket.py check': 496 tickets, 0 faults. 'check_config.py': 0 faults. 'docs_check.py': 91 documents checked, 0 missing paths, 0 stale commands. 'evidence_check.py': before the fetch 'not run: the audit's commit 68370714b7 is not in this clone', after it 0 changed or missing. 'scheduler.py plan --dry-run': nothing was recorded, and nothing was started. 'locks.py status': 1 job, 4 of 4 emulators (the landing's own check). 'pre_push.py --list --base origin/dev': 19 of 19 checks; for a commit of papers and the handoff alone 4, with a proposals file 5. In the rehearsal's clone: 'team_digest.py r4 --team story': 0 answers, 294 reports, 206 hints, 0 stops. 'agent_cost.py FOLDER --session FILE --marks' was run in the audit's own session. Not run in a fresh clone: 'make -j4' and 'agents/mcp/setup.sh' (the cloud environment's setup script runs them on each new machine; a build beside the running check is not allowed), 'boss_teams.py' (needs an emulator), 'git fetch --unshallow' (the page says it was not tried), 'ticket.py propose' (its form was used for this ticket).
- 2026-12-31, code-reviewer: verdict accept for commit 8a174b647ee86bf96b89bfeea853bd3815585047: Reviewer at 8a174b64: accept, no must-fix. Seven tool tickets agree with the handoff's order; the bug-fix sentence matches the owner's draft; no limit of theirs is lost. One should-fix: opening question 1 counts the tool tickets in the share, but its estimate and option B's 5 percent leave no room for them.
- 2026-12-31, qa-release: verdict ready for commit 8a174b647ee86bf96b89bfeea853bd3815585047: QA at 8a174b64: ready, no must-fix; five light checks clean. Do not close yet: accepted-when 1 does not hold in full (the Log leaves some commands unnamed or not run), and 2 waits for the third walk. Should-fix: 'All of this belongs to Stage B' also reads as deferring the audit.
- 2026-12-31, orchestrator: The third walk (another analyst that had not read this ticket, in a fresh shallow clone at 8a174b64, 10:55:34 to 10:58:25 UTC), in its own words: 'a fresh session can start from this'. It found no must-fix point; four should-fix, three notes. All seven are answered in the next commit, with the reviewer's and QA's should-fix points and notes above.
- 2026-12-31, orchestrator: The rest of the commands the page names, in a fresh clone of depth 50 at 8a174b64 (Dec 31, 10:59 UTC). Run: 'sim_jobs.py --help', 'scheduler.py authorize --help', 'agent_cost.py --help' and 'digest.py --help' end with 0; 'aggregate.py r4 --check' ends with 1 and names round r4's known gaps (its evidence is older than the rules it is measured by); 'team_digest.py r4 --team' ends with 0 for all nine teams. Not run, and why: 'scheduler.py authorize' itself writes down a yes of the owner's; 'sim_jobs.py' without --help makes jobs; 'aggregate.py ROUND' and 'digest.py ROUND' need a new round's folder; 'pre_push.py' without --list runs the checks (it is run at each landing); 'make -j4', 'setup.sh' and 'boss_teams.py' build or start an emulator, which the landing's running check forbids; 'git fetch --unshallow' the page itself calls not tried.
- 2026-12-31, code-reviewer: verdict accept for commit d50963c5999c4e12c8486e09cbec3d5bf5909e81: Reviewer at d50963c5: accept, no must-fix. My should-fix and five notes are answered. The new facts hold against the repository, the check-machine paragraph gives no more than O82 and O83, and nothing of the owner's draft is lost. Four notes on wording remain.
- 2026-12-31, qa-release: verdict ready for commit d50963c5999c4e12c8486e09cbec3d5bf5909e81: QA at d50963c5: ready, no must-fix; three checks clean. Third walk found no must-fix. Do not close yet: accepted-when 1 does not hold by its words (some commands not run; the plain fetch line unrecorded). Points 2 to 4 hold.
- 2026-12-31, orchestrator: The two lines above are the reviewer's and QA's own. QA's condition for the closing (each command of the page run in a fresh clone, or named with its reason) is met now. Run on Dec 31 in fresh clones of depth 50 at 8a174b64. 11:04 UTC: the plain 'git fetch origin dev:... master:...' after the first fetch: nothing printed, exit 0, 0.3 s; 'digest.py r4': exit 0; 'aggregate.py r4' (it wrote its manifest, in that clone only); 'ticket.py propose' with a made-up file: exit 0, '497 tickets, 0 faults' (that clone only). After the landing's checks had ended, 11:23:50 to 11:28:20 UTC: 'git fetch --unshallow origin': exit 0, 55 s, .git from 164 to 833 MB, 23,266 commits; the plain fetch as the first one in a cut-short copy: exit 0, 58 s, it brings the whole history too (the page says so now); 'make -j4': exit 0, 181 s, the ROM with the sha1 015f9ed3... of the landing; 'bash agents/mcp/setup.sh': exit 0, 1 s, 26 MB; 'uv run agents/sim/boss_teams.py FIRE': exit 0, 29 s, the eight Leaders' teams; 'sim_jobs.py FILE --round rehearsal --commit ... --rate 2.5 --minutes 60 --where here --out FILE --built .': exit 0, one job of 756 fights written to a file outside the repository, 'Nothing is queued', and 'the queue would hold 1 of them now: no simulator work without the owner's approval'. Not run, and why: 'scheduler.py authorize' (it writes down a yes of the owner's; only its --help was run) and 'pre_push.py' without --list in a fresh clone (it runs the checks; the landing's second push, which holds this page, runs it).
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. written and read; the page's commands have been run
- 2026-12-31, orchestrator: testing to review. the reviewer accepted the page at this commit
- 2026-12-31, qa-release: verdict ready for commit 739305193eb42bd5f75ecadcfacb93fff7139528: QA, last look: point 1 holds with the reasons given; the changed page text agrees with the prints; four light checks clean. The ticket may close, once the reviewer's word names the page as it stands, which changed after d50963c5.
- 2026-12-31, code-reviewer: verdict accept for commit 3faf8d2b092291488278c8e198db2e08795359eb: Reviewer at 3faf8d2b: accept, no must-fix. The changed sentences are true and plain, answer the notes on question 10 and history item 12, add no rule and take nothing from the owner's draft. From my side the page may close at this commit.
- 2026-12-31, orchestrator: The two lines above are QA's and the reviewer's own. QA read the page at 73930519; the one sentence that changed after it is QA's own wording, and the reviewer read the page as it stands, at 3faf8d2b. For QA's notes: 'aggregate.py r4' and 'digest.py r4' were run again in the throwaway clone at 11:30 UTC: exit 0 each, the first with 'wrote agents/results/rounds/r4/manifest.json', the second with '959 answers from 126 games'; 'agent_cost.py' with a session's file ran in the audit's own session, since a fresh clone holds none to count. The reviewer's note that the plain fetch brings a little less than the whole history's 670 MB (about 630) is left as it is: the warning holds.
- 2026-12-31, qa-release: verdict ready for commit 3faf8d2b092291488278c8e198db2e08795359eb: QA at 3faf8d2b: ready. The one changed sentence is right and names the intended fetch line; documents and ticket checks clean; the new aggregate and digest prints match. The ticket may close.
- 2026-12-31, orchestrator: The line above is QA's own, asked for because the ticket tool closes a ticket only at a commit whose files QA has read: one sentence of the page had changed after its look at 73930519.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted the page as it stands and QA said ready; its condition, that each command of the page was run or named with its reason, is met
