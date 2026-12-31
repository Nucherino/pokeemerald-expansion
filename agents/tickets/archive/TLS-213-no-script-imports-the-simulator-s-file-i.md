---
id: TLS-213
team: tools
owner_team: engineering
title: No script imports the simulator's file: importing it starts the simulator
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: `agents/sim/sim.py` ends with a bare `main()` (its last line) and has no `if __name__ == "__main__":`; the merge reviewer of Dec 30 (its report in the ledger of the audit, section 10, 19:01 UTC) imported the file in a try script and the simulator started, stopping at the missing ROM in a checkout without a build; `sim.py`'s options: without arguments it fights every boss and type and writes `agents/results/sim.csv` and `agents/results/summary.csv`; `sim.py`, `settings_of()`: a run's configuration hash holds the sha1 of `sim.py` itself, so one changed line of the file makes every later run another configuration; `tests/evidence_check.py`, `FILES`: the file must keep its bytes; `git grep` on Dec 30: no tracked Python file imports it (`agents/orchestrator/run_job.py` says of its own copy of the settings' names: "Not imported")
depends_on: -
paths: tests/tools_check.py, agents/sim/README.md
assignee: coder-181
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
Importing `agents/sim/sim.py` runs the simulator. A test, a try script or a tool that imports it to read one
of its tables starts a run: in a checkout with a built ROM that is a full run with six emulators that writes
into two stored result files, beside whatever else the machine does (CLAUDE.md, rule 2), with no lock, no job
and no yes of the owner. On Dec 30 it happened in a checkout without a build and stopped at once. The usual
cure, a guard in the file's last line, is not free here: the file is frozen, and its own bytes are part of
every run's configuration hash, so the guard would make every later run a new configuration that cannot
continue or be compared with the stored ones. That cure is the owner's (the audit's questions, page 3).

## Expected outcome
No tracked script imports the simulator's file, a check says so on every push that touches a script, and the
simulator's guide says why. `agents/sim/sim.py` keeps its bytes.

## Proposed change
`tests/tools_check.py`: one check more: every tracked Python file outside `app/` is read for an import of the
module `sim` (`import sim`, `from sim import`, or loading `agents/sim/sim.py` by its path), and one that has
it is a fault with the file's name and line. `agents/sim/README.md`: two sentences where the scripts are
listed: the file runs when imported, so it is started as a command and never imported; what another script
needs from it, it copies with a comment (as `run_job.py` does). Nothing under `agents/sim/` but the guide
changes.

## Accepted when
- A made-up script that imports the module (each of the three ways) is a fault with its name and line; the
  repository gives no fault.
- `git diff` shows no change of `agents/sim/sim.py` or of any other fingerprinted file; the evidence check is
  clean.

