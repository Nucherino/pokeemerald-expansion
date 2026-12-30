# What waits for the owner (audit of Dec 30), page 3

This page continues `owner-questions-2.md` beside it, which stays as the third landing put it on `dev`: a stored
file is not changed once `dev` holds it (`tests/evidence_check.py` watches that). A point keeps the number it had on
page 2; new points start at 34. On Dec 30 between 19:29 and 20:21 UTC the owner answered nearly every point of this
page; sections 0 and 1 say what was answered, in short, and section 2 holds what is still open. The owner's own
words for each answer are in `ledger.md`, section 4, in the row named with it. When a landing puts this page on
`dev` it stays as it is, and whatever is open then is carried in the audit's final report.

Each open point has three options: **A** is the usual practice, **B** is what suits this project best, **C** is
another way. Where the usual practice and the best fit are the same, the point says "A is heavily recommended" and B
and C are two other ways. An answer is the number and the letter ("34 B").

Words used below: a *seat* is one role an agent can be started in; a *round* is one paid run of a team; the *queue*
is the list of jobs that `agents/orchestrator/scheduler.py` keeps.

## 0. Answered on Dec 30, 16:25 UTC (ledger, section 4, O29 to O34)

- Point 1, QA before a ticket closes: B. Built as TLS-172 and merged on the audit's branch at 20:24 UTC: from then
  on the ticket tool asks for QA's word before a ticket of code closes. The exact line it draws is point 34, still
  open.
- Point 6, the first simulator job: B. One job, 60 fights. **Its run on this machine passed** (Dec 30, 18:45 UTC: 60
  of 60 fights in 27 seconds, exit code 0, the same ROM, no frozen file changed, no lock left; the ledger, section
  9a). It decides nothing about the game. Still to come, once: the same job on one cloud machine, in a folder of its
  own (O35), after the fourth landing and before Dec 31 19:00 UTC. After a failure nothing runs again without you.
- Point 26, tickets the orchestrator approved itself: B. The 28 are confirmed together; from then on the
  orchestrator approves a follow-up itself only when it changes no rule.
- Point 27, how many build at once: B. Three coders, and writers of documents beside them while their files do not
  overlap.
- Point 31, a players job that fails at its start: A. No second try for a paid players job (TLS-198, closed).

## 1. Answered on Dec 30, 19:29 to 20:21 UTC (ledger, section 4, O35 to O86)

- Point 2, what your recorded yes holds still: the title and the checks are held still, the list of files may only
  lose entries, a new command takes a yes back. (O43; TLS-180, approved.)
- Point 3, who may start a simulation by hand: every simulation goes through the queue; a standing yes with an end
  day for simulations on the orchestrator's own machine, a yes of its own for one on a cloud machine. No standing
  yes is recorded yet, because no end day was named: point 48. (O44; DOC-024, approved.)
- Point 4, who builds an animation proposal before it is picked: a trial build for each proposal, in a worktree of
  its own, never merged. (O46; DOC-025, approved.)
- Point 5, the tools of the seats that only read: a list of tools for each, shown to work by one start of each seat
  from the orchestrator's session. (O45; TLS-181, approved.)
- Point 7, how many emulators a players job counts: four; a queue entry starts only the job of its own name. (O49;
  TLS-130, approved.)
- Point 8, what a yes for a paid job holds: its end day and the exact job; a failed paid job waits for you; no
  players job on a cloud machine before one such run was measured. (O50; TLS-131, approved.)
- Point 9, the bound of one game: a job names where its games end and a token bound for one game; one launcher a
  game; a command typed by hand names the model and the starters. (O51; TLS-132, being built; what it leaves open is
  point 47.)
- Point 10, which model plays: measure first: the two models' reports from round 4's stored evidence are compared,
  and the point comes back to you with the numbers. No players run for it. (O53; TLS-159 stays proposed; in section
  2.)
