---
id: DOC-022
team: docs
owner_team: engineering
title: The pool machine's brief says how to get the commit, and the fleet's brief has the numbers the queue has
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the caretaker group's finding 3: `agents/orchestrator/WORKER.md` gives no checkout commands; `agents/teams/fleet_machine.md` says about 19 machines, the queue has 18 slots and the approval of Dec 30 allows 5)
depends_on: -
paths: agents/orchestrator/WORKER.md, agents/players/fleet_machine.md
assignee: doc-keeper-48
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/scheduler.py status
tokens: 0
---

## What
A pool machine's brief tells it to run `run_job.py` for the job it was given, but not how to get the job's
commit into its checkout; the check machines' brief (`CHECKER.md`, TLS-114) has those steps. The fleet's brief
gives a number of machines that neither the queue's slots nor the approval in force has.

## Expected outcome
A pool machine can follow its brief from a fresh checkout to the job's start without a guess, and no brief names
a number of machines that a file of the repository contradicts.

## Proposed change
- `WORKER.md`: the fetch and checkout of the job's commit, as `CHECKER.md` has them, and what the machine does
  when the commit is not there.
- `fleet_machine.md`: the number of machines points to `agents/config/resources.yaml` (slots, and `spending`)
  and gives none of its own.

## Accepted when
- Every command in both briefs exists with its options (`--help` of the script, or its parser), read by the
  reviewer; no step starts a job, a session or a player.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. Reviewed (accept at d82eee05, a reviewer that wrote none of it) and checked by QA (ready for 625ec4aa, played again in made-up repositories after its first not-ready). On the audit's branch as 625ec4aa; not yet on `dev`. Follow-up: TLS-186.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/WORKER.md, agents/players/fleet_machine.md' (it was 'agents/orchestrator/WORKER.md, agents/teams/fleet_machine.md').
