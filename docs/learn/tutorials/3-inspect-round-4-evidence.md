# Lesson 3: inspect the evidence of round 4

Back to [the start page](../README.md) of these pages.

In a **round**, a team of AI agents (programs that an AI model drives) looks at one side of the game. Round 4
was a large play test: 126 games. A number taken from such games is worth only as much as what you know about
them: which games should exist, which do, and on which version of the game they were played. You read how this
project records that, including what it does not know. About fifteen minutes.

## What you need

- A clone of the repository (your own copy of the project's folder, made with Git, the program that keeps the
  history of a project's files).
- Linux with Python 3.10 or newer (the outputs here come from 3.13).
- A terminal in the top folder of the clone, with `git`, `ls`, `cat`, `grep`, `cut`, `sed` and `echo`.

You need no build of the game (a build makes the game's file from its sources) and no emulator (a program that
runs that file on a computer). Every command below only reads.

Words for this lesson: a **player** is an AI agent that plays the game as a person would; a **run** is one
player's game, with its save, notes and reports; **JSON** is a plain text format of names and values; a
**manifest** is a list of everything that belongs to one delivery, with the state of each item.

## Step 1: the folder of the round

```
ls agents/results/rounds/r4/
```

```
interviews.json
manifest.json
round.json
```

`round.json` says what was planned, and `manifest.json` says what was found. (`interviews.json` counts what the
players answered and is not part of this lesson.)

## Step 2: the plan

```
cat agents/results/rounds/r4/round.json
```

Long lines are cut with `...`, and the line about AI models is left out, also with `...`.

```
{
 "round": "r4",
 "about": "Round 4 (Dec 27): the last look before the release. This description was written afterwards, ...
 "games": {"r4e": "every type with every starter", "r4f": "every type with every starter", "r4s": ...
 "jobs": [],
 "recorded": {
  "commit": "unknown",
  "rom_sha1": "unknown",
  "build": "unknown",
  "simulator": "unknown",
  ...
  "dates": "agents/results/rounds.md: Dec 27; no game records its start or its end",
  "machines": "agents/results/rounds.md: 126 players on 18 machines; which game ran on which machine is ...
 }
}
```

`games` groups the plan by tag (a short label that ends each game's name). The game has 18 types of Pokémon and,
for each, three **starters** (the Pokémon a player begins with), so "every type with every starter" is 54 games,
twice, and "one game a type" is 18 more: 126. A **job** is a piece of scripted work that a round plans beside its
games; `jobs` is empty: this round planned none.

`recorded` holds facts about the round as a whole:

- `commit`: the saved version of the project, named by an id.
- `rom_sha1`: a fingerprint of the **ROM**, the game's file. `sha1` is a method that turns any file into a short
  text; a different file gives a different text.
- These are `unknown`, and so are `build` and `simulator`, the entries for the build and for the **simulator**
  (a tool that fights boss battles inside the game by itself, without AI). Read the line `about`: this plan was
  written after the round.

## Step 3: what the project's book of rounds says

```
grep '^| Dec 27 |' agents/results/rounds.md | cut -d'|' -f2,3
```

```
 Dec 27 | all (126 games, tags `r4e`, `r4f`, `r4s`), then the owner's picks from it 
```

`rounds.md` has a table with a row for each round, and for some work that was no round, with its cost. `grep`
prints the lines of a file that match a pattern; `^` means the start of a line. The `|` outside the quotes is a
**pipe**: it hands what `grep` prints to `cut`, which keeps only the date and the team's column here. The
**owner** in it is the person who decides what the game should be.

## Step 4: check the evidence

```
python3 agents/orchestrator/aggregate.py r4 --check
echo $?
```

```
round r4: complete: yes; comparable: unknown
games: 126 of 126 planned found, 0 missing, 0 failed or without their files; 959 interview answers, 2186 pictures
jobs: 0 planned, 0 missing, 0 failed
GAP: no game of the round records its commit, rom_sha1, model, effort, temper, slot, session_title, started, ...
GAP: the round's commit is unknown
GAP: the round's rom_sha1 is unknown
GAP: the round's build is unknown
GAP: the round's simulator is unknown
GAP: not shown comparable: whether every game and job ran on one commit and one ROM is not recorded
1
```

With `--check` the script collects the evidence and writes nothing. Line by line:

- `complete: yes`: every planned game and job is there and finished, each game has the files it must have, and
  the script found nothing that cannot be right (a fault).
- `comparable: unknown`: comparable would mean that all games are shown to be of one commit and one ROM. Two
  versions of the game can differ in a boss's level, and then an average over both means little.
- The `games` and `jobs` lines count what was planned and what is there.
- Each `GAP` line says what is not known. The first five name facts that no file records. The last is what
  follows from them: the games are not shown to be of one version.
- Among the facts of the first: `model` is the AI model that played, `effort` how hard it was set to think,
  `temper` the kind of person it was told to be, `slot` the number of its rented machine, and `session_title` the
  name of its **session** (one running agent, from start to end).
- `1` is the **exit code**: the number a program leaves behind when it ends, where 0 means passed. This check
  passes only for a round that is complete and shown comparable. Round 4 is not, and the answer says so.

## Step 5: one game in the manifest

```
sed -n '/"name": "bug-average-0-r4e"/,/"ended"/p' agents/results/rounds/r4/manifest.json
```

```
   "name": "bug-average-0-r4e",
   "type": "BUG",
   "skill": "average",
   "starter": 0,
   "tag": "r4e",
   "state": "done",
   "why": "",
   "badges": 8,
   "travel": "explorer",
   "commit": "unknown",
   "rom_sha1": "unknown",
   "model": "unknown",
   "effort": "unknown",
   "temper": "unknown",
   "slot": "unknown",
   "session_title": "unknown",
   "started": "unknown",
   "ended": "unknown",
```

(`sed -n` with two patterns prints from the line that matches the first to the line that matches the second.)
The upper lines come from the game's folder name and its own files. The lower ones, from `commit` down, are
facts about how the game was played: nobody wrote them down at the time.

## Step 6: why it says "unknown"

Look at the file a game keeps about itself, then count the word in the manifest:

```
grep -c '"commit"' agents/saved_runs/bug-average-0-r4e/status.json
grep -c '"commit": "unknown"' agents/results/rounds/r4/manifest.json
```

```
0
127
```

`grep -c` counts the lines that match. The game's `status.json` has no commit at all. The manifest says so 127
times: once for each of the 126 games and once for the round.

The script could leave the field out, or fill in the version that is current today. A reader could not tell a
left-out field from one that nobody needed, and a filled-in one would be a guess that looks like a fact. With the
word `unknown`, the hole can be seen, counted and tested. Tests in `agents/orchestrator/tests/test_aggregate.py`
hold this: `test_every_stored_game_and_nothing_guessed` and
`test_the_committed_manifest_is_what_the_stored_files_say_now`.

The tool that runs a player now writes these facts for every game it starts; see "Where the whole is".

## The form that writes (not part of this lesson)

Without `--check` the same script writes `manifest.json` anew. The orchestrator (the one AI session that runs the
project) does that, after it has collected a round:

```
python3 agents/orchestrator/aggregate.py ROUND
```

The test `test_the_committed_manifest_is_what_the_stored_files_say_now` shows that for round 4 the stored file
holds what the script reads today.

## If something looks different

A round that has no plan gets one line and another exit code:

```
python3 agents/orchestrator/aggregate.py r9 --check
echo $?
```

```
refused: agents/results/rounds/r9/round.json is missing or does not describe the round r9
2
```

- For a round that exists, lines may also begin with `MISSING`, `FAILED` or `FAULT`: a planned game or job is not
  there, did not finish or does not fit the plan, or a file holds what cannot be right. Report these lines to the
  orchestrator.
- Do not put a value into `round.json` or the manifest to make a `GAP` go away. A fact that was never recorded
  stays `unknown`.

## What you saw

The plan of round 4 names 126 games, and all 126 are there with their files. Which version of the game they were
played on is not recorded, so the round is complete but not shown comparable, and the check ends with 1. You
succeeded if you can say why that 1 is the right answer and not a broken script.

## Check that nothing changed

```
git status --short
```

It prints nothing. (`git status --short` lists every changed or new file, one a line.)

## Where the whole is

[`WORKFLOWS.md`](../../WORKFLOWS.md), section "A round's evidence", describes the two files, when a game or job
counts as done, and what is recorded for new games.
