# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.


**Now (Dec 27, late): the owner's picks are all built and in `dev`; next the bugs-only round, then the release.** Read
this block first.
- Built since `master` at `68bd250a39`: the sprites, 19 animations and six screens; the mentor after a lost Gym fight
  and no money lost to a boss (TXT-012, BAL-017); balance B1 to B8 with the thin types' early Pokémon and the
  Petalburg gift (BAL-006, 009, 010, 012 to 016); the aura (UI-027, with the tag battle fix); bosses' lines and VS
  screens (TXT-024); the Mega practice fight (TXT-025); the one that beat you (TXT-026); hits you can feel and the
  music at a boss's last Pokémon (ANI-030); the Repel fix and the players' tools (BUG-012, TLS-062, 065, 069, 070,
  072, 073).
- `master` has all of it (Dec 27, late). The whole set by hand before the push: unit tests 5794 passed and 0 failed,
  smoke 55 of 55, rich palettes, sets, documents 0 missing, the three tool checks, and the story check 18 of 18 types
  clean (nine on the final build, nine on the build just before the aura's tag battle fix).
- The owner's order from here: the owner deletes the old branches (54 on GitHub: `claude/all54-*`, `claude/r2x54-*`,
  `claude/r3x54-*` and this session's);
  **one more round of play testers, for bugs only** (the owner's word is given: start it when `master` is updated;
  afterwards only the bugs and tools leads read it); then the release patch (REL-001), on the owner's word.
- The owner's answers of Dec 27: Keen Eye and Intimidate stay as they are for the walking wild Pokémon; the showcase
  text names the aura, the bosses that talk back, the practice fight and Petalburg's gift. Theirs to change if they
  wish: the wording of the 133 bosses' lines, the 36 practice-fight lines and the 16 revenge lines (the builders').
- Not checked by anyone: how ANI-030's tracks and the revenge fanfare sound; a link battle with the aura; Maxie,
  Archie and the League in a real fight for TXT-026 (unit tests only). The showcase page is updated with the new data and text; `showcase/look.png` shows the look
  before the aura: retake it.
- TLS-068 stays approved: the Route 118 stall was not reproduced.
- Faults of the checks found on a loaded machine, both put right in `tests/play/story_check.py`: a midnight of the
  game's clock in the once-a-day steps, and a type menu that took its keys too early (a Poison run played as Normal).
- GitHub's automatic checks are off, so the whole set is run by hand before `dev` goes to `master`. One command may
  run two hours at most here; with three builders on the machine every check takes about three times as long, so
  the story check for all 18 types is run in two halves.


## A round of play testers

