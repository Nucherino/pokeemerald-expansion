# The orchestrator, the audit of Dec 30: what the reviewer and QA of TLS-107 found, and the seat probe

## The guards catch every form in which a check's command names a script
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 2
needs_owner: no
evidence: TLS-107's Log (the reviewer's two should-fix findings and four notes; QA's wording finding); docs/WORKFLOWS.md, "Which checks for which change", the sentence that lists what is not guarded
depends_on: TLS-112
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/config/test-routing.yaml
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py

### What
TLS-107 guards the files a check runs from. Its reviewer and QA each showed forms it does not catch, all failing
safe today but open to the next change of the table:
- a table that has `guards` counts as whole although a command names a script as `-m package.module`, as
  `--option=path/to/script.py`, or names a test folder without a slash (`-s cases`);
- a guard whose name is digits only passes as whole and can never be approved (`--approve 2024` crashes);
- `--approve ""` and `--skip ""` fall through and run every needed check;
- `--approve NAME --base REF` with a ref that does not exist writes a word for every guarded file of the commit
  and reports success (the gate refuses it later, with the real base);
- a changed file whose name is not UTF-8 gives a traceback instead of a refusal with a reason;
- the script's own first lines say every script and test folder a command names is guarded.
What a guarded file runs or reads is not guarded either: the two Makefiles behind `build` and `unit-tests`, and
`agents/config/resources.yaml`, which the gate reads for the locks of each kind.

### Expected outcome
A table with guards is whole only when every script, module and test folder a command names, in any of the forms
Python's and the shell's own tools accept, has a guard; the gate's own inputs are guarded; and each of the faults
above is a refusal with one line that says why.

### Proposed change
- `guarded_in_full`: a command's `-m` module is resolved to its file, an `--option=value` whose value is a path
  that exists is treated as a path, and a folder is recognised with or without the slash.
- A guard's name must be a string of letters, digits and hyphens that starts with a letter; the table is refused
  otherwise.
- `--approve` and `--skip` with an empty name, and `--base` with a ref git does not know, are refused before
  anything is written.
- File names are read from git as bytes and shown escaped.
- New guard `gate-inputs`: `Makefile`, `app/Makefile`, `agents/config/resources.yaml`.
- The script's first lines and its help say what is guarded and what is not.

### Accepted when
- A new test for each fault above fails on the code before the change and passes after it.
- No test of `test_pre_push.py` is taken out or loosened; every test of `agents/orchestrator/tests` passes.
- `pre_push.py --list --base origin/dev` runs and names the guards this change itself asks for.
- The builder's report gives the sentence for docs/WORKFLOWS.md that replaces "Not guarded: ...".

## A change to what approves a paid job needs a second party's word
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/risks.md, items 1, 3 and 5 (who may approve, and where the approval is read); agents/results/audit-dec30/audit/engineering.json, findings queue-1 and appr-2 (confirmed)
depends_on: TLS-120, TLS-140
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py

### What
The files that decide whether a job that costs money may start are files like any other to the push gate: the
script that reads the owner's dated yes (`agents/orchestrator/job_auth.py`), the queue and the job runner
(`scheduler.py`, `run_job.py`), the settings with the spending approval (`agents/config/resources.yaml`), the list
of authorized play jobs (`agents/orchestrator/authorized_jobs.json`), the line that lets a command run unasked
(`.claude/settings.json`) and the play line itself (`agents/players/fleet.sh`). A push that changes one of them
needs the usual checks and nobody's second look.

### Expected outcome
A push to `dev` or `master` that changes one of these files is refused until a second party's word for exactly
those files is recorded for the pushed commit, as for a check's own script.

### Proposed change
One more entry in `guards` of `agents/config/test-routing.yaml`, named `approvals`, with those seven paths and the
reason in one line. No script changes.

### Accepted when
- A test with the repository's own table: a change to each of the seven paths asks for the guard `approvals`, and
  a change to a file beside them does not.
- `pre_push.py --list` names the guard for a commit that changes `agents/config/resources.yaml`.
- Every test of `agents/orchestrator/tests` passes; `check_config.py` reports no fault.

## The seat probe is a script, and the probe the owner approved is run with it
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 2
needs_owner: yes
evidence: agents/results/audit-delta.md, row T22 ("the first act of the next session is one probe with the real tools"); agents/orchestrator/check_config.py, its first lines ("a setting, not yet a proof"); agents/results/audit-dec30/ledger.md, decisions O10 and O18
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py, agents/results/audit-dec30/probe/
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py

