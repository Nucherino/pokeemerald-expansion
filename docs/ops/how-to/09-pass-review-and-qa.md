# Pass review and QA

Take a built change through a reviewer that did not build it and through QA, and know what a script holds and
what only a rule holds. Every command here only reads.

**Who does what:** builder, reviewer and QA are always three different agents (the owner's choice O6,
[the ledger](../../../agents/results/audit-dec30/ledger.md), section 4). The orchestrator starts the reviewer and
QA, records what they say and moves the ticket. A builder moves nothing and reviews nothing of its own.

## Preconditions

- The change is committed, inside the ticket's `paths`
  ([stage a change](08-stage-a-zero-cost-change.md)).
- The ticket names its builder and the checks it needs.
- The reviewer built none of it. QA neither built nor reviewed it.

## Command or action

Outputs are from Dec 30. `...` marks what was cut. Your ticket is in `agents/tickets/open/`.

### 1. See who the ticket names

```sh
grep -E '^(status|assignee|reviewer|tests):' agents/tickets/archive/TLS-121-*.md
```

```text
status: complete
assignee: coder-16
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
```

### 2. Follow the order

1. The builder reports its last commit and a line for the Log.
2. While the ticket is in `testing`, the orchestrator names the reviewer and starts it
   ([assign a reviewer](05-assign-a-reviewer.md)). The reviewer reads the change against the ticket, tries to make
   it fail and reports. It changes nothing ([its role](../../../.claude/agents/code-reviewer.md)).
3. Faults are fixed in a new commit, and the reviewer reads again: its verdict must be about the last commit. The
   audit of Dec 30 went further, as its own practice recorded in its ledger: "a ticket does not leave
   `implementing` before the reviewer has seen the last commit" (the ledger, section 10, entry 06:30). Either way,
   no ticket is merged, moved on or closed on a verdict about an older commit.
4. After its report is in the Log, the ticket moves to `review` ([move a ticket](03-move-a-ticket.md)). The tool
   refuses that move when no reviewer is named or the reviewer built the change; naming alone does not move it.
   Once the Log holds a verdict line ([guide 05](05-assign-a-reviewer.md)), it also refuses it unless the
   reviewer's newest verdict accepts the commit the move names.
5. QA checks the merged change in a checkout of its own and runs the checks again
   ([assign QA](06-assign-qa.md); [its role](../../../.claude/agents/qa-release.md)).
6. `dev` moves by fast-forward after review, QA and the gate (the ledger's choice O1;
   [run the push gate](10-run-the-push-gate.md)). The orchestrator closes the ticket
   ([assign QA](06-assign-qa.md)).

A line recorded for a reviewer or for QA holds that agent's own Log line, word for word; what the orchestrator adds
goes in a line of its own. The ledger's entry 06:30 (section 10) gives this rule, with the clause on `implementing`
in point 3, as its "Rule since".

### 3. See that the reviewer saw the last commit

```sh
git log --oneline origin/dev..HEAD
grep -E '^- [0-9-]+, (code-reviewer|qa-release): |implementing to testing' agents/tickets/archive/TLS-121-*.md \
    | cut -c1-90
```

The first lists your branch's commits, the newest on top. The second, on a closed ticket:

```text
- 2026-12-30, qa-release: seen again by QA of TLS-108 (Dec 30): with dev set to approved:
- 2026-12-30, code-reviewer: review of 6d0ed99d: ACCEPT, with one should-fix that goes to
- 2026-12-30, code-reviewer: Review of c28a0a0c: FIX asked once more. retired_profiles now
- 2026-12-30, code-reviewer: Review of e0c645a0: ACCEPT. Every wrong shape of retired_prof
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, qa-release: QA of the merged commit 5aca4fca, read at 74660c51 in a checkout
```

The last review names `e0c645a0`, and the ticket left `implementing` after it. The newest commit of your change
must be the one that the last review names.

### 4. See what the tool asks

```sh
grep -A9 'if state in ("review", "complete"):' agents/tickets/ticket.py | cut -c1-110
```

```text
    if state in ("review", "complete"):
        if t["reviewer"] in (NONE, UNKNOWN):
            raise No(f"{ticket_id} has no reviewer (`set {ticket_id} reviewer NAME`)")
        if person(t["reviewer"]) in {person(name) for name in [t["assignee"], *earlier_builders(body)]}:
            raise No(f"{t['reviewer']} built {ticket_id} and cannot be its reviewer")
        if state == "complete" and not documents_only(t["paths"]) and (found := seated_qa(t, body)):
            way = (f"name another reviewer: `set {ticket_id} reviewer NAME`" if found[1] == "its reviewer"
                   else f"`move {ticket_id} rejected --why ...`, and file the work as a new ticket")
            raise No(f"{ticket_id}: {found[0]} is the QA seat and {found[1]}, so the ticket does not close on 
        named, given = named_commit(commit) if commit else "", verdicts(body)
```

