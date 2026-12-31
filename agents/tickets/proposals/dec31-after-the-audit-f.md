# The orchestrator, Dec 31, from QA of TLS-285, TLS-283, TLS-240 and TLS-226

Two that today's tickets left behind.

## A change to the trainers, the species or the maps runs the tests that read them
team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: yes
evidence: agents/config/test-routing.yaml; agents/orchestrator/tests/test_level_curve.py, agents/orchestrator/tests/test_map_sketch.py, agents/orchestrator/tests/test_map_check.py and agents/orchestrator/tests/test_map_table.py read the game's own files; QA of TLS-285 (its Log, Dec 31): for app/src/data/trainers.party and a species file the push gate names docs, evidence, tickets, sets, build, unit-tests, smoke and story, and not these tests
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_pre_push.py"

### What
Four test files of the orchestrator's folder read the game's real trainers, species and maps: the level curve and the three map scripts. A
push that changes those files of the game does not run them. A Leader moved by more than five levels, a species with another experience
yield, or a map whose walls change would pass its own push, and the next, unrelated push of a tool would fail on it. The longer campaign
changes just these files.

### Expected outcome
The push that changes the trainers, the species or a map is the one that shows what the tests say about it. A figure that is meant to change
is changed in the same work, with the reviewer's word.

### Proposed change
One rule more in the routing file: app/src/data/trainers.party, app/src/data/pokemon/**, app/data/maps/** and app/data/layouts/** also ask
the orchestrator's tests. It adds eight to sixteen minutes to such a push, which already asks the story check (an hour and more). As second
way, if that is too long: a check of its own that runs only those four files (under half a minute).

### Accepted when
- `python3 agents/orchestrator/pre_push.py --list` names the tests for a change to each of the four places, and no more than today for any other.
- The table in docs/WORKFLOWS.md says so.

## Two leftovers of a broken start: a mistaken start's session logs after a restore, and a half-written table
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/players/backup.py (restore copies the saved session logs over the run's folder of sessions and leaves higher-numbered ones of the mistaken start; save then stores them with the restored game); agents/players/playthrough.py (report writes agents/results/.playthrough_runs.csv.PID first); QA of TLS-240 and TLS-226 (their Logs, Dec 31)
paths: agents/players/backup.py, .gitignore, tests/tools_check.py
tests: python3 tests/tools_check.py

### What
A game started anew by mistake and then restored keeps the mistaken start's session logs where their numbers are higher than the restored
game's. The next save stores them with the restored game, so its record of sessions holds some that are not its own. And a launcher that is
killed while it writes the table of games leaves a file beside it that git does not ignore, so it can be committed by mistake.

### Expected outcome
A restored game's folder of sessions holds that game's sessions only. A half-written table never gets into a commit.

### Proposed change
restore moves the run's own session logs aside, into a folder beside it that says so, before it copies the saved ones; nothing is deleted.
One line more in .gitignore for the table's temporary name.

### Accepted when
- A test: a mistaken start with three sessions, a restore of a game with one, then a save: the saved game holds one session, and the three lie in the folder set aside.
- `git check-ignore` names the table's temporary file.
