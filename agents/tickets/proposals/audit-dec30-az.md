# The orchestrator, the audit of Dec 31: two follow-ups from the reviews of TLS-232 (the play tools after a lost fight)

## The play tools' wait for the saved game: tests for its two untested paths, and an error whose advice can be followed
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the two reviews of TLS-232 (Dec 30 and 31, its Log): `agents/mcp/play/game.py`, `wait_for_save`: with the condition for `CB2_InitBattle` taken out, the play tools' check still passed (no test holds that clause); the error after 600 frames was reached only by a probe that set the game's VBlank callback to nothing; in that state the error advises `advance`, which raises the same error, and `press` and `save` raise it too, so the caller cannot tell whether the key or the save happened
paths: agents/mcp/play/game.py, tests/play/check_play.py
tests: uv run tests/play/check_play.py

### What
Since TLS-232 the play tools wait while the game moves its saved data and say plainly when it cannot be read.
Two parts of that wait are held by no test, and the error's advice names a command that fails the same way.

### Expected outcome
A part of the play tools' check holds the clause for a battle's start (it fails with the clause taken out) and
the error path (the plain error after the bound, no hang, and normal reads once the game runs again). The
error's text advises something that works in that state, or says that nothing but waiting or a restart does.

### Proposed change
`tests/play/check_play.py`: two parts, the second by setting the game's own state as the reviewers' probe did.
`game.py`: the error's text. No game file, no saved game and not the frozen harness changes.

### Accepted when
- Each new part fails with its clause taken out and passes with it; each passes 20 of 20 runs.
- The error's text names no command that raises the same error.

## One part of the play tools' check fails now and then: the catch after the learned move
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the second look at TLS-232 (Dec 31, its Log): one of two whole runs of `uv run tests/play/check_play.py` failed in `check_bag`, at the `catch` after the learned move: "AssertionError: catch {}: wanted ': caught. Balls: 0 thrown, left 3 POKE_BALL.'", got "No battle is on and no wild FIRE Pokémon is in view"; the part alone then passed 12 of 12 runs with TLS-232's change and 12 of 12 without it; the first review of TLS-232 found a part of the same file that failed 3 of 20 runs because one move does not always end a fight
paths: tests/play/check_play.py
tests: uv run tests/play/check_play.py

### What
The play tools' check is one of the push gate's checks (`play-tools`). A part of it that fails by chance turns
a push red for no fault of the change, and "run it again" hides real faults. The cause is not known: it
showed once in a whole run and not in 24 runs of the part alone, so it may depend on what the parts before
it leave behind (the random numbers, a wild Pokémon in view) or on the machine's load.

### Expected outcome
The cause is found and named in the ticket's Log. The part passes whatever the parts before it did, and
still fails when `catch` is broken. If the cause is the tool `catch` itself and not the test, that is said
and becomes a ticket for the tool.

### Proposed change
Whoever builds it first runs the whole check until it fails again (40 whole runs at most, on a quiet machine)
and keeps the failing run's log; then makes the part's start certain (its own save, or a wait for the wild
Pokémon it needs) in `tests/play/check_play.py` only. A check script changes: a second party's word at the
landing (the guard `check-scripts`).

### Accepted when
- The Log names the cause, with the failing run's lines.
- 40 of 40 whole runs pass; the part fails when `catch` is made to fail.