That is what the two moves ask about who built and who reviews. Names are compared, not agents. The condition
that starts with `if state == "complete"` is for that move alone, and not for a ticket whose paths are all
documents or records. It refuses a ticket whose builder, earlier builder (by the Log) or reviewer is the QA seat:
`qa-release`, with or without a number. The lines after these read the **verdict lines**, the Log lines that
`log --verdict` writes. Once the Log holds one, the move needs `--commit`, and the reviewer's newest verdict must
be `accept` or `ready` and count for that commit ([guide 05](05-assign-a-reviewer.md)). For `complete`, QA's newest
must be `ready` and count for it too. Only where every path is a document or a record may QA's be missing, and one
that is there must still accept ([guide 06](06-assign-qa.md)).

| Rule | What holds it |
|---|---|
| the reviewer is not a builder, by name | `ticket.py`: `set`, the moves to `review` and `complete`, `check` |
| the QA seat is not a ticket's builder or reviewer, by name | `ticket.py`: `set`, `move ID complete` where QA's word is asked, `check` on a ticket not closed |
| a reviewer is named before `review` | `ticket.py move` |
| the newest verdicts accept the files of the commit the move names | `ticket.py move`, once the Log holds a verdict line |
| a review took place | no tool |
| the reviewer saw the last commit | no tool: the move looks at the commit it is given |
| the Log line is the reviewer's or QA's own | no tool: `--by` is text |
| QA's `ready` is in the Log at `complete`, unless every path is a document or a record | `ticket.py move` |
| QA happened, and by a third agent | no tool: `--by` is text; the push gate asks for no QA |
| the change is merged before `complete` | no tool |
| each needed check has a passing record | the push gate |
| a changed guarded file, or a check left out, has a second party's word | the push gate |

Apart from that word, the gate asks for no review and no QA. It does run `ticket.py check`, one of the checks
for every change.

### 5. Check the tickets and the guards

```sh
python3 agents/tickets/ticket.py check
python3 agents/orchestrator/pre_push.py --list
```

The first prints `... tickets, 0 faults` as its last line. Before it, lines that start with `note:` may stand on
the error stream (closed tickets whose files changed later); they are no faults. In the second, each `guard` line
asks for a second party's word ([a changed check script](16-investigate-a-check-script-change.md)).

## Expected result

- The reviewer's verdict (`accept`, `fix` or `reject`) is recorded for the last commit.
- QA's verdict on the merged commit is recorded, with what it did not check.
- The ticket is `complete`.

An `accept` approves no merge, and a QA "ready" is a recommendation. Neither is the owner's yes.

## Evidence to inspect

- The ticket's Log and its `reviewer` field.
- The check records in `agents/results/checks/` ([status](01-check-branch-and-gate-status.md)).
- [`test_tickets.py`](../../../agents/orchestrator/tests/test_tickets.py): `test_the_builder_is_not_the_reviewer`,
  `test_what_a_move_needs`, `test_a_ticket_goes_through_every_state` (a ticket of documents becomes `complete` with
  no QA line and no merge) and the classes `ClosingAsksForQa` and `TheQaSeat`.

## If it fails

| What happens | Next |
|---|---|
| the reviewer asks for a fix | the builder fixes in a new commit; the reviewer reads that commit too |
| QA finds a fault | [assign QA](06-assign-qa.md), "If it fails" |
| `refused:` about a verdict or a commit | [move a ticket](03-move-a-ticket.md), "If it fails" |
| `refused:` on a reviewer or a move | [assign a reviewer](05-assign-a-reviewer.md), "If it fails" |
| the gate refuses the push | [why a push is refused](12-triage-a-failed-push-gate.md) |
| no review of the last commit | ask the orchestrator for one; write no line for the reviewer |

## Blast radius

The steps here read only. A review and QA change no file of the repository. Recording and moving change one
ticket and the board files.

## Rollback

For a verdict in the Log, the repository defines no rollback: the line stays. A closed ticket can be reopened
([assign QA](06-assign-qa.md), "Rollback"). For a change that `dev` already holds, the repository defines no
rollback: stop and ask the orchestrator.

## Escalation

- The orchestrator: a finding you disagree with, a check that QA cannot run, a red check (it is put right before
  anything else).
- The owner, through the orchestrator: a finding that is a question of balance, story or taste
  ([escalate](14-escalate-owner-gated-work.md)).
