# Escalate owner-gated work

Bring the owner a decision that only the owner may make, and do not mistake something else for the answer. One
picture shows what may start and where the owner's yes stands in the way:
[what may start](../diagrams/3-who-may-start-what.md).

## Preconditions

- You have read [`CLAUDE.md`](../../../CLAUDE.md), "Who decides" and "Talking to the owner", and
  [the ledger](../../../agents/results/audit-dec30/ledger.md), section 4.
- Only the owner's word is a yes. The orchestrator asks for it and records it.
- Only the orchestrator writes tickets, and only in the main checkout
  ([`agents/tickets/README.md`](../../../agents/tickets/README.md)).

**None of these is a yes:**

| Not a yes | For example |
|---|---|
| an earlier recommendation | "recommended" beside an option the owner has not chosen |
| an empty or permissive setting | until Dec 30, `.claude/settings.json` let the players' play line run without a question; a round still needed the owner's word |
| a ticket marked ready | a review or QA verdict "ready"; `approved` on a ticket with `needs_owner: no` |
| a successful dry run | the queue's plan says nothing is wrong |
| an agent's suggestion | a lead's proposal, a coder's report |
| an earlier conversation | what you remember was said, with no record of it |
| an allowance that is there | tokens left, or a spending approval: each job still needs the owner's dated yes (for a simulator job on the orchestrator's own machine that can be the standing yes of Dec 31, 2026, good until Jan 7, 2027: `docs/WORKFLOWS.md`, "Balance") |

## Command or action

1. See whether the work needs the owner:

```
sed -n '/^## Who decides/,/^## Rules for changes/p' CLAUDE.md
```

