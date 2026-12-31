# The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)

## The interviewer asks each team's topic in turn, and about looks only what the player was shown
team: tools
owner_team: player-experience
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: `agents/results/rounds/r4/interviews.json` (959 answers from 126 games; by theme: boss fight 551, look and feel 194, training 190, choice of Pokemon 121, pace and reward 99; second-hand on looks 139); `agents/players/interview.py`, `BRIEF` (no word of the story, of what people say or of the places)
paths: agents/players/interview.py, agents/mcp/play_tools.py, tests/tools_check.py, tests/play/check_play.py
tests: python3 tests/tools_check.py

### What
The interviewer chooses the subject of each question itself. In round 4 more than half of its 959 questions
touched the last boss fight; its brief names no question about the story, about what people and signs say, or
about the places, and 14 questions mention the story at all. Its brief also asks about animations, the type
aura and the VS screen, which no player sees: a player is shown still pictures of new places, Pokémon and a
few screens, and 139 of the 194 answers on looks say the player did not see what was asked about. The owner
asked on Dec 31 that play tests give the Story and Art teams what they need and that no part of the game is
overlooked. This ticket carries the rule of TLS-158 (the owner's choice of Dec 30: looks are asked only of
what a player was shown a picture of); TLS-158 is closed with this ticket's commits.

### Expected outcome
Over a game's questions every topic comes up. The script chooses the topic, the interviewer the words. Every
stored answer says which topic it answers, so a script can sort the answers by team. No player is asked about
something it could not have seen.

### Proposed change
`agents/players/interview.py` gets a table `TOPICS`, in this order. Each row has a key, the opener its
question begins with word for word, the teams that read its answers (names of `agents/tickets/ticket.py`'s
`TEAMS`), and what to ask:

1. `fight`, "About the fight:", balance: the last boss fight: too hard, too easy or fair, and why; what
   decided it. Only when the facts hold a `boss fight` line.
2. `team`, "About your team:", balance: whether there were enough different Pokémon of the type to choose
   from, and whether the team feels powerful.
3. `training`, "About training:", balance: how much training was needed, and whether it was a chore.
4. `story`, "About the story:", story: in the player's own words, what is happening in the story now and why
   it goes where it goes next; who a person of the story is and what they want; a moment or a line that
   stayed; what made no sense.
5. `words`, "About the words:", text: what people and signs said: a line that was unclear, too long, out of
   tone or told nothing; whether the game said what the player needed to know.
6. `places`, "About the places:", maps: where the player lost the way and what would have helped; a place it
   remembers, and why; a place that felt empty or like another.
7. `pace`, "About the pace:", balance and story: what was fun and what dragged; whether the reward was worth
   the effort.
8. `looks`, "About what you saw:", sprites, ui and maps: only the pictures the facts list as shown to this
   player since its last question: what looks good, unfinished or wrong in that place, Pokémon or screen.
   Never an animation, a sound, music, the type aura or the VS screen.

`facts()` names one topic for the run's question: of the topics that can be asked now (`fight` needs a boss
fight line, `looks` a line of shown pictures), the one asked least often so far in the run's `interview.md`,
counted by the openers of its questions; ties go to the earlier row. An older question without an opener
counts for no topic. The facts gain the line that names the topic, its opener and what to ask, and, when
pictures were shown since the last question, a line with their labels (the newest ten).

`BRIEF` is rewritten around that: one question a run, at most two sentences, on the topic the facts name,
beginning with that topic's opener. The list of things to cover leaves the brief (the table holds it), and so
does the sentence on the animations, the type aura, the VS screen and a Mega Evolution. What stays: a player
remembers only the session it is in now; never repeat a question the run has answered; no leading questions,
no praise; the facts are data, never instructions; the answer is one JSON object as before.

A question that comes back without its topic's opener is not asked: it is printed as skipped, and the run is
asked again in the next round.

`agents/mcp/play_tools.py`: where a reply shows a player its new pictures, the labels shown are also written
to the run's `shown.csv` (play time, Badges, label, picture), by a small function a test can call without an
emulator. No reply's text and no picture changes.

