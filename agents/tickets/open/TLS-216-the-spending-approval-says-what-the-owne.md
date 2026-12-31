---
id: TLS-216
team: tools
owner_team: engineering
title: The spending approval says what the owner decided: checks in parts with no end day, a paid round by its own entry
status: implementing
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Keep it, and run it in parts on check machines. Record this as always bring a yes from me, I would always want long runs split like this where possible. [The owner's own words on the story check after the audit, Dec 30, 20:09 UTC.] Heavily recommended: splitting. Whenever a run is long (a check, a simulator job, a player round) I split it across up to five cloud machines without asking again, with no end day. Checks start freely. A simulator job or a player round still starts only on your own yes for that job, as you chose today; once you gave it, splitting it needs no second yes. [The option the owner chose at 20:14 UTC, as it was put to them.] Also you are not locked to 5 machines for very large simulations or player runs you should use as many VMs/sessions are allowed [The owner's own message of 20:15 UTC.] Best for us: any gate check. Any check of the push gate may run in parts on the five machines, until the approval's end day. [The option the owner chose at 20:00 UTC.]
size: hard
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review
evidence: the ledger of the audit, section 4, rows O66, O82, O83 and O85 (the owner's words of Dec 30, 20:00 to 20:15 UTC); `agents/config/resources.yaml`, `spending.covers`: one list of kinds, one number of machines (5) and one last moment (2026-12-31T19:00:00Z) for everything; `agents/orchestrator/job_auth.py`, `covers_fault()` and `spending_fault()`: a covered kind is covered until that one moment, and a moment is required; `agents/orchestrator/scheduler.py`, `held()`: a job for a pool slot is held when as many slots are in use as `spending.covers.machines`, whatever the job's kind
depends_on: TLS-131
paths: agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/config/resources.yaml, agents/orchestrator/reference.py, docs/ops/reference/approvals.md, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_reference.py, tests/tools_check.py, docs/WORKFLOWS.md, docs/ops/how-to/14-escalate-owner-gated-work.md
assignee: senior-coder-7
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_reference test_run_job test_sim_jobs; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
On Dec 30 the owner decided three things the approval's file cannot say. A long check is always run in parts on
up to five check machines, with no end day and without asking again. A simulator job or a player round still
starts only on the owner's own yes for that job; once that yes is given, splitting the job across machines
needs no second yes. And a very large simulator job or player round is not held to five machines: it may use
as many as are allowed. The file has one end day for everything (Dec 31, 19:00 UTC, after which no check
machine may start), one number of machines for everything, and one list in which a simulator's kind stands
beside the checks. After the end day the next session could not split the story check without a change of
the approval, and a large round could not be given more than five machines without lifting the number for
the checks as well.

## Expected outcome
The approval has two parts that the tools read. The first covers the script-only checks: their kinds, five
machines at once, and either a last moment or the words that there is none. The second is a list with one
entry for each paid round the owner said yes to: its name, its kinds, how many machines it may use at once,
its last moment, the day and the owner's words. A paid job is covered only by an entry that names its round.
Nothing that is refused today is allowed by the new form alone: every entry of the second part is written
from a dated yes of the owner and reaches `dev` as a reviewed change with a second party's word (the guard
`approvals`).

