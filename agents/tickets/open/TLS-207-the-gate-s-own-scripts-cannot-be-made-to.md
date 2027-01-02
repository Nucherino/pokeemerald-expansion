---
id: TLS-207
team: tools
owner_team: engineering
title: The gate's own scripts cannot be made to load a file beside them in a standard module's place
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the review of TLS-184
evidence: the builder's report and the review of TLS-184 at `aa0d50db` (both in that ticket's Log, Dec 30); `agents/orchestrator/pre_push.py`, `gate_parts.py`, `run_job.py`, `scheduler.py`, `locks.py` and `job_auth.py` each put their own folder first on the import path (`sys.path.insert(0, ...)`) and then import modules of the standard library; `tests/play/story_check.py` puts `app/dev_scripts` first on its path; `agents/orchestrator/check_config.py`, the rule `module_names`, leaves `app/` out
depends_on: -
paths: agents/orchestrator/pre_push.py, agents/orchestrator/gate_parts.py, agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/locks.py, agents/orchestrator/job_auth.py, agents/orchestrator/check_config.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_check_config.py
assignee: coder-85
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_pre_push test_check_config test_gate_parts test_run_job test_scheduler test_locks test_reference; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
A script started by its path finds a file beside it before a module of the standard library that is written in
Python. TLS-184 made the settings check fault a tracked file with such a name and made that check itself safe
from one. The push gate and the queue's scripts are not: each puts its own folder first on the import path and
then imports standard modules, so a tracked `json.py` or `re.py` in `agents/orchestrator/` would run inside the
gate before the settings check's result is read. The settings check also leaves `app/dev_scripts` out, although
the story check puts that folder first on its path. No such file exists today, and a change is read by a
reviewer and by QA before it lands; this closes what a reader could miss.

## Expected outcome
The gate, the check machines' script, the job runner, the queue's script, the lock script and the players'
check load the standard library's modules from the standard library, whatever stands beside them, and still
find their own neighbours. The settings check names a file under `app/dev_scripts` that carries a standard
module's name. Nothing these scripts decide changes.

## Proposed change
- In each of the six scripts: the standard modules are imported before the script's folder is put on the import
  path, or the neighbours are loaded by their path, so that no file beside the script can stand in for a
  standard module; the script's own neighbours (`conf`, `locks`, `pre_push`, `job_auth`, `scheduler`) are still
  found. No refusal, check, record or printed line changes.
- `agents/orchestrator/check_config.py`, the rule `module_names`: `app/dev_scripts` is looked at too (the rest
  of `app/` stays out: it is the base project's code). The script's opening text says so.
- `agents/orchestrator/reference.py` keeps fingerprints of functions of `pre_push.py` and `locks.py`: they follow
  only where a fingerprinted function's text changes, and the generated pages do not change.
- Tests: for each of the six scripts, a made-up copy with a `json.py` (or another standard name the script
  imports) beside it that would print a mark: the script runs as without it and the mark is not printed; the
  settings check's rule with a file under `app/dev_scripts`.

## Accepted when
- New tests, each failing without the change: each of the six scripts, started by its path from a made-up
  folder that holds a file named like a standard module the script imports, does not load that file; each
  still loads its neighbours; `check_config.py` faults `app/dev_scripts/json.py` in a made-up repository and
  not `app/src/json.py`.
- Old script against new for the gate: the tests of `test_pre_push.py` and `test_gate_parts.py` pass unchanged
  (no expectation of an older test changes), and `--list` and `--gate` on the repository print the same lines.
- `python3 agents/orchestrator/check_config.py`: every line ends with 0 faults;
  `python3 agents/orchestrator/reference.py --check`: 0 differ.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ak.md.
- 2026-12-30, orchestrator: Filed from the builder's report and the review of TLS-184 (aa0d50db), which both named the two gaps. Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the audit's ledger, O29: a follow-up is self-approved only when it changes no rule): it hardens how six scripts find the standard library and widens one check by one folder; nothing they decide, refuse or record changes. It changes the gate's own script and five others under guards: the push that carries it needs a second party's word for `gate`, `approvals`, `check-scripts` and `test-folders`. Built after the tickets that are changing the same scripts (TLS-127, TLS-143, TLS-194, TLS-206, TLS-193).
- 2026-12-30, the orchestrator: proposed to approved. a tool fix that needs no yes of the owner's (O27, O29): the gate's own scripts load the standard library whatever stands beside them; no rule changes
- 2026-12-30, orchestrator: The line above says that nothing these scripts refuse changes: not exact, and corrected here. The six scripts decide nothing differently; the settings check gains a fault in one more folder (app/dev_scripts): a push that adds a file named like a standard module there is refused where it passes today. It is the rule the owner said yes to for TLS-184 (the ledger, O30), made to hold in the folder the story check imports from, as TLS-188 made an older rule hold in two more places. It is named to the owner in the questions' page 3, who may strike it; until this ticket has a builder nothing of it is built.
- 2026-12-30, orchestrator: Added at the review of TLS-199 (Dec 30): the opening text of agents/orchestrator/pre_push.py (its lines about the guard `gate-inputs`) names the guard's files as "(GNUmakefile, makefile, Makefile, app/GNUmakefile, app/makefile, app/Makefile and agents/config/resources.yaml)" and gives "(the .mk files the Makefiles include, a module put beside a script)" as an example of what is not guarded. Since TLS-199 the table also names `app/*.mk` and the make files in and below app/libagbsyscall/ and app/tools/. This ticket's builder, who changes the first lines of that file anyway, puts the two sentences right in the same change (TLS-199's builder proposed: "…, agents/config/resources.yaml, app/*.mk and the make files in and below app/libagbsyscall/ and app/tools/)" and "(a script or a data file that a rule of the build runs or reads, a module put beside a script)"), and its reviewer reads them against agents/config/test-routing.yaml.
- 2026-12-30, orchestrator: From QA of TLS-184 (Dec 30, 19:13 UTC), for this ticket's builder to try and report, and to close only if it lies inside the ticket's text: a folder `agents/orchestrator/conf/` with an `__init__.py` is loaded in place of conf.py by check_config.py (its line `import conf`), with no fault from the rule `module_names` (conf is no standard module) and no second party's word asked by the gate; pre_push.py imports conf too. QA tried it in a made-up folder with the settings check only.
- 2026-12-30, orchestrator: For this ticket's builder, from the build and review of TLS-215 (Dec 30): the opening text of agents/orchestrator/pre_push.py says that `gate-inputs` is the Makefiles and resources.yaml and names a module put beside a script as not guarded. Since TLS-199 and TLS-215 the guard also names the other make files of the build and the scripts they run; not guarded are the data the build reads (as app/sound/songs/midi/midi.cfg) and the sources of the tools it compiles. The text is put right with this ticket.
- 2027-01-02, the orchestrator: assignee set to 'coder-85' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
