# The orchestrator, the audit of Dec 30: found by the reviewers of TLS-183, TLS-175 and TLS-182, and by the second landing

## The evidence check's opening text says which lost tree is "not run"
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the second look at the documents of TLS-183, Dec 30, at `2d6a31bc`: in a made-up repository a lost tree of `docs/` that `origin/dev` shares ends in a traceback with exit code 1, and a lost tree of `agents/results` ends with 3; lines 7 and 30 of `tests/evidence_check.py` say that a tree of dev's commit that cannot be read is "not run"; the first look, at `601a5e19`: a `packed-refs` cut in the middle of a line prints "the audit's commit is not in this clone (a shallow clone?)" with exit code 3 in a clone that is not shallow
paths: tests/evidence_check.py
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 agents/orchestrator/reference.py --check

### What
The script's opening text promises "not run" (exit code 3) for any tree of dev's commit that cannot be read.
The code gives 3 only for a tree it needs to list that commit's watched files; a lost tree elsewhere, such as
`docs/`, ends in a traceback with exit code 1. `tests/README.md` and `docs/WORKFLOWS.md` say it right since
TLS-183; the script's own text does not. And where git cannot read the refs at all, the line that is printed
speaks of a shallow clone.

### Expected outcome
The opening text of the script says what the code does, in the words `tests/README.md` uses.

### Proposed change
- The two sentences of the opening text that speak of a tree of dev's commit (the paragraph on the two commits
  and the paragraph on exit codes) name it as a tree needed to list that commit's watched files, and name the
  limit: a lost tree outside that listing ends in a traceback with 1.
- The opening text names among its limits that the line for a clone whose refs git cannot read speaks of a
  shallow clone.
- No line of code changes and no message changes.

### Accepted when
- `git diff` of `tests/evidence_check.py` shows lines of the opening text only; the code before and after is
  the same by a comparison of the syntax trees, with the opening text left out; `python3 tests/tools_check.py`
  passes unchanged.
- A reviewer reads each changed sentence against the code, and tries the two cases in a made-up repository (a
  lost tree inside the listing and one outside it).
- `python3 agents/orchestrator/reference.py --check` says 0 differ, or the page it names is written again at
  the merge.

## The settings check: a linked `.claude` folder, hooks in a role file's head, and a key written another way
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 2
needs_owner: yes
evidence: the review of TLS-175, Dec 30, at `76b8c306`, in made-up repositories: a committed link `.claude -> cfg` with a tracked `cfg/settings.local.json` that allows Bash gives 0 faults; a linked subfolder of role files with `permissionMode: auto` gives 0 faults; the key written as `"permission\x4dode"` or folded over two lines gives 0 faults; `git check-ignore -v app/.claude/settings.local.json` ends with 1. The builder of TLS-175: `hooks` in a role file's head and `allowed-tools` in a command's or a skill's file are not read
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, .gitignore
tests: python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 agents/orchestrator/check_config.py

### What
TLS-175 made a tracked second settings file and a permission mode in a role file faults of the settings check.
Its reviewer and its builder found ways past the rule. Each needs a deliberate commit, and none is used in the
repository today:
- a `.claude` folder, or a folder of role files, that is a committed link to another folder;
- `hooks` in a role file's head, and `allowed-tools` in a command's or a skill's file (the repository has
  neither folder today);
- the key written with YAML escapes or folded over two lines;
- a `.claude/settings.local.json` below another folder, which git does not ignore.
The script's opening text names these limits truthfully. It needs the owner's yes: each new fault is a new
rule that every later push is held to, as with TLS-184.

### Expected outcome
What the repository holds cannot let an agent run something unasked without the settings check saying so, for
the four ways above.

