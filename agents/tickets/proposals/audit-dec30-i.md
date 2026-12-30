# The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found

## A Log line cannot pass for the ticket tool's own, and a ticket's text holds still after the owner's yes
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the Log of TLS-124, QA's line of Dec 30 (two should-fix points and a note)
paths: agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check

### What
QA of TLS-124 showed two things on a scratch copy. A Log text that quotes the tool's own words (`assignee set to`
with the reviewer's name) is accepted by `log`, and `check` then reports an earlier builder as reviewer: a fault
that only a hand edit cures. And `section` still rewrites the text of a proposed ticket after the owner's yes is
recorded, so a yes can stand over words the owner did not see.

### Expected outcome
`check` reads who built a ticket only from lines the tool itself wrote, and a ticket's text cannot change under a
recorded yes.

### Proposed change
- `check` and the move to `review` tell the tool's own lines from a text given to `log`, or `log` refuses a text
  that reads as one of the tool's own lines; the builder picks the one that needs no change to old tickets.
- `section` on a ticket with a recorded yes is refused, with a line that says how the text is changed (the yes is
  taken back and asked again).
- The README's row for `assignee` and the refusal for a bad `--by` name the underscore.

### Accepted when
- New tests: the Log text of QA's probe makes no fault; `section` after `yes` is refused and the ticket's file is
  byte for byte as before; every archived ticket still passes `check`.
- `python3 agents/tickets/ticket.py check`: 0 faults on the repository's tickets.

## The players' launcher refuses an empty draw and names the file it could not read
team: tools
owner_team: player-experience
priority: low
size: small
seen: 1
needs_owner: no
evidence: the Log of TLS-110, QA's line of Dec 30 (one should-fix point and three notes)
paths: agents/players/playthrough.py, agents/players/batch.sh, tests/tools_check.py
tests: python3 tests/tools_check.py

### What
`playthrough.py --draw ""` (an unset variable in a line) plays by the old rule without a word, while `batch.sh`
refuses `DRAW=`. `batch.sh` prints "started" for a draw the launcher then refuses, and the refusal is only in
`batch.log`. An empty or binary draw is refused without the file's name.

### Expected outcome
A line that names a draw either plays from that draw or starts nothing and says why, where the one who typed it
sees it.

### Proposed change
An empty `--draw` is refused before any player starts; a refused draw's line names the file; `batch.sh` reads the
draw (or asks the launcher to) before it prints "started". No player is started by any test: stand-ins only.

### Accepted when
- New tests with stand-ins: an empty draw, a binary one and one the launcher refuses each start nothing, end with
  a code that is not 0 and print one line that names the file.
- `python3 tests/tools_check.py` passes; `agents/players/fleet.sh` and `agents/orchestrator/job_auth.py` are
  unchanged.

## The gate does not write over a check's record that the branch already holds
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: the Log of TLS-125, the reviewer's first point (Dec 30); docs/WORKFLOWS.md, "Which checks for which change" (the run before master)
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
tests: python3 -m unittest agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/pre_push.py --list

### What
A run of a check for a commit that already has that check's record writes the file again. Once `dev` holds the
record, the evidence check (since TLS-125) reports it as a stored result that changed, and the push is refused.
Two documented ways lead there: the run of every check before `master` (`--base origin/master`), and a real run
that follows a record of a skip.

### Expected outcome
A record that the branch's history holds is never written over, and both documented ways still work: a check that
already has a passing record is not run again unasked, and a real run after a skip is kept beside the skip.

### Proposed change
- Before a check runs, the gate looks for its record at the commit in the branch's history (not only in the
  folder). A passing record there: the check is not run, and one line says so with the record's time.
- A record of a skip or a failure there: the check runs, and the new record goes into a file of its own beside
  the old one; the gate reads the newest. The old file is not touched.
- The documents' sentence on the run before `master` says what is run and what is read.

