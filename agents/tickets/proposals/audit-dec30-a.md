# The orchestrator, the audit of Dec 30: what is built first

## A change to a check's own script needs a second party's word
team: tools
priority: high
size: normal
seen: 2
needs_owner: no
evidence: agents/results/implementation-status.md, section 5, item 5, and section 9, item 5
paths: agents/config/test-routing.yaml, agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/pre_push.py --list; python3 agents/orchestrator/check_config.py

### What
The push gate guards a check's entry in the table (its command, its kind, its lines) but not the script the check
runs. A push can change `tests/evidence_check.py` (its ALLOWED list, for example) together with the files that
script watches, and the gate asks only for that script's own passing run. QA showed this on Dec 29.

### Expected outcome
A push that changes a guarded file (a script a check runs, the tests a check discovers, the gate's own files) is
refused unless the pushed commit holds a second party's word for exactly those changed files.

### Proposed change
- `agents/config/test-routing.yaml`: a list `guards`, each with a `name`, `paths` (patterns as in the rules) and a
  `why`. Guarded from the start: the gate itself (`agents/orchestrator/pre_push.py`, `conf.py`, `locks.py`,
  `.githooks/**`); every script a check's command names; the folders the three `unittest discover` checks read; and
  `tests/unit/**`. A table in which a check's script or test folder has no guard is not whole (`whole()` says which).
- `pre_push.py --approve NAME --by WHO --why "..."` writes `agents/results/checks/COMMIT/guard-NAME.json` (the
  guard, the commit, `approved`, by whom, why, the guarded paths this change touches, when). WHO is one of the
  branch's second parties; it refuses when the change touches no path of that guard.
- The gate: for every guard of the branch's table and of the pushed table with a changed path, the pushed commit
  must hold that record for the commit the records are for, by one of the branch's second parties, with a reason,
  and naming exactly the guarded paths the push changes. So a push cannot drop a guard for itself, and a word given
  before another guarded file changed does not count.
- `--list` names the guards a change asks for.
- Nothing else of the gate changes: which checks are needed, how a record is judged, the fast-forward rule.

### Accepted when
- New tests in `agents/orchestrator/tests/test_pre_push.py`, in a made-up repository with the real script and hook:
  a changed guarded script without a word is refused; with a second party's word it goes; a word by anyone else, for
  other paths, or for another commit is refused; a push that takes the guard out of the table is still asked; a
  table whose check script has no guard is refused as not whole; a push that touches no guarded path is judged as
  before. QA's case of Dec 29 (`tests/evidence_check.py` with a longer ALLOWED list) is one of the tests.
- Every test of `agents/orchestrator/tests` passes; `pre_push.py --list` runs.
- The builder's report gives the text for docs/WORKFLOWS.md ("Which checks for which change"); the orchestrator
  puts it in with the merge.

## The spending approval says what it covers, and the scripts hold to it
team: tools
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 4, O2 and O16; agents/config/resources.yaml, spending
paths: agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py

### What
`spending.approved` in `agents/config/resources.yaml` is one switch. Once it is true (with its day, the owner's
words, how the allowance was checked and the marks) it counts for every job that costs tokens: a check on a cloud
machine, a simulator share, a fleet of players. On Dec 30 the owner approved only script-only check jobs, on five
machines at most, until Dec 31 19:00 UTC, with marks at 150M, 300M and 450M weighted tokens.

### Expected outcome
The recorded approval names what it covers, and every script that reads it refuses what lies outside: a kind of
job it does not name, a sixth machine, a job after its last moment, and so every players job and simulator job.

### Proposed change
- `spending` gains `covers`: `kinds` (job kinds of `job_kinds`), `machines` (pool slots at once, a number) and
  `until` (a time like 2026-12-31T19:00:00Z). An approval without `covers` covers nothing.
- `job_auth.spending_fault` takes the kind and the moment asked about and says what is outside the approval; the
  queue (`held`, the plan) and `job_auth.spending_on_dev` use it. The plan gives no more than `machines` slots to
  jobs under the approval at once. A players job (`fleet.sh play`) is asked about as the kinds that start players
  (`targeted-play`, `fleet-share`): not covered, so refused, as today.
- The settings' own check (`scheduler.settings_fault`) refuses a `covers` that is not whole (an unknown kind, no
  number, no time).