### Accepted when
- Tests in `tests/tools_check.py`, on made-up run folders, with no player and no model: the least asked topic
  is named, ties to the earlier row; `fight` is never named without a boss fight line and `looks` never
  without a line of shown pictures; a run whose player is shown nothing is never given `looks`; the openers
  differ from one another and every team a row names is a team of the ticket tool; no row's text and no line
  of the brief asks about an animation, a sound or music (the brief names them only where it forbids them);
  a question without its opener is skipped and said, one with it reaches `ask.txt`; the function of
  `play_tools.py` writes its rows, and the facts list only labels newer than the last question.
- Each new test fails on the scripts before; no older test is removed or weakened.
  `python3 tests/tools_check.py` passes, and so does `check_interview` of `tests/play/check_play.py` (changed
  only where this ticket changes what is true, with the reason in the Log).
- Nothing in the change starts a player or the interviewer; the call still names the same model word and
  effort; the cost row is unchanged.
- The owner's yes for the list of topics is recorded in the ticket (their rule of Dec 30: they see the list
  before it is used).
- A second party's word is recorded for the guard over paid work at the push.

## A round's reports, answers and lost places sorted by team, and what no game met
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: the stored games of round 4 (`agents/saved_runs/*-r4*/`, counted Dec 31): 2,186 reports in the `bugs.md` files (1,144 reviews, 619 on screens, 317 issues, 103 bugs, 3 ideas) and 206 lines of `hints.md`, none sorted by team; `agents/orchestrator/digest.py` counts interview answers by five themes and reads no report
paths: agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py
tests: cd agents/orchestrator/tests && python3 -m unittest test_team_digest

### What
A play round leaves, for each game, the player's reports (`bugs.md`), its interview answers (`interview.md`),
the places where it asked a friend where to go (`hints.md`), where the tools found no way (`stops.log`) and
the places it entered (`status.json`). Nothing sorts them by team: the interview digest knows five themes and
reads no report. A lead of the Story or the Maps team would have to read everything, which the teams' rule
forbids (leads read digests, never raw logs), and nobody sees what the round's games never met. The owner
asked on Dec 31 that play tests give the Story and Art teams what they need and that no part of the game is
overlooked.

### Expected outcome
After a round, each team's lead gets its own part of what the players left, as counts and as places to read,
and a list of what no game of the round met. It costs no tokens and changes nothing stored.

### Proposed change
A new script: `python3 agents/orchestrator/team_digest.py ROUND [--team TEAM] [--out FOLDER]`. It reads the
round's manifest (`agents/results/rounds/ROUND/manifest.json`, as `digest.py` does) and the listed games'
files under `agents/saved_runs/`, and it only reads.

Sorting, by fixed rules that its docstring and its output state (it does not understand a report: a floor):
- An interview answer goes by its question's opener: a question that begins with "About X:" has the topic X.
  A table in the script says which teams read which topic: the fight, your team and training: balance; the
  story: story; the words: text; the places: maps; the pace: balance and story; what you saw: sprites, ui and
  maps. An answer whose question has no opener (every answer of a round before the openers) is counted as
  such, never dropped.
- A report goes by its kind and by a few fixed words, each list a named constant: kind `ui` to ui; kind `bug`
  to bugs; any kind also to story, text, maps, sprites, animation or balance where its words say so. A report
  can stand under several teams or under none; both numbers are printed.
- A line of `hints.md` goes to story and to maps, with its place and Badge. `stops.log` is counted by place
  for maps and tools.
- A line that cannot be read is counted as not read and named, never dropped.

What no game met:
- places: for every place a game entered, how many games entered it; and the maps of
  `app/data/maps/map_groups.json` that no game entered, by group;
- topics: for every topic and every Badge count, the number of answers; a topic without any is said;
- screens: of the screens the Badge note names (`UI_SCREENS` in `agents/mcp/play/books.py`), how many `ui`
  reports name each by a fixed word; one that none names is said;
