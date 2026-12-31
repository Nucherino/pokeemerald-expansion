---
id: DOC-037
team: docs
owner_team: documentation
title: Two sentences of the commands document say more than the scripts do
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: QA of batch K (three QA agents at `38e95653`, Dec 30), its notes on TLS-205 and TLS-193; `docs/WORKFLOWS.md`, the bullet on `builds_on` ("Of the job's own settings `run_job.py` checks only the ROM") and the row of a file in `.claude/` (YAML's reader "can read each of those heads"); `agents/orchestrator/run_job.py`, `builds_on_fault()`; `agents/orchestrator/check_config.py`, `head_of()`
depends_on: -
paths: docs/WORKFLOWS.md, tests/README.md, agents/tickets/README.md, agents/teams/README.md, agents/teams/docs.md, agents/orchestrator/WORKER.md, agents/orchestrator/CHECKER.md, agents/players/fleet_machine.md, docs/ops/how-to/14-escalate-owner-gated-work.md
assignee: doc-keeper-207
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Two sentences of `docs/WORKFLOWS.md` read wider than the code. The bullet on a job that builds on earlier
files says that of the job's own settings `run_job.py` checks only the ROM: since TLS-203 and TLS-205 it also
refuses a top-up whose mode is not the controlled one or that names a settings file. The row of the settings
check says that YAML's reader can read each head of a role, command or skill file: a head without its closing
`---` line is never given to that reader.

## Expected outcome
Both sentences say what the scripts do, no more.

## Proposed change
Reword the two sentences from the code as it is on the day (read `builds_on_fault()` and the refusals around
it; read `head_of()` and where the YAML reader is called). No other sentence changes.

## Accepted when
- Each reworded sentence names the function that shows it, and a reviewer that did not write it finds it true.
- `tests/docs_check.py` and `reference.py --check` pass.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-30, orchestrator: One more sentence for this ticket, from the review of TLS-132's documents (Dec 30): docs/WORKFLOWS.md, 'Players', first bullet: 'starts the type's games' follows an example with `--starters 0`, which starts only that starter's three games, not all nine.
- 2026-12-30, orchestrator: For this ticket's writer, from TLS-213 (Dec 30): docs/WORKFLOWS.md's list of what the `tools` check holds (near its line 308 at 1d5ec3b3) does not yet name the check that no tracked Python file outside `app/` imports `agents/sim/sim.py` or loads it by its path (tests/tools_check.py, class SimulatorImports; the check's own text says what it cannot see). One clause, written with this ticket.
- 2026-12-30, orchestrator: For this ticket's writer, from QA of TLS-132 (Dec 30): docs/WORKFLOWS.md, 'Players' (near its line 563 at 56ca01e6), says a spent game goes on under 'a higher bound': it must be a bound above what the game has used. And the bullet on the bound (near lines 565-569) names two ways the carried total can fall short (a status file cut short, a missing saved game) and not a third: on a lost and replaced machine the sessions since the last push are in no restored total, so a game can end over its bound by more than its last session (the rule for that is TLS-226's, which waits for the owner; the sentence is this ticket's).
- 2026-12-30, orchestrator: For this ticket's writer, from TLS-217 (Dec 30): docs/WORKFLOWS.md, the paragraph that begins 'A reviewer's or QA's verdict is logged with the commit it is about': after the pointer to "When QA is asked" it gains one sentence: the QA seat is never a ticket's builder or reviewer: `set` refuses its name, and such a ticket does not close on QA's word (agents/tickets/ticket.py; the tool knows names, not agents).
- 2026-12-30, orchestrator: For this ticket's writer, from the documents' review of TLS-213 (Dec 30): tests/README.md, the row for `tools_check.py`, says the check takes 'a few seconds'; it took 79 s and 95 s on this machine while other work ran (167 tests). Time it once on a quiet machine and write what it takes.
- 2026-12-30, orchestrator: From the review of DOC-034 (Dec 30): the three briefs a cloud machine follows (agents/orchestrator/WORKER.md, agents/orchestrator/CHECKER.md, agents/players/fleet_machine.md) say that each call of a tool of the session's connector waits for a person's approval. That was seen for two kinds of call (one that sends a message, one that stops a session); the other kinds were not tried. The prohibition stays as it is; where the commands document repeats the reason, it says what was seen.
- 2026-12-30, orchestrator: From the simulator job's run on one cloud machine (Dec 30, 22:42 to 22:47 UTC; the caretaker followed agents/orchestrator/WORKER.md for the first time, with five rules the orchestrator added in its launch text). Three points for this ticket: (1) a session created from the branch `dev` with a branch of its own to push starts ON `dev`; the brief's step 1 says to stop when `git branch --show-current` prints `dev`. The run went on only because the launch text's first rule said to create the slot's branch once (`git checkout -b NAME`) before step 1. The brief must say this itself, or say that the orchestrator's launch text does. (2) The brief's paragraph 'This brief has not been followed on a real machine yet' is no longer true for a simulator job: it was followed once (the record: agents/results/rounds/audit-dec30-sim-pool/jobs/); it is still true for a players job. (3) The caretaker chained the brief's step-1 commands and ran `git fetch --unshallow` after its first fetch had already succeeded; nothing depended on it, but the step would read more safely as one command a line with what each must print. Also seen, for the commands document: the machine's `core.hooksPath` was `.githooks` BEFORE the brief's first step, which the checker's brief sets itself and the pool machine's brief does not: the environment's setup script set it (the two lines the owner approved on Dec 30).
- 2026-12-30, orchestrator: From the review of TLS-235's documents (Dec 30): docs/WORKFLOWS.md, the check machines' order, says the caretaker's row is added 'at whatever point of this order' to the round's folder, which may not exist yet; if the orchestrator makes `agents/results/rounds/ROUND/caretakers.json` in the `dev` checkout before the `mv` of the given-up steps, that `mv` onto a folder that is not empty would fail (read, not tried). A check round also has no round.json, so nothing reads the row. Whoever writes this ticket's passage sets the place of the step after the next landing has shown the order that works.
- 2026-12-31, orchestrator: For this ticket's writer, from DOC-035's review (Dec 31): after the last landing of the audit, (a) docs/WORKFLOWS.md, 'Jobs and locks', the standing list's item on the game, the ROM and stored results speaks of the audit's freeze: put it into the past, so that a later session reads from it only what holds at all times (CLAUDE.md, 'Who decides'); (b) agents/teams/README.md, step 6 of 'A round': the sentence on the three tests that depended on the machine holds 'until TLS-127 is on dev': once it is, take the sentence out and keep the practice sentence. This ticket's paths gain the files these points and the earlier ones name before it is built.
- 2026-12-31, orchestrator: For this ticket's writer, from QA of TLS-224 (Dec 31): docs/WORKFLOWS.md, near line 946, 'A link where a result file belongs ... is a fault' does not hold where only the branch's record names the file and the record in this checkout was changed by hand (`--from-branch`; the collector before TLS-224 did the same). Make the sentence as narrow as the script.
- 2026-12-31, orchestrator: For this ticket's writer, from the review of TLS-216's documents (Dec 31, at 78276058), three wording notes: (1) docs/WORKFLOWS.md, "Jobs and locks", the sentence "Today it names ... on five slots with no end day, by the owner's words of Dec 30, 20:14 UTC": The attribution can be read as covering the list of seven kinds too. The 20:14 words give the split across five machines with no end day, not the list. Nothing needs to change unless the file is touched again.; (2) docs/WORKFLOWS.md, "So scripts and settings go to `dev` in one push": This is a rule for the landing that no script enforces, and it matters mainly until the landing is done. The fact around it is true. TLS-247's two tests must go in the same landing, as the ticket's Log already says.; (3) docs/ops/how-to/14-escalate-owner-gated-work.md, step 3 command and "shows as an entry `- round: NAME`": The grep shows the name line only when `round` is the entry's first key. An entry written with another key first would not show its name, nor that first line. The example comment in resources.yaml writes `round` first, and none is recorded today.
- 2026-12-31, orchestrator: paths set to 'docs/WORKFLOWS.md, tests/README.md, agents/tickets/README.md, agents/teams/README.md, agents/teams/docs.md, agents/orchestrator/WORKER.md, agents/orchestrator/CHECKER.md, agents/players/fleet_machine.md, docs/ops/how-to/14-escalate-owner-gated-work.md' (it was 'docs/WORKFLOWS.md').
- 2026-12-31, orchestrator: assignee set to 'doc-keeper-207' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the tickets that held the commands document and the tests guide are in review (TLS-218, TLS-214, TLS-219); written in two lanes
- 2026-12-31, orchestrator: Started (Dec 31). The ticket has grown from two sentences to 35 numbered points: every sentence that reviewers, QA and writers of other tickets found untrue, too wide or incomplete in the commands document and in the guides beside it, outside the two sets (those are DOC-018's). So its paths gain eight files (the tests guide, the tickets guide, the teams' guide and the documents team's guide, the three briefs a cloud machine follows, and guide 14 of the operations set, which DOC-018 leaves to this ticket). No rule changes: a point that cannot be written without changing one is left and comes back to the orchestrator. Written in two lanes side by side, each in a worktree of its own: lane A is docs/WORKFLOWS.md alone (three writers one after another, doc-keeper-207, -208, -209; 25 points), lane B the other eight files (doc-keeper-210 and -211; 11 points); a reviewer that wrote none of it reads each part, other writers put right what is found, a second look gives each lane its verdict; then the two lanes are put on one branch and one reviewer's look at the whole is the ticket's verdict. The newest points: the row of the evidence check names the one calibration file that may differ (from TLS-219, whose paths could not gain the document under its recorded yes); one sentence on patterns in the tickets guide (from TLS-214's builder); what `machine` means where two branches end in the same slot number (from TLS-237's writer); that the parts' order was followed on real machines more than once (from a writer of DOC-018); that the probe of the seats is done (from two writers of DOC-018); when a check must not be run again (from a writer of DOC-018).