- Point 11, where a job's games end: a job may name the Badge its games end at; your yes names it. (O54; TLS-157,
  approved.)
- Point 12, saved games at each Badge: only the saving is built, after this audit; starting from a saved game is
  decided after the next round. (O55; TLS-156, approved, waits.)
- Point 13, what the interviewer asks about looks: only what a player was shown a picture of; you see the new list
  of questions before it is used. (O56; TLS-158, approved.)
- Point 14, the picture sheet a ticket cites: it is kept in the repository with the round. (O57; TLS-160, approved.)
- Point 15, the simulator's worker: built together with the next change of the simulator, not in this audit. (O58;
  TLS-136, approved, waits.)
- Point 16, seats that have never worked: kept; each gets a first small task in the next round of its team. (O79;
  DOC-035.)
- Point 17, the cloud cost of the 1.5 million controlled fights: worked out from the stored rows and written to the
  rounds table. (O80; the orchestrator, before the audit ends.)
- Point 18, where the standing list of what stays closed lives: in `docs/WORKFLOWS.md` beside the spending approval,
  with one line in `CLAUDE.md` that points to it. (O69; DOC-035, DOC-036.)
- Point 19, who can push the queue and the approval: the push gate also asks a second party's word for a change of
  the queue's file; GitHub stays as it is. (O67; TLS-218, approved.)
- Point 20, a release from a commit with a check left out: never: a release needs all 19 checks passed. (O68;
  DOC-035.)
- Point 21, the branch ruleset ticket: accepted as an exception: the builder was you. Written in the ledger and the
  final report: the closed ticket's own file is held to its bytes. (O81; TLS-118.)
- Point 22, check machines for other checks: any check of the push gate may run in parts on the five machines. (O66;
  TLS-216, approved.)
- Point 23 and 41, session links in commit messages: the link stays in the orchestrator's commits and rule 9 says so
  in one sentence; the keeper script's fixed lines go. (O37; DOC-036; TLS-133.)
- Point 24, tickets closed before `dev`: it stays; the guide says that in an audit a ticket closes on QA's word and
  the report lists what has landed. (O71; DOC-035.)
- Point 25, the orchestrator's recording slips: the built fix alone; the ledger lists each slip and the final report
  counts them. (O78; the ledger.)
- Point 28, the story check after the audit: kept, and always run in parts on check machines, in your own words; a
  long run is always split where it can be, with no end day and without asking again; a simulator job or a player
  round still starts only on your own yes for that job; a very large one is not held to five machines. (O82, O83,
  O85; TLS-216, approved.)
- Point 29, GitHub's own checks: left off. (O70; nothing to build.)
- Point 32, ticket files ask for fewer checks: it stays as recorded. (O72; nothing to build.)
- Point 33, how often the orchestrator's whole test folder runs: once after each batch's merges, before QA. (O73;
  DOC-035.)
- Point 35, QA is a third agent: one small refusal: a ticket's builder or reviewer may not be the QA seat. (O41;
  TLS-217, approved.)
- Point 36, the six follow-ups the orchestrator approved itself: as done; each is listed in the report. (O74; the
  final report.)
- Point 37, one writer at a time for a batch's documents: as now. (O75; DOC-035.)
- Point 38, a seat that ends an agent without a report: the bounds stay; a big documents ticket is split into parts.
  (O76; DOC-035.)
- Point 39, three tests that depend on the machine: as now: each record names them, they are run alone once the
  machine is quiet, merges go on. (O77; TLS-127, being built.)
- Point 40, a second try on a cloud machine for jobs that are not players: the script-only checks keep theirs; none
  for the simulator's kind. (O42; TLS-131, approved.)
- Point 42, what the guard over the players' starters names: the three files they load or start, with a test that
  holds the list. (O52; TLS-218, approved.)
- Point 43, an agent's command went outside its folder: the rule goes into every role file and the teams' guide, and
  the settings check holds it. (O38; TLS-212, being built.)
