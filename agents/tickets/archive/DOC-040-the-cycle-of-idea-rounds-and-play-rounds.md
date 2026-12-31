---
id: DOC-040
team: docs
owner_team: documentation
title: The cycle of idea rounds and play rounds, and what a play round gives each team
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)
evidence: the owner's request of Dec 31 (rounds from the code and from research, between play tests; tickets from play tests for the Art and Story teams); `agents/teams/README.md` has "A proposal round" and no order of rounds; the briefs of story, maps, text, sprites, ui and animation name no part of a play round as theirs
depends_on: -
paths: agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/ops/reference/approvals.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md, agents/orchestrator/digest.py, agents/players/fleet.sh, docs/ops/diagrams/3-who-may-start-what.md, docs/ops/how-to/14-escalate-owner-gated-work.md
assignee: doc-keeper-227
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The teams' guide says how a proposal round and a team's round run, but not in which order rounds follow one
another, and no brief says what its team gets from a play round and what it cannot get. The owner asked on
Dec 31 for rounds that work from the code and from research alone, placed between play tests, and for play
tests that give the Art and Story teams their tickets.

## Expected outcome
Whoever leads the next sessions reads one section and knows the order: which round comes when, what each
needs from the one before, and what may run side by side. Each lead knows where its part of a play round is.

