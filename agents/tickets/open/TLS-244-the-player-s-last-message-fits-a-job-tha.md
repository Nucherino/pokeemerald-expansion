---
id: TLS-244
team: tools
owner_team: player-experience
title: The player's last message fits a job that ended at a Badge
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: the review of TLS-157 (Dec 31, its Log): a game whose job ends at a Badge is `done` like one that reached the Hall of Fame, and the play tools' last message to the player (`agents/mcp/play/books.py`, the text that asks for "a review of the whole game") asks for a review of the whole game also when only a part was played
depends_on: -
paths: agents/mcp/play/books.py, tests/play/check_play.py
assignee: coder-201
reviewer: -
tests: uv run tests/play/check_play.py
tokens: 0
---

## What
Since TLS-157 a players' job may end its games at a Badge. The player is then asked to review "the whole
game", which it has not played; its answer would be read as a judgment of parts it never saw.

## Expected outcome
A game that ended at a Badge short of the Hall of Fame is asked for a review of what it played, and the
message names how far that was. A game that reached the Hall of Fame gets the message it gets now, word for
word.

## Proposed change
`books.py`: the last message is worded from where the game ended (the text that begins "RUN OVER"). A step
for both cases in the play tools' check (`tests/play/check_play.py`, which needs the built ROM).

## Accepted when
- The message for a game ended at Badge 3 names the three Badges and does not say "whole game".
- The message for a Hall of Fame game is unchanged, byte for byte.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, the orchestrator: assignee set to 'coder-201' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. approved under O29 (a follow-up of TLS-157's review); TLS-232, which shares its files, is merged and in review; one coder in a worktree of its own with the finished build