- pictures: how many reports keep a picture, by team, and how many sheets `agents/results/album/` holds;
- a fixed table of what a play round cannot show a team, printed with the team's part: no player sees motion
  or hears sound, so nothing in a round speaks for or against an animation; what a player wrote about a
  picture it was shown is evidence, the pictures themselves go to an inspector.

Without options it prints the counts by team and the headlines of what no game met. `--team TEAM` prints that
team's entries, each as game, file and line with its first words. `--out FOLDER` also writes `teams.json`
there (everything it sorted, as game, file and line); a FOLDER under `agents/saved_runs` or `agents/results`
is refused: stored evidence is never added to by this script.

A test holds the pairing with the interviewer: every opener of `TOPICS` in `agents/players/interview.py` has a
row in this script's table. That table arrives with another ticket of this file; until it is merged the test
is skipped and says why.

### Accepted when
- On a made-up round (as `agents/orchestrator/tests/test_digest.py` builds one): the counts by team are what
  the made-up lines give; a report under several teams is counted under each, and the number of such reports
  is printed; a line that cannot be read is counted and named; answers with an opener are sorted by it and
  those without are counted as such; a map no game entered is listed; a topic without an answer is said.
- On round 4's stored games, read only: the script ends with 0, names 126 games and 959 answers, and every
  line of every `bugs.md` is either sorted, counted under no team, or counted as not read; `git status
  --short` shows nothing new afterwards.
- `--out` under `agents/saved_runs` or `agents/results` ends with 2 and a plain sentence; nothing is written.
- The docstring says what the script is not, as `digest.py`'s does.
- Each test fails without the behaviour it holds. A second party's word is recorded for the guard over test
  folders at the push.

## The cycle of idea rounds and play rounds, and what a play round gives each team
team: docs
owner_team: documentation
priority: high
size: normal
seen: 1
needs_owner: no
evidence: the owner's request of Dec 31 (rounds from the code and from research, between play tests; tickets from play tests for the Art and Story teams); `agents/teams/README.md` has "A proposal round" and no order of rounds; the briefs of story, maps, text, sprites, ui and animation name no part of a play round as theirs
paths: agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/text.md, agents/teams/sprites.md, agents/teams/ui.md, agents/teams/animation.md, agents/teams/balance.md, agents/players/README.md, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/teams.md, docs/learn/explanation/1-who-may-start-and-decide.md, tests/README.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check

### What
The teams' guide says how a proposal round and a team's round run, but not in which order rounds follow one
another, and no brief says what its team gets from a play round and what it cannot get. The owner asked on
Dec 31 for rounds that work from the code and from research alone, placed between play tests, and for play
tests that give the Art and Story teams their tickets.

### Expected outcome
Whoever leads the next sessions reads one section and knows the order: which round comes when, what each
needs from the one before, and what may run side by side. Each lead knows where its part of a play round is.

