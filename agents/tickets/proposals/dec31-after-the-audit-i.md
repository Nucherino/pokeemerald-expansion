# The orchestrator, Dec 31, 2026: two small tool faults met while the first idea round and the trial were read

## The animation sheets go on after a move whose turn never ends

team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: tests/play/anim_sheet.py (`Battle.record`: a turn that has not ended after 2,400 frames returns every picture it took, and only each second frame has one, so the last entry is none; `write_sheet` then opens it: AttributeError, and the run ends there); the move Taunt on Dec 31, 2026, in a run over 76 moves: 23 were drawn, 47 after it were not played
paths: tests/play/anim_sheet.py
tests: uv run tests/play/anim_sheet.py Taunt "Hone Claws"

### What

A move that leaves the other Pokémon without a move it may use (Taunt: the wild Pokémon only knows Splash) keeps the turn from
ending. The tool has a word for that ("the turn never ended"), but on its way there it tries to open a picture that was never taken,
stops with an error, and every move named after it is not played. A long list of moves is lost at the first such move.

### Expected outcome

The tool writes the sheet of such a move with its warning, or says in one line that there is none, and plays the moves after it.

### Proposed change

`record` ends its list at the last frame that has a picture. The move's line carries the warning, as for any other. An error in one
move's sheet names the move, and the run goes on with the next; its exit code stays 1.

### Accepted when

- `uv run tests/play/anim_sheet.py Taunt "Hone Claws"` writes Hone Claws' sheet and GIF, names Taunt with its reason, and ends with 1.
- The sheet of a move that worked before is the same picture, byte for byte.

## Talking to a person who walks about says what to do when they were not walked to

team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/results/trial-dec31/steel/reports.md (the review of the Steel game: `interact` "kept nudging me around the room without starting his talk until I used go"); agents/mcp/play/talking.py, `interact` (it follows a person who walks a beat only when `go` went to that person before; otherwise it gives up after six tries and says nothing of it)
paths: agents/mcp/play/talking.py, tests/play/check_play.py
tests: uv run tests/play/check_play.py --only talking

### What

Mr. Briney walks up and down in his house. `interact` catches up with him only when the player went to him with `go` before. A player who
walked there another way presses into the air, reads no reason, and tries again. It cost a real player some of its turns on Dec 31, and an
older run 80 tries (the comment in the script).

### Expected outcome

The reply says why nothing was said and names the call that works.

### Proposed change

When `interact` gives up and a person who walks about is within six squares, its reply ends with one line: who is near, and
`go(to="...")` with that person's name as `look` shows it.

### Accepted when

- In Mr. Briney's house, `interact` without a `go` before it either starts his talk or names `go(to="...")` for him.
- A sign, a wall and an empty square get the same reply as today.