- Then record the owner's approval, exactly: `approved: true`; `approved_on: "2026-12-30"`; `owner_words`: the two
  choices O2 and O16 of the ledger, word for word; `allowance_checked`: "not read by the session: the owner reads
  /usage at each mark; the session reports only that the weekly window is allowed and resets Dec 31 19:00 UTC";
  `marks: [150000000, 300000000, 450000000]`; `covers`: kinds `script-check`, `build`, `unit-tests`, `smoke`,
  `play-checks`, `story-check`; `machines: 5`; `until: "2026-12-31T19:00:00Z"`. `idle_simulator_allowed` stays false.
- The authorization of players itself (`job_auth.py`'s rules for a play job, `authorized_jobs.json`) does not change.

### Accepted when
- New tests: a covered kind on a pool slot before `until` is not held for spending; the same job after `until`,
  a sixth such job, a `sim-share`, an `idle-sim`, a `fleet-share` and a `targeted-play` job are held, each with a
  reason that names the limit; an approval without `covers` holds everything; a `covers` with an unknown kind is a
  settings fault; `job_auth.py play` still refuses every play job with the approval as recorded.
- Every job still needs its own dated yes: nothing starts by this ticket.
- Every test of `agents/orchestrator/tests` and `tests/tools_check.py` passes.
- The builder's report gives the text for docs/WORKFLOWS.md; the orchestrator puts it in with the merge.

## The seats the owner proposed on Dec 29 are in force (decision D4)
team: tools
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: agents/config/models.proposed.yaml; agents/results/audit-dec30/ledger.md, section 4, O8
paths: agents/config/models.yaml, agents/config/models.proposed.yaml, agents/config/proposed-roles/, .claude/agents/, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md, agents/players/interview.py
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 tests/docs_check.py

### What
The owner's table of seats (four teams with leads, analysts and artists; specialists; the orchestrator and the
caretaker) has waited in `agents/config/models.proposed.yaml` since Dec 29. On Dec 30 the owner decided D4: that
table is in force. `agents/config/models.yaml`, the role files and `agents/teams/README.md` still say the old seats.

### Expected outcome
One table in force. Every seat of the owner's table is in `agents/config/models.yaml` with its model and effort;
the role files, the launchers' own defaults and the README's table agree with it; `check_config.py` fails when
they do not; nothing reads or mentions the proposed file any more.

### Proposed change
- `agents/config/models.yaml`: the seats of `models.proposed.yaml` (teams, specialists, the orchestrator, the
  caretaker, the player), each with model and effort, and which role file serves which seats. A role file has one
  model and one effort: where its seats differ, the file carries the setting most of its seats have and the table
  says that the orchestrator gives the seat's own model and effort at each start.
- `.claude/agents/`: `team-lead.md` becomes Fable at high effort; `analyst.md` and `artist.md` move in from
  `agents/config/proposed-roles/` (with the line that withholds the tools that start cloud sessions and scheduled
  tasks, as every role file has); the other files keep or take the table's values. `doc-keeper.md` serves two
  seats (routine: Haiku, medium; architectural: Sonnet, high).