It prints that section. Then read the standing list of what stays closed in
[`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks". The owner's own words for it are in the ledger
(`agents/results/audit-dec30/ledger.md`, section 4):

```
sed -n '/^### What stays closed/,/^- "Making game-design/p' agents/results/audit-dec30/ledger.md
```

```
### What stays closed without the owner's approval (the brief of Dec 30, word for word)

"The following operations are prohibited until the required explicit, dated owner approval is present and
verified:"

- "Running `fleet.sh play`."
- "Starting cloud/player/simulator jobs."
- "Running Phase 7 paid validation."
- "Changing `.claude/settings.json`."
- "Changing the `fleet.sh play` authorization rule."
- "Modifying frozen game, ROM, simulator, calibration, saved-game, or stored-result surfaces."
- "Enabling GitHub checks or changing branch protection."
- "Authorizing a new player round."
- "Making game-design decisions that are explicitly owner-gated."
```

The standing list is stricter than "tool fixes" in "Who decides", and wins where both apply: what it closes needs
the owner's approval also when the change is a fix. The brief's line on frozen surfaces is the exception: that
freeze was the audit's. The standing list's line on them says what holds now: for the game, "Who decides", so a bug
fix needs no yes; for stored files, `tests/evidence_check.py`. The ledger's table in the same section holds the
approvals given so far; an operation that the standing list closes and no row covers is closed. If in doubt, ask.

2. Look at the ticket (`TLS-131` is an example):

```
grep -E "^(status|needs_owner|owner_yes):" agents/tickets/*/TLS-131-*.md
```

3. For paid work, read the spending approval: whether, since when, what it covers and until when.

```
grep -E "^  (approved|approved_on):" agents/config/resources.yaml
grep -E "^ +(- )?(round|kinds|machines|until):" agents/config/resources.yaml
```

4. Write the question and give it to the orchestrator, which asks the owner:
   - plain words, the result first, short enough for a phone;
   - what it changes, and what it does not cover;
   - **one decision a question**, with the options;
   - for a redesigned screen, three options as pictures.

   The owner's decisions of Dec 30 are recorded in this form: the question, the chosen option word for word,
   what it does not cover ([the ledger](../../../agents/results/audit-dec30/ledger.md), section 4; when they
   were answered, section 10). The table keeps the chosen option, not the others. One row:

```
grep "^| O3 |" agents/results/audit-dec30/ledger.md
```

5. While the answer is out, **the orchestrator** marks the ticket blocked, and other work goes on. This writes
   the ticket and the board:

```
python3 agents/tickets/ticket.py move ID blocked --why TEXT
```

6. After the owner has answered yes, **the orchestrator** records the day and the owner's own words, then moves
   the ticket back to the state it was in (its `resume` field). Never before the answer. `yes` is taken only on a
   ticket that is `proposed` or later with all four sections written ([move a ticket](03-move-a-ticket.md), "If
   it fails"). Set the
   ticket's `paths` and `tests` before `yes` (`ticket.py set`, which writes): under the recorded yes `tests`
   cannot be changed and `paths` only loses entries.

```
python3 agents/tickets/ticket.py yes ID DATE "WORDS"
python3 agents/tickets/ticket.py move ID STATE
```

## Expected result

Step 2, on Dec 31:

```
status: complete
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: all three. ...
```

(The yes is cut at `...`.) A ticket with no yes shows `owner_yes: -`. The values change as the ticket moves.

Step 3, on Jan 1, 2027:

```
  approved: true
  approved_on: "2026-12-30"
    kinds: [script-check, build, unit-tests, smoke, play-checks, story-check, gate-part]   # ...
    machines: 10                  # pool slots at once
    until: "no end day"
    kinds: [ticket-build]         # ...
    machines: 10                  # ...
    until: "no end day"
```

(A comment is cut at `...`.) The first `kinds`, `machines` and `until` are `spending.covers`: script-only
checks alone, on ten slots at once, with no end day. The second three are `spending.builders`, the owner's standing
yes for builders' machines, which are sessions of a model and no check: counted in the same ten slots, also with no
end day. Neither covers players, a simulator job on a cloud machine or idle simulator work. A paid round the owner
said yes to shows as an entry with a `round: NAME` line and its own kinds, machines and last moment (a `- ` stands before
the entry's first key, whichever that is); none is recorded today. What the command prints is your checkout's copy;
the players' check reads the one on `dev`.

Step 4 prints that decision's row. Steps 5 and 6 each end with a line that counts the tickets (tried on a copy of
the tickets folder). A blocked ticket shows `status: blocked` and `resume:` its old state. A recorded yes shows as
`owner_yes: DATE: WORDS`.

## Evidence to inspect

**What a script refuses without the yes:**

| Refuses | What | Shown by |
|---|---|---|
| `ticket.py move` | `approved` with `needs_owner: yes` and no yes | `test_the_owners_yes` |
| `ticket.py set` | `needs_owner` back to `no` | `test_the_owners_yes_is_not_taken_back_with_set` |
| `scheduler.py` | holds a paid or simulator job, no dated yes | `test_every_job_still_needs_its_own_dated_yes` |
| `scheduler.py authorize` | a players' job with no spending approval | `test_not_without_the_spending_approval` |
| `fleet.sh play` | players with no authorized job on `dev` | `test_play_a_job_that_may_not_start` |

`fleet.sh` asks `job_auth.py`. The ticket tests are in `agents/orchestrator/tests/test_tickets.py`, the queue's in
`agents/orchestrator/tests/test_scheduler.py`, the play line's in `tests/tools_check.py`.

Under a recorded yes, `ticket.py` also refuses `section`, a `set` of `title` or `tests`, and a `set` of `paths`
that adds an entry or empties the list (`test_section_is_refused_under_a_recorded_yes`,
`test_the_title_and_the_tests_are_held_under_a_yes_and_free_without_one`,
`test_the_paths_lose_entries_under_a_yes_and_never_gain_one`).

**What only a rule holds:**

- That the words are the owner's. `ticket.py` and `scheduler.py` record what they are given.
- That `needs_owner` is `yes` where it should be. The refusal above looks only at that field.
- A round of a team that the orchestrator starts itself ([the teams' guide](../../../agents/teams/README.md)).
- Players started by hand through `batch.sh` or `playthrough.py`
  ([the audit's risks](../../../agents/results/audit-dec30/risks.md), path 2).
- That a queued job's digest is the one the queue wrote. The queue holds a job that no longer matches the digest
  in its yes, but a hand that changes the job and writes a new digest is not stopped
  ([`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks").
- A tuning script's `--owner-yes` or `OWNER_YES=1` is a switch that anyone can type.

A dry run is not evidence of a yes. This one prints no word about an approval when no job in the queue waits:

```
python3 agents/orchestrator/scheduler.py plan --dry-run
```

```
nothing to do
dry run: nothing was recorded, and nothing was started
```

An empty list is not a yes either: with no job listed, no players may start.

```
grep '"jobs"' agents/orchestrator/authorized_jobs.json
```

```
 "jobs": []
```

## If it fails

| You see | Do |
|---|---|
| `refused: ... needs the owner's yes, and none is recorded` | Ask. Do not type words the owner did not say |
| `HELD` with a reason, in a queue's plan | The job waits. Report the reason |
| `no players ...` from the play line | Nothing starts. Report the line |
| No answer yet | The ticket stays blocked. Silence is not a yes |
| The owner says no | The orchestrator rejects the ticket, with why, where its state allows it |
| The yes covers less than the work | Do only what it covers; ask a new question for the rest |

## Blast radius

Steps 1 to 3 change nothing. A wrongly recorded yes lets work start that the owner did not approve: changes to
the game, something public, or paid jobs.

## Rollback

The read steps have nothing to roll back. A yes recorded in error is taken back by **the orchestrator**. This
writes the ticket and the board:

```
python3 agents/tickets/ticket.py unyes ID --why TEXT
```

The Log keeps the yes word for word with the reason, `owner_yes` is `-` again, an `approved` ticket is `proposed`
again, and nothing is rejected. `unyes` takes a `proposed` or `approved` ticket. A ticket in `implementing` goes
back with `move ID approved` first, and one in `testing` or `review` with `move ID implementing`, then
`move ID approved`. A held one first goes back to its `resume` state, and a `discovered` or `analyzed` one first
moves on to `proposed` ([how to move a ticket](03-move-a-ticket.md)). A closed ticket keeps its yes, which a
reopening sets aside. Do not edit the ticket by hand; tell the orchestrator and the owner.

## Escalation

The orchestrator takes the question to the owner. If you find work that started without a yes, tell the
orchestrator at once, with what runs and what you read.
