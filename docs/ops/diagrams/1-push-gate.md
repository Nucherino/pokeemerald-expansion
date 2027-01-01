# Which checks does a push need, and what stops it?

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 330}}}%%
flowchart TD
    CH["changed files,<br/>origin/dev to HEAD<br/>(check records left out)"] --> RT["the routing table<br/>picks the checks<br/>(pushed table and<br/>branch's table)"]
    RT --> TIERS
    subgraph TIERS["the twenty checks, by tier"]
        direction TB
        QU["quick: docs, evidence,<br/>tickets, config,<br/>orchestrator-tests,<br/>game-tables, tools, sets, sim-tests,<br/>calibration-tests,<br/>calibration-check"]
        BU["build: build,<br/>unit-tests, palettes"]
        PL["play: smoke, server,<br/>play-tools, harness,<br/>double-ko, story"]
        QU --> BU --> PL
    end
    TIERS --> RUN["run each needed check<br/>under its locks<br/>(guide 10). A pass the<br/>gate counts is not run<br/>again; the build may<br/>still rebuild the ROM"]
    RUN --> J{"exit code 0, pass line,<br/>no fault line, and an equal<br/>line's two counts agree?"}
    J -->|"no"| KO["record: failed (beside a<br/>committed one: NAME.run-2.json)<br/>later tiers do not run (guide 12)"]
    J -->|"yes"| OK["record: passed<br/>COMMIT/NAME.json (beside a<br/>committed one: NAME.run-2.json)"]
    OK --> PU["commit the records,<br/>push (guide 10)"]
    PU --> BM{"pre-push hook:<br/>from a builder's<br/>machine?"}
    BM -->|"yes"| OWN{"new commits on<br/>its own branch,<br/>and nothing else?"}
    OWN -->|"yes"| SENT
    OWN -->|"no"| NO
    BM -->|"no"| HK{"to dev or<br/>master?"}
    HK -->|"another branch"| NJ(["not judged"])
    HK -->|"yes"| G1{"no deletion, and<br/>the table is whole,<br/>in the commit and<br/>as checked out?"}
    G1 -->|"yes"| G2{"master:<br/>allowed, and<br/>already on dev?"}
    G2 -->|"yes, or to dev"| G3{"a fast-forward?"}
    G3 -->|"yes"| G4{"each needed check:<br/>a record for this<br/>commit, or all<br/>its parts?"}
    G4 -->|"yes"| G5{"each passed,<br/>or left out by a<br/>second party?"}
    G5 -->|"yes"| G6{"each pass fits<br/>its definition and<br/>a clean tree?"}
    G6 -->|"yes"| G7{"played the ROM<br/>the build record<br/>names?"}
    G7 -->|"yes"| G8{"guarded files:<br/>a second party's<br/>word?"}
    G8 -->|"yes"| SENT(["the push goes on"])
    G1 & G2 & G3 & G4 -->|"no"| NO(["push refused:<br/>no push to ...<br/>(guide 12,<br/>guard: guide 16)"])
    G5 & G6 & G7 & G8 -->|"no"| NO