- The interviewer: Haiku at medium effort, in `agents/players/interview.py` (the table's value; today Sonnet, low).
  The player stays Haiku at high effort; `playthrough.py` is not changed.
- `agents/orchestrator/check_config.py` and its tests: the new shape of the table, a role file that serves several
  seats, and no script or document may name `models.proposed.yaml`, which is deleted with
  `agents/config/proposed-roles/`.
- `agents/teams/README.md`: the table "Who does what" and the sentences about D4 say what is in force.

### Accepted when
- `python3 agents/orchestrator/check_config.py` ends with 0 faults, and its tests show a fault for: a role file with
  another model or effort than its seats allow, a seat without a role file, the README's table against the settings,
  and a file that still names the proposed table.
- Every test of `agents/orchestrator/tests`, `tests/tools_check.py` and `tests/docs_check.py` passes.
- No model session is started by any test.
- The builder's report lists every seat with its model, effort and role file, as the settings now have them.

## The launcher reads a draw and writes each game's facts
team: tools
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/implementation-status.md, section 9, item 5; agents/orchestrator/draw.py and agents/orchestrator/aggregate.py, their first lines
paths: agents/players/playthrough.py, agents/players/batch.sh, agents/players/README.md, agents/orchestrator/draw.py, agents/orchestrator/tests/test_draw.py, tests/tools_check.py
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/docs_check.py

### What
`agents/orchestrator/draw.py` draws a balanced fleet (who plays which type with which temper and way of travel),
but the launcher does not read a draw: `playthrough.py` still takes temper and travel from type and starter. And no
launcher writes a game's own facts, so `aggregate.py` reports commit, ROM, model, effort, temper, slot, session,
start and end of every game as unknown.

### Expected outcome
A launcher started with a draw gives each game the temper and travel the draw names, and every game's
`status.json` holds its facts under the names `aggregate.py` reads (`commit`, `rom_sha1`, `model`, `effort`,
`temper`, `slot`, `session_title`, `started`, `ended`), so a round's manifest shows them instead of unknown.

### Proposed change
- `playthrough.py --draw FILE` (a draw as `draw.py` writes it; `batch.sh` passes `DRAW=FILE` on as that option):
  temper and travel of a game come from the draw's line for its type and starter; a game the draw does not name is
  refused; without the option everything is as today.
- When a game starts, its `status.json` gets the facts; `ended` when it ends. `slot` and `session_title` are what
  the environment gives (`SLOT`, `SESSION_TITLE`), else the word unknown. A game that is resumed keeps its `started`.
- `agents/players/fleet.sh` and `agents/orchestrator/job_auth.py` are NOT changed: how an authorized job names a
  draw is the owner's decision and gets a ticket of its own.
- No test starts a player: the tests use stand-ins and never run the `claude` program.

### Accepted when
- New tests in `tests/tools_check.py`: with a draw, the games the launcher would start have the draw's temper and
  travel; a game missing from the draw is refused; a started game's `status.json` holds the nine facts; a resumed
  game keeps its start; `aggregate.py` reads them for a made-up game (no fact unknown except what the environment
  did not give).
- Every test of `tests/tools_check.py` and `agents/orchestrator/tests` passes; `draw.py`'s first lines no longer
  say that the launcher does not read a draw.
- The builder's report gives the text for docs/WORKFLOWS.md ("Players"); the orchestrator puts it in with the merge.

## Simulator results are collected from a machine's branch
team: tools
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/implementation-status.md, section 9, item 5; agents/orchestrator/aggregate.py, its first lines
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/aggregate.py r4 --check; python3 tests/evidence_check.py

### What
`aggregate.py ROUND --from-branch REF` copies a round's job records out of a machine's branch, but not what a
simulator job wrote beside its record: the two CSV files its command names with `--out` and `--summary`. They stay
on the machine's branch and the manifest does not say whether they exist.

### Expected outcome
One command brings a simulator job's result files into the round's folder with its record, never overwriting a
file that is already there with other bytes, and the manifest lists for every job the files its command names:
there with their size and sha1, or missing.

### Proposed change
- `--from-branch`: for each job record copied (or already there), also the files the record's command names after
  `--out` and `--summary`, only when they lie in the job's own folder of the round. A file that exists here with
  other bytes is a fault that is reported; nothing is overwritten.
- The manifest: per job, `results` (path, bytes, sha1) and `missing_results`; a job whose command names result
  files that are not there does not count as done.
- Stored rounds are read as before: `aggregate.py r4 --check` gives what it gives today.

### Accepted when
- New tests in `agents/orchestrator/tests/test_aggregate.py` with a made-up round and made-up branches: the two
  files arrive; a second run changes nothing; a different file here is reported and kept; a job without its result
  files is listed as failed with that reason; a job whose command names no result files is judged as before.
- `aggregate.py r4 --check` prints what it printed before the change, and `tests/evidence_check.py` passes.
- The builder's report gives the text for docs/WORKFLOWS.md; the orchestrator puts it in with the merge.

## A check may be made of parts run on several machines: the story check first
team: tools
priority: high
size: hard
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 4, O2; agents/results/checks/6eb092b031c1e7b8a6e9c1bb6f5d5d0f0e2a5c6e/ (18 checks in about 27 minutes, the story check about 100 more)
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/config/test-routing.yaml, agents/config/resources.yaml
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/pre_push.py --list; python3 agents/orchestrator/check_config.py

### What
The story check plays 18 types, four at a time, in about 100 minutes on one machine; every other check together
takes under half an hour. The gate knows a check only as one command with one record, so the story check cannot
be shared out over machines.

### Expected outcome
A check whose table entry names `parts` can be run as N parts, each on its own machine, each writing a record of
its own; the gate counts the check as passed when it holds either the whole record, as today, or a full set of
part records that fit together. Nothing weaker than today passes.

### Proposed change
- `agents/config/test-routing.yaml`: a check may name `parts`, a list of words its command can be run with. The
  story check names the 18 types. `parts` belongs to what a check is (DEFINES), so a push that adds or changes it
  is judged by the branch's table: the first push that adds `parts` needs the whole story check once more.
- `pre_push.py --only NAME --part K/N`: runs the command with the K-th of N shares of the words (a fixed rule,
  the same on every machine, shares as even as can be) and writes `agents/results/checks/COMMIT/NAME.part-K-of-N.json`:
  a record as today plus the part (K, N, its words). The rule for checks that play the ROM holds as for `--only`.
- `pre_push.py --without NAME`: every needed check but that one, and a last line that says its parts are still to
  come.
- The gate: for a needed check with `parts`, the whole record or else, for the commit the records are for, N part
  records of one N, K from 1 to N each once, every one judged like a record (its command is the table's command
  plus exactly its share, exit code 0, its lines pass, a clean tree) and all naming the ROM of the build's record.
  A set with a part missing, twice, of another N, with words that are not its share, of another commit or another
  ROM is refused, and the refusal says which.
- `agents/config/resources.yaml`: a kind `gate-part` (no emulators and no groups of its own, because the check
  takes its own kind's locks; 150 minutes; one command: `python3 agents/orchestrator/pre_push.py --base SHA --only
  NAME --part K/N`, each word held by the pattern), added to what the spending approval covers.

### Accepted when
- New tests in `agents/orchestrator/tests/test_pre_push.py` with a made-up repository and a stand-in check: the
  shares of 18 words for N = 1 to 6 are disjoint, complete and even; a full set passes the gate; each of the
  refusals above is a test; a push that adds `parts` is asked for the whole check by the branch's table; a part
  record is refused for a check without `parts`; `--without` leaves that check out and says so.
- The queue accepts a `gate-part` job with the command above and refuses one with another word.
- Every test of `agents/orchestrator/tests` passes. No emulator is started by the tests.
- The builder's report gives the text for docs/WORKFLOWS.md; the orchestrator puts it in with the merge.

## A pool job's own record frees its slot, so one session can serve a slot's next job
team: tools
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 4, O15; agents/orchestrator/scheduler.py, event()
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/WORKER.md
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json

### What
The queue frees a pool job's slot only when the orchestrator says the job's session has been ended
(`--session-ended`), because a failed push looks the same as a dead machine. The owner's check machines are kept
for the whole audit: the same session serves its slot's next job, so its session is not ended between jobs.

### Expected outcome
A pool job that has demonstrably ended, shown by the record it wrote, frees its slot without its session being
ended. A job nobody has a record of still needs `--session-ended`.

### Proposed change
- `scheduler.py event done|failed --job ID --record FILE`: FILE is the job's own record as `run_job.py` writes it.
  It counts only when it names this job, this try (the entry's tries plus one), the entry's commit, ROM and command,
  and an end; for `done` its state is done with exit code 0, for `failed` it is one of the failed states. Then the
  slot is free and the history says the session was kept. `slot-lost` still needs `--session-ended`, and so does
  any event without a record.
- The first lines of `scheduler.py` and `agents/orchestrator/WORKER.md` say both ways.

### Accepted when
- New tests in `agents/orchestrator/tests/test_scheduler.py`: done with a fitting record frees the slot and the
  next plan can give that slot again; a record of another job, another try, another commit, another command, or
  without an end is refused; `failed` with a record puts the job back or stops it as today; `slot-lost` without
  `--session-ended` is refused as today.
- Every test of `agents/orchestrator/tests` passes; the replay of `lost-slot.json` prints what it printed before.

## Check machines: their brief, the plan of a check's parts, and how the parts come back
team: tools
priority: high
size: hard
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 4, O2, O12 and O15; agents/orchestrator/WORKER.md
paths: agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/CHECKER.md, agents/orchestrator/README.md
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py

### What
With parts (the ticket before) and kept sessions, three things are still done by hand and nowhere written down:
making the queue's jobs for the parts of one commit, publishing a machine's records on its branch without moving
its checkout, and bringing the parts back to the commit that is checked. The order of events matters: the queue
must be on `dev` before a machine runs, and the commit that is checked must not change after its checks began.

### Expected outcome
One script for the three steps, one brief for a check machine, and the order of events written down and tested
with made-up repositories, so that a gate run on five machines is a list of commands.

### Proposed change
- `agents/orchestrator/gate_parts.py plan NAME N --commit SHA --base SHA --yes-date DAY --yes-words "..."
  [--first-slot S]`: writes a plan for `scheduler.py add`: N `gate-part` jobs for pool slots S to S+N-1 (pinned),
  each with the commit, the ROM built here (it must be the ROM of the build's record for that commit), its command,
  a key and the owner's yes.
- `gate_parts.py publish --branch NAME` (on a check machine): puts the records of the job that just ended (the part
  record under `agents/results/checks/`, the job's record) into one commit whose parents are the checked commit and
  the branch's last commit, and pushes it to that branch. The machine's checkout stays on the checked commit, with
  nothing changed in it.
- `gate_parts.py collect NAME --from REF ...` (the orchestrator's machine): copies the part records out of those
  fetched branches into this checkout, never over a different file; says which parts are there, which are missing,
  and whether the gate would count the set (the gate's own judging, not a second one).
- `agents/orchestrator/CHECKER.md`: the brief of a check machine that is kept for several jobs: fetch the named
  commit, check it out, finish the build (never while a job runs), check the ROM's sha1 against the job's, run the
  one line `python3 agents/orchestrator/run_job.py ID --slot N` in the background, publish, report once to the
  session that started it (job, state, exit code, minutes, the branch's commit), then wait for the next message.
  It changes no file, starts no session, agent or schedule, and never runs a job twice.
- The order of events for the orchestrator, as text for docs/WORKFLOWS.md in the builder's report: the candidate
  commit; the plan and the queue's commit on `dev`; `dev` merged into the candidate; the machines and this machine
  run their checks on that merge commit; collect; the records' commit; the push; the queue's events after it.

### Accepted when
- New tests in `agents/orchestrator/tests/test_gate_parts.py` with made-up repositories: `plan` writes jobs the
  queue accepts and refuses a ROM that is not the build's; `publish` makes the commit with both parents and only
  the records added, and leaves the checkout unchanged; `collect` brings a full set that the gate counts, reports a
  missing part, and keeps a different file; the whole order of events is played once from the plan to a gate that
  says yes, with a stand-in check.
- Every test of `agents/orchestrator/tests` passes. No session, machine or emulator is started by the tests.

## The command that runs without a question is the queue's (decision D6)
team: tools
priority: high
size: small
seen: 1
needs_owner: yes
evidence: agents/results/implementation-status.md, section 5, items 1 and 2; agents/results/audit-dec30/ledger.md, section 4, O4
paths: .claude/settings.json, agents/players/fleet.sh, agents/players/README.md, agents/players/fleet_machine.md, agents/orchestrator/job_auth.py, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 tests/docs_check.py

### What
`.claude/settings.json` lets `agents/players/fleet.sh play ...` run without a question in every session of the
project. The rule allows whatever `fleet.sh` a checkout holds, so a changed copy of that script would run unasked
too. The owner decided on Dec 30 to replace it with one command of the queue.

### Expected outcome
The only command a session runs without a question is `python3 agents/orchestrator/run_job.py ID --slot N`, which
starts only a job that the queue on `dev` holds, approved, on its own commit and ROM. `fleet.sh play` asks again
when a session types it; a players job reaches it only as the command of a queued job.

### Proposed change
- `.claude/settings.json`: the two `fleet.sh play` rules go; one rule allows the `--slot` form of `run_job.py` and
  nothing else (not `--here`, which reads the checkout's own queue). The exact form of the rule is checked against
  the product's documentation, and the report says how.
- `agents/orchestrator/check_config.py`: the settings allow exactly that one command; anything else is a fault.
- Comments and documents that say the play line runs unasked (`fleet.sh`, `job_auth.py`'s first lines,
  `agents/players/README.md`, `agents/players/fleet_machine.md`, `agents/teams/README.md`) say what is true now.
- The rules that decide whether a play job may start (`job_auth.py`'s code, `authorized_jobs.json`) do NOT change:
  comments and first lines only.

### Accepted when
- `check_config.py` ends with 0 faults and has tests for: the old rule back in, a second rule, a rule that would
  also allow `--here`.
- Every test of `agents/orchestrator/tests` and `tests/tools_check.py` passes; `tests/docs_check.py` passes.
- `git diff` of `agents/orchestrator/job_auth.py` and `agents/players/fleet.sh` shows comments and first lines only.

## The push hook is installed by a machine's setup, and the gate says when it is missing
team: tools
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 1 (the hook was not installed on the new machine) and section 4, O13
paths: agents/mcp/cloud_setup.sh, agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; sh -n agents/mcp/cloud_setup.sh

### What
A new cloud machine comes up without the push hook: `git config core.hooksPath` is empty until someone sets it,
and until then a push to `dev` or `master` is not checked at all. On Dec 30 the audit's machine started like that.

### Expected outcome
Every new machine has the hook from its setup, and a gate run on a machine without it says so in a line nobody
can miss.

### Proposed change
- `agents/mcp/cloud_setup.sh` (the copy of the environment's setup script): `git config core.hooksPath .githooks`
  in the checkout, before the build. The orchestrator then proposes the same line for the stored environment, which
  the owner approves in a prompt.
- `pre_push.py`: a run and `--list` print, as their last line, that the hook is NOT installed and the one command
  that installs it, when it is not. The exit code does not change.

### Accepted when
- New tests: the line is printed without the hook and not with it; `sh -n` accepts the setup script; the setup
  script's line is the one `pre_push.py` names.
- Every test of `agents/orchestrator/tests` passes.

## The orchestrator's own turns are counted with the agents'
team: tools
priority: normal
size: normal
seen: 2
needs_owner: no
evidence: agents/results/rounds.md, the two rows of Dec 29 ("Not in these numbers: the orchestrator's own turns"); agents/tickets/README.md, tokens
paths: agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/docs_check.py

### What
`agents/orchestrator/agent_cost.py` counts every agent's transcript but not the session's own: the orchestrator's
turns are missing from every round's cost, and were the larger part on Dec 29 (about 12.5M of 42.8M). The owner
compares the session's count with the usage page at 150M, 300M and 450M, so the count has to be whole.

### Expected outcome
One command gives the weighted tokens of the whole session: the orchestrator's own turns, every agent, each
workflow run; with the marks of `agents/config/resources.yaml` beside the total.

### Proposed change
- `agent_cost.py --session FILE`: FILE is the session's own transcript. Its messages are counted once each (a
  message written in several lines counts once, with its last numbers), as one row `orchestrator`. With `--marks`
  the total is printed against `spending.marks`: which marks are passed and how far the next one is.
- Nothing that names the session, the machine or a person is printed, as today.

### Accepted when
- New tests with made-up transcripts: a message repeated over several lines is counted once; the row and the total
  add up; a cut-short last line refuses the count as for an agent; `--marks` names the passed marks and the next.
- Every test of `agents/orchestrator/tests` passes.
- The builder's report gives the text for docs/WORKFLOWS.md; the orchestrator puts it in with the merge.

## master and dev refuse a force-push and a deletion on GitHub (decision D3, first part)
team: tools
priority: high
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 1 (no protection, no rulesets) and section 9 (the API refuses the session)
paths: agents/results/audit-dec30/
tests: gh api repos/OWNER/REPO/rulesets (read only)

### What
Neither `master` nor `dev` is protected on GitHub: anyone who may push can rewrite or delete them. The owner
decided on Dec 30 to protect both against force-push and deletion. The session's GitHub access may not write
branch rules: both calls were refused.

### Expected outcome
A ruleset on GitHub for `master` and `dev` with "Restrict deletions" and "Block force pushes", no bypass.

### Accepted when
The read-only call shows the ruleset, and the ledger records what it shows.

## Four sentences of CLAUDE.md that are no longer true
team: docs
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: agents/results/implementation-status.md, section 7; agents/results/audit-dec30/ledger.md, section 4, O11
paths: CLAUDE.md
tests: python3 tests/docs_check.py

### What
Four statements in `CLAUDE.md` are not true any more: the checks on GitHub run on a push to `master` (they have
not run since Dec 25; the push gate on the pushing machine runs them); players start from saved games (they start
at the beginning); coders work side by side (only when their tickets' paths do not overlap); and the `agents/` row
does not name the orchestrator's scripts.

### Expected outcome
The four statements say what is true on Dec 30. Nothing else in the file changes. The diff is shown to the owner
before it is committed, and once more at the end of the audit.

### Accepted when
`tests/docs_check.py` passes, and a reviewer that did not write the diff finds each changed sentence true against
the repository.

## The audit of Dec 30: its ledger, registers and reports
team: docs
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/ledger.md
paths: agents/results/audit-dec30/, docs/HANDOFF.md, agents/results/rounds.md
tests: python3 tests/docs_check.py; python3 tests/evidence_check.py

### What
The audit's own record: the state ledger, the register of the 15 unsafe paths, the registry of teams and seats,
the baseline and test records, the budget, the reports for the owner. None of it exists yet.

### Expected outcome
Everything the audit found, decided, tested and spent is in `agents/results/audit-dec30/`, each claim marked
verified, estimated or unverified, and `docs/HANDOFF.md` says where the work stands.

### Accepted when
A reviewer that did not write them finds the registers complete (15 of 15 paths, every team and seat) and each
verified claim backed by a file or a command; QA runs the commands of a sample again and gets the same.
