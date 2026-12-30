---
id: TLS-190
team: tools
owner_team: engineering
title: The queue gives no START to a job whose kind is held to `dev` and whose commit `dev` does not hold
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by QA of TLS-137 and of DOC-027
evidence: QA of TLS-137, Dec 30, at `3ea38f80`, in made-up repositories: with the `commit:` settings on `dev` and a job commit that carries the `run_job.py` from before TLS-137, a `targeted-play` job at a commit that no remote branch held ended "done" on a slot; by reading `agents/orchestrator/scheduler.py`, neither `add` nor `plan` looks at whether `dev` holds a job's commit, so such a job gets a START and a session is paid for before the machine refuses
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/lost-slot.json
assignee: coder-102
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Since TLS-137 a pool slot runs a job only on a commit that `dev` holds, unless the job's kind says `commit: any`.
The rule lives in `run_job.py`, and a pool machine runs the `run_job.py` of the job's own commit (the script
holds the checkout's sources to that commit). So the rule is applied by the very commit it is meant to judge: a
commit cut before the rule carries a script without it, and a slot would run a players job or a simulator job at
such a commit. The queue itself, which only the orchestrator writes and which always runs from the `dev`
checkout, does not look: it gives the job a slot, a session is started and paid for, and only then does the
machine refuse (a new commit) or run the job (an old one).

## Expected outcome
A job of a kind that says `commit: on dev` (or says nothing) whose commit `dev` does not hold never gets a slot:
the queue says why, in one line, before any session is started. The machine's own refusal stays as the second
line of defence.

## Proposed change
- `plan` holds such a job, as it holds a job without the owner's yes, with a line that names the commit and the
  kind; `add` refuses it or takes it as held (the builder says which, and why).
- "`dev` holds it" is asked of this repository only, without a network: the commit is an ancestor of `dev` as
  the checkout that runs the queue has it. A commit the repository does not have is not held.
- `replay`, which plays a made-up queue with no repository, keeps working: say what it does for such a job.
- A job of a kind that says `commit: any` is planned as today, whatever its commit.
- Nothing that is held or refused today is planned afterwards.

## Accepted when
- New tests with made-up repositories and queues, failing without the change: a `sim-share` job at a commit off
  `dev` gets no START and the line names why; the same job at a commit on `dev` is planned as before; a
  `gate-part` job at a merge commit off `dev` is planned as before; a kind that names no `commit` is held like
  `on dev`.
- The existing tests pass unchanged, and the replay of `lost-slot.json` prints what it prints today.
- The orchestrator's five live jobs are not touched: every run is on a made-up queue.
- `docs/WORKFLOWS.md`, "Jobs and locks", says where the rule is applied (the queue first, the machine second)
  and names the limit that is left, if one is (the writer's, at the merge).

## Decided
2026-12-30: complete. QA found it ready on the merged state (`b2cd1cca`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-y.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix filed after the owner's answer O27 and of the kind it names: it adds a refusal to the queue and loosens none (nothing that is held or refused today may be planned afterwards); found by QA of TLS-137 with a run in made-up repositories; approved under CLAUDE.md (tool fixes are built without asking) and reported to the owner in the questions page, point 26, as outside the set that was put before them; its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json); it waits for the other tickets of scheduler.py, one after the other
- 2026-12-30, orchestrator: assignee set to 'coder-102' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-102: coder-102: the queue now holds a pool job whose kind is not `commit: any` unless origin/dev holds its commit (scheduler.py, 4 new tests, commit 24b162a4); 76 tests in test_scheduler with one known load failure that passed alone, gate_parts and sim_jobs 21 OK, replay, status and dry-run unchanged, reference and docs checks clean; to confirm: in a shallow clone a commit that git does show under origin/dev is planned.
- 2026-12-30, code-reviewer: verdict accept for commit 24b162a4603b2b1d44086db8a6f7680b4f390b3e: Reviewer of TLS-190 at 24b162a4: accept. The change only adds a hold (guard `approvals`: nothing held or refused before is planned now). The 4 new tests fail on 3c077eda, test_scheduler ran 76 OK, and replay, status and plan --dry-run are unchanged. Notes for the merge: the WORKFLOWS text, sim_jobs.py:119 leaving ask_dev off, and the shallow-clone reading.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-102, `24b162a4`) and its reviewer's own (accept: the change only adds a hold at the end of `held()`; no line of `authorize`, of the reading of the owner's yes or the spending approval, or of an order to start changed; four deliberate breaks of a scratch copy were each caught by the new tests). Decided: (1) `dev` is `refs/remotes/origin/dev` of the checkout that runs the queue, as last fetched or pushed, not the local branch: accepted, a local `dev` can hold merges GitHub does not have. (2) `add` takes such a job as held: accepted. (3) In a shallow clone a commit that the history at hand shows under `dev` is planned and only what it cannot show is held, which differs from the brief's words (hold everything): accepted knowingly, because a yes cannot come from missing history, and this cloud checkout is itself shallow. (4) Limits the documents name: a partial clone fetches a missing commit when asked (the script's text says nothing is fetched); an annotated tag's id passes as a commit `dev` holds; a local replace ref can make a commit count; the machine asks again in each case. (5) `sim_jobs.py` builds its queue without the new question, so its count of jobs the queue would hold leaves this hold out: given to TLS-194 with the file added to its paths.
- 2026-12-30, code-reviewer: verdict accept for commit 7ac0fdc59b28e9a9ff90e40ed2dfcdb6889957e5: Review of the documents of TLS-190 at 7ac0fdc5: accept; the changed sentences in WORKFLOWS, how-to 07 and lock-states match scheduler.py and the limits were tried in made-up repositories; test_scheduler.py 76 OK, document checks clean; notes only.
- 2026-12-30, orchestrator: The line above is the documents' reviewer's own, about what a writer (doc-keeper-61) wrote on the integration branch `t/w3i`. Merged as `79b15029` on the audit's branch with every file as reviewed (`scheduler.py` and its test as at `24b162a4`; docs/WORKFLOWS.md 'Jobs and locks', the how-to for a dry run and the page of lock states as at `7ac0fdc5`). On the merged state: test_scheduler 76 tests OK; the live queue's `status` and `plan --dry-run` read as before; reference pages 0 differ. The writer found, in a made-up repository, that an annotated tag's object id passes on the machine too (exit 0), so 'the machine asks again' does not hold for it: the document says so, and the refusal on both sides goes to TLS-149, which has both scripts in its paths. The script's own words 'nothing is fetched' (untrue in a partial clone) go there too. One sentence of the document that is easy to misread goes to DOC-031.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit b2cd1ccaa0686d9e9fab9ab9f85fe9b2fb080331: QA of TLS-190 at 79b15029: ready; old against new in made-up repos, the 4 new tests fail on 883a601c's script; notes: a job held by the machines limit can now get the slot (limit unchanged); a local branch named refs/remotes/origin/dev answers when that ref is missing.
- 2026-12-30, orchestrator: The line above is QA's own (in a checkout of its own at `b2cd1cca`, made-up repositories, old script against new): ready, no must-fix, no should-fix. A correction of this ticket's 'Proposed change' and of the merge's message, from QA's first note: 'nothing held or refused before is planned now' is not true word for word. A job that is now held for its commit takes no slot, so another job that the machines limit held can get that slot; the limit itself is kept, which is why it is no loosening. QA's second note (with `refs/remotes/origin/dev` missing, a local branch of exactly that long name answers in its place) goes to TLS-194's builder.
- 2026-12-30, orchestrator: review to complete. QA found it ready on the merged state (`b2cd1cca`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change