### Accepted when
- New tests in a made-up repository: a second run at a commit whose passing record is committed changes no file;
  a real run after a committed skip leaves the skip's file byte for byte and the push counts the real record; a
  failed record followed by a passing run at the same commit counts as passed.
- Nothing the gate refuses today passes: the existing tests are unchanged and pass.
- `python3 tests/evidence_check.py` passes after each of the three cases in the made-up repository.

## The queue's words name both ways a slot comes free, and a record names its slot
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the Log of TLS-113, the reviewer's notes (Dec 30)
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/WORKER.md
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json

### What
Since TLS-113 a job's own record frees its slot. The refusal for an event without a record and the STOP order of a
plan still name only `--session-ended`. The record's slot is not compared with the entry's, and `WORKER.md` does
not say how a kept session pushes after its second job.

### Expected outcome
The queue's own lines tell the orchestrator both ways, a record made on another slot does not count, and the
worker's brief covers the second job.

### Proposed change
The two lines name `--record FILE` for `done` and `failed`; `record_fault` compares the record's slot with the
entry's; `WORKER.md` gains the step for a kept session's next push. The replay's output changes in those two
lines only, and the report shows the difference.

### Accepted when
- New tests: a record that names another slot is refused; the refusal and the STOP order name both ways.
- The replay of `lost-slot.json` differs from today's output only in the lines that name the ways.

## The job runner says what happened when starts collide or a record cannot be written
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the Log of TLS-121, the reviewer's notes (Dec 30)
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py
tests: python3 -m unittest agents/orchestrator/tests/test_run_job.py

### What
Four `run_job.py --slot` starts at once on one checkout: one runs, one is refused as running, and two print "could
not be fetched or has no queue.json", because the fetches race for one ref. And when writing the record fails
after the command ran, the line still says the job "does not run". Both refuse safely; both mislead the reader.
A limit on minutes or emulators that `dev` tightened does not reach a machine either: the locks read the
checkout's kinds.

### Expected outcome
Each refusal says what really happened, and it is decided and written down whether a pool machine takes a kind's
limits from `dev` or from the job's commit.

### Proposed change
The fetch is retried once after a short wait, or the line says that another start was fetching; a failed write of
the record says that the command ran and names what could not be written. The limits' source is decided in the
ticket (from `dev`, as the other three sections, unless a reason is found) and built with a test.

### Accepted when
- New tests: four starts at once give one run and three lines that say the job is taken; a record that cannot be
  written ends with a line that says the command ran.
- The decision about the limits is in the ticket's Log, with the test that shows it.

## A planned simulation can be queued: the planner's lines become jobs the queue accepts
team: tools
owner_team: balance
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F1, BAL-F3 and BAL-O1 (confirmed by the verifier)
paths: agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_sim_jobs.py
tests: python3 -m unittest agents/orchestrator/tests/test_sim_jobs.py

### What
`agents/sim/calibration/plan.py` prints one `sim.py` line for each machine. The queue refuses those lines: the
kind `sim-share` wants `--out` and `--summary` right after `-j`, and the planner puts them last. A type's share of
a lever run is also longer than one job's 120 minutes. So far 2,713 planned lines were placed on machines by hand,
and no stored run says how long it took or on how many emulators.

### Expected outcome
A planned simulation goes through the queue without a hand in its lines, and each share's record holds its
minutes and its command.

### Proposed change
A new script that reads the planner's printed lines and writes a plan file for `scheduler.py add`: the words in
the order the kind's pattern wants, the two result files in the job's own folder of its round, shares cut so that
each fits the kind's minutes, the planner's key carried over. It starts nothing and changes nothing under
`agents/sim/`. A simulator job still needs the owner's dated yes: the queue holds it as before.

### Accepted when
- A test: every line of the stored top-up files and lever files becomes a job that `scheduler.py add` accepts
  into a made-up queue, and none is given a slot without a yes.