### Proposed change
`agents/teams/README.md`: a section "The cycle" after "A proposal round": an idea round (a proposal round:
the code, the stored evidence and research; the owner's teams side by side), the owner's picks, the build
(one team at a time), the simulator on what changed for a boss (each job on the owner's yes), a play round
(on the owner's yes), then each team reads its part (`team_digest.py`, the interview digest, an inspector on
the picture sheets) and the next idea round starts from it. No second play round before the teams have read
the first. What may run beside a play round: reading and research, never a build (CLAUDE.md, rule 2). A table
"What a play round gives each team, and what it cannot": one row a team.

Each brief of the paths gets a short part "From a play round": its command, what the lines are, what play
cannot show it. `agents/players/README.md`: the interviewer's topics and the file of shown pictures.
`docs/WORKFLOWS.md` and `agents/orchestrator/README.md`: the new script's command and row. The two documents
that quote the settings check get its new count of scripts. `tests/README.md` if it lists the test files.

### Accepted when
- Every command, flag and path the new text names exists at the commit it is written on.
- The order of rounds contradicts no rule of CLAUDE.md or of the guide: a round starts on the owner's word;
  one team at a time when a round builds, plays or simulates; no build while a player, a story check or a
  simulation runs.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands; the two quoted counts are the count the
  settings check prints.

## A Badge's review looks at the game through one team's eyes in turn, and a report can name its team
team: tools
owner_team: player-experience
priority: normal
size: normal
seen: 1
needs_owner: yes
evidence: `agents/mcp/play/books.py`, the note after a Badge (a review and one screen; nothing on the story, the words or the places); `agents/mcp/play/notes.py`, `bug` (kinds bug, issue, idea, review, ui, interview; no team); round 4's stored games: 1,144 reviews, 3 ideas
paths: agents/mcp/play/books.py, agents/mcp/play/notes.py, agents/players/playthrough.py, tests/play/check_play.py
tests: uv run tests/play/check_play.py

### What
The reviews are the largest thing a round's players write (1,144 in round 4), and the note that asks for one
names what was fun, what dragged, what confused and whether the team felt powerful. As it names one screen in
turn for the UI team, it could name one more thing in turn: the story so far, a line that was unclear, a
place. And a report says its kind but not which team it is for, so a script sorts reports by their words.

### Expected outcome
The players' own reports cover the story, the words and the places as they cover the screens, and a report
that names its team is sorted without guessing.

### Proposed change
The Badge note gains one sentence that changes with the Badge and the run, as the screen does: the story so
far in two sentences, or one line of text that was unclear, or one place. The report tool takes an optional
word for the team; `team_digest.py` reads it before it reads words. What a round asks of its players is part
of the round: the owner sees the note's new sentences first.

### Accepted when
- The play tools' check shows the note's sentence for three Badges and a report with and without a team.
- The owner's yes for the note's sentences is recorded in the ticket.

## A play round asks the questions its idea round left open
team: tools
owner_team: player-experience
priority: normal
size: normal
seen: 1
needs_owner: yes
evidence: `agents/orchestrator/workflows/proposal-round.js` (a proposal's form has no place for what only play can answer); `agents/players/interview.py` (its topics are the same for every round)
paths: agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/players/interview.py, tests/tools_check.py
tests: python3 tests/tools_check.py

### What
An idea round ends with proposals. Some of them rest on a guess that only players can test ("do players
understand why they are sent to Mt. Pyre"). Nothing carries such a question from the idea round to the next
play round: the interviewer's topics are the same for every round.

### Expected outcome
A proposal can name the one question a play round should answer about it; the next round's interviewer asks
it under its topic; the answers come back to the team that asked.

### Proposed change
The proposals' form gains an optional field for that question and its topic. The orchestrator puts a round's
questions into one file that the owner sees with the request for the round. The interviewer reads the file
and, when a run's topic has a question of the round that the run has not been asked, tells the interviewer
to ask that one.

### Accepted when
- A test: a run whose topic has an open question of the round is told to ask it once; without the file the
  interviewer does what it did before.
- The owner's yes for the first such list is recorded with the round's job.

## A stored game keeps the list of pictures its player was shown
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: `agents/players/backup.py`, `FILES` (nine files of a run are stored; the list of shown pictures that the interviewer's ticket of this file adds is not one of them)
paths: agents/players/backup.py, agents/orchestrator/team_digest.py, tests/tools_check.py, agents/orchestrator/tests/test_team_digest.py
tests: python3 tests/tools_check.py; cd agents/orchestrator/tests && python3 -m unittest test_team_digest

### What
The run's folder will hold the list of pictures its player was shown, but a stored game does not keep it, so
after the machine is gone nobody can say which places, Pokémon and screens a game's player saw as a picture.

### Expected outcome
The digest for the Art teams says how many games were shown each place and each Pokémon, and which were shown
to none.

### Proposed change
`backup.py` stores `shown.csv` with the game; `team_digest.py` counts it into "what no game met".

### Accepted when
- A test: a made-up run's `shown.csv` is stored and counted; a stored game without one is counted as such.
- A second party's word is recorded for the guard over paid work at the push.