## Proposed change
`agents/orchestrator/job_auth.py`: `spending.covers.until` may be a moment, as now, or the words `no end day`;
the words are a fault unless every covered kind is a script-only check (a kind that needs no model, is no
simulator's kind and no idle work). A new optional list `spending.rounds`: each entry has `round`, `kinds`,
`machines` (1 to `pool.slots`), `until` (a moment, required), `approved_on` and `owner_words`; an entry with a
kind that `covers` also names, with an unknown kind, or without one of its fields is a fault.
`spending_fault()` takes the job's round: a kind in `covers` is judged as now; any other kind is covered only
by an entry that names the job's round and kind, until that entry's moment. `scheduler.py`, `held()`: the
slots in use are counted for the part that covers the job, the checks against `covers.machines` and a round's
jobs against that round's `machines`. An approval in today's form, with a moment and without `rounds`, reads
as today, so every test that builds one stays as it is. `agents/config/resources.yaml`: the checks' part
names the seven script-only kinds, five machines and `no end day`, with the owner's words of Dec 30;
`sim-share` leaves that list, and the one simulator job the owner approved (one cloud machine, until Dec 31
19:00 UTC) is an entry of `rounds` while it is still to run, or no entry once it has run. `reference.py` and
its generated page show both parts. No player and no simulation is started by this ticket, and none becomes
startable by it: the players' kinds are in neither part.
It changes how the owner's spending approval is written and read: the owner's yes.

## Accepted when
- Tests in made-up queues: a check job is planned after the old end day when the checks' part says `no end
  day`; `no end day` beside a simulator's or a players' kind is a fault; a simulator job is held without an
  entry for its round, with an entry for another round, after its entry's moment, and when its round's
  machines are all in use, and is planned inside all four; a sixth check machine is held as before while a
  round uses its own count; an entry asking for more machines than `pool.slots` is a fault.
- Old form against new over every made-up approval of the existing tests: the same verdicts.
- On the repository: the players' kinds and `idle-sim` are held exactly as before; `check_config.py` gives 0
  faults; the generated page follows.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aq.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Keep it, and run it in parts on check machines. Record this as always bring a yes from me, I would always want long runs split like this where possible. [The owner's own words on the story check after the audit, Dec 30, 20:09 UTC.] Heavily recommended: splitting. Whenever a run is long (a check, a simulator job, a player round) I split it across up to five cloud machines without asking again, with no end day. Checks start freely. A simulator job or a player round still starts only on your own yes for that job, as you chose today; once you gave it, splitting it needs no second yes. [The option the owner chose at 20:14 UTC, as it was put to them.] Also you are not locked to 5 machines for very large simulations or player runs you should use as many VMs/sessions are allowed [The owner's own message of 20:15 UTC.] Best for us: any gate check. Any check of the push gate may run in parts on the five machines, until the approval's end day. [The option the owner chose at 20:00 UTC.]"
- 2026-12-30, orchestrator: proposed to approved. the owner's words of Dec 30 are recorded on it
- 2026-12-30, orchestrator: From the review of TLS-131 (Dec 30, at 558a5d99), three notes in the files this ticket holds next: (1) job_auth.py `needs_own_yes`: a simulator kind that holds another group beside `sim` and names the program as ./agents/sim/sim.py is not recognised, so it could be given a retry (no real kind does this; the settings are guarded). (2) `build` and `fleet-check` are in the group `sim` but count as script-only checks; they still need a dated yes as before: say so where the kinds are described. (3) scheduler.py `Queue.held`: the local name `own` is used for the own-yes flag and, a few lines later, for the set of the job's slot.
- 2026-12-30, orchestrator: From the build of TLS-133 (Dec 30): the opening text of agents/orchestrator/job_auth.py says of a machine that was replaced and has not put its games back first that 'it plays them from the start, a second time'. Since TLS-133 the launcher starts nothing where the checkout holds their saved games (and plays them a second time only where it does not). Put the sentence right when this ticket changes the file.
- 2026-12-30, orchestrator: For this ticket's builder (from the review of TLS-234, Dec 30): `yes_fault()` in agents/orchestrator/scheduler.py ends its refusal of a past day with "withdraw it and add the job again with the owner's yes for it"; shown by `sim_jobs.py` for a plan that was never added, the sentence reads oddly. If this ticket changes that text anyway, say what holds for a plan not yet in the queue.
- 2026-12-30, orchestrator: From the review of TLS-131's documents (Dec 30): the scripts' own texts say 'a failed paid job waits for the owner' (scheduler.py's opening text, about line 80, and its settings error, about line 279; the comment on job_kinds in agents/config/resources.yaml, about line 58). That is broader than the rule: a script-only check on a pool slot is paid too and is retried as its kind says. Whoever builds this ticket narrows the three texts to 'a failed job of a kind that needs the owner's own yes waits for the owner' while changing these files.
- 2026-12-31, orchestrator: For this ticket's builder and writer, from DOC-035's review (Dec 31): the generated page docs/ops/reference/approvals.md (its opening lines, written by reference.py) and docs/ops/how-to/14-escalate-owner-gated-work.md still send the reader to the audit's ledger, section 4, for the list of what stays closed without the owner's yes; the standing list is now in docs/WORKFLOWS.md, 'Jobs and locks' (DOC-035). Point there while changing these files; the ledger stays the place of the owner's words.
- 2026-12-31, orchestrator: For this ticket's builder (from the build and review of TLS-157, Dec 31): a setting of an authorized play job changed in agents/orchestrator/authorized_jobs.json after the owner's yes is noticed by no script at run time: job_auth.py's SOURCES does not list that file, `scheduler.py authorize` writes no digest into the entry, and the queue's digest of a `JOB=ID` line holds the id, not the settings. What notices it today is the push gate's guard `approvals` on the way to `dev`. Do NOT build a digest for the list in this ticket (a ticket of its own is proposed for it, for the owner's yes); where this ticket's texts describe what the play line checks, they say no more than the scripts do.
- 2026-12-31, orchestrator: For this ticket's builder, from QA of TLS-131 and TLS-234 (Dec 31, at 3674d175): (1) scheduler.py, `yes_fault` (the sentence that ends 'withdraw it and add the job again with the owner's yes for it') and the TICKET line of `plan()`: the sentence cannot be followed as written: after a failed simulator job or an ended yes, `add` refuses the same id ('the queue already has a job'), and a new id is refused for the same key or the same work unless the plan names a new folder and `repeat_on_purpose`; docs/WORKFLOWS.md says the latter. Make the two lines say what works today (a new entry with a new id, its own result folder, `repeat_on_purpose` and the owner's new yes); the planner's part is a ticket of its own. (2) agents/orchestrator/tests/test_scheduler.py, the helper `lost_slot()` and `CommandLine.test_the_real_queue_and_the_replay_write_nothing`: since TLS-131 the test replays a temporary copy of tests/lost-slot.json to which a helper adds `until`; since TLS-234 the stored file holds `until` itself, but the helper stayed, so no test sees the stored replay break (QA took every `until` out of a scratch copy: both replay tests still passed while `scheduler.py replay` on that file refused). Let the test run the stored file as it is stored again.
- 2026-12-31, the orchestrator: assignee set to 'senior-coder-7' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. its dependency TLS-131 is complete; TLS-157 and DOC-035 are in review; built by a senior coder (size hard) in a worktree of its own
- 2026-12-31, senior-coder-7: TLS-216 built (08709b6a, pages 56032ed0): spending.covers may say `no end day` for script-only checks alone; spending.rounds holds one entry per paid round with its own slots and last moment; the play line and `authorize` take a round; the repository's approval names seven check kinds, five slots, no end day, no round. Old scripts against new in today's form: 41 approvals x 2 pools, 37,440 plans, the same verdicts. tools_check 184 OK (4 skipped), check_config 0 faults, reference 0 differ, docs and evidence clean; orchestrator tests 376 with 1 failure, plus 1 in test_locks.Settings: both quote the old approval in files outside the paths, and pass with the lines proposed in the report. BASE's scripts refuse the new settings, so scripts and settings must be pushed together.
- 2026-12-31, orchestrator: The line above is the builder's own (senior-coder-7, its report of Dec 31; commits 08709b6a for the code and 56032ed0 for the pages written again by the script). It reported NOT DONE for one reason: two older tests in files OUTSIDE this ticket's paths quote the approval as it stood before and fail at its commit (test_locks.Settings.test_what_the_owner_set_and_what_must_agree; test_sim_jobs.Stored.test_the_yes_is_the_callers_and_is_written_as_given); I ran both at 56032ed0 and saw both fail as it says (the output is stored: agents/results/audit-dec30/evidence/tls-247-red-at-08709b6a.txt). MY DECISION: the owner's recorded yes holds this ticket's list of files still (it may lose an entry, never gain one), so the two tests are changed by a ticket of their own, TLS-247 (filed today, approved under the owner's O29: it changes no rule, it is the tests' side of this change), built on this ticket's reviewed commit by another coder, read by a reviewer that built neither, and merged right after this ticket: the commit of TLS-216 alone is never pushed. The builder gave the exact lines; its reviewer is asked whether they are as strict as before. The builder also corrects my notes: docs/ops/reference/approvals.md is written by hand, not by the script (it is in this ticket's paths; the reviewer reads its change as a document). The documents outside the paths that become untrue (a diagram, a how-to, a tutorial, an explanation page) are passed on to DOC-018. The review of the change as built is running.
- 2026-12-31, code-reviewer: verdict accept for commit 56032ed04306015b4ac7a2b47335425aec06a92b: TLS-216 reviewed at 56032ed0: accept; old and new verdicts match on today's form, only the two outside tests fail (TLS-247); notes for the merge: two docs_text sentences, more documents for DOC-018, the play line does not compare rounds with the queue job (TLS-243).
- 2026-12-31, orchestrator: The line above is the reviewer's own (one agent, 142,945 tokens by the workflow's own count; it read the change as built, as decided). Accept at 56032ed0: nothing in the ticket's files is to be put right, so no fixer ran. It ran the orchestrator's whole test folder at the builder's commit: 809 tests, and only the two tests outside the paths fail (TLS-247), each for the builder's reason; both pass with the base's scripts and settings. Old against new on 1,266 random queues in today's form: no verdict differs. What follows from its findings, by my decision: (1) two sentences of the builder's proposed text for the commands document are written otherwise by the documents' writer: `covers` names these seven kinds today, and two more script-only checks (fleet-check, picture-sheets) may stand beside `no end day`; and an entry that is not whole is a settings fault that refuses the whole queue, free work included (only a yes dated in the future holds the paid work alone). (2) More documents that become untrue: to DOC-018's Log. (3) Nothing compares the round an authorized players' entry names with the round of the queue's job: a job of one round can start the players of another round's entry, never players without an entry; today's form has no rounds, so nothing is looser than before: to TLS-243's Log (it needs the owner). (4) A made-up kind that starts the simulator as a module, or through `bash -c`, would pass beside `no end day`: no real kind does, and a new kind is a guarded change of the settings; kept for a follow-up ticket of low priority. (5) The lines proposed for the two outside tests are judged as strict as before; that the simulator planner's test would not notice an ignored round (the queue's own tests do) is in TLS-247's notes.
