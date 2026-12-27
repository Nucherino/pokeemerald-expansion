# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.


**Now (Dec 27): the owner's picks are built; what is left before the release.** Read this block first; the older
blocks below are history.
- In `dev`, checked on one combined build (unit tests 5785 passed and 0 failed, smoke 55 of 55, story check clean for
  Water, Fire, Grass, Dark and, on the balance build, Dragon, Fairy, Ice, Steel; the three tool checks; documents):
  the sprites, 19 animations and six screens; the mentor after a lost Gym fight and no money lost to a boss (TXT-012,
  BAL-017); balance B1 to B8 with the thin types' early Pokémon and the Petalburg gift (BAL-006, 009, 010, 012 to
  016); the aura (UI-027); bosses' lines and VS screens (TXT-024); the Mega practice fight (TXT-025); the Repel fix
  and the players' tools (BUG-012, TLS-062, 065, 069, 070, 072, 073).
- Being built, each on its own branch and worktree: `t/TXT-026` (the one that beat you; on top of TXT-024),
  `t/ANI-030` (hits you can feel, the music at a boss's last Pokémon; **a clip goes to the owner before `dev`**),
  `t/UI-027b` (the aura's looks that were not checked: a faint, dark backgrounds, a tag battle, the release build).
- The owner's order for what follows: everything into `dev`; finished tickets archived and old files cleaned up;
  the whole check set (the story check for all 18 types, in two halves); `dev` to `master`; the owner deletes the old
  branches; **one more round of play testers, for bugs only** (the owner's word is given: start it when `master` is
  updated); then the release patch (REL-001).
- Waiting for the owner: whether Keen Eye and Intimidate judge the walking wild Pokémon by the map's level, as the
  Repel now does (BUG-012's Log); the wording of the 133 bosses' lines and the 36 practice-fight lines is the
  builders' and theirs to change; the showcase's own wording (it says nothing yet of the aura, the VS screens, the
  practice fight or the Petalburg gift; its data is regenerated). `showcase/look.png` shows the look before the aura.
- TLS-068 stays approved: the Route 118 stall was not reproduced.
- The story check's once-a-day steps hold the game's day still: on a slow machine a midnight fell into them.
- GitHub's automatic checks are off, so the whole set is run by hand before `dev` goes to `master`. One command may
  run two hours at most here; with three builders on the machine every check takes about three times as long.
- `master` is at `68bd250a39` (Dec 26).


**Dec 24, late.** The repository was reorganised for readers: `app/` the game, `tests/` the checks, `agents/` the AI
teams and their tools, `docs/` every document. `README.md` is for players; `docs/` is for readers curious about the
agent teams. `CLAUDE.md` holds the rules, `docs/WORKFLOWS.md` every command, `docs/ARCHITECTURE.md` how the parts fit.
The base is frozen at pokeemerald-expansion 1.18.1. The night round's 18 games were played on the build before the last four game fixes.

What the reorganisation did, so nobody looks for what is gone:
- The hack's C code is in `app/src/monotype/`, its tables in `app/src/monotype/data/`. The players' tools are
  `agents/mcp/play_tools.py` (registers them) and the modules in `agents/mcp/play/`.
- The base's FireRed and LeafGreen maps (419 folders) were removed. Saved games: only the last round's
  (`agents/saved_runs`). Dated notes were taken out of the documents and the code's comments.
- `python3 tests/docs_check.py` fails when a document names a file that does not exist. Run it after any move.
- Everything removed is in git: old diaries, fleet result files, runs' pictures and talk, the base's tutorials at
  commit `79a0751049`; the earlier fleets' saved games at `ebd52c087e`.

The checks on the reorganised code, all on the same build: unit tests 5,730 passed and 0 failed, smoke 54 of 54, story
check 18 of 18 types clean, document check 0 missing paths. The release build and its smoke test passed one commit
earlier (only one text box changed after). `master` has this layout.

**The round of 54 games (started Dec 25, 22:36 UTC, on the owner's word; tag `all54`).** Running now. If this machine
is lost, carry on from here:
- What: every type with each of its three starters, 54 whole games from the first step, on the build of `master` at
  `132d0a2164` (the League and Juan made harder, the party screen, the new animations). Players: Haiku at high effort,
  level `average`, as in the night round. The games are to give new tickets to every team.
- Where: 18 cloud sessions, one a type, titled `all54 TYPE: three starters`, each on its own branch
  `claude/all54-TYPE` (lower case). Each follows `agents/players/fleet_machine.md`: it starts
  `TYPES="TYPE" MODEL=haiku EFFORT=high TAG=all54 LEVELS=average STARTERS="0 1 2" J=3 HOLD_FIVE=0.85 HOLD_WEEK=0.80 sh agents/players/fleet.sh play`,
  its keeper pushes saved games and report files every 15 minutes, and it sends one message when its three games
  have ended. Games wait by themselves when the plan's five-hour window is 85% used or the week 80%.
- A lost machine: start a new session on the same branch with the same line; the launcher takes up the saved games
  (`uv run agents/players/backup.py restore` first).
- Collecting, when the machines have reported: for each branch `git fetch origin claude/all54-TYPE` and
  `git checkout FETCH_HEAD -- agents/saved_runs agents/results` into a working branch, `backup.py restore`,
  `uv run agents/players/playthrough.py --report`. Then digests by type, one `team-lead` per team reading digests
  only (balance, bugs, ui, text, animation, sprites, docs, tools, release), album sheets and screen sheets to
  inspectors for the picture teams, tickets through `ticket.py`. Then the round's row in `agents/results/rounds.md`,
  the owner's list of tickets marked **Owner**, and the machines' sessions archived (the owner deletes the branches).
- Where the round stands (Dec 26): all 54 games are over, every one with 8 Badges, 50 champions; about 280M tokens
  of the small model. All 54 are collected on `dev` (saved games and books; the talk of the sessions is on the
  machines' branches and, restored, in `agents/runs/` here); the night round's saved games are dropped. The machines'
  album sheets are in `agents/results/album54/TYPE/` (not in git). The 18 machine sessions are idle and NOT
  archived: the owner was asked; their branches `claude/all54-TYPE` can go once they say so.
- What the leads found (all seven have reported; tickets are on the board):
  bugs: no fault of the game in 55 bug and 130 issue reports (what was checked is in
  `agents/teams/known_not_faults.md`). tools: `TLS-037` to `TLS-052`, ranked by games hit. balance: the digest
  `agents/results/balance_all54.md` and `BAL-006`, `BAL-009` to `BAL-015`, all the owner's. sprites: `SPR-003` (a
  suspected fault, Mimikyu) and twelve Pokémon's looks, `SPR-004` to `SPR-006`. ui: `UI-016`, `UI-017` (small
  faults) and six questions, `UI-009`, `UI-018` to `UI-022`. animation: `ANI-009` to `ANI-015` (the owner's) and
  `ANI-016` (Moonblast's blank field, a fault). text: `TXT-005` to `TXT-011` (clearer wording, built without
  asking) and `TXT-012` (a hint of a boss's matchup, the owner's).
- Pictures the owner has been sent and has not answered yet: the sprite alternatives
  (`python3 app/dev_scripts/monotype_sprite_looks.py --sheet OUT`; a pick is written with `--apply SPECIES VARIANT`)
  and the options for six screens (`app/dev_scripts/monotype_ui_options.py`). Also open with the owner: Juan (79%
  first try, target about 55), Wallace (92%, target 70-75), Brawly (48%), Tate & Liza (81%), the matchup hint
  (`TXT-012`), archiving the machines. Nothing of balance is simulated or built before their word.
- Built since round 1's leads reported, all on `master` (`9bbddcdc15`): every tool ticket `TLS-025` to `TLS-052`,
  `BUG-009`, `ANI-016`, the wording tickets `TXT-005` to `011` and `TXT-013`, `UI-016`, `UI-017`, `SPR-003`. A trip
  or a training now hands back after 90 seconds and a far trip flies first. New versions of Rock Slide, Bite and
  Rock Tomb (`ANI-009`, `010`, `015`) are on the branch `t/ANI-009` (kept safe in the session branch too): they wait
  for the owner's yes, move by move.
- The owner's word on Dec 26, before deciding anything of the above: two more rounds of 54 games (three starters
  of every type, the same players), one after the other, to gather more tickets. The first starts when the fixes in
  work (the wording tickets, the route finder's batch, `ANI-016`) are on `master`; the second when the first has
  finished and been collected (with whatever bug and tool fixes are on `master` by then). Tags `r2x54` and `r3x54`,
  branches `claude/TAG-TYPE`. The owner's open decisions wait for those numbers.
- Round 2 (`r2x54`) was started on Dec 26 at 05:35 UTC from master `3fce658ef0`: 18 cloud sessions titled
  `r2x54 TYPE: three starters`, tag `r2x54`, branches `claude/r2x54-TYPE`, three games each (the same players as
  `all54`). On board that `all54` did not have: the wording tickets `TXT-005` to `011`, the route finder's batch,
  `TLS-029`, `TLS-035`, `ANI-016`. Each machine sends one message when its three games are over and makes its own
  album sheets. Collect as `all54` was collected (`agents/players/README.md`); round 3 (`r3x54`) starts after that.
- Round 2 is over but for Normal (Dec 26, 10:00 UTC): 51 games collected on `dev`, 50 with 8 Badges; Normal's
  machine started late (09:33 UTC, after the owner approved its start line) and reports by itself. The leads read
  the first 48 games and filed 31 tickets: `TXT-014` to `020` (wording), `TLS-053` to `062` (tools), `BUG-010` (one
  suspected fault), `UI-023`, `UI-024` and `UI-010` again, `ANI-017` to `023`, `SPR-007` to `009`; the balance
  digest is `agents/results/balance_r2x54.md`. The finding that matters: since the far trips fly first, round 2's
  players flew 1,639 times (round 1: 126), beat about 40 fewer trainers a game, reached Juan two levels lower and
  lost many more Gym fights. Round 1 is an explorer, round 2 a flyer (`TLS-055`).
- The owner's word on that (Dec 26): round 3 plays half its games as explorers and half as flyers, and the mean of
  the two is the difficulty figure. And when round 2 is complete, one page like the night report: the open
  tickets, a pick for every balance ticket (both rounds weighed, and what players of Pokémon games generally say),
  every screen option drawn, sprite options, and a before-and-after GIF for each animation ticket. The page is built
  in the scratchpad (`r2/report/build.py`, not in the repository) and goes out as a private artifact.
- Round 3 (`r3x54`) was started on Dec 26 at 10:32 UTC from master `7ad8ef41e6`, on the owner's word ("run the
  round 3 for more tickets while the Normal type from round 2 runs, just skip the Normal type"): 17 cloud sessions
  titled `r3x54 TYPE: three starters`, tag `r3x54`, branches `claude/r3x54-TYPE`, 51 games, started with
  `TRAVEL=mixed` (25 explorers, 26 flyers; `playthrough.travel`, recorded in each game's `status.json`). Each
  machine reports to this session by itself when its three games end (about three hours). It does not hold the
  wording batch `TXT-014` to `020` (a game change, not on master at the start); tool fixes that land later are sent
  to the machines as in round 2 (`git checkout origin/master -- agents/mcp/play agents/mcp/play_tools.py
  agents/players/playthrough.py`, no rebuild).
- The owner's word after that (Dec 26): when all the games are in, the tickets filed and the art options drawn, one
  report to choose from in the morning; and fresh ideas beyond tuning, for "slight difficulty and a powerful
  feeling". Two agents wrote those: what players say about Pokémon games (thin: search summaries only) and 24
  ideas with costs (top five: bosses that speak in the fight, the ace's and your last Pokémon's flare, the mentor
  after a loss, an aura that grows with Badges, double experience after a boss loss). Both are in the scratchpad
  (`r2/ideas/`) and go into the page; none is built without the owner's yes.
- On master since round 3 started (`14d8a10209`, Dec 26, about 11:25 UTC): the wording batch `TXT-014` to `020`
  (a game change: round 3 plays without it), the tool batch `TLS-053`, `054`, `056` to `060`, and `TLS-063`: the
  players could not Mega Evolve in rounds 1 and 2 (no tool gave a stone to hold or picked Mega in battle), so those
  rounds' late win rates are players without a Mega. All 17 round-3 machines were told to take the tool fixes
  (17 messages delivered at about 11:25 UTC; a game gets them at its next session).
- Round 2 is complete (54 games, 53 with 8 Badges). Round 3 is complete too (51 games, all with 8 Badges). To collect
  a machine's games (they report by themselves when done; remove `agents/runs/NAME` first if it was restored before): fetch `claude/r3x54-TYPE`, copy its `agents/saved_runs/TYPE-average-N-r3x54`
  without `sessions/` into `agents/saved_runs`, the `sessions/` into `agents/runs/NAME.sessions`, its
  `agents/results/album` into `agents/results/album_r3/TYPE`, then `backup.py restore`, `bosses.py r3x54 --no-fetch`,
  `playthrough.py --report`, `moves.py r3x54`). The second tool batch (`TLS-061`, most of
  `TLS-062`, `BUG-010`: not a game fault, a wild Pokémon on a bridge) is on `master` (`2426325a89`) and was sent to
  the 17 machines at 12:38 UTC.
- Round 3's seven team leads are done (Dec 26): no game fault (`BUG-011` dropped: two wild battles in a row,
  each drawn right), nine tool tickets (`TLS-064` to `TLS-072`), three wording tickets (`TXT-021` to `TXT-023`),
  two screens (`UI-025`, `UI-026`), eight more Pokémon (`SPR-010`, `SPR-011`), the Mega Evolution sequence and five
  more moves (`ANI-024` to `ANI-029`), and the balance digest `agents/results/balance_r3x54.md` (three rounds
  pooled by kind of player). Drawn and on `dev`: sprite options for 32 Pokémon in `monotype_sprite_looks.py`, the
  option sheets of eleven screens in `app/dev_scripts/monotype_ui_options.py`.
- Given to the owner on Dec 26, 15:00 UTC: one report page (private, "Monotype: three rounds, your picks") with
  the three rounds' numbers, eight balance picks, eleven screen sheets, sprite options for 32 Pokémon, 23 clips
  (16 moves, the Mega sequence for both sides, five more moves), one wording pick and 17 ideas. **Waiting for the
  owner's picks; nothing of it is built.** Its builder lives in the session's scratch folder, not in the repository.
  The finding to keep in mind: the early game is short of Pokémon, not of levels (first tries at Roxanne: 49% with
  one or two Pokémon, 72% with three, 84% with four or more, at the same level; `agents/results/bosses_*.csv`).
- Animation proposals are never on `dev` before the owner's yes: 16 moves on `t/ANI-009`, `t/ANI-011`,
  `t/ANI-013`, the Mega sequence on `t/ANI-024`, five more moves on `t/ANI-025` (the last two both stand on
  `t/ANI-013` and both touch `app/README.md` and `battle_anim_scripts.s`); all are backed up on the session branch.
- In work when this was written: the wording batch `TXT-021` to `TXT-023` on `t/TXT-021`; tool fixes `TLS-064`,
  `TLS-068`, `TLS-067`, `TLS-066`, `TLS-071` on `t/TLS-064`. Round 3 is complete: 51 games, all with 8 Badges, collected by 16:10 UTC (the last one stood three game
  hours at New Mauville's locked door, the fault of `TLS-071`, and got through by itself).
- GitHub's checks do not run: Actions is switched off for the repository (the API says so; no run since Dec 25,
  23:22 UTC, and the two before it were red on the document check, put right in `tests/docs_check.py`). Switching
  it on is the owner's; until then the checks are run by hand here before `dev` goes to `master`.
- The owner's word for this round (Dec 25): keep the win rates against every boss, with the teams, levels and the
  training a loss cost (`python3 agents/players/bosses.py all54`, at every check; commit its two files). Bugs and
  tool faults that come up are fixed without asking. UI, sprites (a single Pokémon's too) and animations: draw
  alternatives as pictures for the owner to pick. Balance: the owner decides, from the tracker's numbers. Every
  player scores each stretch out of 10, 7 not allowed (in the tools since the commit after `81d0be3a4c`; earlier
  reviews of this round have a score out of 5 and are not counted).
- Two answers from the owner: about 20 minutes of training after a loss is fine (so Roxanne and Brawly as they
  stand are not a fault by that measure); sprite alternatives are drawn for any Pokémon a player calls dull, not
  only the common ones.
- The goal in the owner's words: slightly difficult but very fun. The player should feel powerful (the Pokémon to
  choose from, how they look, the battle animations); the enemies are powerful too, and that is what makes it hard.
- Do not rebuild the ROM on a machine whose games run. Tool fixes reach running games by a checkout of
  `agents/mcp/play` and `agents/mcp/play_tools.py` from `master`, no restart.

**The night round (Dec 25, 01:45 to about 09:00 UTC, on the owner's word).** If this machine is lost, carry on from here:
1. Done and on `master`: the twelve tickets of the owner's list (`BUG-001`, `BUG-002`, `BUG-003`, `TXT-001`, `TXT-002`,
   `UI-002`, `UI-003`, `UI-005`, `UI-007`, `UI-008`, `TLS-001`, `ANI-001`) and, from what the night's games reported,
   four game bugs (`BUG-004` to `BUG-007`) and seventeen tool faults (`TLS-006` to `TLS-022`).
2. The games (`BAL-001`, done): 18 fresh average games, one a type (Haiku, high effort, tag `night1`), on five cloud
   sessions named "night1 m1" to "m5", archived like the story-check session. All 18 beat the Champion with eight Badges, in 248 hours of
   play and 652 sessions: 99M tokens of the small model, about $10. Their saves and books are in
   `agents/saved_runs` (they replaced the round before), the tables in `agents/results`. The players' talk and
   pictures are only on the machines' branches `claude/night1-m1` … `m5`, which are the owner's to delete.
3. What the games reported: two digests (151 and 145 notes) made 27 tickets. Every bug and tool fault among them is
   fixed; screen, animation and sprite ideas are NOT merged: pictures for the owner.
4. Checks, all passed. The final game build (commit `83ce022d7d`, ROM `3efb5894080d`, with `BUG-006` and `BUG-007`)
   on a fresh cloud machine: unit tests 5,740 passed and 0 failed (18 known failing), smoke 55 of 55, story check
   with every scene 18 of 18 types clean. Later commits changed only tools, tests, tickets and documents. Tool
   checks (`tests/play/check_play.py`, thirteen steps) pass on it. No release build this round.
5. The owner's picks from the report (Dec 25, afternoon), all built, checked and on `master`: the party screen in
   two columns of three cards (`UI-001`, `UI-006`, `UI-011`); all six reworked animations (`ANI-002` to `ANI-007`);
   Norman's and the weather scientist's lines (`TXT-003`, `TXT-004`); the Pokédex "caught" counter, grey unvisited
   places on the maps, the quest header (`UI-014`, `UI-013`, `UI-012`); START skips the credits (`UI-015`); a thin
   rim in the team type's colour on your own Pokémon in battle (`SPR-001`). Checked per change: the hack's unit
   tests, smoke 55 of 55, the tool checks, the story check's new steps. The work branch
   `claude/intelligent-ride-by2f3m` now holds the same files as `master`; the looks' switch headers are gone.
6. Also on `master` from the picks: richer colours for every Pokémon by one rule (`SPR-002`, made at build time by
   `app/dev_scripts/monotype_rich_palettes.py`). The full unit run on that build: 5,744 passed, 0 failed (18 known
   failing). The showcase was updated with the new looks (screenshots, sprites in the richer colours, caption).
7. The last of the picks, a harder Juan and League (`BAL-008`), is on `master`, to the owner's targets set after the
   first runs: each Elite Four fight won about 80 times in 100, Wallace 70 to 75, Juan about 55. Simulated at the
   levels the night's players arrived with: Juan 56%, Sidney 77, Phoebe 76, Glacia 82, Drake 78, Wallace 75 (they
   were 85 to 96). Juan is two levels up with held items; Sidney, Phoebe and Drake have a sixth Pokémon, items and
   stronger moves; Glacia keeps her five and gains Lapras; Wallace is one level up. The ticket's Log has the numbers
   and how they were found (a balance lead was stopped when it overran; the proposal was pieced together from its
   fights). The showcase has the new teams.
8. `BUG-008`, found by the story check on that build and fixed: the Hall of Fame froze with an Egg in the party.
9. The checks moved to GitHub (`.github/workflows/ci.yml`; `docs/WORKFLOWS.md`, "The checks on GitHub"). Work lands
   on `dev`; a push of `dev` to `master` runs the unit tests, the smoke test, the tool checks, the release build and
   the story check with one machine per type, in about 25 minutes, from one build of the ROM.
10. After the picks (Dec 25, evening), on the owner's word: `ANI-008` (Bulldoze is now the smaller Earthquake; Pika
    Papow ends on its hit) and `TLS-023` (`screens.py battle` takes real battle pictures again). Still the owner's,
    without a ticket: Winona as the late wall, two guardians that resist the player's own type, Brawly.

## Where things are

- `dev` and `master` are the lasting branches; every commit has the owner as author. No pull request unless the owner asks.
  Other branches on GitHub are the owner's to delete (a session may not: 403).
- No machine plays now. The cloud sessions that played are archived; the last fleet's games (saves and books, without
  pictures and talk) are in `agents/saved_runs`, the tables made from all games in `agents/results`.
