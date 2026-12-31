# Something failed: what do I look at, and who takes it?

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 330}}}%%
flowchart TD
    S(["something failed<br/>or was refused"]) --> Q{"what do<br/>you see?"}
    Q -->|"no push to ..."| PG["read each line<br/>(guide 12)"]
    Q -->|"a check or<br/>test failed"| T["save the record,<br/>look at the behaviour<br/>without the check<br/>(guide 16, step 3)"]
    Q -->|"lock-timeout,<br/>timed-out,<br/>no build now"| LK["see what<br/>holds what<br/>(guide 11)"]
    Q -->|"a yes of the owner is missing,<br/>expired, or does not cover the job:<br/>refused or HELD"| AP["start nothing<br/>(guide 14)"]
    Q -->|"refused or HELD for another<br/>reason: branch, commit, sources,<br/>tree, ROM, machines"| OR["give it to the<br/>orchestrator"]
    Q -->|"guard NAME"| GD["a guarded file<br/>changed<br/>(guide 16)"]

    PG -->|"a check failed"| T
    PG -->|"guard NAME"| GD
    PG -->|"no record, or<br/>one that does<br/>not fit"| RN["the orchestrator<br/>runs that check<br/>(writes, guide 10)"]
    PG -->|"not a<br/>fast-forward"| FF["fetch, work from<br/>the tip, new records<br/>(guide 12)"]
    PG -->|"left out without<br/>a second party"| SE["run the check: only<br/>a second party may<br/>leave it out<br/>(guide 12)"]
    PG -->|"master not<br/>allowed"| OW["the orchestrator<br/>asks the owner.<br/>Blocked until a yes<br/>(guide 14)"]
    PG -->|"any other line"| OR

    T --> TQ{"what is<br/>at fault?"}
    TQ -->|"the change"| OQ{"is the fix<br/>the owner's?<br/>(guide 14)"}
    OQ -->|"yes: ask<br/>before any build"| OW
    OQ -->|"no"| FX["the builder fixes<br/>it in a new commit<br/>(guide 08). The<br/>check runs again"]
    TQ -->|"a lock"| LK
    TQ -->|"the check"| BR["a broken test:<br/>orchestrator, ticket,<br/>review by another,<br/>then QA (guide 16)"]
    BR --> GD

    LK --> LQ{"the holder"}
    LQ -->|"still runs"| WT["wait: it ends,<br/>or its limit does"]
    LQ -->|"is gone"| NX["the next job<br/>takes over"]
    LQ -->|"damaged file,<br/>or it repeats"| OR

    AP --> OW
    GD --> WD["a second party who<br/>did not build it reads<br/>the change and decides<br/>(guide 16)"]
```

## How to read it

Start at the top with the line you see. Follow one path to its end. The end says who takes it. A job that is held or
refused goes to the owner when a yes is missing, expired or does not cover the job; any other cause goes to the
orchestrator. A line that says how many machines the approval covers at once (`spending.covers.machines`, or a paid
round's own `machines` in its entry of `spending.rounds`) is not a missing yes: no slot is free for that job, and it
is the orchestrator's. What a yes opens, and who may start what: [picture 3](3-who-may-start-what.md) and [who must
say yes](../reference/approvals.md). "Second party" means one of the branch's `second_parties` in
`agents/config/test-routing.yaml`, never the one who built the change. A red check is put right before anything else
([`CLAUDE.md`](../../../CLAUDE.md), "Rules for changes"). Ask whose the fix is before anyone builds it: one that is
the owner's (balance, story and the rest of guide 14) waits for the yes. Keep the printed lines and the record
before you run anything again. A run of a check writes records: it is the orchestrator's, and never a build while a
simulation, a story check or a player runs.

The guides: [11, a failed lock](../how-to/11-triage-a-failed-lock.md),
[12, a refused push](../how-to/12-triage-a-failed-push-gate.md),
[08, stage a change](../how-to/08-stage-a-zero-cost-change.md),
[10, run the gate](../how-to/10-run-the-push-gate.md),
[14, owner-gated work](../how-to/14-escalate-owner-gated-work.md),
[16, a changed check script](../how-to/16-investigate-a-check-script-change.md). The push gate as a whole:
[picture 1](1-push-gate.md). Locks in time: [picture 2](2-locks-in-time.md).

## Where each line comes from

"Guide N" is the file of that number in `docs/ops/how-to/`. `pre_push.py` and `ticket.py` are
`agents/orchestrator/pre_push.py` and `agents/tickets/ticket.py`.

| From | To | The arrow means | Shown by |
|---|---|---|---|
| something failed | what do you see | start here | guides 11, 12, 14, 16 |
| what do you see | read each line | a refused push | `pre_push.py`, `main` (`no push to`) |
| what do you see | save the record | a failed check or test | guide 16, step 3 |
| what do you see | see what holds what | a lock, a limit or a refused build | guide 11, step 1 |
| what do you see | start nothing | a yes of the owner is missing, expired, or does not cover the job | `scheduler.py`, `held` ("no dated yes of the owner"; `spending_ok`: what the approval covers, until when), `yes_fault`; `job_auth.py`, `spending_fault` ("no spending approval is recorded"), `settings_of` (the job's `expires`) |
| what do you see | give it to the orchestrator | refused or HELD for another reason: branch, commit, sources, tree, ROM, machines | `job_auth.py`, `this_checkout`; `run_job.py`, `this_checkout`, `REFUSED`; `scheduler.py`, `held` (the machines of `spending.covers`, or of the round's entry of `spending.rounds`) |
| what do you see | a guarded file | a `guard` line | `pre_push.py`, `gate`, `unapproved` |
| read each line | save the record | `failed` | guide 12, "A record is there and is not a pass" |
| read each line | a guarded file | a second party's word is missing | guide 12, "A guarded file" |
| read each line | run that check | no record, or one that does not fit | guide 12, "A record is missing"; guide 10 |
| read each line | fetch, work from the tip | the branch moved | guide 12, "The push itself" |
| read each line | run the check or ask | a skip that does not count | guide 12, "A check was left out" |
| read each line | the owner | `master` is closed by the table | guide 12, "The push itself" |
| read each line | the orchestrator | a table fault or an unknown line | guide 12, "The push itself", "If it fails" |
| save the record | what is at fault | judge after looking | guide 16, step 3 |
| what is at fault | is the fix the owner's | a real fault: first ask who decides the fix | `CLAUDE.md`, "Who decides"; guide 08, "Preconditions" |
| is the fix the owner's | the owner | balance, story and the like: the yes comes before the build | `CLAUDE.md`, "Who decides"; guide 14 |
| is the fix the owner's | the builder fixes it | a fix that needs no yes | guide 16, step 3; guide 08 |
| what is at fault | see what holds what | the cause is outside the commit | guide 12, "A record is there and is not a pass" |
| what is at fault | a broken test | the check is wrong | guide 16, step 3 |
| a broken test | a guarded file | a changed check needs a second party's word | `agents/config/test-routing.yaml`, `guards` |
| see what holds what | the holder | read `status` | guide 11, step 2 |
| the holder | wait | `running`, or left behind by a killed job | guide 11, "Expected result" |
| the holder | the next job takes over | `gone` | guide 11, "Expected result" |
| the holder | the orchestrator | damaged file or repeated timeout | guide 11, "Escalation" |
| start nothing | the owner | the question goes through the orchestrator | guide 14, "Escalation" |
| a guarded file | a second party | only a second party gives the word | guide 16, step 5; `pre_push.py`, `unapproved` |
