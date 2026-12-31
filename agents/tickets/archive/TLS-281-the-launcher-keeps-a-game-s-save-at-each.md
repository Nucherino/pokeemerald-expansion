---
id: TLS-281
team: tools
owner_team: player-experience
title: The launcher keeps a game's save at each new Badge
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best for us: saving first. Build only the saving, so the next round leaves saved games behind; decide on starting from them after that round. [The option the owner chose, as it was put to them on Dec 30 for TLS-156, whose saving half this ticket is; answered at 19:50 UTC.]
size: hard
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the saving half of TLS-156, as a ticket of its own
evidence: TLS-156 and its Log (the owner's word of Dec 30: "Build only the saving"); `agents/players/playthrough.py`, `session()`: the launcher looks at a running game every 30 seconds and keeps no save of its own; `agents/players/backup.py`, `FILES` and `save()`: a game's folder in `agents/saved_runs/` holds one `game.sav`, the last one
depends_on: -
paths: agents/players/playthrough.py, agents/players/backup.py, tests/tools_check.py, agents/players/README.md, docs/WORKFLOWS.md
assignee: senior-coder
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
A game leaves one save behind, its last. In round 4's 108 Haiku games a median 75% of a game's clock had passed
before the first fight with 8 Badges, and 44% before 6 (TLS-156). If the owner later wants a question about late
bosses answered from a saved game, there is none to start from: each game's earlier states are gone.

## Expected outcome
The next play round leaves, for each game, one save in the game for each Badge it won, on the ROM it was played on,
kept in git with the game. Whether a game may ever start from one is the owner's decision after that round; nothing
here does it.

## Proposed change
- `playthrough.py`: in the look every 30 seconds, and once more when a session has ended, the launcher compares the
  Badges in `status.json` with the saves it has kept. For a new Badge it waits for the game's next save in the game
  (a `game.sav` written after the Badge was seen, and not being written at that moment) and copies it into
  `runs/NAME/badges/`. The name, or a small list beside the files, says the Badge, the play time and the sha1 of the
  ROM the game plays. A kept save is never written over. Two Badges between two saves in the game leave one save,
  and the list says so.
- `backup.py`: `save` copies the folder and writes over no file in it, `restore` brings it back, `prune` leaves it.
- Two edges of `backup.py save` that the reviews of TLS-133 left (TLS-156's Log): a saved game without a readable
  state is not written over by a run that cannot be shown to be the same game, as the script's own text already
  says; and a saved state without `started` (a save made by hand during a game's first session) does not make every
  later save of the same game be refused.
- `agents/players/README.md` and `docs/WORKFLOWS.md` say what is kept and that no game starts from it.

## Accepted when
- With stand-ins, and each shown to fail without the change: a game that wins three Badges in one session leaves
  three saves, each from after its Badge; a save from before the Badge is not taken for it; a second look, a second
  session and a restored game write over none of them; the ROM's sha1 stands with each.
- `backup.py save`, `restore` and `prune` on such a game: the folder is stored, comes back, and stays.
- The two edges behave as above, and every older refusal of `over_saved()` still stands (its tests unchanged).
- Nothing in the launcher, the fleet script or the job rules starts a game from a kept save.
- What a round of 18 and one of 126 games adds to the repository is measured on a real save file of
  `agents/saved_runs/` (packed by git) and stands in the Log.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-a.md.
- 2026-12-31, the orchestrator: size set to 'hard' (it was 'normal').
- 2026-12-31, orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: saving first. Build only the saving, so the next round leaves saved games behind; decide on starting from them after that round. [The option the owner chose, as it was put to them on Dec 30 for TLS-156, whose saving half this ticket is; answered at 19:50 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 30 is for exactly this half of TLS-156; the audit has ended (Dec 31, 12:01 UTC), so the hold on it is over
- 2026-12-31, orchestrator: For the builder: the two edges of `backup.py save` are described in the Log of TLS-156 (Dec 30). The seat is senior-coder, as `docs/HANDOFF.md` said for this half (size hard).
- 2026-12-31, orchestrator: assignee set to 'senior-coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built after the audit's end, in the same session, before the week's allowance starts again; lands on dev only
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 2ef09786636f9d052f09dbdc6c9df5412fe6a699: The changes since my first look hold: 214 tools checks pass (3 skipped), BadgeSaves passed in 8 runs, four beside each other, and both new tests fail when their change is taken out. The temporary name and the report comparison are settled. Nothing blocks a real session.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The growth the ticket asks for, measured by the builder with git pack-objects on the 126 stored saves: one save median 7.3 KB, largest 8.9 KB; at eight a game about 1.05 MB for 18 games (at most 1.3) and 7.4 MB for 126 (at most 9.0); packed together about 0.5 and 3.4 MB. The reviewer packed the 126 stored saves together: 467,512 bytes, about 3.7 KB each. A game that ends at Badge N usually has no save for Badge N: the next save in the game is what is kept. The builder saw one failure of the whole test file that it could not name (its log was gone); it did not come back in its three later runs, nor in the reviewer's.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 2ef09786636f9d052f09dbdc6c9df5412fe6a699: QA at 2ef09786: tools check 214 OK (4 skipped), orchestrator tests 888 OK, all 12 new tests fail on the old code, 126 stored saves parse with matching Badges. Nothing found that stops or spoils a normal session. Four notes.
- 2026-12-31, orchestrator: The line above: QA's own words. Its notes: a saved copy with a game.sav and no status.json (a save cut between the two copies) is refused for good, as the ticket asks; keep_badge's message can itself fail when the launcher's output cannot be written; a game from before this change gets a badges/list.json with empty rows when it is saved again; the guide's 'less than half once packed' is put right with DOC-056 (126 saves of different games packed together: 50.6% of their single sizes).
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