- A share longer than the kind's minutes is cut, and the parts add up to the fights the planner asked for.
- No file under `agents/sim/` or the stored results changes.

## The balance brief sends a simulation through the queue, as the teams' guide says
team: docs
owner_team: balance
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F7 and BAL-O4 (confirmed), and the verifier's missed point on agents/teams/README.md
paths: agents/teams/balance.md
tests: python3 tests/docs_check.py; python3 tests/tools_check.py

### What
Step 3 of `agents/teams/balance.md` tells the lead to start `sim.py` by hand. Started so, a simulation takes no
lock and needs no yes, while the queue holds every simulator job until the owner's dated yes, and the teams' guide
forbids an analyst to start a simulator run at all.

### Expected outcome
A simulation has one way to start: the one that is recorded, locked and held for the owner's yes.

### Proposed change
Step 3 becomes: the lead names the fights and the `plan.py` call in its report, and the orchestrator queues them
(a simulator job starts on the owner's dated yes). The tools paragraph says the same.

### Accepted when
- The brief names no line that starts `sim.py`; it points to "Balance" and "Jobs and locks" in
  `docs/WORKFLOWS.md`.
- `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.

## A top-up as a queue job fights only what is new
team: tools
owner_team: balance
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F2 and BAL-O2 (partly: the verifier's corrections), and the verifier's missed point on packed result files
paths: agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py
tests: python3 -m unittest discover -s agents/orchestrator/tests

### What
A top-up adds fights to an earlier run and skips what the earlier result file holds. A queue job may write only
into its own folder, so the earlier file is not there unless a hand puts it there; and the stored result files are
packed (`.csv.gz`) while the stored top-up lines name a plain `.csv`, so a rerun finds nothing to skip. One stored
line asks for 63 fights to add 3.

### Expected outcome
A top-up job names the earlier results it builds on, and fights only what they lack.

### Proposed change
A job may name earlier result files of its own round with their sha1. `run_job.py` copies each into the job's
folder before the start (unpacked where it is packed), and only when its sha1 is the one named; the queue checks
the names as it checks every other word. A job without the field runs as today.

### Accepted when
- A test with a made-up round: the second job's file holds the first job's rows, and its command is asked only
  for the new ones; a wrong sha1 refuses the job before anything is written.
- No stored result changes; `python3 tests/evidence_check.py` passes.

## A collected simulator job keeps its settings file, and the manifest sets the jobs side by side
team: tools
owner_team: balance
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F4 and BAL-O3 (partly: the verifier's corrections), BAL-F6
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
tests: python3 -m unittest agents/orchestrator/tests/test_aggregate.py; python3 agents/orchestrator/aggregate.py r4 --check

### What
`sim.py` writes a settings file beside its results. The collection from a machine's branch (TLS-111) takes the
results and leaves that file, so a collected run loses its expanded settings and the hash of its seeds. Nothing
sets two jobs' configurations side by side.

### Expected outcome
Every collected table can be told apart by ROM and configuration and fought again from its settings.

### Proposed change
The collection also takes the settings file beside each result file; the manifest lists each simulator job's
configuration hash and ROM; `--check` reports jobs of one lever setting that differ in configuration or ROM (not
jobs of different settings, which differ on purpose).

### Accepted when
- A test with made-up branches: the settings file arrives, the manifest lists hash and ROM, and two jobs of one
  setting with different ROMs are a GAP.
- `python3 agents/orchestrator/aggregate.py r4 --check` prints what it prints today.

## The check of the sets says that the build is missing
team: tools
owner_team: balance
priority: low
size: small
seen: 2
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F8 (confirmed); agents/results/audit-dec30/baseline/tests.md, section 5
paths: agents/sim/check_sets.py, tests/tools_check.py, agents/config/test-routing.yaml
tests: python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py

### What
In a checkout without a build, `agents/sim/check_sets.py` ends with a traceback and exit code 1, the code of a
real fault, because a header the build writes is not there. The routing table lists it as a quick check that
needs nothing.

### Expected outcome
A machine without a build is told so in one line, with a code no reader takes for a fault of the sets, and the
table says what the check needs.

### Proposed change
The script ends as "not run" (the code the other checks use for it) with one line that names the missing file;
the table marks the check as one that needs the build. The check script is guarded: it may only ask more.

### Accepted when
- A test: without the header the script prints one line and ends as "not run", which the gate does not read as a
  pass; with it, every result is as today.
- The push that brings it carries a second party's word for the guarded script.

## A round's token rows are collected from every machine
team: tools
owner_team: player-experience
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F5 and PLA-O5 (partly: no existing ticket covers it), ART-F6
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
tests: python3 -m unittest agents/orchestrator/tests/test_aggregate.py; python3 agents/orchestrator/aggregate.py r4 --check

### What
A round's cost is an estimate. The players' rows of `playthrough_runs.csv` reach the repository only when a
machine's branch is merged by hand, the interviewers' file was never stored, and the caretakers' tokens (41% of
round 4's Haiku players) are counted by no script. Round 5's players are "not totalled".

### Expected outcome
A round's manifest totals the tokens of its players, interviewers and caretakers from files, per machine and per
model family.

### Proposed change
The collection takes each machine's rows of the two token files from its branch; the manifest totals them and
names every machine without rows as a GAP. Where a caretaker's tokens are recorded nowhere, the manifest says so
instead of leaving them out.

### Accepted when
- A test with two made-up branches: the totals are the sums of the rows, and a machine without rows is a GAP.
- No stored row of the two tables of games changes; `python3 tests/evidence_check.py` passes.

## The digest lists the first-hand answers
team: tools
owner_team: player-experience
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F4 (confirmed), PLA-O1 (partly) and the verifier's missed point on TLS-078
paths: agents/orchestrator/digest.py, agents/orchestrator/tests/test_digest.py
tests: python3 -m unittest agents/orchestrator/tests/test_digest.py; python3 agents/orchestrator/digest.py r4 --check

### What
At least 276 of round 4's 959 interview answers are second-hand (139 of 194 on how a fight looked). The digest
counts answers by theme and does not tell the lead which are first-hand. The fix to the questions (TLS-078) was
built after round 4 and has never been tried with a model.

### Expected outcome
For a new round the lead reads the first-hand answers of a theme, and the share of second-hand answers is a number
of the round.

### Proposed change
For each theme the digest lists the answers its phrases do not mark as second-hand (run and line) and their
count, in a new file for new rounds; round 4's stored files are not changed.

### Accepted when
- A test on round 4's answers: 276 are marked, and the stored `interviews.json` is byte for byte as before.
- The ticket's Log names the first interviewed round as the place where TLS-078's fix is measured.

## A game can start from a saved game at a Badge
team: tools
owner_team: player-experience
priority: high
size: hard
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F3 and PLA-O3 (confirmed); agents/teams/README.md (planned, not built)
paths: agents/players/playthrough.py, agents/players/backup.py, tests/tools_check.py
tests: python3 tests/tools_check.py

### What
Every player starts at the beginning of the game. In round 4's 108 Haiku games a median 75% of a game's clock had
passed before the first fight with 8 Badges, and 44% before 6. A question about late bosses pays for the whole
game before them.

### Expected outcome
A round about late bosses pays for the late game only.

### Proposed change
The launcher keeps a saved game at each Badge and can start a game from one. Open, for the owner: a player on a
saved game it did not play answers second-hand about the earlier game, and a saved game of an older build may not
fit a changed game. A trial of one game from Badge 7 is part of the ticket and needs the owner's word, as every
player does.

### Accepted when
- With stand-ins: a game started from a saved game records where it started, and a saved game of another ROM is
  refused.
- The owner's decision on the two open points is in the ticket before anything is built.

## A fleet job can end its games at a Badge
team: tools
owner_team: player-experience
priority: normal
size: normal
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F1 (partly), PLA-F8 (confirmed) and PLA-O2 (partly: it needs launcher code)
paths: agents/players/fleet.sh, agents/players/batch.sh, agents/orchestrator/job_auth.py, tests/tools_check.py
tests: python3 tests/tools_check.py

### What
`playthrough.py` can end a game at a Badge (`--until`), but an authorized fleet job cannot say so: `fleet.sh`,
`job_auth.py` and `batch.sh` pass no such word. 16 of the 22 text tickets players found were seen by 11 or more
games, so a fleet of 54 mostly repeats what a few games report.

### Expected outcome
A round's plan can name its question and games that end at the Badge the question concerns.

### Proposed change
An authorized job may name the Badge its games end at; the play line passes it on. This changes what an
authorized job is made of, which is the owner's to allow.

### Accepted when
- With stand-ins: a job that names a Badge starts games that end there, and a job without the word plays as today.
- The owner's yes for the change to the authorized job is recorded in the ticket.

## The interviewer asks a player that reads the game as text nothing about looks
team: tools
owner_team: player-experience
priority: low
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: the verifier's missed points (139 of 194 answers on looks are second-hand; the next round's interviewer is another model)
paths: agents/players/interview.py, tests/tools_check.py
tests: python3 tests/tools_check.py

### What
Players read the game as text and see pictures only of new places, bosses, catches and menus. The interviewer's
brief still asks about animations, the aura and the VS screen, and the answers on looks have the highest share of
second-hand ones. What a round asks its players is part of the round, which the owner starts.

### Expected outcome
An interview asks only what its player could have seen.

### Proposed change
The questions about looks are asked only of what a player was shown a picture of; the rest go to the picture
sheets and an inspector. The owner sees the changed list of questions first.

### Accepted when
- A test: the brief built for a text player holds no question about an animation.
- The owner's yes for the changed questions is recorded in the ticket.

## A fleet job plays with Haiku unless the owner's yes names another model and why
team: tools
owner_team: player-experience
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F2 and PLA-O4 (confirmed)
paths: agents/orchestrator/scheduler.py, agents/orchestrator/job_auth.py, agents/orchestrator/tests/test_scheduler.py
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py

### What
In round 4, 18 Sonnet games cost $61 and 108 Haiku games $56, for 17.7 against 17.3 reports a game. A job already
names its model; nothing asks why a costlier one was chosen.

### Expected outcome
A costlier player is a decision the owner made for a stated reason, not a default.

### Proposed change
`scheduler.py authorize` refuses a play job with another model than Haiku unless the owner's words name the model.
Whether a stronger player is worth its price for some question is the owner's.

### Accepted when
- A test: a play job with another model and words that do not name it is refused; with words that name it, it is
  written as today.
- The owner's yes for the rule is recorded in the ticket.

## A picture that a ticket cites is kept where a clone can see it
team: tools
owner_team: art
priority: normal
size: normal
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/leads.json, art: ART-F1 (partly), ART-F2, ART-F7 and ART-O1 (confirmed), and the verifier's missed points (proposal branches gone; the picture job cannot draw sprite sheets)
paths: agents/orchestrator/aggregate.py, agents/config/resources.yaml, agents/players/backup.py, agents/orchestrator/tests/test_aggregate.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py

### What
About 50 of the 52 art tickets that cite a sheet or picture cite one that no clone holds: album, screen and
animation sheets are left out of git, a picture job writes only into such folders, and the album exists only on a
machine that played. The branches that hold rejected proposals are gone too. A sprite round today needs paid
players before it can look at anything.

### Expected outcome
The picture a ticket was judged on can be seen from a clone, and sheets drawn on a pool machine reach an
inspector.

### Proposed change
A picture job may write into its round's job folder, and the collection lists the sheets as results; when a ticket
is filed, the one sheet it cites is copied there. The picture job's kind may also draw sprite sheets. The public
repository grows with every kept picture: how much is kept is the owner's.

### Accepted when
- A script counts the tickets whose cited picture is a file of the repository; a new art ticket's is.
- The owner's decision on what is kept is recorded in the ticket.

## A check redraws each generated screen and compares it with the file in the game
team: tools
owner_team: art
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, art: ART-F3 and ART-O2 (confirmed); CLAUDE.md, rule 3
paths: tests/gfx_check.py, tests/tools_check.py, agents/config/test-routing.yaml, tests/README.md
tests: python3 tests/gfx_check.py; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py

### What
Generated files are changed in their script, never by hand (rule 3). Of the 19 generator scripts in
`app/dev_scripts/` one has a check. For the ten that draw screens nothing compares a picture in the game with what
its script draws, so a hand edit or a stale picture is found by nothing.

### Expected outcome
A generated screen that is not what its script draws fails a check, with the file's name.

### Proposed change
A check outside `app/` runs each screen generator into a scratch folder and compares the result with the committed
file; it writes nothing under `app/`. The routing table runs it for a change of a generator or of a generated
picture. If a generator does not draw today's file, that is a finding for the orchestrator: the check's first run
lists such files, and none is "repaired" by the ticket.

### Accepted when
- A test with a made-up generator: one changed pixel fails the check and names the file.
- The first run's result on the repository is in the report, file by file; nothing under `app/` changed.

## Animation proposals get the cheap checks before the owner's pick
team: docs
owner_team: art
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, art: ART-F5 (confirmed) and ART-O3 (partly: the suite ran once a batch)
paths: agents/teams/animation.md
tests: python3 tests/docs_check.py; python3 tests/tools_check.py

### What
All 13 rejected art tickets were dropped on the owner's taste, and four animation proposals were built and fully
checked before the pick, then restored byte for byte.

### Expected outcome
What may still be rejected costs the cheap checks only; the full checks run once, on what the owner picked.

### Proposed change
In `agents/teams/animation.md`: before the pick, the build, the narrowed animation test and the sheet; the full
checks once, on the batch the owner approved.

### Accepted when
- The brief says so in its steps; `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.

## An animation sheet keeps the picture from before the change
team: tools
owner_team: art
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, art: the verifier's missed points (no "before" is stored; anim_sheet.py has no test)
paths: tests/play/anim_sheet.py, tests/tools_check.py
tests: python3 tests/tools_check.py

### What
`agents/teams/animation.md` asks for sheets from before and after a change. `tests/play/anim_sheet.py` writes one
folder a move and stores no "before", so the comparison is made by memory, and the script has no test.

### Expected outcome
A changed move has two sheets side by side, and the script that draws them has a test.

### Proposed change
An option that names where the sheet from before is kept, and a comparison sheet of both; a test with a stand-in
for the emulator.

### Accepted when
- A test: two runs with the option leave a "before" and an "after" and one sheet of both.
- No emulator is started by the test.

## The move animations the hack changed are played by a standing check
team: tools
owner_team: art
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, art: the verifier's missed point (the animation tests are compiled out; art tickets switched them on by hand and back)
paths: tests/unit/, agents/config/test-routing.yaml
tests: make check -j4

### What
The base project's animation tests are compiled out by default. Each animation ticket switched them on, narrowed
them to its move by hand, and switched them off again, so no check plays the animations the hack changed after
their ticket is closed.

### Expected outcome
A later change that breaks one of the hack's changed animations fails a check.

### Proposed change
To be analysed first: what a narrowed, standing animation test costs in minutes of `make check`, and whether it
can live in the hack's own test file without a change to the base's settings. Built only after that analysis is
in the ticket.

### Accepted when
- The analysis (minutes, files touched) is in the ticket's Log before a builder starts.
- A deliberately broken animation of one changed move fails the check.
