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


## A round of play testers

Only on the owner's word. The next one is for bugs only, on the build of `master`. The three before it (`all54`,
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