Only on the owner's word. **The fourth round runs now (started Dec 27 on the owner's word), on the build of `master`:**
126 games at once. The owner asked for a machine a game, but only about 19 cloud sessions run at one time (the 20th
start was refused), so each of 18 machines plays its type's seven games: each starter by Haiku at high effort as an
explorer (tag `r4e`) and as a flyer (tag `r4f`), and one game by Sonnet at low effort (tag `r4s`; starter = the type's
place in the menu modulo 3, explorer on even places, flyer on odd). Sessions are titled `r4e TYPE 0: explorer` (they
were started for one game), branches `claude/r4e-TYPE-0`, games `TYPE-average-N-TAG`. A machine's three lines
(`fleet_machine.md`, "A machine with several start lines"):
`TYPES="TYPE" MODEL=haiku EFFORT=high TAG=r4e LEVELS=average STARTERS="0 1 2" J=3 TRAVEL=explorer HOLD_FIVE=0.85 HOLD_WEEK=0.80 sh agents/players/fleet.sh play`,
the same with `TAG=r4f TRAVEL=flyer`, and
`TYPES="TYPE" MODEL=sonnet EFFORT=low TAG=r4s LEVELS=average STARTERS="N" J=1 TRAVEL=explorer` (or `flyer`) with the same holds.
The machines send no message at the end (only when something is broken): the round is collected from the branches.
From about an hour in, one Sonnet interviewer a machine (`agents/players/interview.py`, TLS-074, the owner's wish) asks
each player a question every 20 minutes or so; the answers are in each game's `interview.md`, the cost in
`interview_cost.csv` among each machine's results. At the end a few Sonnet agents compare the answers with what players say online.
Afterwards every team's lead reads it, but the patch is due the same day: the owner is shown only tickets and ideas
with a large payoff for the player. The three rounds before it (`all54`,
`r2x54`, `r3x54`) were every type with each of its three starters, whole games from the first step, by Haiku at high
effort, level `average`; their tables are in `agents/results` and their rows in `agents/results/rounds.md`.

- One cloud session a type, titled `TAG TYPE: three starters`, on its own branch `claude/TAG-TYPE` (type in lower
  case). Each follows `agents/players/fleet_machine.md` with this line (`TRAVEL=mixed` gives explorers and flyers; the
  difficulty figure is the mean of the two):
  `TYPES="TYPE" MODEL=haiku EFFORT=high TAG=TAG LEVELS=average STARTERS="0 1 2" J=3 HOLD_FIVE=0.85 HOLD_WEEK=0.80 TRAVEL=mixed sh agents/players/fleet.sh play`
- Its keeper pushes saved games and report files every 15 minutes, and it sends one message when its three games have
  ended (about three hours). Games wait by themselves when the plan's five-hour window is 85% used or the week 80%. A
  machine may wait for the owner to approve its start line.
- Do not rebuild the ROM on a machine whose games run. Tool fixes reach running games without a restart:
  `git checkout origin/master -- agents/mcp/play agents/mcp/play_tools.py agents/players/playthrough.py`, no rebuild
  (a game gets them at its next session).
- Collect into a working branch, one machine at a time: `git fetch origin claude/TAG-TYPE`; copy its
  `agents/saved_runs/TYPE-average-N-TAG` without `sessions/` into `agents/saved_runs`, the `sessions/` into
  `agents/runs/NAME.sessions` (remove `agents/runs/NAME` first if it was restored before) and its album into an
  untracked folder for inspectors. Then `uv run agents/players/backup.py restore`,
  `python3 agents/players/bosses.py TAG --no-fetch` (commit its two files),
  `uv run agents/players/playthrough.py --report` and `python3 agents/players/moves.py TAG`.
- Then one `team-lead` per team, reading digests only, album sheets and screen sheets to inspectors, tickets through
  `ticket.py` (check `agents/teams/known_not_faults.md` first), the round's row in `agents/results/rounds.md`, the
  owner's list of tickets marked **Owner**, and the machines' sessions archived (the owner deletes the branches).

## A lost machine

Set it up as `docs/WORKFLOWS.md`, "Set up a machine", says. A fleet machine that is lost: start a new session on the
same branch with the same line, `uv run agents/players/backup.py restore` first; the launcher takes up the saved games.

## Release

`docs/WORKFLOWS.md`, "Release", and `agents/teams/release.md` (ticket REL-001). Only on the owner's word.

## Where things are

- `dev` and `master` are the lasting branches; every commit has the owner as author. No pull request unless the owner
  asks. Other branches on GitHub are the owner's to delete (a session may not: 403).
- `agents/saved_runs` holds the last round's games only (`r3x54`, without pictures and talk). Earlier rounds' games and
  old diaries are in git history (`ebd52c087e`, `79a0751049`).
- The cloud environment's setup script must name the paths as they are (`agents/mcp/cloud_setup.sh` is the copy to
  compare).
- How a fleet of machines is run: `agents/players/fleet.sh`, `batch.sh`, one branch a machine. Keep a machine awake by
  waiting on the process id.
- After any move of files: `python3 tests/docs_check.py`.

## The owner's standing words

- The goal of a round: every type with every starter through the whole game; every bug, visual ones too, and
  suggestions; agents as close to a human player as possible for the fewest tokens.
- Bugs and tool faults are fixed without asking. Screens, sprites and animations: alternatives as pictures for the
  owner to pick, and none is on `dev` before the yes. Sprite alternatives are drawn for any Pokémon a player calls
  dull. Balance: the owner decides, from the tracker's numbers.

## Traps

- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`) and, where it sets
  `CLAUDE_AUTO_BACKGROUND_TASKS`, moves one that takes 2 minutes to the background, with the next calls stuck behind
  it. `playthrough.py` changes both for its players (`CLIENT_ENV`); other clients of the tools need the same.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 8 minutes, `check_server.py` 1.
- To try a tool: `agents/players/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.

## Open with the owner

- `REL-001`, the first release patch, and the questions at the end of the first block above.
- Named before and never made a ticket: Winona as the late wall, two guardians that resist the player's own type.
- Known gap: battle animations are off in agent runs, so nobody sees those.