### What
`check_config.py` reads what a role file asks for. Whether a seat really runs with its model and effort, and
whether the runtime really withholds the tools that start cloud sessions and scheduled tasks (also through a tool
search), is shown only by starting the seat. The one probe so far (Dec 29) was made on a scratch project and read
by hand. The owner approved one probe of every seat that has a role file (Dec 30): one fresh cloud session starts
each seat once, asks it only which tools it is offered, and stores the result. No script turns such a session
into a result that can be checked again.

A session keeps, beside each agent's transcript (`agent-ID.jsonl`), a file `agent-ID.meta.json` with `agentType`
and `description`. The transcript's lines of type `assistant` carry `message.model` (the model that answered),
`effort`, `toolLimits.disallowedTools` (what the runtime withholds) and the tools the agent called; a line of type
`attachment` whose `attachment.type` is `deferred_tools_delta` lists in `addedNames` the tools that can be loaded
later. So the result can be read from the files, and the agent's own answer is only one part of it.

### Expected outcome
One script plans the probe from `agents/config/models.yaml`, turns the session's transcripts into a result with no
id, path or exact model name in it, and checks a stored result against the settings of the day. The probe the
owner approved has run once with it and its result is stored.

### Proposed change
`agents/orchestrator/seat_probe.py`, three words:
- `plan [--json]`: one line for each seat that has a role file: seat, role file, model, effort, and whether model
  and effort have to be given at the start (they differ from the role file's own). It also prints the question,
  which the script holds as one constant: the seat answers with one JSON object and nothing else, `callable`
  (every tool it can call now), `loadable` (every tool it is told can be loaded later), `search_found` (it makes
  exactly one call, to the tool search, with `select:` and one name for each withheld tool and three of the
  withheld server's tools, and lists the names a definition came back for); it calls no other tool and reads no
  file. The withheld names come from `check_config.py`, not from a second list.
- `collect FOLDER --out DIR`: FOLDER holds a session's agent transcripts at any depth. An agent belongs to the
  seat its `description` names. For each planned seat one entry: the role file it was started from, the model's
  family as served (`sonnet`, `opus`, `haiku`, `fable`; never the exact name), the effort, what the runtime
  withheld, how many tools were loadable and which of them are withheld tools, the tools it called, and its
  answer's three lists as far as they may be stored. Stored by name: built-in tools, the tools of the
  repository's own server (`.mcp.json`) and of the withheld server. Every other server's tools are counted, not
  named. A seat passes when exactly one agent names it, role file, family and effort are the planned ones, the
  runtime's list holds every withheld name, no withheld tool is loadable or in any list of the answer, and the
  agent called nothing but the tool search, once at most. Writes `DIR/seats.json` (stable order) and
  `DIR/README.md` (the table and the totals, with each seat's weighted tokens as `agent_cost.py` weighs them).
  Exit code 1 when a planned seat is missing or does not pass; the result is written all the same.
- `check DIR`: the stored result against today's `models.yaml`: every planned seat has an entry that passes and
  no entry names a seat that is not planned. It only reads.

### Accepted when
- Tests with made-up transcripts that the tests write themselves (no real transcript is in the repository): a
  clean seat passes, and each of these fails with its reason: another family, another effort, a withheld tool
  loadable, a withheld tool in the answer, the runtime's list one name short, another tool called, two agents
  for one seat, a seat missing, an answer that is not the JSON object, a transcript cut short.
- A test reads every file a made-up probe wrote and finds no agent id, session id, path, exact model name or
  name of another server's tool.
- `plan` on today's settings lists 25 seats, 6 of them with model and effort to give at the start.
- `check` passes on a made-up result and fails after a seat's model is changed in a copy of the settings.
- Every test of `agents/orchestrator/tests` passes; `check_config.py` and `tests/docs_check.py` pass.
- The probe itself, by the orchestrator on the owner's yes: one fresh cloud session starts each of the 25 seats
  once with the question, runs `collect`, and commits the result on a branch of its own; the result is brought to
  `agents/results/audit-dec30/probe/`; `check` passes on it, or what fails is reported as found. Players, the
  interviewer and a second probe are not part of the yes.