## Decided
2026-12-31: complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as ef047c24; not yet on dev (it lands with the next landing)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed from the merge reviewer's own mistake of Dec 30, 19:01 UTC (the ledger's log). NOT approved by the orchestrator: it adds a rule to a check, so it is not a follow-up the owner's answer O29 lets the orchestrator approve alone. It goes to the owner with two other ways (the audit's questions, page 3): the guard in the simulator's own last line, which changes a frozen file and makes every later run another configuration; or nothing but the sentence in the agents' briefs, which they hold since 19:05 UTC.
- 2026-12-30, orchestrator: The owner's word of Dec 30 on this ticket, which did not wait for it by its head: Best for us: a check. The file stays as it is. One more check faults any tracked script that imports it, and the simulator's guide says why (ticket TLS-213, built now with reviewer and QA). [The option the owner chose, as it was put to them on Dec 30; answered at 19:31 UTC.]
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-181' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. built by coder-181 in a worktree of its own, read by a reviewer that did not build it; a fixer (coder-182) only if the review asks
- 2026-12-30, coder-181: coder-181: built at 5812461f. tests/tools_check.py faults a tracked Python file outside app/ that imports agents/sim/sim.py, loads it by its path or gives Python code that does (9 new tests, 7 fail without the check; repository clean); agents/sim/README.md says why; sim.py unchanged. tools_check 166 OK (skipped=3), docs, evidence, config and ticket checks clean. Open: test-routing.yaml does not run `tools` for every script path, so not every push that touches a script runs the check.
- 2026-12-30, code-reviewer: verdict fix for commit 5812461fab18e17ed67bb59848392684f0370547: Review of TLS-213 at 5812461f: fix. Scope and checks hold (166 tests OK, 3 skipped; the new tests fail without the check), but the check's text says code after "-c" is read as code while an f-string, %r or .format template, or dedented text importing sim passes; read them or say so. For the merge: test-routing.yaml does not run `tools` for every script, and tests/README.md and docs/WORKFLOWS.md do not name the new check.
- 2026-12-30, coder-182: coder-182 (fix after review): the simulator-import check now also reads code given to exec or "-c" as an f-string, a `+` text, a % or .format template or an indented text (9 scripts in one new test, all unflagged before), and its text names what it still cannot see; tools_check 167 OK (3 skips), docs, evidence, config and ticket checks clean; 92176728.
- 2026-12-30, code-reviewer: verdict accept for commit 921767284a0224eeedb57e50f6bf8938c19703cb: Re-review of TLS-213 at 92176728: accept. The must-fix (f-string, %/.format and indented code after -c or exec) is fixed and its test fails without each part of the fix; 167 tests OK (skipped=3), repository gives no fault, only the ticket's two files changed. For the merge: test-routing.yaml does not run `tools` for every script.
- 2026-12-30, orchestrator: The four lines above are the builder's (coder-181), the reviewer's (fix at 5812461f: the check's text said more than the check did for code in an f-string, a template or an indented text), the fixer's (coder-182) and the second look's (accept at 92176728); 4 agents, 349,391 tokens. The orchestrator's decisions on the notes: (1) the gate's table does not run the `tools` check for every tracked script (a new import under agents/orchestrator/, agents/tickets/ or showcase/ would pass a push that touches only that file): outside this ticket's paths and a guarded file, so a ticket of its own (TLS-231, filed next); until then the check speaks at every landing, where all 19 checks run, and on every push that touches the paths the table names for `tools`. (2) What the check cannot see is said in its own text; the contrived forms the second look names (`-Ic`, a list joined with `+`, string.Template, inspect.cleandoc) are recorded here and not built. (3) `exec(f"import sim{x}")` is faulted although the name could be another module's: kept; the repository has no such line, and a check that faults one line too many is the safe side. (4) The second look's own slip: it removed its scratch folder by its literal absolute path without the `test -d` the rule asks for; nothing outside the folder was touched (its report). (5) Documents: tests/README.md's row for the tools' check is written by the batch's writer now; the commands document's list of what that check holds gains its clause with DOC-037 (another writer holds that file now).
- 2026-12-30, doc-keeper-139: Documents written in c523361c (one clause at the end of the row for `tools_check.py` in tests/README.md): the row names the new check on imports of the simulator's file, in the builder's proposed words but for 'since that file runs when it is imported'; no row added to "Which checks for which change" (the gate does not run the `tools` check for every script: TLS-231); docs check, reference check and tools_check (OK, skipped=4) clean. Seen and not changed: the row's 'a few seconds' is older than this ticket and looks wrong (79 s here on a shared machine).
- 2026-12-30, code-reviewer: verdict accept for commit c523361cefc580a5d9db38633b214e3f4733b362: Review of the documents of TLS-213 at c523361cefc580a5d9db38633b214e3f4733b362: accept. The one changed clause in tests/README.md matches SimulatorImports; tools_check 167 OK (skipped=4), docs, reference and ticket checks clean; only tests/README.md changed. Notes: the row's "a few seconds" is older and wrong (about 95 s here), and the commands document's list is incomplete (DOC-037).
- 2026-12-30, orchestrator: The two lines above are the documents' writer's (doc-keeper-139) and the documents' reviewer's (accept at c523361c; 2 agents, 140,050 tokens). The reviewer's two notes are passed on: the row's 'a few seconds' for tools_check.py (older than this ticket; about a minute and a half on this busy machine) is to be timed on a quiet machine and corrected with DOC-037; the commands document's list of what the tools' check reads is on DOC-037 already. The ticket is merged onto the audit branch as ONE commit (the code as reviewed at 92176728 and this row).
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged onto the audit branch as one commit (ef047c24: the code as reviewed at 92176728 and the tests' guide's row as reviewed at c523361c; each of the three files compared byte for byte with its reviewed commit)
- 2026-12-30, orchestrator: Tests on the merged state (the orchestrator, in a checkout of its own at ef047c24, Dec 30, 22:14:15 to 22:15:55 UTC, beside the four real emulators of a landing's story part and three builders): `python3 tests/tools_check.py`: 'Ran 167 tests in 100.532s', 'OK (skipped=4)', exit 0. On the same commit: `python3 tests/docs_check.py`: 83 documents checked, 0 missing paths, 0 stale commands; `reference.py --check`: 0 differ; `check_config.py`: five lines, each 0 faults; the evidence check: 0 changed or missing; `ticket.py check`: 0 faults. Machine-dependent: the four skipped tests (they need an emulator's own files or a tool this machine lacks; QA names them). QA has not read it yet.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-31, code-reviewer: verdict accept for commit 3674d17555d6b513e86a224884418413754e06c1: Look at the later changes under TLS-213's paths at 3674d175: accept; TLS-133 adds tests elsewhere in tools_check.py, SimulatorImports is unchanged and its 10 tests pass, sim.py is unchanged, the whole tools check ran 178 tests OK (skipped=4). WHY: TLS-133 changed tools_check.py elsewhere; the SimulatorImports class and what it uses are unchanged and it runs.
- 2026-12-31, qa-release: verdict ready for commit 3674d17555d6b513e86a224884418413754e06c1: QA of TLS-213 at ef047c24: ready; the made-up imports are faulted with name and line, the repository gives none, sim.py unchanged, 8 of 10 new tests fail without the check; note: a mock.patch("sim.x") target imports the file and is neither flagged nor named. WHY: the accepted import forms are faulted, the repository is clean and sim.py is unchanged FINDINGS: [note] tests/tools_check.py, the comment 'What it cannot see' and import_lines (above class SimulatorImports): A string target of mock.patch imports the module, so mock.patch("sim.main") or mock.patch("agents.sim.sim.finish") in a test would start the simulator. The check does not flag it and its list of blind spots does not name it, while the simulator's guide says the check faults a file that imports it. builtins.exec("import sim") also passes. No such line is in the repository today. Name these in the limits, or read them.
- 2026-12-31, orchestrator: The two lines above are a reviewer's look at what later merges changed under this ticket's paths, and QA's, each in its own words (agents that built and reviewed none of this, in checkouts of their own at 3674d175; the run from Dec 30, 23:54:31 UTC). Accept and ready. QA's note (a string target of mock.patch, or an exec of an import line, imports the simulator's file and is neither faulted nor named among the check's limits; no such line is in the repository) gets a small follow-up ticket. The tools' check skips four tests in a checkout without a build and three in a built one: both counts are right.
- 2026-12-31, orchestrator: review to complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as ef047c24; not yet on dev (it lands with the next landing)
