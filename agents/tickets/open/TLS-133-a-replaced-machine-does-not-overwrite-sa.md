---
id: TLS-133
team: tools
owner_team: engineering
title: A replaced machine does not overwrite saved games, and a backup that fails is seen
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings L-3 (partly), L-6 and appr-4 (confirmed) and the verifier's two "missed" of approval and launchers
depends_on: TLS-132
paths: agents/players/playthrough.py, agents/players/backup.py, agents/players/keep.sh, tests/tools_check.py
assignee: coder-187
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
On a machine that was replaced, the start line begins the games anew, and the next backup writes over the saved
game and the session logs of the same names in `agents/saved_runs` (the old ones remain in git's history only).
The keeper commits whatever is staged, pushes whichever branch is checked out, under a model's name and a
session's link that are fixed in the script, and when its push is refused only a line in its log says so. And a
game that is resumed keeps the ROM it began with, while the job's record names the ROM of today's build.

## Expected outcome
Saved games are not written over by a new game of the same name; a backup that cannot be pushed stops the batch
or is reported where the caretaker looks; a resumed game's record names the ROM it really plays.

## Proposed change
`play()` refuses a run that has a saved game but no run folder and says how to restore it; `keep.sh` commits
only the backup's paths, refuses `dev` and `master`, carries no fixed trailer, and leaves a file the brief tells
the caretaker to look for when a push fails; a resumed run compares its ROM with the job's and refuses or
records the difference.

## Accepted when
- Tests with stand-ins for each. No saved game of the repository is touched by the tests.
- Before the next round of players.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: Stays proposed in the audit of Dec 30: it depends on TLS-132, which needs the owner's yes, and it changes the scripts that write saved games (a frozen surface of the audit). It goes to the owner with TLS-132.
- 2026-12-30, orchestrator: The owner's word of Dec 30 on this ticket, which did not wait for it by its head: Best for us: build it now. With your yes for those scripts (the launcher, the backup script, the keeper script, the players' machine brief). Tests use stand-in files; no real saved game is read or written. Built after the cost-bound ticket, with reviewer and QA. [The option the owner chose, as it was put to them on Dec 30; answered at 20:00 UTC.]
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: For this ticket's builder, from the review of TLS-132 (Dec 30): `agents/players/backup.py`, `slim()`: a line of a session log that is JSON but no object ends the backup with a traceback (after `except ValueError: continue` the row is used as an object). The launcher's own reader passes over such a line since TLS-132; the backup must too, with a test. A bug of this ticket's own script, so it is built with it; nothing else is added to the ticket.
- 2026-12-30, orchestrator: For this ticket's builder, from the review of TLS-132's documents (Dec 30): agents/players/fleet_machine.md, lines 29-30, says that a second session on the same game is paid too: since TLS-132 a second launcher in the same checkout skips a game that a launcher or a living player session still plays; line 38 ends a round on done, stuck or parked and omits `spent`, which every job can now meet because it names a bound. Both sentences are put right with this ticket.
- 2026-12-30, orchestrator: For this ticket's builder, from QA of TLS-132 (Dec 30, at 56ca01e6): agents/players/playthrough.py, its opening text (lines 14-15) and one refusal (near line 472), says a spent game goes on when the job 'names a higher bound'; a bound higher than the old one but not above what the game has used does nothing (the game is marked spent again). The words should be 'a bound above what the game has used'. One wording change in a file this ticket holds; the commands document's sentence goes with DOC-037.
- 2026-12-30, orchestrator: paths set to 'agents/players/playthrough.py, agents/players/backup.py, agents/players/keep.sh, tests/tools_check.py' (it was 'agents/players/playthrough.py, agents/players/backup.py, agents/players/keep.sh, agents/players/fleet_machine.md, tests/tools_check.py').
- 2026-12-30, orchestrator: At assignment (Dec 30): agents/players/fleet_machine.md is taken out of this ticket's paths, because DOC-034's writers hold that file now; its sentences (what the caretaker looks for when the keeper's push failed; lines 29-30 and 38, as the lines above say) are proposed by the builder and written by the documents' writer at the merge, after DOC-034. The builder's order, in the orchestrator's notes: (a) a saved game is not written over, (b) the keeper, (c) the ROM of a game that goes on: recorded always, refused under an authorized job only where the game's ROM is known and is not the job's, (d) the backup's reader of session logs, (e) the wording 'a bound above what the game has used'. No player, no real backup and no real keeper is run by anyone for this ticket; nothing under agents/saved_runs changes (the evidence check holds it).
- 2026-12-30, orchestrator: assignee set to 'coder-187' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-187: coder-187, 8cd58aec: the launcher starts nothing and backup.py save writes nothing where a saved game would be written over by a new or lesser one; keep.sh commits only the backup, refuses dev/master/no branch, has no trailer and leaves backup-failed.log; a second ROM is recorded and reported; non-object log lines skipped; bound wording. tools_check 178 OK (skipped=3); config, reference, docs, tickets OK; evidence 28 missing, all from dev's newer landing; play checks, orchestrator tests and make not run. Left: refusing a game on another ROM than the job's needs one export in fleet.sh.
- 2026-12-30, orchestrator: The line above is the builder's own (its build on the branch t/TLS-133, base 09e0cf39; it reported NOT DONE for one half of one point of the orchestrator's notes). Decision (orchestrator): the ticket's text asks that a resumed run 'compares its ROM with the job's and refuses or records the difference'; the recording is built, and that is the ticket. The refusal under an authorized job needs a line in the play block of agents/players/fleet.sh, which is outside this ticket's files and outside the owner's yes of Dec 30 (the launcher, the backup script, the keeper script, the players' machine brief): it is filed as TLS-233 (proposed, needs the owner's yes) and is not built here. The builder changed four older tests of tests/tools_check.py (TLS-132's) and says why; the reviewer is asked to read each old and new body side by side. The reviewer reads the build as it is, with this decision in its notes. Nothing is merged yet.
- 2026-12-30, code-reviewer: verdict accept for commit 8cd58aecbb764bb3bd33686449b5376e97dd3103: Review of TLS-133 at 8cd58aec: accept. Tools tests 178 OK (3 skipped); new tests fail on the old scripts; only the four ticket files changed. One should-fix (the refusal text reads as if restore moves a partial run folder aside; it does not), one note on saved games without status.json, and document sentences for the writer. evidence_check reports 37 missing files that come from origin/dev having moved past BASE.
- 2026-12-30, coder-188: coder-188 (review fix): the launcher's refusal for a saved game with no run folder now says to first move aside any folder of that name in agents/runs/ (restore leaves an existing folder as it is); wording only, c89203e8. tools_check 178 OK (skipped=3); config, reference, docs and ticket checks clean; evidence check reports 37 missing, all records on origin/dev that are not on this branch, 0 changed; orchestrator and play checks not run.
- 2026-12-30, code-reviewer: verdict accept for commit c89203e8c7d39a6b64f87916ee86a7b3457b6ede: Review of TLS-133 at c89203e8: accept. The one should-fix (the refusal's wording) is fixed; no test asserts that wording. Only the ticket's four files changed; tools_check 178 OK (3 skipped); the 11 new tests fail on BASE's scripts; evidence_check exits 1 only for records landed on dev after BASE. Note: a manual save during a game's first session makes later saves of that game be refused. Documents to be written at the merge.
- 2026-12-30, orchestrator: The three lines above are the agents' own (the reviewer, a second coder for the one wording finding, the reviewer's second look; branch t/TLS-133, base 09e0cf39). The reviewer read the four older tests the builder changed side by side: every assertion is unchanged, three only clear the made-up saved games in their setup (a state a new test now covers with the refusal), the fourth quotes the new wording. Two edges the reviews name and this ticket leaves as they are (nothing is written over in either): a saved game without a status file is compared by its save file's size only; a save made by hand during a game's first session makes later saves of that game be refused until a person mends it. Both go to TLS-156 (saving at each Badge, which reworks the saving) and into the handoff. The sentence of agents/orchestrator/job_auth.py's opening text about a replaced machine is now untrue and lies in another ticket's file: a note on TLS-216. Not merged yet: its documents are written first (the players' brief, the players' guide, the commands document), by the one writer, after the documents of TLS-224.