```

## How to read it

Read from the top. The upper half is a run of `agents/orchestrator/pre_push.py`. It takes a committed tree, writes
records and can build the ROM: whoever brings the change to `dev` runs it, the orchestrator. A committed pass
that the gate would count is not run again. A committed build pass is the exception: the build runs again when
the ROM here is missing or another one, and either a check that plays it is still to run or `--only build` is
given; that rebuild writes no record. So a second run can rebuild the ROM: look first
([guide 10](../how-to/10-run-the-push-gate.md), "Preconditions"). Where a check's entry names `parts` and an
`equal` line, a pass also needs that line's count to be the number of words the run played: a part's share, or all
of `parts` for a whole run. The lower half is what the hook asks at a push; there the change is counted from the
commit the remote branch holds. On a builder's machine (`agents/orchestrator/BUILDER.md`) the hook asks about every
push, to any branch or tag, and only new commits on that machine's own branch, `claude/build-slot-N`, go through; no
record is asked for there, and none opens `dev` or `master`. Everywhere else only a push to `dev` or `master` is
judged. Diamonds are questions; from "no deletion" on, any "no" refuses the push. A deletion, a table fault or
a push that is not a fast-forward ends the questions at once. The other problems are printed together, one `no push
to` line each. Records count for the pushed commit, or for an earlier one when only records were added since. The
hook is this machine's: it is not GitHub's branch protection.

To act: [run the push gate](../how-to/10-run-the-push-gate.md),
[find out why a push was refused](../how-to/12-triage-a-failed-push-gate.md),
[look into a guarded file](../how-to/16-investigate-a-check-script-change.md). Which path asks for which check:
[the push gate's checks](../reference/push-gate-checks.md). The locks of a run: [picture 2](2-locks-in-time.md).

## Where each line comes from

In this table `pre_push.py` is `agents/orchestrator/pre_push.py`, and "routing" is
`agents/config/test-routing.yaml`.

| From | To | The arrow means | Shown by |
|---|---|---|---|
| changed files | routing table picks | the paths choose the checks | `pre_push.py`, `changed`, `needed` |
| routing table picks | the twenty checks | these, plus those of every change | routing `rules`, `always`, `checks`; `pre_push.py`, `both`, `asked` |
| quick | build | the order of the tiers | routing `tiers`; `pre_push.py`, `needed` |
| build | play | the order of the tiers | routing `tiers`; `pre_push.py`, `needed` |
| the twenty checks | run each needed check | each runs under its kind of job | `pre_push.py`, `run` (`rebuild`), `run_check`, `passed_before` |
| run each needed check | exit code, pass line, equal counts | the run is judged | `pre_push.py`, `judge` (its `equal` line) |
| exit code, pass line, equal counts | record: failed | not a pass; later tiers stay unrun; the record is written too | `pre_push.py`, `judge`, `run_check`, `write_record` |
| exit code, pass line, equal counts | record: passed | a pass, stored; beside a committed record it is NAME.run-2.json | `pre_push.py`, `write_record` |
| record: passed | commit the records, push | records travel with the push | `pre_push.py`, `run`, `covered` |
| commit, push | pre-push hook | Git asks the hook | `.githooks/pre-push` |
| from a builder's machine | its own branch | git's setting `monotype.buildSlot`, or a branch `claude/build-slot-N` checked out: every push is asked about | `.githooks/pre-push`; `pre_push.py`, `build_branch` |
| its own branch | the push goes on | new commits on `claude/build-slot-N` | `pre_push.py`, `builder_fault` |
| its own branch | push refused | another branch or a tag, a deletion, no fast-forward, or a slot that cannot be told | `pre_push.py`, `builder_fault` |
| from a builder's machine | to dev or master | any other checkout | `.githooks/pre-push` |
| to dev or master | not judged | from any other checkout only `dev` and `master` are asked | `.githooks/pre-push` |
| to dev or master | no deletion | the hook asks `--gate` | `.githooks/pre-push`; `pre_push.py`, `gate` |
| no deletion | master: allowed | next question | `pre_push.py`, `gate` |
| master: allowed | a fast-forward | next question | `pre_push.py`, `gate` |
| a fast-forward | a record for this commit | next question | `pre_push.py`, `gate` |
| a record for this commit | passed or left out | next question | `pre_push.py`, `gate` |
| passed or left out | fits the definition | next question | `pre_push.py`, `gate` |
| fits the definition | played the ROM | next question | `pre_push.py`, `gate` |
| played the ROM | guarded files | next question | `pre_push.py`, `gate` |
| guarded files | the push goes on | no problem was found | `pre_push.py`, `gate`, `main` |
| no deletion | push refused | deletion, or the table is missing, broken or differs | `pre_push.py`, `gate`, `routing`, `whole`, `guarded_in_full` |
| master: allowed | push refused | `master` closed, or the commit is not on `dev` | `pre_push.py`, `gate`; routing `master.pushes_allowed` |
| a fast-forward | push refused | the branch has commits the push drops | `pre_push.py`, `gate` |
| a record for this commit | push refused | missing, unreadable, for another commit, or parts that make no set | `pre_push.py`, `record_at`, `part_records` |
| passed or left out | push refused | failed, or left out without a second party and a reason; a part is not left out alone | `pre_push.py`, `gate`; routing `second_parties` |
| fits the definition | push refused | other command or lines, unclean tree, or the check redefined | `pre_push.py`, `vouches`, `gate` (`REDEFINED`) |
| played the ROM | push refused | a play record names another ROM than the build's | `pre_push.py`, `gate` |
| guarded files | push refused | no word, or a word for other paths | `pre_push.py`, `guarded`, `unapproved`; routing `guards` |
