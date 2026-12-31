---
id: TLS-156
team: tools
owner_team: player-experience
title: A game can start from a saved game at a Badge
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: hard
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F3 and PLA-O3 (confirmed); agents/teams/README.md (planned, not built)
depends_on: TLS-132, TLS-133
paths: agents/players/playthrough.py, agents/players/backup.py, tests/tools_check.py
assignee: -
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
Every player starts at the beginning of the game. In round 4's 108 Haiku games a median 75% of a game's clock had
passed before the first fight with 8 Badges, and 44% before 6. A question about late bosses pays for the whole
game before them.

## Expected outcome
A round about late bosses pays for the late game only.

## Proposed change
The launcher keeps a saved game at each Badge and can start a game from one. Open, for the owner: a player on a
saved game it did not play answers second-hand about the earlier game, and a saved game of an older build may not
fit a changed game. A trial of one game from Badge 7 is part of the ticket and needs the owner's word, as every
player does.

## Accepted when
- With stand-ins: a game started from a saved game records where it started, and a saved game of another ROM is
  refused.
- The owner's decision on the two open points is in the ticket before anything is built.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-132, TLS-133' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: saving first. Build only the saving, so the next round leaves saved games behind; decide on starting from them after that round. [The option the owner chose, as it was put to them on Dec 30; answered at 19:50 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: Not built in this audit: saved games are frozen for it, and the owner's word names the saving alone ('decide on starting from them after that round'). It stays approved for the session after the audit, which builds the saving and nothing of the starting from saved games.
- 2026-12-30, orchestrator: From the reviews of TLS-133 (Dec 30, at 8cd58aec and c89203e8), two edges of `backup.py save` that TLS-133 leaves (nothing is written over in either): (1) a saved game without a status file is compared with the run by its save file's size only, and save files normally have one size, so another game of the same name could be written over it; (2) a save made by hand while a game's first session runs stores a status without `started`; once the launcher writes `started`, every later save of that game is refused as 'not the saved game' until a person mends it. This ticket reworks the saving: decide both there.
- 2026-12-31, orchestrator: For the builder, from QA of DOC-053 (Dec 31, at c2aebf37): the title and the two checks speak of starting a game from a saved one, and the owner's yes is for the saving alone. What is accepted now: with stand-ins, the launcher keeps a saved game of its own at each new Badge, named by the game, the Badge and the ROM it was played on, and never writes over an earlier one; what backup.py saves and restores holds them; the two edges named above are decided; nothing starts a game from a saved one. The two written checks wait for the owner's decision after the next play round, so this ticket is not closed by the saving: the saving is filed as a ticket of its own, with the owner's words of Dec 30 as its yes, and this one stays approved for the second half.
- 2026-12-31, orchestrator: Correction of the line above (the reviewer of DOC-053, Dec 31, at 5a12dded): the yes of Dec 30 covers the saving only. Starting a game from a saved one is NOT approved, here or elsewhere. When the saving has a ticket of its own, this one's yes is taken back (the ticket tool's word unyes), so that it stands as proposed, and nothing of the starting is built before the owner's own yes, which they give or refuse after the next play round.
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-30: Best for us: saving first. Build only the saving, so the next round leaves saved games behind; decide on starting from them after that round. [The option the owner chose, as it was put to them on Dec 30; answered at 19:50 UTC.]". Reason: its yes of Dec 30 was for the saving alone, and the saving is TLS-281 now, with the same words as its yes. What is left here is starting a game from a saved one: the owner decides on that after the next play round
- 2026-12-31, orchestrator: The saving half is TLS-281 (filed Dec 31, 12:02 UTC). Nothing of what is left here is built before a yes of the owner's own.
