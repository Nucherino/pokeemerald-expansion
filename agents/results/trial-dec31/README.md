# The trial of Dec 31, 2026: three short games by real players

The owner's yes (ticket TLS-286): three games of three types on one cloud machine, only to the 2nd Badge, all three on Haiku at
high effort, each limited to 2.5 million tokens, valid that day only. It was asked for one reason: the play test tools had been
changed by the audit and never been used by a real player. Written by the orchestrator from the files beside this page.

**In short: starting, playing, stopping, saving and collecting work. The paid interviewer asked nobody anything, because the
games were over before its first look.** A small play test can be planned on these tools; ticket TLS-291 comes first.

## The games

| Game | Temper, way of travel | Real time | Hours played | Sessions | Weighted tokens | Battles (wild) | Trainers beaten | Trainer fights lost | Badges |
|---|---|---|---|---|---|---|---|---|---|
| Steel, Tinkatink | explorer, explorer | 14:23 to 14:37 | 1.69 | 4 | 565,943 | 93 (59) | 37 | 1: the rival in Rustboro | 2 |
| Fairy, Togepi | story, flyer | 14:23 to 14:39 | 1.92 | 5 | 666,390 | 82 (48) | 37 | 2: the rival on Route 103, Allen | 2 |
| Fighting, Riolu | explorer, explorer | 14:23 to 14:35 | 1.21 | 4 | 502,048 | 52 (15) | 37 | 2: Roxanne, Johnson | 2 |

Together 1.73 million weighted tokens, 0.17 dollars by the client's own figure, which is no bill. The cloud session that looked
after the machine used another 0.32 million, the interviewer none. For comparison: round 4's whole games averaged 5.2 million
on Haiku (108 games, 11 to 12 hours played) and 2.4 million on Sonnet (18 games), by `agents/results/playthrough_runs.csv`.

## What was shown to work

- **Starting.** The play line started the one authorized job, with the settings the owner had approved, and nothing else.
- **Ending.** Each game ended by itself at the 2nd Badge, far below its token limit. Thirteen sessions of at most 40 turns or so followed one
  another from the save and the player's notes, and no game lost its thread.
- **Recording.** Every game names its start, end, commit, ROM, model, effort and tokens; its tokens are the sum of its session
  logs (added up again for all three).
- **Saving.** The games were pushed 15 minutes after the start and again at the end.
- **Collecting.** In another checkout the three games came back from the machine's branch (`backup.py restore`), the table was
  made (`playthrough.py --report`), and with a `round.json` written for it `aggregate.py` called the round complete and
  comparable; `digest.py` and `team_digest.py` sorted its nine reports and two calls for help by team.
- **The questions at a Badge.** The note at a Badge asks for a review, a screen and one question of a team. Two of the three
  players answered: four reviews, one of a screen, one answer for the Maps team that names its team.

## What did not work, or was not shown

| What | Ticket |
|---|---|
| **No interview.** `interview.py` looks once at the start, when nobody has anything to tell, and then every 20 minutes. The games took 12 to 16 minutes. The eight topics, a round's own questions (TLS-264) and the interviewer's cost are therefore still shown with stand-ins only | TLS-291 |
| **The save of the last Badge is missing.** The game stops at the moment the end Badge is won, before the player saves: each `badges.json` names a save for Badge 1 and none for Badge 2 | TLS-292 |
| **One of three games gave no review at all.** The Fairy player passed over the note at Badge 1, and its last session had used its 40 turns when it won Badge 2, so nobody was there to answer the closing question | TLS-292 |
| **`keep.log` holds a git error**: the machine's clone knew only its own branch, and `keep.sh` looks for the author of the last commit of `origin/master`. Its commits were made all the same, each under the name of the commit before it: the first backup got the project's author that way, and the last one, made after a commit of the machine's own session, got that session's. So the files were stored here by content and the branch was not merged | TLS-293 |

Known and as designed: a machine lost in the first 15 minutes would have taken these games with it; `slot` and `session_title`
are unknown for a machine that is no slot of the pool; the tables made on the machine hold only its own games and are not merged.

## What the players said of the game

Three voices, so no finding stands on them alone; the reports are in each game's `reports.md`.

- **The boat.** Two of three found it hard to see that Mr. Briney's cottage is the way on: the story says "go to Dewford", the
  boat cannot be reached on foot before he has been spoken to, and nothing says so. The scene itself was liked by both. One
  player's `interact` led it round the room and never began the talk; `go` to the same person did (TLS-296).
- **The Professor's aide** offers a trade that needs three Pokémon of other types, which a run of one type hardly catches
  (Steel, Fairy). And there are two of them: the quest log promised the Fairy player a free Pokémon from the aide in Petalburg's
  Center, but it had walked on to Rustboro, asked the aide there, heard of the trade, called the log misleading and went
  into the first Gym without the gift.
- **Fairy's start** is hard: Togepi lost its first fight against the rival at level 5 against 3, and at level 10 it lost to two
  Pokémon of level 4 and 3.
- **A team of one is thin.** Riolu alone lost to Roxanne once and beat her with Metal Claw at the second try.
- **The Pokédex**: the page of a Pokémon only seen is empty, and the dots on the area map have no words.
- Liked: Steel against Roxanne, the Gym about the book, Peeko and the boat, the call from Dad. Scores: 8 and 6 (Steel), 8 and 6
  (Fighting).

One report is no fault of the game: Metal Claw is shown as Steel and is Steel; "FIGHTING against ROCK" is what a person in the Gym
says.

## The files

`machine.md`: the machine's own page. A folder a game: `journal.md` (its notes), `reports.md` (what it reported; `bugs.md` in the
game's folder), `hints.md` (where it asked for help), `battles.csv`, `badges.json` and `status.json`. The saved games and the
session logs lie on the machine's branch only.
