# The orchestrator, Dec 31, 2026: what the trial of three real games showed, and the push gate's question on working papers

## The interviewer asks a short game too

team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: no
evidence: agents/results/trial-dec31/README.md (three games of 12 to 16 minutes, no question asked); agents/players/interview.py, main() (one look at the start, then one every EVERY minutes, 20 if not given); agents/players/fleet.sh (the play block takes EVERY out of the environment)
paths: agents/players/interview.py, tests/tools_check.py, agents/players/README.md, docs/WORKFLOWS.md
tests: python3 tests/tools_check.py

### What

The interviewer looks at the games once when it starts, when nobody has anything to tell, and then every 20 minutes. A game to the
2nd Badge takes 12 to 16 minutes, so in the trial of Dec 31 no player was asked anything. The owner wants every aspect of the game
heard from players, and wants short tests between the full ones.

### Expected outcome

Every game that has something to tell gets its first question soon after, short games too. A long game is asked as often as before.

### Proposed change

`interview.py` looks every minute, which costs nothing (it reads files), and pays for a call only when a game is due: a game's first
question as soon as it has something to tell (a boss fight, a Badge, 40 minutes of play), each later one at the earliest EVERY minutes
after that game's last. No topic, opener or word of the brief changes.

### Accepted when

- A test with made-up games and a made-up clock: a game that wins its first Badge after 6 minutes is asked within the next look; the
  same game is not asked again before EVERY minutes have gone, whatever happens in it.
- With nothing to tell, any number of looks starts no call.
- `git diff` shows TOPICS and BRIEF unchanged; the players' guide says how often a game is asked.

## A game that ends at its end Badge leaves the save of that Badge and its closing review

team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/trial-dec31/README.md (three `badges.json` without a save for Badge 2; the Fairy game without a review); agents/mcp/play/books.py (the state turns to done as the Badge is won); agents/players/playthrough.py, keep_badge() and session()
paths: agents/mcp/play/books.py, agents/players/playthrough.py, tests/tools_check.py, tests/play/check_play.py, agents/players/README.md
tests: python3 tests/tools_check.py; uv run tests/play/check_play.py

### What

A job can end its games at a Badge. The game then stops at the moment the Badge is won: the newest save is from before it, and a session
that has no turn left gives no closing review. The two things a short test is for, the state at its end and the player's opinion of it, can
both be missing.

### Expected outcome

A game that ended at its end Badge has a save that holds it, and a review.

### Proposed change

The closing note asks for `save` first and then for the review. Where a game is over and no review followed its last Badge, the launcher starts
one closing session of a few turns that saves, reviews and writes the last note, inside the game's token limit.

### Accepted when

- With stand-ins: a game whose session ends as it wins its end Badge gets one closing session and no second one; a game that has its review
  gets none; `badges.json` names a save for the end Badge.
- A game that reaches the Hall of Fame ends as before.

## The keeper of a play machine finds the author where the clone holds only its own branch

team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/results/trial-dec31/machine.md, section (d) ("fatal: ambiguous argument 'origin/master'"); agents/players/keep.sh, the line with --author
paths: agents/players/keep.sh, agents/players/fleet_machine.md, tests/tools_check.py
tests: python3 tests/tools_check.py

### What

`keep.sh` takes the author of its commits from the last commit of `origin/master`. A cloud machine that was started on one branch has no such
name in its clone; the look-up fails with an error in `keep.log`, and only the machine's own settings decide whose name the backup carries.

### Expected outcome

The backups carry the project's author on every machine, and `keep.log` holds no error for it.

### Proposed change

`keep.sh` takes the author from `origin/master` where it is there, else from the commit the machine's branch began at; the machine's brief says the
same for a commit the session makes itself.

### Accepted when

- A test with a clone that holds one branch only: the backup's commit has the project's author, and nothing is written to the error output.

## A round's working papers ask only the quick checks

team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: agents/config/test-routing.yaml (`agents/work/` is named for Markdown pages only); on Dec 31 a list in `agents/work/ideas-1/` made the landing ask all 19 checks, the story check too, until it was turned into a page
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py

### What

A running round keeps its papers in `agents/work/`. Its Markdown pages ask four quick checks at a push; a list, a picture or a plan beside them
(`.csv`, `.png`, `.txt`) is a path the table does not know, so it asks every check, the long story check too. Nothing in that folder reaches the game.

### Expected outcome

A round's lists and pictures reach `dev` in minutes, so that nothing of a round is lost with a machine.

### Proposed change

One line in the table: every file under `agents/work/` asks what its Markdown pages ask. It loosens the gate's table, so the owner says yes first and a
second party gives its word.

### Accepted when

- `pre_push.py --list` for a commit that adds a list and a picture under `agents/work/` names the four quick checks and no other.
- A file one folder higher still asks every check.
