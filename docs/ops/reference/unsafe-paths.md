# The unsafe paths

This page is written by `agents/orchestrator/reference.py` from `agents/results/audit-dec30/risks.md` and is not edited by hand: change the source, then run `python3 agents/orchestrator/reference.py`.

Status and Disposition are what the audit recorded, not today's: a ticket's state is read on [the board](../../../agents/tickets/BOARD.md) and in [the closed tickets](../../../agents/tickets/CLOSED.md), and `python3 agents/tickets/ticket.py check` reads every ticket.

| Number | Path | Status | Disposition | Tickets |
| --- | --- | --- | --- | --- |
| 1 | The settings let `fleet.sh play` run without a question, in every session (until Dec 30) | partly held: confirmed | built: the project's settings allow no command. Not closed: a session whose own mode does not ask can still run the line, so the line's own check of an authorized job stays the gate | TLS-115, TLS-121, TLS-132 |
| 2 | The launchers under it have no check of their own | open: confirmed (`keep.sh` starts nothing paid) | proposed | TLS-132 |
| 3 | Who can push `dev` can authorize; on the orchestrator's machine nothing needs pushing | open: partly confirmed. Correction: a play job always reads `dev`, also through `--here`, so a yes typed into a local queue starts no players; and a pool machine reads the approval from its own checkout, not from `dev` as the list of Dec 29 said | built, in part; a required review on GitHub is the owner's to add | TLS-108, TLS-121, TLS-118 |
| 4 | The hook is this machine's, not GitHub's | open: confirmed | built, in part: it keeps a mistake out, not an intent, until GitHub requires a check | TLS-116, TLS-119 |
| 5 | A check's own script can change in the same push as what it checks | open at `d5928b57`: confirmed | built | TLS-107 |
| 6 | GitHub's own checks have not run since Dec 25, and no branch was protected | open for the checks (the last run: Dec 25, 23:22 UTC; the last two runs on `master` failed); held for the branches since Dec 30, 03:49 UTC | built, in part; turning the checks on is the owner's | TLS-118, TLS-119 |
| 7 | A job is tied to a branch's name, not to a signed commit | open: confirmed | proposed | TLS-137, TLS-121 |
| 8 | A yes on a queued job has no end and is not tied to the job's command | open: confirmed by a probe (a changed command and commit under a yes a year old were not held) | built, in part; proposed | TLS-108, TLS-131 |
| 9 | The locks hold what goes through them | open: confirmed | built, in part; a tool started by hand is accepted as a limit | TLS-127, TLS-113, TLS-128 |
| 10 | The settings check reads names as they are written | open, and wider than listed: confirmed | proposed | TLS-109, TLS-135 |
| 11 | The ticket tool sees one clone | open: confirmed | built, in part; two clones numbering at once is accepted as a limit of files in git | TLS-124 |
| 12 | The role files' withheld tools are unproven | open: confirmed. One sign on Dec 30: an agent started from the `code-reviewer` role file in this session said it was offered none of the six withheld tools | approved to run once TLS-109 is on the session's branch | none (the register says: phase 7, step 1) |
| 13 | The simulator's own loop asks again | partly held: confirmed | proposed; frozen in this audit | TLS-136 |
| 14 | A players job through the queue is unproven | open: confirmed. New on Dec 30: `fleet.sh play` ends with success whatever the batch did, so a job that started nothing is recorded as done; a job may ask for four games where its kind counts three emulators | blocked until the owner opens players (O12: after the probe, a pool machine and a simulator job) | TLS-129, TLS-130, TLS-131 |
| 15 | A build beside a live emulator | partly held: confirmed; nothing material changed since Dec 29 | accepted for this audit; rule 2 of `CLAUDE.md` holds it | TLS-128 |
