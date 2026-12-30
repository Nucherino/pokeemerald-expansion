# What waits for the owner (audit of Dec 30), page 3

This page continues `owner-questions-2.md` beside it, which stays as the third landing puts it on `dev`: a stored
file is not changed once `dev` holds it (`tests/evidence_check.py` watches that). This page is the whole list as it
stands now, so only this one needs reading. A point keeps the number it had on page 2; new points start at 34. When
a landing puts this page on `dev`, it stays as it is too, and the list goes on in a page 4.

Every point here is the owner's to decide. Nothing in it is built, run or changed before the answer, except where a
point says what was done and asks whether it stays. Each has three options: **A** is the usual practice, **B** is
what suits this project best, **C** is another way. Where the usual practice and the best fit are the same, the
point says "A is heavily recommended" and B and C are two other ways. An answer is the number and the letter ("2 B,
3 A"). The ticket named with a point holds the full text and the evidence. The decisions the owner has made are in
`ledger.md`, section 4; this page holds only what is open, and a point leaves it when it is answered.

Words used below: a *seat* is one role an agent can be started in; a *round* is one paid run of a team; the *queue*
is the list of jobs that `agents/orchestrator/scheduler.py` keeps.

## 0. Answered on Dec 30, 16:25 UTC (ledger, section 4, O29 to O34)

- Point 1, QA before a ticket closes: B. Built as TLS-172 and accepted by its reviewer; it is merged after its
  documents are written, and from then on the tool asks for QA's word. The exact line it draws is point 34.
- Point 6, the first simulator job: B. One job, 60 fights. **Its run on this machine passed** (Dec 30, 18:45 UTC: 60
  of 60 fights in 27 seconds, exit code 0, the same ROM, no frozen file changed, no lock left; the ledger, section
  9a, with one slip of the orchestrator's: point 25). It decides nothing about the game. Still to come, once: the
  same job on one cloud machine, after the simulator's kind of job is added to what the spending approval covers
  (TLS-205: accepted by its reviewer, then QA and a landing) and before Dec 31 19:00 UTC. After a failure nothing
  runs again without you.
- Point 26, tickets the orchestrator approved itself: B. The 28 are confirmed together; TLS-184, TLS-185, TLS-193
  and TLS-199 are built on your yes (O30); what was approved under the new rule since is point 36.
- Point 27, how many build at once: B. Three coders, and writers of documents beside them while their files do not
  overlap; the teams' guide says so (DOC-032).
- Point 31, a players job that fails at its start: A. No second try for a paid players job; built as TLS-198 (merged
  on the audit's branch; QA is reading it). What it leaves open is point 40.

## 1. Decisions that let work go on inside this audit

**2. What your recorded yes holds still (TLS-180).** After your yes the tool holds a ticket's text still, but
its title, its list of files and its checks can still be changed, and a yes recorded by mistake cannot be taken
back cleanly.
- A (usual practice): none of the three can change under a yes; a new word takes a yes back, with the reason.
- B (best fit): title and checks are held still; the list of files may lose an entry but never gain one; the
  same new word.
- C: the three stay free; each change under a yes is marked in the ticket's history; the same new word.

**3. Who may start a simulation by hand (DOC-024).** The queue starts no simulator job without your dated yes.
The commands document still gives the lines that start the simulator by hand, with no lock and no yes. A
simulation costs no tokens, but started beside a build or a story check it breaks rule 2 of `CLAUDE.md`.
- A (usual practice): one way only: every simulation is a job of the queue and starts on your dated yes.
- B (best fit): the queue for every simulation, and a standing yes of yours, with an end day, for simulations
  on the orchestrator's own machine; a simulation on a pool machine keeps its own yes.
- C: both ways stay; the documents say a hand-typed line is the orchestrator's alone and never runs beside a
  build, a story check or a player.

**4. Animation proposals before your pick (DOC-025).** The animation brief has a proposal built before you pick,
names nobody who builds it and no place, and `CLAUDE.md` says a ticket that needs you is not built before the
yes. The art lead counted: one in five things that needed your yes was drawn or built before you said no.
- A (usual practice): each proposal gets a trial build in a worktree of its own, by an agent the orchestrator
  starts; never merged; the picked one becomes a ticket with your yes.
- B (best fit): as A, the trial builds one after another on the orchestrator's machine, ten moves a round at
  most.
- C: nothing is built before your yes; you pick from the picture of the move as it is and the proposal's words.

**5. The seats that only read (TLS-181).** The inspector, the reviewer, QA and the analysts keep the tools to
edit, publish and message; "changes nothing" is a sentence of their brief, not a limit of the seat.
- A (usual practice): each reading seat gets a list of tools, and the seat probe runs again in one cloud
  session (the first run counted 1.6 million weighted tokens; a second is of that order, an estimate).
- B (best fit): the same lists, shown by starting each reading seat once from the orchestrator's own session;
  no cloud session.
- C: the seats stay; the teams' guide says that "changes nothing" is a rule of the brief.

**34. Which tickets close on the reviewer's word (TLS-172; your answer to point 1).** You chose: QA's word is needed
for tickets that touch the game, a check or the push gate, and documents close on the reviewer's word. The tool
needs an exact line between the two. As it is being built, a ticket closes without QA only when every file it names
is a document or a record: a file whose name ends in `.md`, or anything under `docs/`, `agents/results/` or
`agents/tickets/proposals/`. Nothing under `.claude/` counts: the role files there end in `.md` but say what an
agent may do. In this audit every change gets QA either way. The reviewer of the change (accepted on Dec 30; merged
after its documents) named three limits of it, none of them new with this change: QA's `ready` counts whoever gave
it (point 35); the paths of a ticket in review can still be set to documents alone, after which the tool asks for no
QA; and a ticket closed by an edit of its file, not by the tool, is not found by the tool's `check`.
- A (usual practice): narrower: only `docs/` and the stored records count. A brief, a guide beside code (a
  `README.md` under `agents/` or `tests/`) and `CLAUDE.md` ask for QA.
- B (best fit): as built, and the briefs that agents work by ask for QA too (`agents/teams/`, the players' and the
  two machines' briefs): a wrong sentence there steers agents that cost tokens. And the paths of a ticket are
  refused a change once it is in review. One small follow-up ticket.
- C: as built.

**35. QA is a third agent, and the ticket tool cannot tell (found while building TLS-172).** The tool takes QA's
word from the seat's name, `qa-release`. If a ticket's builder or reviewer were recorded under that same name, one
line would count as the review and as QA. It has not happened: the orchestrator starts the three as three agents.
- A (usual practice): the tool records each agent's own name for all three and refuses QA's word from the builder's
  or the reviewer's name.
- B (best fit): one small refusal: a ticket's builder or reviewer may not be the seat `qa-release`.
- C: no change; it stays the orchestrator's duty.

**40. A second try on a cloud machine for jobs that are not players (found while building TLS-198).** Your answer to
point 31 took the automatic second try from the two kinds of players job. Nine other kinds of job still say one
second try: the build, the unit tests, the smoke check, the play checks, the story check, the fleet's own check, the
script checks, the picture sheets and the simulator's job. On this machine a second try costs nothing. On a cloud
machine each try is one more caretaker session, about 0.2 million tokens as measured for the five check machines.
The parts of a check that ran on those machines already say no second try.
- A (usual practice): no automatic second try for any job on a cloud machine: a failed job comes back to the
  orchestrator, who looks and orders it again.
- B (best fit): the second try stays for the script-only checks your spending approval covers (a machine that drops
  out should not stop a landing, and each try is small and inside the approval's five machines and end day); none
  for the simulator's kind, whose every job needs your dated yes.
- C: no change.

**45. How far the guard over the build's files reaches (found while building TLS-199).** Since TLS-199 a push that
changes a make file of the game's build needs a second party's word. Two more kinds of file can change what the
build does and need no such word: the list of music (`app/sound/songs/midi/midi.cfg`), each line of which the build
turns into a rule with its options, and the scripts the build runs (`app/check_history.sh` and the Python tools
under `app/tools/`). The music list changes whenever a song is added, so a guard on it asks a second party's word
for ordinary game work. TLS-215 holds the three ways.
- A (usual practice): the guard names both kinds.
- B (best fit): the guard names the scripts the build runs, not the music list; the limit is written where the guard
  is described.
- C: no change; the limit is written where the guard is described.

## 2. Rules for paid player jobs

None of these starts a player. Each changes what a paid job may ask for, so each waits for you. All would be built
after this audit's landing unless you say otherwise.

**7. Games at once (TLS-130).** A play job may ask for four games at once; the queue counts three emulators for
it, so the queue may start a job with one more emulator beside it: five on four cores.
- A (usual practice): a job may ask for no more games than its kind counts (three), and a queue entry starts
  only the job of its own name.
- B (best fit): the players' kinds count four, so a job may still ask for four games; the same own-name rule.
- C: no change; the guide says a play job fills the machine.

**8. A yes for a paid job (TLS-131).** A yes on a queued job has no end and is not tied to the job; a paid job that
failed is planned again under the same yes; a players job could go to a pool machine that was never measured. Since
page 2: the kind of the simulator's job says one second try as well; for the one simulator job you approved (O32)
the orchestrator takes a failed job out of the queue by hand, so nothing runs twice on your one yes. A is heavily
recommended.
- A: a yes names its end day and the exact job; a failed paid job waits for you; no players job on a pool
  machine before one such run was measured.
- B: only the first two.
- C: no change; the orchestrator checks each by hand.

**9. What one game may cost (TLS-132).** Nothing bounds one game's tokens; a second launcher started by hand
pays for the same games; the guide's bare command starts nine Sonnet games to the Hall of Fame. A is heavily
recommended.
- A: a job names where its games end and a bound for one game; one launcher a game; a command typed by hand
  must name the model and the starters.
- B: only the one-launcher rule and the named model and starters.
- C: no change in the tools; the guide's command is corrected.

**10. A fleet without a costlier player (TLS-159).** In round 4, 18 Sonnet games cost $61 and 108 Haiku games
$56, for about the same number of reports a game. A is heavily recommended.
- A: the queue refuses a play job with another model than Haiku unless your words name the model.
- B: no refusal; the tool prints round 4's two prices when a job names another model.
- C: no change.

**11. Games that end at a Badge (TLS-157).** A fleet job cannot say where its games end. 16 of the 22 text
tickets players found were seen by 11 or more games. A is heavily recommended.
- A: an authorized job may name the Badge its games end at; your yes names it.
- B: the Badge is a setting of the whole round, written in the round's plan.
- C: no change: every game runs to the end.

**12. Starting from a saved game (TLS-156).** In round 4 a median 75% of a game's clock had passed before the
first fight with 8 Badges. Saved games are frozen for this audit, so none of this is built in it.
- A (usual practice): build saving at each Badge and starting from one, then try one Haiku game from Badge 7 on
  your word before a round uses it.
- B (best fit): build only the saving now, so the next round leaves saved games behind; decide on starting from
  them after that round.
- C: not built: every player starts at the beginning.

**13. What the interviewer asks (TLS-158).** Players read the game as text; the interviewer still asks about
animations and looks, and those answers are the most second-hand. A is heavily recommended.
- A: questions about looks are asked only of what a player was shown a picture of; you see the new list of
  questions before it is used.
- B: the questions stay; the digest marks those answers as second-hand.
- C: no change.

**14. Pictures a ticket cites (TLS-160).** About 50 of the 52 art tickets cite a picture that no clone holds,
and a sprite round today needs paid players before it can look at anything. A is heavily recommended.
- A: the one sheet a ticket cites is kept in the repository with the round; the public repository grows with
  each.
- B: every sheet a picture job draws is kept.
- C: none is kept; each sprite round follows a round of players.

**15. The simulator's worker that never gives up (TLS-136).** When an emulator cannot start, the worker asks
again every five seconds with no count; only the queue's 120-minute limit ends it. The fix changes
`agents/sim/sim.py`, whose fingerprint names every stored result. A is heavily recommended.
- A: build it together with the next change that moves the fingerprint anyway.
- B: build it now, after the audit: the stored results then name an older simulator.
- C: leave it; the queue's limit ends the worker.

**42. The guard over what starts players names the starters, not what they load (found while building TLS-185).**
Since TLS-185 a push that changes one of the three scripts that start a paid player needs a second party's word.
Those scripts load or start three more files that the guard does not name: `agents/players/backup.py` (loaded by
both starters), `agents/players/keep.sh` (started by the play line; it commits and pushes) and the players' tool
server under `agents/mcp/` (it runs inside every player's session). A change of one of them could start or spend
something without that word. It changes a rule of the push gate, so it waits for you.
- A (usual practice): the guard names every file under `agents/players/` and `agents/mcp/`: more pushes need a
  second party's word.
- B (best fit): the guard gains the three named files, with a test that holds the list, as TLS-185 did.
- C: no change.

## 3. Points the teams' leads raised

**16. Seats that have never worked.** Four balance analysts and four of six art seats have never been started,
and three player-experience analysts have no brief; no number says whether their models fit.
- A (usual practice): keep them, and give each a first small task in the next round of its team, so that there
  is a number.
- B (best fit): the next round of each team runs with its lead alone; a seat is added when the lead names work
  for it.
- C: take the unused seats out of the settings until someone needs one.

**17. The cloud cost of the 1.5 million controlled fights.** It was never totalled (three rows of
`agents/results/rounds.md`). A is heavily recommended.
- A: the orchestrator works it out from the stored rows, at no extra cost, and writes it to the rounds table.
- B: only an estimate in the audit's report.
- C: leave it.

**18. A standing list of what stays closed (documentation lead).** The list of things closed without your dated
yes is only in this audit's ledger.
- A (usual practice): it becomes a section of `CLAUDE.md`, the one document every session reads.
- B (best fit): it goes into `docs/WORKFLOWS.md` beside the approval, and `CLAUDE.md` points to it.
- C: it stays in the audit's records.

**19. Who can push the queue and the approval (caretaker audit).** Any session with write access can push a
change of the job queue or of the spending approval to `dev`; only the local gate and briefs stand before it.
- A (usual practice): GitHub requires your review for those two files (a rule you set on GitHub).
- B (best fit): the push gate asks for a second party's word for them (ticket TLS-140 does this for the
  approval's file; the queue's file would be added), and GitHub stays as it is.
- C: no change.

**20. A release from a commit with a check left out (QA audit).** The gate lets a check be skipped with a name
and a reason; nothing says whether a release may be made from such a commit. A is heavily recommended.
- A: no: a release needs all 19 checks passed, as you ruled for `master` in this audit (O1).
- B: yes, when you named the skipped check yourself.
- C: no rule.

**21. The branch ruleset ticket (TLS-118).** You made the change on GitHub yourself, the orchestrator was its
recorded reviewer, and QA read it apart. That is not "a reviewer that is a different agent from the builder".
- A (usual practice): a different reviewer reads it again now.
- B (best fit): you accept it as an exception, written on the ticket: the builder was you.
- C: the ticket is reopened and the rule set is read back by a reviewer and QA.

**22. Check machines for other checks.** Your words of approval speak of the story check. The kind of job that
was added for it (`gate-part`) would let a part of any check of the gate run on the five machines. If another
check is split into parts later:
- A (usual practice): each other check that is to run in parts needs your yes.
- B (best fit): any check of the push gate may run in parts on the five machines until the approval's end day.
- C: the approval ends with this audit, and a new one is asked for each landing.

## 4. How this audit was run: things you should know, and what to do about each

**23. Commit messages carry a link to the session.** `CLAUDE.md` rule 9 says no ids in the public repository; a
reviewer pointed at the line. The link opens only for you.
- A (usual practice): no session link in commit messages from now on; the old commits stay.
- B (best fit): the link stays, and rule 9 says so in one sentence.
- C: the link stays for this audit and goes afterwards.

**24. The audit's tickets are closed before `dev`.** The tickets' guide says a ticket is complete when merged
into `dev`. In this audit a ticket was closed when merged on the audit's branch and found ready by QA; each
closing line says "not yet on `dev`".
- A (usual practice): from now on a ticket closes only after its landing; the closed ones stay closed.
- B (best fit): as done, and the guide gains a sentence: in an audit, a ticket closes on QA's word and the
  report lists what has landed.
- C: a new state between review and complete, "accepted", for work that waits for its landing.

**25. The orchestrator's recording slips.** The ledger's log names each. Those that touched a ticket's history, a
commit message, a builder's worktree or a builder's brief, so far: a reviewer's line recorded for a commit the
reviewer had not seen (06:30); a commit message that named a move the tool had refused (09:31); three lines under a
writer's name in the orchestrator's wording (10:06); a line that misdescribed an earlier line (10:09); a worktree
one commit behind its named base (10:12); a commit message that named three reviews whose lines came one commit
later (11:00); the first page of these questions changed after the second landing's candidate was cut (12:56; put
back as `dev` holds it); the source of a generated page corrected between its review and its merge, which the ticket
tool refused until another reviewer had read the merge (14:22); a ticket's list of files set without the script that
keeps a fingerprint of the changed function, so its builder had to stop and a second builder went on (17:14); a
launch brief and a notes file that said two things about who writes two guides (17:14); a time in the handoff and in
one commit message that was not read from the clock (17:16); a writer started a second time with the same brief
before the cause of its end was known (17:17; point 38); the handoff of 17:16 said of one ticket what was true of
another (put right at 18:10); a log entry took a time and a verdict from a list of running steps and not from the
agent's stored result (put right at 18:20); a builder's launch text and its notes file said two different things
about one setting, and the builder rightly stopped (17:50; a second builder went on from the notes); and the
orchestrator's steps for the one simulator job had no line for the round's description, a file the orchestrator
writes, so the job's collection refused twice until the file was written after the run (18:47; the ledger, section
9a, says what that takes from the comparison). Each was put right in the record, and none changed what was merged.
- A (usual practice): verdict lines only in a fixed form with their commit (TLS-171, built), and agents' own lines
  written by a script from their stored reports, never typed.
- B (best fit): TLS-171 alone.
- C: nothing more; the ledger lists each slip.

**28. The story check after every game or play-tool change.** Since TLS-120 every change of the game's code or
of `agents/mcp/` asks for the story check, which takes about 93 minutes on one machine.
- A (usual practice): keep it; a change that can break a play-through is played through.
- B (best fit): keep it, and run it in parts on the check machines. The second landing did: five parts on five
  machines, 18 to 26 minutes each instead of 93 to 115 on one, for about 1.1 million tokens together.
- C: ask for it only at a landing on `master`.

**29. GitHub's own checks.** They are off since Dec 25. The workflow file matches the gate's table (TLS-119),
and it has never run in this form.
- A (usual practice): turn them on for every push to `dev` and `master`.
- B (best fit): leave them off; the local gate and the check machines hold the rule.
- C: turn them on for `master` alone.

**30. One acceptance line that is not met.** TLS-169 was closed with its third line open (a record taken out does
not "count again at once" when it is committed). The open part became TLS-177: built, merged and closed on QA's word
on Dec 30 at 18:00 UTC (no must-fix). Nothing to decide unless you want TLS-169 reopened instead.

**32. Ticket files ask for fewer checks at a push (TLS-138).** This ticket was in the set you approved (O22) and
did what it said: a push that changes only a ticket's file, the board or the closed list is asked for three checks
(documents, evidence, tickets) where it was asked for five (the settings check and the orchestrator's tests as
well). For that, one expectation of the test that holds the floor ("no file asks for fewer checks than before")
was lowered for those files, on purpose. A reviewer and QA each read it: no other file asks for less, and the
ticket check now holds what the orchestrator's tests held for those files. It is the one place where this audit
made the gate ask for less, so it is put before you. A is heavily recommended.
- A: it stays, as recorded; the reader of the landing gets QA's sentence that names the loosening.
- B: the lighter set stays for the board and the closed list only; a ticket's own file asks for all five again.
- C: the table goes back: every change under the tickets' folder asks for all five (about two minutes more for
  each push of records).

**33. A check failed at a landing, and why nobody saw it sooner.** The third landing's first candidate failed one of
the gate's 19 checks (14:48 UTC): one test of the orchestrator's own folder held a list that an earlier ticket
(TLS-186) had made out of date. Nothing was pushed. The test was corrected first, as a ticket of its own with a
builder, a reviewer and QA (TLS-200), and the landing was cut again. The cause is in how the audit ran: each agent
ran the test files of its own change, and QA was told not to run the whole folder beside the machine's other work,
so four batches were merged between two landings without one run of it. Since 15:05 UTC the orchestrator runs the
whole folder once after each batch's merges, before QA (a script, about six minutes, no tokens). Since then: the
runs of the whole folder after 16:00 UTC, beside the third landing's story check (QA's for batch H, the
orchestrator's for batch I), failed only in the three tests of point 39; the two runs before it passed.
- A (usual practice): the whole folder, and every quick check of the gate, after EVERY merge and before the next
  one: about six minutes a ticket, longer while other work uses the machine.
- B (best fit): as now: once after each batch's merges, before QA; the gate at the landing stays the last line.
- C: as before: the gate alone, at each landing; a failure then costs a landing's cut, about half an hour.

**36. Follow-ups the orchestrator approved itself since your answer to point 26.** That answer lets the orchestrator
approve a follow-up itself only when it changes no rule. Six so far, each from a reviewer's or QA's report. TLS-206:
the job runner refuses a simulator job that adds fights to an earlier table unless it runs in the same, controlled
mode, since such a job would mix two kinds of rows; one refusal more, for a job that could not be right. TLS-207:
the push gate's and the queue's scripts load Python's own modules whatever file stands beside them, and the rule you
said yes to as TLS-184 also looks into `app/dev_scripts`, where the story check loads from; one folder more for a
rule you approved. TLS-209: one test of the documents check is made to fail as it should on a machine that sets its
programs to write without a buffer; no rule and no script changes. DOC-033: the brief a pool machine follows no
longer asks for a report by message, which does not arrive (the same correction as for the check machines' brief).
TLS-214: the script that writes the reference pages notices a change of the ticket tool's rule for what a document
is, as it notices a change of the moves today. DOC-034: the brief a players' machine follows says the same about
reporting as the pool machine's brief (no message; sentences only, and no machine reads it before you open players).
A is heavily recommended.
- A: as done: the six are built with builder, reviewer and QA, and each such ticket is listed for you here.
- B: the six are built; from now on a follow-up that adds any refusal waits for your yes.
- C: TLS-206 and TLS-207 are held until you say yes to each.

**37. One writer at a time for the documents of code tickets.** Until 16:50 UTC each code ticket ended with a
documents pass of its own, and two writers could work in the same document at once, each in its own worktree.
Nothing was lost, but your answer to point 27 forbids it (writers beside coders only when no file of a writer's is
another's). Since then the code tickets of a batch are built side by side and one writer writes the batch's
documents afterwards. A is heavily recommended.
- A: as now: one writer for a batch's documents.
- B: each ticket keeps its own writer, and the commands document is split into one file a section, so that two
  writers cannot meet.
- C: the builder writes its ticket's documents itself, and the reviewer reads them with the code.

**38. A seat that ends an agent without a report.** Each role file bounds an agent's steps: 60 for the document
writer and the team lead, 30 for the inspector, 80 for the analyst and the artist, 150 for the coder, the reviewer
and QA. A writer that reaches its bound is ended with no report and no change. Two writers of one big documents
ticket (DOC-031: thirteen sentences, each to be tried against a script) were lost this way, about 0.32 million
tokens. Since then such a ticket is written in parts, by writers one after another.
- A (usual practice): the bounds stay; a ticket is sized to its seat when it is filed (a documents ticket holds six
  sentences at most).
- B (best fit): the bounds stay; the orchestrator's script splits a big ticket into parts, as done since.
- C: the document writer's bound is raised to the coder's 150 (a change of a role file).

**39. Three tests that depend on what else the machine does (TLS-127).** Three of the orchestrator's 650 tests read
the machine's real emulators or hold a bound of 20 seconds. They pass on a quiet machine (the push gate's own run
for the third landing passed) and fail while a story check plays in four emulators beside them, as in every run of
the whole folder since 16:00 UTC. At 18:28 UTC, beside the landing's last two emulators, one of the three failed in
the whole folder (670 tests); at 18:37, on the quiet machine, each of the three passed alone, and the gate's own two
runs of the folder after that passed. TLS-127 (approved, marked hard) makes them independent of the machine.
- A (usual practice): nothing is merged while a known test fails: merges wait for the landing's check to end (about
  two hours a landing).
- B (best fit): as now: each record names the three, they are run alone once the machine is quiet, and TLS-127 is
  built in this audit.
- C: the whole folder is run only while no story check plays; QA waits for it.

**41. Session links in commit messages.** The program that runs the orchestrator's sessions asks for a link to the
session at the end of each commit message, and the orchestrator's commits carry one. Fifty of the last 400 commits
on `master` carry one from an earlier session, so this is older than the audit. The link opens only for your account
and names no person. `CLAUDE.md`, rule 9, says no ids in the public repository; a reviewer raised it on Dec 30. One
thing beside it is a fault whatever you choose: the players' keeper script (`agents/players/keep.sh`) writes a fixed
link of an old session, and a model's name, into every commit it makes.
- A (usual practice): no session link in any new commit message; the keeper's fixed lines go (a small ticket).
  Commits already on `dev` and `master` stay as they are: history is not rewritten.
- B (best fit): the link stays in the orchestrator's commits, as before; rule 9 gets one sentence that says so; the
  keeper's fixed lines go, because they name a session that is not the one that commits.
- C: no change.

**43. An agent's command went outside its folder (Dec 30, 18:38 UTC).** Every agent the orchestrator starts on its
cloud machine works as the machine's administrator, beside every other agent's folder and the one git store they
share. A coder's cleanup line, written with a relative path after a step that had failed, changed file permissions
from the top of the machine down for 27 seconds. The coder reported it at once. Checked: no tracked file changed in
any of the 23 working folders, the stored evidence and the game's ROM are intact, and the permissions of the git
store's files were put back. Three stray copies of that coder's script lie outside the project (`/new.py`,
`/tmp/new.py`, `/tmp/claude-0/s/new.py`); the session's safety check refused their removal and was not worked
around; they go when the machine goes. A line of the same shape with a delete in it would have removed the
repository's working copy and the session's unpushed records. Since 18:58 every launch text of the orchestrator
carries a rule for such commands.
- A (usual practice): each builder works on a machine of its own, so that no command of its can reach another's
  files. Here that means a cloud session a coder (about 0.2 to 0.4 million tokens more a ticket, as the check
  machines measured), a new kind of job in your spending approval, and it is a change of how the teams build: not in
  this audit.
- B (best fit): the rule goes into every role file and the teams' guide, and the settings check faults a role file
  without it (TLS-212, filed; it needs your yes because it changes what every seat is told). The orchestrator pushes
  before each wave of builders, as it does now.
- C: the launch texts alone, as since 18:58.

**44. Importing the simulator's file starts the simulator (found Dec 30, 19:01 UTC).** `agents/sim/sim.py` ends with
a plain call of its main function. A script that imports the file to read one of its tables starts a full run: every
boss and type, six emulators, and it writes into two stored result files, with no lock, no job and no yes of yours.
A reviewer's try script did it by mistake, in a folder without a built ROM, where the run stopped before its first
fight; nothing was written. No script in the repository imports the file. The usual cure, two lines at the file's
end, is not free: the file is frozen in this audit, and its own bytes are part of every run's configuration number,
so after the cure no new run could continue or be set beside a stored one of today's configuration.
- A (usual practice): the two lines in the simulator's file, with your yes for a change of a frozen file; the next
  calibration starts a new configuration anyway, so it is best done together with the next change of the simulator,
  not now.
- B (best fit): the file stays as it is; one check more faults any tracked script that imports it, and the
  simulator's guide says why (TLS-213, filed, not approved: it adds a rule to a check). The agents' briefs say it
  since 19:05.
- C: the briefs alone.

## 5. Comes at the end, in the product's own prompt

- The hook line in the setup script that is stored with the cloud environment (TLS-116): a new cloud machine comes
  up without the push hook until it is added. The orchestrator asks through the environment's own approval prompt.
- The second change of `CLAUDE.md` (DOC-007): the diff is shown to you before it is committed (O11). It will carry
  your answer to point 27 into the sentence on coders.
