# What waits for the owner (audit of Dec 30), page 2

This page continues `owner-questions.md` beside it. That page stays as the second landing put it on `dev` at
12:46 UTC: a stored file is not changed once `dev` holds it (`tests/evidence_check.py` watches that). This page is
the whole list as it stands now, so only this one needs reading. When a landing puts this page on `dev`, it
stays as it is too, and the list goes on in a page 3.

Every point here is the owner's to decide. Nothing in it is built, run or changed before the answer. Each has
three options: **A** is the usual practice, **B** is what suits this project best, **C** is another way. Where
the usual practice and the best fit are the same, the point says "A is heavily recommended" and B and C are two
other ways. An answer is the number and the letter ("1 B, 2 A"). The ticket named with a point holds the full
text and the evidence. The decisions the owner has made are in `ledger.md`, section 4; this page holds only what
is open, and a point leaves it when it is answered.

Words used below: a *seat* is one role an agent can be started in; a *round* is one paid run of a team; the
*queue* is the list of jobs that `agents/orchestrator/scheduler.py` keeps.

## 1. Decisions that let work go on inside this audit

**1. QA before a ticket closes (TLS-172).** Your rule of Dec 30 is three different agents for every change:
builder, reviewer, QA. The ticket tool holds the first two. QA is held by the orchestrator's habit alone, and a
QA look cost about half a million weighted tokens a ticket in this audit.
- A (usual practice): the tool refuses to close any ticket without a QA verdict for its last commit.
- B (best fit): the tool refuses it for tickets whose files touch the game, a check or the push gate; documents
  and records close on the reviewer's word.
- C: the tool stays as it is, and the rule stays the orchestrator's duty.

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

**6. The first simulator job through the queue.** Step 3 of the paid runs you ordered (O12). Steps 1 and 2
are done: the seat probe, and one real machine with a test job (then five: the second landing's story check
ran in five parts on five machines, about 1.1 million tokens together). The request, with its operations,
numbers, safety checks and how it is taken back, is `phase7.md`, section 4, beside this page. The job: 60
fights, a Fire team against Roxanne, the smallest job the planner gives. It decides nothing about the game.
- A (usual practice): on this machine only. No tokens of its own, a few minutes. I report and ask again before
  anything runs on a cloud machine.
- B (best fit): on this machine, then once on one cloud machine, on this one yes: about 0.2 to 0.5 million
  tokens, after the simulator's kind of job is added to what your spending approval covers, as a reviewed
  change, until Dec 31 19:00 UTC.
- C: not this week. The simulator stays closed; the request stays ready.

## 2. Rules for paid player jobs

None of these starts a player. Each changes what a paid job may ask for, so each waits for you. All would be
built after this audit's landing unless you say otherwise.

**7. Games at once (TLS-130).** A play job may ask for four games at once; the queue counts three emulators for
it, so the queue may start a job with one more emulator beside it: five on four cores.
- A (usual practice): a job may ask for no more games than its kind counts (three), and a queue entry starts
  only the job of its own name.
- B (best fit): the players' kinds count four, so a job may still ask for four games; the same own-name rule.
- C: no change; the guide says a play job fills the machine.

**8. A yes for a paid job (TLS-131).** A yes on a queued job has no end and is not tied to the job; a paid job
that failed is planned again under the same yes; a players job could go to a pool machine that was never
measured. A is heavily recommended.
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

**31. A players job that fails at its start (TLS-198).** Since TLS-129 a players job whose games did not start is
recorded as failed, where it was recorded as done. Both kinds of players job say `retries: 1`, so the queue then
orders the job once more on the same yes. In one narrow case (the launcher died after a session had begun) the
second try can start a second session on a game whose first session still runs, which is paid twice. It was read
in the scripts, not reproduced; no players job can start today. The machine's brief now tells a worker not to
start a dead launcher again but to report. A is heavily recommended.
- A: no second try for a paid job: both kinds say `retries: 0`, and a failed start comes back to the orchestrator,
  who looks and orders it again.
- B: one second try stays, and the start line refuses while a session of the job's games still runs (new code in
  the players' scripts).
- C: nothing changes; the brief's warning is the only guard.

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

**25. The orchestrator's recording slips.** The ledger's log names each. Those that touched a ticket's history,
a commit message or a builder's worktree, so far: a reviewer's line recorded for a commit the reviewer had not
seen (06:30); a commit message that named a move the tool had refused (09:31); three lines under a writer's
name in the orchestrator's wording (10:06); a line that misdescribed an earlier line (10:09); a worktree one
commit behind its named base (10:12); the first page of these questions changed on the audit's branch after the
second landing's candidate was cut, which the evidence check named as a changed stored file once `dev` held
the page (12:56; that page was put back as `dev` holds it and the list goes on here). Each was put right in the
record, and none changed what was merged.
- A (usual practice): verdict lines only in a fixed form with their commit (TLS-171, approved), and agents' own
  lines written by a script from their stored reports, never typed.
- B (best fit): TLS-171 alone.
- C: nothing more; the ledger lists each slip.

