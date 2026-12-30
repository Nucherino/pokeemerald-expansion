# The orchestrator, the audit of Dec 30: follow-ups from QA of TLS-167, TLS-135 and TLS-171

## The workflow's test says where its two readers still differ
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: QA of TLS-167 at 72fd07f1 (its Log, Dec 30) and the ticket's reviewer before it: a `run: |` whose first line is only spaces, more of them than the script's indent, and U+FFFE in a comment, are each refused by PyYAML and taken by the test's own reader; both differed before TLS-167 too
paths: agents/orchestrator/tests/test_ci.py
tests: python3 -m unittest agents/orchestrator/tests/test_ci.py

### What
The test of the GitHub workflow file reads the file with PyYAML where the package is there and with a reader
of its own where it is not. TLS-167 made the two agree on spaces and comments. QA found two shapes on which
they still differ: PyYAML refuses the file, the test's own reader takes it. Neither lets a shell text through
that the file does not show. The opening text of `test_ci.py` says the test "judges a line the same with and
without PyYAML", which is not true of these two. GitHub's checks are off and have never run.

### Expected outcome
The test gives one answer for a workflow file whether PyYAML is installed or not, or its opening text names the
shapes on which the answers differ.

### Proposed change
- The test's own reader refuses the two shapes as PyYAML does, each with a test that runs with and without the
  package; or, where that cannot be done in a few lines, the opening text names the shape and says which reader
  is the stricter.
- No existing test is changed or removed.

### Accepted when
- For both shapes the test gives the same answer with PyYAML and with it hidden, shown by tests that fail on the
  file as it is; or the opening text names what is left.
- `python3 -m unittest agents/orchestrator/tests/test_ci.py` passes with and without PyYAML.

## Three sentences about the settings check say what the check does
team: docs
owner_team: documentation
priority: low
size: small
seen: 2
needs_owner: no
evidence: QA of TLS-135 at eebcf072 (its Log, Dec 30): in made-up folders a model set in a script under `agents/sim/tests` or `agents/sim/calibration/tests` is a fault, while `agents/teams/README.md` says the check leaves out "the two folders of tests"; `python3 agents/orchestrator/check_config.py` prints three lines, and two pages show two
paths: agents/teams/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/ops/reference/teams.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py

### What
Three sentences written with TLS-135 are not exact:
- `agents/teams/README.md` says the settings check does not read "the two folders of tests". It leaves out
  `tests/` and `agents/orchestrator/tests/` only; the simulator's two test folders are read.
- The lesson "who may start and decide" and `docs/ops/reference/teams.md` show two of the lines the check
  prints. It prints three.

### Expected outcome
A reader who runs the check sees what the page shows, and knows which folders the check leaves out.

### Proposed change
- The guide names the two folders that are left out, as the script's own list has them.
- Both pages show the three lines as the command prints them on the repository, or say that a third line follows.

### Accepted when
- Each changed sentence is true of `agents/orchestrator/check_config.py` and of what the command prints.
- `python3 tests/docs_check.py` finds nothing.

## The settings check sees a model in a command or a skill file, and a second effort in a launcher
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-135 at eebcf072 (its Log, Dec 30), in made-up folders: `model:` or `effort:` in the head of `.claude/commands/x.md` or `.claude/skills/x/SKILL.md` gives 0 faults; `"--effort", "max"` added to `agents/players/interview.py` or `agents/players/playthrough.py` gives 0 faults; the repository holds no such file and no such line
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md
depends_on: TLS-175
tests: python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 agents/orchestrator/check_config.py

### What
Since TLS-135 the settings check faults a model or an effort that is set outside `agents/config/models.yaml`:
in the settings files and in a script that is no launcher. QA found two places it does not look:
- the head of a command file or a skill file under `.claude/`, where the client may read `model:` (not tried
  with the client; the repository has none);
- a launcher itself: the three launchers are compared with the table for the model and the effort they carry,
  and a second `--effort` or `--model` further down the same file is not counted.

### Expected outcome
The rule `seats` names every place in the repository where a model or an effort would be set beside the table,
or the teams guide says which places it does not see.

### Proposed change
- A `model:` or `effort:` in the head of a file under `.claude/commands/` or `.claude/skills/` is a fault of the
  rule `seats`, as it is in a settings file.
- In a launcher, a model or an effort flag beyond the one the table is compared with is a fault.
- `agents/teams/README.md` (the paragraph on what the check does not see) says what is left.
- Nothing that is a fault today passes afterwards; the repository still gives `0 faults`.

### Accepted when
- A test in a made-up folder for each of the two, failing on the script as it is.
- `python3 agents/orchestrator/check_config.py` prints three lines that end `0 faults`; the existing tests pass
  unchanged.