### Proposed change
- A link in place of `.claude`, of a folder below it, or of a role file is a fault (the check reads what git
  tracks, and a link's target is another path).
- A role file's head is read as YAML where the package is there, and by the script's own reader otherwise, so
  that a key is found however it is written; `hooks` in a role file's head is a fault; a tracked file under
  `.claude/commands/` or `.claude/skills/` that names `allowed-tools` is a fault.
- `.gitignore` ignores `.claude/settings.local.json` in every folder.

### Accepted when
- A test for each of the four ways, each failing without the change.
- The repository gives 0 faults on every line, before and after.
- The existing tests of `test_check_config.py` pass unchanged.

## The queue's script: four edges of entries written by hand
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the build and the review of TLS-182, Dec 30, at `1a3bf628` (the notes are on the Log of TLS-148); the build of TLS-148 at `225fbb5e` left all four, as its report says
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json

### What
Four things the queue's script does with an entry or a reason that a person wrote by hand:
1. `plan`, and every event but `withdrawn`, end in a traceback on a whole entry whose `history` is not a list
   (`event started`: AttributeError).
2. `failed` and `slot-lost` store a reason with line breaks, which `status` then prints; `withdrawn` refuses
   one since TLS-182.
3. A reason with terminal escape sequences is one line to the check and is printed raw by `status`.
4. A whole entry for this machine that was written by hand as `assigned` is withdrawn without
   `--session-ended`.

### Expected outcome
The script refuses in one line what it cannot read, and stores and prints only one line of printable text as a
reason.

### Proposed change
- An entry whose `history` is not a list is refused by `plan` and by every event in one line that names the
  job, as other entries that are not whole are.
- `failed` and `slot-lost` hold a reason to the rule `withdrawn` has; all three refuse a reason with control
  characters.
- For the fourth: the builder says whether it is a fault (a job of this machine has no session to end) and
  builds a refusal only if it is one.

### Accepted when
- A test for each of the first three, each failing without the change; for the fourth, a test of what was
  decided, or a sentence in the report on why nothing changes.
- The replay of `agents/orchestrator/tests/lost-slot.json` prints the same lines as before.
- The existing tests of `test_scheduler.py` pass unchanged.

## The check machine's brief and the landing's steps, after the first run on real machines
team: docs
owner_team: documentation
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the second landing of Dec 30 (`agents/results/audit-dec30/ledger.md`, the log from 11:37 to 12:57; `agents/results/rounds/landing-dec30-2/`; the commits of the five branches `claude/check-slot-1` to `claude/check-slot-5`): each of five check machines ended its job and published its record; each one's report by message (step 8 of `agents/orchestrator/CHECKER.md`) waited in the machine's own session for a permission that only the owner can give, and the orchestrator read the branches instead; `agents/results/audit-dec30/owner-questions.md`, changed on the candidate's branch after the cut, was named as changed by `tests/evidence_check.py` once `dev` held it; after the push every worktree behind `dev` showed that check red until it took `dev` in
paths: agents/orchestrator/CHECKER.md, docs/WORKFLOWS.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check; python3 -m unittest agents/orchestrator/tests/test_gate_parts.py

### What
The check machine's brief and the landing's steps were written before any machine had followed them. The first
run showed four things they do not say:
1. A machine's report by message does not arrive: sending it waits in the machine's own session for a
   permission, and the session then shows as waiting for a person. The record on the machine's branch is the
   report. A machine that is kept for a second job has that question open.
2. The brief still says that it has not been followed on a real machine.
3. A file under `agents/results/` that the candidate holds must not be changed on the candidate's branch
   between the cut and the push, unless the evidence check's own list allows it: once `dev` holds the file,
   the check names it as changed.
4. After a landing, the evidence check is red in every worktree that is behind `dev`, until it takes `dev` in.
   The script's opening text says so; the landing's steps do not.

### Expected outcome
A person or an agent who follows the two documents lands a change with check machines without learning these
four things again.

### Proposed change
- `CHECKER.md`: the machine sends no message. After publishing (or when it stops early, after writing what it
  would have reported as its last words in its own session) it ends its turn. The steps are numbered again
  where needed, and every "go to step 8" says where to go.
- `docs/WORKFLOWS.md`, the landing's steps: the orchestrator learns that a part has ended from the machine's
  branch (the command that lists the branches, and what a branch must hold), and from the session's state when
  a part may be lost; what was run on Dec 30 (five machines, one job each) and what has not been tried (a kept
  session's second job); the rule of point 3 with the line the check prints; point 4 in one sentence.
- The sentence of `CHECKER.md` that says the brief has not been followed says what was followed on Dec 30 and
  names the round's folder. `agents/orchestrator/WORKER.md` is not changed: that brief has still not been
  followed on a real machine.

### Accepted when
- Read with only `CHECKER.md`, a machine never calls a tool that sends a message, and every step that sent it
  to the report says what to do instead.
- Every command the changed sentences name is in the repository and runs as written (`--help`, or a made-up
  repository for the listing of branches).
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands, and
  `python3 -m unittest agents/orchestrator/tests/test_gate_parts.py` passes unchanged.