**26. Tickets the orchestrator approved itself.** Your answer O22 was read as the 23 tickets that stood approved
(the question said 22). Twenty-five more were approved outside the set you saw for O27, as tool or document fixes
under `CLAUDE.md` ("you build without asking"); each came out of a review, a QA look or a landing and adds no rule
to a push. By 10:06 UTC: TLS-177, TLS-178, TLS-179, TLS-182, DOC-023. At 10:38: DOC-026 (a gap QA found in the list
of pages a change touches). At 11:08: TLS-183 (edges of the evidence check that two reviewers left open). Between
11:30 and 11:43: TLS-186 (a job's record names the commit whose files its command read), DOC-027 (the reviewer's
role file names the verdict words the ticket tool takes), TLS-187 (the workflow test's two readers still differ on
two shapes), DOC-028 (three sentences about the settings check that are not exact), TLS-188 (two places the
settings check does not look) and TLS-189 (a reference page names a guarded file that is not there). At 12:33:
TLS-190 (the queue gives no slot to a players or simulator job whose commit `dev` does not hold; before it only the
machine refused, after its session was paid for) and DOC-029 (one sentence of the reviewer's role file). At 12:45:
TLS-191 (the guard over the build files misses one spelling, `app/makefile`). By 13:09: TLS-192 (the evidence
check's opening text says more than its code does), TLS-194 (four edges of the queue's script with entries written
by hand) and DOC-030 (the check machine's brief and the landing's steps, after the first run on real machines). At
13:48, from QA of nine merged tickets: TLS-195 (the evidence check ends in a traceback for a stored file it may not
read; two guides name the wrong line), TLS-196 (the ticket check does not name an archived ticket it cannot read),
TLS-197 (the interviewers' cost rows record local time) and DOC-031 (two inexact sentences). At 14:50, from the
push gate's own run for the third landing: TLS-200 (one test of the locks did not know a setting that TLS-186 had
added; the gate stopped the landing on it, point 33). At 15:05, from that ticket's review: TLS-201 (the page of the
queue shows neither of two settings of a kind of job). Where they stand at 15:29: seventeen are built and closed
(DOC-023, TLS-182, DOC-027, DOC-028, TLS-189, TLS-183, DOC-029, TLS-178, TLS-187, TLS-192, TLS-186, TLS-190,
TLS-191, TLS-196, TLS-188, TLS-179, TLS-200); TLS-201 is built and accepted by its reviewer; the other seven wait
their turn (TLS-177, DOC-026, TLS-194, DOC-030, TLS-195, TLS-197, DOC-031). Five more follow-ups were filed and are
NOT approved, because each changes a rule: TLS-184 (a tracked Python file named like a standard module becomes a
fault of the settings check), TLS-185 (a change to one of the three scripts that start players needs a second
party's word), TLS-193 (three more ways past the settings check become faults: a linked `.claude` folder, hooks in
a role file's head, a key written another way), TLS-198 (point 31) and TLS-199 (a change to a make file that the
build includes or runs in another folder needs a second party's word, as `app/Makefile` does; filed at 14:36 from
QA of TLS-191). All but TLS-198 wait for this answer.
- A (usual practice): you confirm or strike each of the twenty-five by name, and say yes or no to TLS-184,
  TLS-185, TLS-193 and TLS-199.
- B (best fit): you confirm the twenty-five together; from now on a follow-up found in review is filed as
  approved only when it changes no rule; TLS-184, TLS-185, TLS-193 and TLS-199 are built on your yes to each.
- C: all go back to proposed; what is built of them is taken out again.

**27. How many build at once.** `CLAUDE.md` says at most three coders at once. At times three coders worked
beside one to three writers of documents, each in its own worktree on files no other touched.
- A (usual practice): every agent that writes files counts toward the three.
- B (best fit): three coders, and writers of documents beside them while their files do not overlap; the
  teams' guide says so.
- C: the limit follows the machine's load, not a count.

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

**30. One acceptance line that is not met.** TLS-169 was closed with its third line open (a record taken out
does not "count again at once" when it is committed). The open part is TLS-177, approved. Nothing to decide
unless you want TLS-169 reopened instead.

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

**33. A check failed at a landing, and why nobody saw it sooner.** The third landing's first candidate failed one
of the gate's 19 checks (14:48 UTC): one test of the orchestrator's own folder held a list that an earlier ticket
(TLS-186) had made out of date. Nothing was pushed. The test was corrected first, as a ticket of its own with a
builder, a reviewer and QA (TLS-200), and the landing was cut again. The cause is in how the audit ran: each
agent ran the test files of its own change, and QA was told not to run the whole folder beside the machine's
other work, so four batches were merged between two landings without one run of it. Since 15:05 UTC the
orchestrator runs the whole folder once after each batch's merges, before QA (a script, about six minutes, no
tokens).
- A (usual practice): the whole folder, and every quick check of the gate, after EVERY merge and before the next
  one: about six minutes a ticket, longer while other work uses the machine.
- B (best fit): as now: once after each batch's merges, before QA; the gate at the landing stays the last line.
- C: as before: the gate alone, at each landing; a failure then costs a landing's cut, about half an hour.

## 5. Comes at the end, in the product's own prompt

- The hook line in the setup script that is stored with the cloud environment (TLS-116): a new cloud machine
  comes up without the push hook until it is added. The orchestrator asks through the environment's own
  approval prompt.
- The second change of `CLAUDE.md` (DOC-007): the diff is shown to you before it is committed (O11).