- The cloud environment's setup script must name the new paths (`agents/mcp/cloud_setup.sh` is the copy to compare).
- How a fleet of machines is run: `agents/players/fleet.sh`, `batch.sh`, one branch a machine. Keep a machine awake
  by waiting on the process id.

## The goal (user, Dec 23)

Play every type with every starter through the whole game (18 x 3 = 54 runs). Report every bug, **visual ones too**, to
a file, and suggestions that would make the game more enjoyable. Agents as close to a human player as possible for the
fewest tokens. The user asked whether to rent more machines and whether Sonnet at medium effort is the right player.

## Traps

- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`) and, where it sets
  `CLAUDE_AUTO_BACKGROUND_TASKS`, moves one that takes 2 minutes to the background, with the next calls stuck behind
  it. `playthrough.py` changes both for its players (`CLIENT_ENV`); other clients of the tools need the same.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 8 minutes, `check_server.py` 1; GitHub runs both on every push.
- To try a tool: `agents/players/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.
- The two pilot runs began before runs got their own hour of the day: all their outdoor pictures are at night.

## Open with the owner

- Decided Dec 25: Bloodmoon Ursaluna and Eternal Floette stay in the exchange list (`BAL-005`); `BAL-002`, `BAL-003`
  and `BAL-004` were archived without a change. Open: only `REL-001`, the first release patch.
- Every other ticket marked **Owner** on the board.
- Known gap: battle animations are off in agent runs, so nobody sees those.
