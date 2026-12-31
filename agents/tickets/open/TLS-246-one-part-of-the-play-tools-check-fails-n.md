---
id: TLS-246
team: tools
owner_team: engineering
title: One part of the play tools' check fails now and then: the catch after the learned move
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: two follow-ups from the reviews of TLS-232 (the play tools after a lost fight)
evidence: the second look at TLS-232 (Dec 31, its Log): one of two whole runs of `uv run tests/play/check_play.py` failed in `check_bag`, at the `catch` after the learned move: "AssertionError: catch {}: wanted ': caught. Balls: 0 thrown, left 3 POKE_BALL.'", got "No battle is on and no wild FIRE Pokémon is in view"; the part alone then passed 12 of 12 runs with TLS-232's change and 12 of 12 without it; the first review of TLS-232 found a part of the same file that failed 3 of 20 runs because one move does not always end a fight
depends_on: -
paths: tests/play/check_play.py
assignee: -
reviewer: -
tests: uv run tests/play/check_play.py
tokens: 0
---

## What
The play tools' check is one of the push gate's checks (`play-tools`). A part of it that fails by chance turns
a push red for no fault of the change, and "run it again" hides real faults. The cause is not known: it
showed once in a whole run and not in 24 runs of the part alone, so it may depend on what the parts before
it leave behind (the random numbers, a wild Pokémon in view) or on the machine's load.

## Expected outcome
The cause is found and named in the ticket's Log. The part passes whatever the parts before it did, and
still fails when `catch` is broken. If the cause is the tool `catch` itself and not the test, that is said
and becomes a ticket for the tool.

## Proposed change
Whoever builds it first runs the whole check until it fails again (40 whole runs at most, on a quiet machine)
and keeps the failing run's log; then makes the part's start certain (its own save, or a wait for the wild
Pokémon it needs) in `tests/play/check_play.py` only. A check script changes: a second party's word at the
landing (the guard `check-scripts`).

## Accepted when
- The Log names the cause, with the failing run's lines.
- 40 of 40 whole runs pass; the part fails when `catch` is made to fail.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-az.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
