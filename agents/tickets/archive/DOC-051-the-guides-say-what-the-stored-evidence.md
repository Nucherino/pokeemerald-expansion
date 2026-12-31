---
id: DOC-051
team: docs
owner_team: documentation
title: The guides say what the stored evidence cannot show, and what the tracing of the findings left over
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: what the tracing of the audits' findings left over
evidence: three QA agents traced each of the 156 findings of the audit's three stored audits at `522d1aa4` (Dec 31, 09:39 to 09:46 UTC): 11 had no end anywhere and 16 were carried only in part. The points of this ticket: BAL-F5, BAL-F9 and balance-missed-1 (balance), ART-F4, ART-F6, ART-F8, ART-F9 and ART-O4 (art), player-experience-missed-3, G-DOC-2 and G-ORC-6 (the orchestrator and the documents). Checked again by the orchestrator: `agents/results/gym_attempts.csv` holds the games `all54`, `r2x54`, `r3x54`, `r4e`, `r4f` and `r4s` and none of `r5b`; 38 stored tables of fights (60,526 rows) have no `config` column and no settings file; `balance_r2x54.md`, `balance_r3x54.md` and `monotype_ui_options.py` were taken out on Dec 27 with DOC-002 (`16d4482c`, `0c49bec5` on GitHub), so a finding that calls them unrecorded is wrong
depends_on: -
paths: agents/sim/README.md, agents/teams/README.md, agents/teams/balance.md, agents/teams/ui.md, agents/teams/docs.md, docs/NEXT_SESSION.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
The next session begins with the teams reading stored evidence, and the guides do not say what that evidence
cannot show. The balance team's first source is a table of real games that were all played before the bosses were
changed on Dec 29. Thirty-eight older tables of fights hold no word of what made them. Old tickets cite two
reports and a script that a clean-up took out. Beside that, four small facts that the audit measured or found
stand only in its own records: what it costs to ask an agent again, how an agent's tokens can be told apart, that
no round is on record in which a lead named sheets for an inspector, and that round 4's interviewers ran on
another model than the seat has now.

## Expected outcome
Who reads a guide of a team learns there what the evidence covers and what it does not. No rule is new: each
sentence is a fact with its source, and what a rule would have to say is left to the owner's points.

## Proposed change
- `agents/sim/README.md`: the 38 tables without a settings file, and that no later fight can be matched with them.
- `agents/teams/balance.md`, step 1: which rounds the real games are from, that all were played before BAL-034,
  and where the two reports are that old tickets cite.
- `agents/teams/ui.md`: the script of decided options went on Dec 27.
- `agents/teams/README.md`: an agent is known in the cost table only by the words it was started with; what asking
  an agent again cost; no round on record shows the way pictures are to be looked at; round 4's interviewers.
- `agents/teams/docs.md`: the two sets of pages and the six that a script writes.
- `docs/NEXT_SESSION.md`: one clause beside the table of real games.
- `agents/results/audit-dec30/risks.md` and the page written from it: what rules alone hold, for paths 9 and 11 and
  for the art teams' generators.

## Accepted when
- Each added sentence is found true against the file, the commit or the table it names.
- The three checks named under `tests` pass.
- A reviewer that did not write them has read the sentences, and also the four commits of this audit whose
  document edits no record shows as read (`6be0ba49`, `c6d08474`, `a17f0343`, `e58dd02e`).