- 2026-12-30, orchestrator: The paths named `agents/teams/fleet_machine.md`, a file that never existed: the fleet machine's brief is `agents/players/fleet_machine.md`. Put right before the approval.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-39' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-39: DOC-022: WORKER.md gained the job's commit fetch and checkout as step 1 (refusal and report when absent); fleet_machine.md's machine count points to resources.yaml; commit 7b347ac6 on t/DOC-022.
- 2026-12-30, code-reviewer: DOC-022 review: fix. WORKER.md step 1 detaches HEAD while steps 4 and 5 push by hand to the session's branch, so the record can be lost or rejected; scope and checks are clean.
- 2026-12-30, doc-keeper-42: DOC-022: WORKER.md step 1 checks out a new branch per job and try (claude/job-ID-try N) with exact push commands for steps 4 and 5, and the stop rule covers a missing queue entry; commit 8004b7c3 on t/DOC-022.
- 2026-12-30, code-reviewer: DOC-022 review: fix. WORKER.md step 5 leaves out the record of a job without a round (agents/runs, ignored), and the players paragraph says run_job.py refuses what fleet.sh/job_auth.py refuses as a failed run.
- 2026-12-30, orchestrator: The four lines above are the writer's, the first reviewer's, the fixer's and the second reviewer's own (two different reviewers; neither wrote). The fleet's brief is accepted as it is at `7b347ac6`. The pool machine's brief is not: the first writer left the machine on a detached HEAD, which cannot be pushed as the later steps ask, and the fixer gave every job and try a branch of its own, which leaves out the record of a job without a round and says the wrong script refuses a players job. Two writers guessed the design two ways, so the orchestrator decided it from the code: the machine stays on its session's own branch, as the brief said before this ticket, and brings the job's commit into it by a merge. `run_job.py` compares only the sources with the job's commit (`this_checkout`), so the records of earlier jobs on that branch do not stand in its way; a cloud session is given one branch to push to; the round's collection takes one branch a machine; and a players job must be on the branch the owner named. A third writer (doc-keeper-43) writes that, with the second reviewer's four points, and another reviewer plays the brief's git steps in made-up repositories. No pool machine has run: the brief still says so.
- 2026-12-30, doc-keeper-43: DOC-022: WORKER.md back on the session's branch; the job's commit merged in by exact steps; record push fixed for no-round jobs (ebc6b571).
- 2026-12-30, code-reviewer: DOC-022 re-review at ebc6b571: the four findings are fixed; one should-fix remains (use `git diff --name-only` in WORKER.md step 1, because `--stat` shortens paths).
- 2026-12-30, orchestrator: The two lines above are the third writer's and its reviewer's own (the review at `ebc6b571`, verdict fix). The reviewer played the brief's git steps in made-up repositories and found every line of "Accepted when" met; what remains is one option the orchestrator's own decision had named: `git diff --stat` cuts a long path down to `.../`, so the machine cannot tell whether a listed file lies under one of the three folders. The reviewer's two notes go to the same round: a job whose commit is older than one the branch already holds stops at the listing (safe, but that session cannot run that job), and nothing stops a machine whose branch is `dev` or `master`. A fourth writer (doc-keeper-44) puts the three right and another reviewer reads it; `agents/players/fleet_machine.md` stays as accepted at `7b347ac6`.
- 2026-12-30, doc-keeper-44: DOC-022: step 1 of WORKER.md lists paths whole with --name-only, says Already up to date. is not ready, and stops on dev or master (899a5a95 on t/DOC-022)
- 2026-12-30, code-reviewer: DOC-022: re-review of 899a5a95 accepts; the three findings are fixed (step 1 played in scratch repositories), checks green, only the two briefs changed; two wording notes, none blocking.
- 2026-12-30, orchestrator: The two lines above are the fourth writer's and its reviewer's own (the review at `899a5a95`, verdict accept). Four writers and four reviews in all: the first writer (doc-keeper-39) and three that put right what a review found (doc-keeper-42, 43, 44), each read by a reviewer that wrote none of it; the design between the second and third was the orchestrator's decision from the code (the Log above). Merged on the audit's branch as `7f179568`: the two briefs there are the same files as at `899a5a95` (compared, no difference), and `reference.py --check`, `docs_check.py` and `check_config.py` end with 0 differ and 0 faults. The reviewer's two notes are not put right here and go to TLS-148's Log, the next ticket on this brief. No pool machine has run, and no test plays the brief: its git steps were played in made-up repositories only.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA at f069d0f8: not ready. Bytes and 3 doc checks hold. Must-fix: WORKER.md step 1 stops a branch that holds the queue entry's commit (queue.json is listed), though run_job.py leaves that file out. Fails safe; no pool machine has run.
- 2026-12-30, orchestrator: The line above is QA's own. The orchestrator read `run_job.py` and finds it right: the script compares only the folders a job runs or reads (its list SOURCES) and leaves out the queue's file and the list of authorized jobs, while the brief's own listing, which the orchestrator's design of Dec 30 asked for, stops at any differing file outside three results folders. An entry that names a commit can only be committed after that commit, so every session cut from `dev` at or after the queue's commit would stop. The fault is in that design, not in the writers' work. Decided: the brief does not judge a listing of its own; after the merge the job runner's own comparison decides (step 3: one line, exit code 3), and the brief says what that comparison leaves out. The merge `7f179568` is taken out again on the audit's branch (the two briefs are byte for byte what they were before it), so the next landing does not carry a brief that failed QA. QA's two notes go with the fix: `ROUND` in step 4 is not said to be the entry's `round`; and the brief's sentence about another session ignores a kind with no second try.
- 2026-12-30, orchestrator: review to implementing. QA at f069d0f8: not ready, one point that must be fixed in the pool machine's brief (step 1's own listing stops a machine the job runner accepts)
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-45' (it was 'doc-keeper-39').
- 2026-12-30, doc-keeper-45: 2026-12-30, doc-keeper: WORKER.md: the listing rule is out; step 2 says what run_job.py compares; ROUND defined in step 4; played (a) (b) (c) in made-up repos; commit a4970caa on t/DOC-022.
- 2026-12-30, code-reviewer: 2026-12-30, reviewer: DOC-022 at a4970caa: the three earlier findings are fixed; fix one sentence of WORKER.md step 2 (documents inside SOURCES folders do stop the job); docs_check 0 missing, 0 stale; played step 1 in made-up repos.
- 2026-12-30, orchestrator: The two lines above are the writer's (doc-keeper-45) and its reviewer's own (the review at `a4970caa`, verdict fix). The reviewer's one finding is right and the false words were the orchestrator's own, given to the writer in the round's notes ('in documents'): the job runner compares whole folders, so a newer document inside one of them stops the job. Read again by the orchestrator in `run_job.py` (`SOURCES`, `this_checkout`). Another writer (doc-keeper-48) is asked to put that one sentence right; nothing else of the brief changes.
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-48' (it was 'doc-keeper-45').
- 2026-12-30, doc-keeper-48: DOC-022: WORKER.md step 2 now says what the comparison leaves out, and that a document in a compared folder fails it (d82eee05, round 7); docs_check 0 missing, 0 stale.
- 2026-12-30, code-reviewer: DOC-022 review r8: accept; the step 2 sentence matches run_job.py's SOURCES in a replay (d82eee05), docs_check 0 missing and 0 stale, only the ticket's paths changed; one note, no change needed.
- 2026-12-30, orchestrator: The two lines above are the writer's (doc-keeper-48) and its reviewer's own (the review at `d82eee05`, verdict accept, one note that asks for no change). The reviewer replayed the comparison with the script's own list: a record under `agents/results/`, a ticket's file and a document under `docs/` pass; the brief itself, `fleet_machine.md`, `app/README.md`, the Makefile and `ticket.py` do not. The orchestrator read the changed sentence in the diff `a4970caa..d82eee05`: one sentence, as asked. The brief goes onto the audit's branch again once the second landing's candidate is cut, and QA then plays it once more: the last QA said not ready, and no merge rests on the reviewers alone.
- 2026-12-30, code-reviewer: verdict accept for commit d82eee0544e8bb78b403078b815b407feea5fad4: DOC-022 review r8: accept; the step 2 sentence matches run_job.py's SOURCES in a replay (d82eee05), docs_check 0 missing and 0 stale, only the ticket's paths changed; one note, no change needed.
- 2026-12-30, orchestrator: The verdict line above holds the last reviewer's own words a second time, in the tool's fixed form. Merged onto the audit's branch as `625ec4aa`: both briefs are byte for byte the reviewed commit's (`cmp`), `docs_check` finds 0 missing paths and 0 stale commands, and `reference.py --check` says 0 differ. QA plays the brief again on the merged state before the ticket closes.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 625ec4aae9b91622b9ed5bfc168015834450b1ee: QA at c05b689b: ready. M1 is fixed: a branch holding the queue's commit goes on and the comparison returns 0; a differing source returns 1. Follow-up wanted: SOURCES leaves out docs/, .claude/ and tickets, which some script-check jobs read. No pool machine has run.
- 2026-12-30, orchestrator: The verdict line above is QA's own (the agent that said not ready for the brief's first form; it played the merged brief again in made-up repositories at `c05b689b`, whose two briefs are byte for byte those of `625ec4aa`, and gave its verdict for `625ec4aa`). Its one should-fix lies mostly in the job runner, outside this ticket's paths, and is filed as TLS-186: for a job of the kind `script-check` the list `SOURCES` does not hold everything the command reads (`docs/`, `.claude/`, the tickets), so step 2's words 'can run or read' say more than the list does for that kind; TLS-186 puts the script and that sentence right together, and no `script-check` job goes to a pool slot before it. The orchestrator read the kind's commands in `agents/config/resources.yaml` and the list: the finding holds. No pool machine has run.
- 2026-12-30, orchestrator: review to complete. Reviewed (accept at d82eee05, a reviewer that wrote none of it) and checked by QA (ready for 625ec4aa, played again in made-up repositories after its first not-ready). On the audit's branch as 625ec4aa; not yet on `dev`. Follow-up: TLS-186.
