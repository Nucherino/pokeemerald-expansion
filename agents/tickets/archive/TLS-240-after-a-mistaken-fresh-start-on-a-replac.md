---
id: TLS-240
team: tools
owner_team: engineering
title: After a mistaken fresh start on a replaced machine a restored saved game is never backed up again
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: yes, today. Tested with made-up files only, no player. [The option the owner chose, as it was put to them on Dec 31; answered at 12:24 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: QA of TLS-133 (Dec 31, at 3674d175, its Log): the launcher writes a game's facts (`agents/runs/NAME.sessions/facts`, among them when the game began) at a fresh start; `restore` puts the saved game back but leaves those facts; `agents/players/backup.py` then compares the restored game with facts of the other game and refuses every backup as "another game"; nothing is written over; and a game moved back to the ROM it began on drops out of the report of `backup.py`
depends_on: -
paths: agents/players/playthrough.py, agents/players/backup.py, tests/tools_check.py, agents/players/README.md
assignee: coder
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
TLS-133 keeps a replaced machine from writing over saved games. One path is left: a machine starts a game
fresh by mistake, the caretaker notices and restores the saved game. The facts of the fresh game stay, and
from then on the backup script takes the restored game for another one and never backs it up again; a second
loss of the machine would then cost everything played since.

## Expected outcome
After `restore` the facts are the restored game's. The backup script's refusal "another game" names the two
start times, so that a caretaker can see which is which. A game moved back to its first ROM is still listed.

## Proposed change
`backup.py restore` restores or removes the facts file together with the saved game (its own copy in the
backup, if there is one; otherwise the facts are removed and the launcher writes them at the next session
from the saved game). The refusal names both times. Tests with stand-in files only: no real saved game is
read or written. It changes scripts that write saved games: the owner's yes.

## Accepted when
- Stand-in checkout: fresh start by mistake, restore, one more session, backup: the backup is taken.
- The refusal for a truly different game still refuses and names both start times.
- A game back on its first ROM is listed by the report.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: Needs the owner's yes (it changes scripts that write saved games); listed for the owner in the audit's final report and the handoff. Not built before.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes, today. Tested with made-up files only, no player. [The option the owner chose, as it was put to them on Dec 31; answered at 12:24 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:24 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. TLS-226 is merged and in review; the worktree stands on it
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 595229abff0c08b382fdb364c656c6850a8b2874: Accepted: restore drops the stale facts, totals cannot fall, the backup's refusal condition is unchanged, the new report heading is correct; both new tests fail on the old scripts. Notes only: a saved state without started leaves the restored game without facts; TLS-233 must judge the recorded ROM.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Merged with the sentence its reviewer worded for the players' guide (a saved game whose status.json has no facts yet gets none).
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 595229abff0c08b382fdb364c656c6850a8b2874: QA at b7568a2f: all three points hold. A made-up mistaken fresh start, restore and next save worked with the new backup.py and were refused with the old one. Both new tests fail on the old scripts. tools_check: 222 ran, OK, 4 skipped. The tickets' own lines are unchanged since their closing commits; later edits are TLS-286's or in other WORKFLOWS.md sections. Their tests passed here and failed on the parents' files. Whole test files and document checks were run at b7568a2f only, not at those two commits.
- 2026-12-31, orchestrator: The line above: QA's own words. QA judged b7568a2f; asked whether its word holds for the closing commit, it said yes (its second sentence group above). Of this ticket's files only tests/tools_check.py differs between the two, in two Fleet tests of TLS-286, which have their own review. Its notes need nothing now; the second (higher-numbered session logs of a mistaken start stay beside a restored game) is older than this ticket.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