## Decided
2026-12-31: complete. the reviewer accepts it and QA finds it ready at 68154899, with no must-fix on this ticket's files


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-br.md.
- 2026-12-31, orchestrator: proposed to approved. Documents only, facts with their sources, no new rule (O29).
- 2026-12-31, the orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: paths set to 'agents/sim/README.md, agents/teams/README.md, agents/teams/balance.md, agents/teams/ui.md, agents/teams/docs.md, docs/NEXT_SESSION.md' (it was 'agents/sim/README.md, agents/teams/README.md, agents/teams/balance.md, agents/teams/ui.md, agents/teams/docs.md, docs/NEXT_SESSION.md, agents/results/audit-dec30/risks.md, docs/ops/reference/unsafe-paths.md').
- 2026-12-31, orchestrator: The risk register's sentences (paths 9 and 11 and the art teams' generators) and the page written from it are built under DOC-008, which holds that file and is still at work: the tool refuses two tickets at work on one file. The last point of 'Proposed change' is that ticket's.
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, code-reviewer: verdict fix for commit 676fcc653470114cc1fa6bd2abc08cb2dd9b90ba: Review of DOC-051 at 676fcc65: fix, because three added sentences are not true (where round 5's per-game tries are, how many inspectors are on record, and that WORKFLOWS says which pages the script writes); the other added sentences in the guides held, and the four commits' document edits are still true or were since replaced.
- 2026-12-31, orchestrator: The line above is the reviewer's own (a new agent of the reviewer's seat, 09:57 to 10:00 UTC). It gave eight findings: three must-fix, three should-fix, two notes. All three untrue sentences are corrected in the commit that brings this line: the balance brief names the file that holds round 5's tries, the teams' guide says what is on record of inspectors, and the documents' brief points to the page that lists the six written ones. Also put right: the risk register's sentence on ART-F9 (DOC-008's file), the sentence of the next session's prompt on stored games, two statements in DOC-052, and the audit's script tools/own_changes.py, which could count a passing mention or a removed file as read (its numbers for the audit's range are the same after the correction: 174 commits, 172 in front of a reader). The reviewer read the four commits' document edits that no line names: each is still true or was replaced since.
- 2026-12-31, code-reviewer: verdict fix for commit fae8fb6bbf8b97a412750cdd9807c384a0437f28: Second look at DOC-051 at fae8fb6b: fix; the three untrue sentences are now true, but the next session's prompt newly says that points 74 to 77 stand in section 10 of the audit's report, where only point 74 is.
- 2026-12-31, orchestrator: The line above is the reviewer's own, a second look (10:04 to 10:05 UTC). It found the first look's points answered and one new must-fix: the next session's prompt sent the reader to points 75 to 77 of the report, and the report in the repository did not hold them yet (only the orchestrator's draft did). The commit that brings this line stores the report, the synthesis, the levers page, the registry and the handoff built again with those points, and the table of the findings' ends. The note on the opening text of tools/own_changes.py is taken over.
- 2026-12-31, orchestrator: implementing to testing. built by the orchestrator; three looks of one reviewer, the last one an accept
- 2026-12-31, code-reviewer: verdict accept for commit f44f3ff98e8d067570262fce59888dbf07121805: Third look at DOC-051 at f44f3ff9: accept; points 74 to 77 and their texts are now in section 10 of the audit's report and agree with the next session's prompt, the handoff and the four tickets, and the note on the script's opening text is answered.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. the reviewer's accept at this commit; QA reads the same commit
- 2026-12-31, qa-release: verdict not-ready for commit f44f3ff98e8d067570262fce59888dbf07121805: QA of DOC-051 at f44f3ff9: not-ready, because one added sentence in the simulator's guide is untrue (stored pages name the commit that made 59,400 of the 60,526 fights), while the other added sentences I checked held, no new rule is set and the light checks pass.
- 2026-12-31, orchestrator: review to implementing. QA's verdict: one untrue sentence in the simulator's guide, and sentences of the audit's own pages that go further than the records
- 2026-12-31, code-reviewer: verdict fix for commit 3ab9eb337182a6bb82bde72ae273f37cbfa92b40: Review at 3ab9eb33: fix. The simulator guide's new passage holds; the audit report names a ticket, DOC-053, that this commit does not hold, and one sentence on TLS-164 overlooks QA's own Log line.
- 2026-12-31, qa-release: verdict not-ready for commit 3ab9eb337182a6bb82bde72ae273f37cbfa92b40: QA at 3ab9eb33: not-ready; the simulator's guide and the trace table's corrections hold, but report.md now names a ticket DOC-053 that does not exist, and two pages count DOC-051's not-ready line among QA totals that leave it out; the five light checks pass.
- 2026-12-31, orchestrator: implementing to testing. the second readers' findings are answered in 68154899
- 2026-12-31, code-reviewer: verdict accept for commit 68154899ababf8d4c2c2eb06781d84e4657f925e: Review at 68154899: accept. The findings at 3ab9eb33 on the simulator's guide, DOC-053 and TLS-164 are answered; the balance brief's note on round 4's books is right in its figures, though it gives one of two causes.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit 68154899ababf8d4c2c2eb06781d84e4657f925e: QA at 68154899: ready; the three points are answered (the guide's commit sentences hold, the trace table matches its sources, DOC-053 now exists), the five light checks pass, and one should-fix stays in the balance guide's account of round 4's short battle books.
- 2026-12-31, orchestrator: The lines above are the reviewer's and QA's own, read at 68154899 (the ticket's own work is in f44f3ff9, corrected in 3ab9eb33 and 68154899). The should-fix both name (round 4's battle books are short for two reasons, not one) is put right under DOC-008 in the commit after this line, which has readers of its own.
- 2026-12-31, orchestrator: review to complete. the reviewer accepts it and QA finds it ready at 68154899, with no must-fix on this ticket's files