- Point 44, importing the simulator's file starts the simulator: the file stays; one more check faults any tracked
  script that imports it. (O39; TLS-213, approved.)
- Point 45, how far the guard over the build's files reaches: the scripts the build runs, not the music list. (O40;
  TLS-215, approved.)

Decided in the same hour, outside the numbered points: the simulator's cloud run gets a round folder of its own
(O35). The five check machines of the second landing are archived, and each landing starts five fresh ones (O47).
The change of `CLAUDE.md` for the audit's end is approved as shown, and a line whose ticket is not closed by then is
left out (O48; DOC-036). You are reached by a notification only when a step cannot go on without you, and once when
the final report is ready (O59). The audit ends before the week's restart, and a ticket not built by then stays
approved for a later session (O60). No player runs in this audit; the final report holds the exact request for a
round (O61). The five check-slot branches stay and two helper branches are deleted at the end (O62). The save guard
is built now, with stand-in files only (O63; TLS-133). The animation check waits for after the audit (O64; TLS-163).
The old brief in the calibration folder is corrected, that one file (O65; TLS-219). First after the audit come the
tickets you held, then the request for a player round (O84). The setup script's two lines for the push hook were
approved on the product's own card (O58a).

What comes after the audit, in your words of 20:21 UTC (O86): large player tests and battle simulations with every
team, with what other ROM hacks and forums say and the simulator's numbers for difficulty; the handoff and the
master prompt for that session are part of the final report.

## 2. Still open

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

**10. Which model plays (TLS-159): comes back with numbers.** You asked whether one model's reports are better, not
only how many there are. That was never measured. The orchestrator compares the two models' reports from round 4's
stored evidence (how many became tickets, how many only one model found, by game and by dollar) and brings this
point back in the final report. Nothing to decide before.

**30. One acceptance line that is not met.** TLS-169 was closed with its third line open (a record taken out does
not "count again at once" when it is committed). The open part became TLS-177: built, merged and closed on QA's word
on Dec 30 at 18:00 UTC (no must-fix). Nothing to decide unless you want TLS-169 reopened instead.

**46. The gate does not ask for the settings check when a link named like a settings folder is all a push adds
(TLS-220; found by the reviewer of TLS-193).** Since TLS-193 the settings check faults a tracked link put in the
place of a `.claude` folder. The gate's table asks for that check for files below such a folder, not for a path that
is itself named `.claude`: a push that adds only such a link is not checked for it, and the fault is found at the
next push that touches a settings file or a script. The change asks for more checks, never fewer; it changes the
gate's table, so it waits for you. A is heavily recommended.
- A: build it as its own small ticket, with builder, reviewer and QA.
- B: build it together with the next ticket that changes the same table (TLS-218), to save one round of building.
- C: no change; the limit is written where the check is described.

**47. Must a start by hand name a token bound too (found while building TLS-132)?** Your answer to point 9: a job
names a token bound for one game, and a command typed by hand names the model and the starters. As it is being
built, a start by hand may name a bound and need not: without one its games are bounded only by their sessions and
turns. A is heavily recommended.
- A: every start names a bound: a start by hand without one is refused, like one without a model.
- B: by hand the bound stays a choice, and the launcher prints one line that says there is none and what the
  sessions and turns allow at most.
- C: no change.

**48. Your standing yes for simulations on the orchestrator's own machine has no end day yet (your answer to point
3).** You chose that such simulations go through the queue under a standing yes with an end day. No end day was
named, so none is recorded and each simulation still needs its own dated yes. A simulation on this machine costs no
tokens beyond the session's own turns; it uses the machine's emulators while it runs.
- A (usual practice): no standing yes: each simulation job keeps its own dated yes.
- B (best fit): a standing yes for one week at a time, ending at the week's restart, for jobs on the orchestrator's
  own machine through the queue; a job on a cloud machine, and any change of the game from a result, keep their own
  yes.
- C: a standing yes until you take it back, with the same limits as B.