## Proposed change
`agents/teams/README.md`: a section "The cycle" after "A proposal round": an idea round (a proposal round:
the code, the stored evidence and research; the owner's teams side by side), the owner's picks, the build
(one team at a time), the simulator on what changed for a boss (each job on the owner's yes), a play round
(on the owner's yes), then each team reads its part (`team_digest.py`, the interview digest, an inspector on
the picture sheets) and the next idea round starts from it. No second play round before the teams have read
the first. What may run beside a play round: reading and research, never a build (CLAUDE.md, rule 2). A table
"What a play round gives each team, and what it cannot": one row a team.

Each brief of the paths gets a short part "From a play round": its command, what the lines are, what play
cannot show it. `agents/players/README.md`: the interviewer's topics and the file of shown pictures.
`docs/WORKFLOWS.md` and `agents/orchestrator/README.md`: the new script's command and row. The two documents
that quote the settings check get its new count of scripts. `tests/README.md` if it lists the test files.

## Accepted when
- Every command, flag and path the new text names exists at the commit it is written on.
- The order of rounds contradicts no rule of CLAUDE.md or of the guide: a round starts on the owner's word;
  one team at a time when a round builds, plays or simulates; no build while a player, a story check or a
  simulation runs.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands; the two quoted counts are the count the
  settings check prints.

## Decided
2026-12-31: complete. QA's ready at 7f5a8d94 (Dec 31); the one point left goes to TLS-270.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bg.md.
- 2026-12-31, orchestrator: proposed to approved. Documents; they follow the two scripts of this file and the owner's request of Dec 31. Written after TLS-261 and TLS-262 are merged and TLS-258 is in review (it shares three paths with TLS-258).
- 2026-12-31, orchestrator: paths set to 'agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/ops/reference/approvals.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md' (it was 'agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md').
- 2026-12-31, orchestrator: The owner's answers of Dec 31, 04:18 UTC, which this ticket writes down (their words are in the audit's ledger, rows O92 to O95): (1) beside a play test, reading and research may run; proposals wait until each team has read its part of the play test; nothing is built while one runs. (2) The default size: a small play test after each batch of changes (18 games, one a type), the full one (126 games) only before a release; every play test still starts only on the owner's own yes, and they can change the size each time. (3) TLS-263 and TLS-264 are approved and built first in the next session, before the first play test. (4) A standing yes for simulator jobs on the orchestrator's own machine, through the queue, until Jan 7, 2027; a simulator job on a cloud machine and every play test keep their own yes. So `docs/WORKFLOWS.md`, "Balance" ("No standing yes is recorded") and the row of a simulator job in `docs/ops/reference/approvals.md` change with this ticket; the path of that page is added.
- 2026-12-31, orchestrator: paths set to 'agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/ops/reference/approvals.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md, agents/orchestrator/digest.py, agents/players/fleet.sh' (it was 'agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/ops/reference/approvals.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md').
- 2026-12-31, orchestrator: Two scripts join the paths, for ONE COMMENT LINE each and no code: the comment above `THEMES` in `agents/orchestrator/digest.py` ("The five things the interviewer's brief covers") and the header line `# INTERVIEW=1:` of `agents/players/fleet.sh` ("about bosses, party and fun"). Both reviewers of TLS-261 named them as untrue after its merge; TLS-261's own paths were held by its yes. With them this is no longer a ticket of documents alone, so it closes on QA's word; `fleet.sh` is under the guard over what may start paid work, whose second party's word at the landing must say that one comment line changed. Written in two parts by two writers one after another on branch t/DOC-040 (the owner's choices of Dec 30 for documents: one writer at a time, a big ticket split), read by a reviewer that wrote none of it.
- 2026-12-31, orchestrator: assignee set to 'doc-keeper-227' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. TLS-261 and TLS-262 are merged (f7e22ac8, 28d525da), so the documents can describe what the scripts do. Part 1 (the teams' guide and seven briefs): doc-keeper-227; part 2 (the players' guide, the commands document, the reference pages, the two comment lines): doc-keeper-228.
- 2026-12-31, orchestrator: paths set to 'agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/ops/reference/approvals.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md, agents/orchestrator/digest.py, agents/players/fleet.sh, docs/ops/diagrams/3-who-may-start-what.md, docs/ops/how-to/14-escalate-owner-gated-work.md' (it was 'agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/ops/reference/approvals.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md, agents/orchestrator/digest.py, agents/players/fleet.sh').
- 2026-12-31, doc-keeper-227: DOC-040 part 1 written: "The cycle" and its team table in the teams' guide, "From a play round" in seven briefs; docs, reference, settings and evidence checks pass. Part 2 (points 3-7) is open.
- 2026-12-31, doc-keeper-228: DOC-040 part 2 written (points 3-7): interviewer topics, team_digest command, the standing yes in WORKFLOWS, approvals and the learn page, script count 208, two comment lines; checks pass. For the reviewer: the cycle table's animation row against team_digest's word rule.
- 2026-12-31, code-reviewer: verdict fix for commit d864482ed7c77f40e294434034d321b8cf4e5834: Review of DOC-040 at d864482e: fix. Learn page still says no new entry repeats an old yes (false under the standing yes); the animation row says "nothing" though the script lists word-matched reports; story.md overstates the story check. All checks pass.
- 2026-12-31, doc-keeper-229: Fix pass of DOC-040: three findings written (standing yes on the learning page, the animation row, the story check's reach in story.md); e21a12ac, f263bba6, d4b2e064; listed checks and tools_check passed.
- 2026-12-31, code-reviewer: verdict fix for commit d4b2e06475e1d5be2745fdc7dcd6bf15a5ce0634: Second look at DOC-040 at d4b2e064: fix. The learning page and the animation row are right; story.md says the story check covers the villain bosses, but it never fights Maxie and Tabitha at the Space Center. Checks passed.
- 2026-12-31, orchestrator: The five lines above are the agents' own: two writers one after another in the worktree of branch t/DOC-040 (doc-keeper-227: points 1 and 2, ten commits; doc-keeper-228: points 3 to 7, seven commits), a code-reviewer that wrote none of it, the fixer of its three findings (doc-keeper-229) and the reviewer's second look; started by the orchestrator as one run. Where the notes the orchestrator gave the writers differed from the repository or the ledger, the writers followed those, rightly: the order of rounds is the orchestrator's, not the owner's (the owner left it open, row O89); aggregate.py totals no battles; maps also reads the answers on what a player saw. The one point the second look left, and the first review's notes, were then written by the orchestrator in one commit, 7804da21: story.md names the one villain fight the story check does not play (the tag battle at the Space Center); two pages of the engineer's set outside the first list of paths said that no new entry repeats an old yes, which the standing yes now does, so both name it as the one exception (docs/ops/diagrams/3-who-may-start-what.md, docs/ops/how-to/14-escalate-owner-gated-work.md: added to this ticket's paths); the paragraph of the commands document names three duties no script holds (no line typed by hand; a standing yes only into jobs for this machine; a new yes written only after the owner gave it); "a boss fight no game had" in the balance row and brief; two paragraphs wrapped again. Two slips, for the audit's list: doc-keeper-227 created an empty file outside its folders by a stray command (in the machine's temporary folder, at 04:42:32 UTC by its own report) and removed it two minutes later; the first reviewer removed its own scratch folder before the `test -d` the rule asks for (nothing else was touched).
- 2026-12-31, code-reviewer: verdict accept for commit 7804da219a6e22e1cf0cbf730f7066aefa8eb74c: Third look at DOC-040 at 7804da21: accept; the Space Center exception matches BOSS_NAMES, the standing-yes sentences match O95 and the scripts, all 18 files are in paths, the five read-only checks pass; two notes only.
- 2026-12-31, orchestrator: The line above is the reviewer's own (a third code-reviewer, which wrote none of the branch, read the orchestrator's commit and ran the five read-only checks at the tip). Its two notes: (1) "which the owner gives by renewing the standing one" in docs/WORKFLOWS.md, "Balance", reads as the only way after Jan 7, though a yes for one job would serve as well: left for that paragraph's next change and listed with the audit's follow-ups; (2) this ticket's earlier lines say "one comment line" for each of the two scripts: exactly, agents/orchestrator/digest.py has one comment of two lines in the place of one line, and agents/players/fleet.sh one comment line; no code in either.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged as 7172d196 (the 21 branch commits as one; 18 files, each as at the tip the reviewer accepted)
- 2026-12-31, orchestrator: The merged state 7172d196, the orchestrator's run in the main checkout on Dec 31, 05:00 UTC: `python3 tests/docs_check.py`: 91 documents checked, 0 missing paths, 0 stale commands; `reference.py --check`: 6 reference pages checked, 0 differ; `check_config.py`: five lines, each 0 faults (208 scripts, as the two quoted blocks now say); `tests/evidence_check.py`: 0 changed or missing; `agents/results/audit-dec30/tools/sets_check.py`: both sets 0 not reached, 0 links to missing files, 0 links into the other set; `bash -n agents/players/fleet.sh` and a compile of agents/orchestrator/digest.py: clean; `git diff ded40d27 7172d196` of those two scripts: one comment each (two lines for one in digest.py, one line in fleet.sh), no code; `python3 -m unittest test_digest test_team_digest`: Ran 23 tests, OK. The merge took every file as at the reviewed tip 7804da21 (the merge helper's line: 18 files; 18 as at the tip).
- 2026-12-31, orchestrator: testing to review. merged and checked on the merged state; QA reads it with the batch
- 2026-12-31, orchestrator: `python3 tests/tools_check.py` on the merged state (the main checkout at 5e0658a5, which holds 7172d196; Dec 31, ended 05:02:30 UTC): OK (skipped=3), exit 0.
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of DOC-040 at 7172d196: ready; cycle, team table, briefs and topics match the ledger rows and scripts; two scripts change one comment each. Should-fix left: digest.py line 9 still says the brief covers five things.
- 2026-12-31, orchestrator: The line above is QA's own at 7f5a8d94: ready. The one point left (the head of digest.py still says five things where the brief has eight topics) is passed on to TLS-270, whose paths gained that file.
- 2026-12-31, orchestrator: review to complete. QA's ready at 7f5a8d94 (Dec 31); the one point left goes to TLS-270.
