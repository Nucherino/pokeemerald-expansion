# What waits for the owner at the audit's end (audit of Dec 30 and 31), page 4

This page continues `owner-questions-3.md` beside it, which stays as the fourth landing put it on `dev`: a stored
file is not changed once `dev` holds it. It holds every point that was open when the audit ended on Dec 31, the
follow-up tickets that wait for the owner's yes included (points 69 to 71 and 73). None of them stops the next session's start: that session asks its own eight opening questions first
(`docs/NEXT_SESSION.md`, "The opening questions"), and each point here can wait until its work comes up. The
owner's words for the answers given so far are in `ledger.md`, section 4 (O1 to O96).

Each point that asks for a decision has three options: **A** is the usual practice, **B** is what suits this project
best, **C** is another way. Where the usual practice and the best fit are the same, the point says "A is heavily
recommended" and B and C are two other ways. An answer is the number and the letter ("49 A"). A point keeps the
number it had on page 3; new points start at 49. Points 30 and 48 are answered (section 1). Points 64 and 65 ask
nothing: they are notes. Every other point asks for a decision and has its three options.

Words used below: a *seat* is one role an agent can be started in; the *queue* is the list of jobs that
`agents/orchestrator/scheduler.py` keeps; the *push gate* is the script that checks a push to `dev` or `master`
on the machine that pushes; a *guard* is a list of files whose change needs the word of the reviewer or of QA
before the gate lets it through.

## 1. Answered since page 3 (Dec 31; the ledger, O87 to O95)

- **48 (the end day of the standing yes for simulations):** answered on Dec 31, 04:18 UTC (O95). Simulator jobs
  on the orchestrator's own machine, through the queue, have a standing yes until Jan 7, 2027; the owner renews
  it. A simulator job on a cloud machine and every play test keep their own yes.
- **30 (TLS-169's open line):** nothing was asked for; the open part was built as TLS-177 and is closed.

## 2. Carried over from page 3

**34. Which tickets close on the reviewer's word (TLS-172).** As built, a ticket closes without QA only when
every file it names is a document or a record: a file whose name ends in `.md`, or anything under `docs/`,
`agents/results/` or `agents/tickets/proposals/`; nothing under `.claude/` counts. In this audit every change
got QA either way. Points 51 and 57 below are two small gaps of the same rule. A third is still open: the paths
of a ticket in review can be set to documents alone with no recorded yes (the tool refuses a change of paths only
under a recorded yes or on a closed ticket, not by state), and then `move` asks for no QA.
- A (usual practice): narrower: only `docs/` and the stored records count. A brief, a guide beside code and
  `CLAUDE.md` ask for QA.
- B (best fit): as built, and the briefs that agents work by ask for QA too (`agents/teams/`, the players' and
  the two machines' briefs): a wrong sentence there steers agents that cost tokens. And the paths of a ticket are
  refused a change once it is in review, which closes the third gap. One small follow-up ticket.
- C: as built.

**10. Which model plays in a fleet (TLS-159), now with the numbers** (`player-models.md` beside this page;
measured from round 4's stored games, no player ran). A single report is about as good from either line. A
report that can be acted on costs about 4.5 cents from the Haiku line and about 26 cents from the Sonnet line.
A Sonnet game found more for each game: 12 of the round's 24 tickets have a report from its 18 games, 13 from
the 108 Haiku games, and each line found things the other did not (6 and 7 tickets). The two lines also
differed in effort and in games a type, so the measure cannot say the model alone made the difference. The
owner's table of seats (Dec 30) gives the player's seat Haiku at high effort, so another model is an exception
that a yes must name.
`player-models.md` beside this page gives the same three options with the measurements behind them; its first
three, written on Dec 30 for a full round, were replaced when the owner chose the small play test (O93). Costs are estimates from round 4's stored per-game figures: a Haiku game (high effort) cost
$0.52 on average (108 games, $56.14) and a Sonnet game (low effort) $3.40 (18 games, $61.11). [ESTIMATED — NOT
EXECUTED: nothing is run by this page.]
- A (usual practice): one default, as the ticket proposes and the seats table says: a fleet plays with Haiku at
  high effort unless the owner's yes for the round names another model and why. Rounds then compare with each
  other and with rounds 1 to 4. An 18-game test of this kind: about $9 [ESTIMATED].
- B (best fit): no default: every yes for a play test names its model, and the request recommends one each time
  from what the last round showed. For the first small play test of 18 games, one a type (O93), that is Sonnet at
  low effort, the line that found more for each game in round 4. An 18-game test: about $61 [ESTIMATED].
- C: the first small play test is a controlled comparison: nine types, each played once by each of the two models
  with the same starters, effort and way of play, so that the model is the only difference; the default is decided
  from its result. This departs from O93's "one per type": nine types would be played twice and nine not at all.
  An 18-game test: about $35 [ESTIMATED: nine Haiku games and nine Sonnet games at the round-4 averages, each model
  at its round-4 effort; the stored figures do not give the cost at one shared effort [UNVERIFIED]].

**46. The gate does not ask for the settings check when a link named like a settings folder is all a push adds
(TLS-220).** The gap is in two places: a link named `.claude` under `app/` (for example `app/.claude`) or under `agents/results/`
(for example `agents/results/x/.claude`) is named by a rule of another check, and no rule there asks for the settings
check. Under `agents/players/` a rule does ask for it. A link at the root or directly under `agents/` is named by no
rule, so the gate asks every check, the settings check among them. The fault is found at the next push that touches
a settings file or a script.
The change asks for
more checks, never fewer; it changes the gate's table, so it waits for the owner. A is heavily recommended.
- A: build it as its own small ticket, with builder, reviewer and QA.
- B: build it together with the next ticket that changes the same table, to save one round of building.
- C: no change; the limit is written where the check is described.

**47. Must a start of players by hand name a token bound too (found while building TLS-132)?** A job names a
bound for one game. A start typed by hand may name one and need not: without one its games are bounded only by
their sessions and turns. A is heavily recommended.
- A: every start names a bound: a start by hand without one is refused, like one without a model.
- B: by hand the bound stays a choice, and the launcher prints one line that says there is none and what the
  sessions and turns allow at most.
- C: no change.

## 3. New at the audit's end

**49. The players' kinds count four emulators (TLS-130): how its two missing files are added.** The owner said
yes to this ticket on Dec 30 (O49). It could not be built whole: the change also needs the page that a script
writes from the settings (`docs/ops/reference/queue-and-locks.md`) and one paragraph of `docs/WORKFLOWS.md`, and
neither is among the ticket's files. Since the owner's rule of Dec 30 (O43) the list of files under a recorded
yes may lose entries and never gain one. The orchestrator did not take the yes back by itself: the session's own safety check refused that step, and it was
not done another way (TLS-130's Log, Dec 31, 01:39 UTC). Until this is
built, no other job is started beside a players job. A is heavily recommended.
- A: the owner says yes again to the same change with the two files added; the ticket's old yes is taken back
  and the new one recorded, with this reason.
- B: a second small ticket carries the page and the paragraph and is built, reviewed and landed together with
  TLS-130; the first ticket's files stay as they are.
- C: the rule of O43 gains one exception: a page that a script writes may always be added to a ticket's files.

**50. A game's carried token total survives three rare cases (TLS-226).** The bound for one game rests on the
total its status file keeps (`used_tokens`, read by `used_before()` in `agents/players/playthrough.py`) and on the
session logs of the machine it runs on. That total can begin again from the logs alone when the status file is cut
short (`status()` then reads a new run), or after a restore on another machine without a saved game. A second
launcher's report rewrites the table (`agents/results/playthrough_runs.csv`) and drops the row of a game it does not
see: that row is lost, but the total is not reset. The fix (TLS-226) changes the players' launcher and the script
that saves and restores games (`agents/players/backup.py`), so it needs the owner's yes, as TLS-133 did. Tests use
stand-in files only. A is heavily recommended.
- A: yes, and built before the first play test that runs under a token bound.
- B: yes, and built after the first small play test: the three cases are rare, and that test shows whether any
  of them happens.
- C: no change; the three cases are written where the bound is described.

**51. Which files under the stored results count as records when a ticket closes (TLS-227).** The tool counts
every file under `agents/results/` as a record, scripts among them, so a ticket that changes only such a script
would close without QA. The evidence check (`tests/evidence_check.py`) holds only files that are already stored: a
script that a ticket adds under `agents/results/` is not watched by it. So what is open today is a ticket that adds
a new script there and closes without QA. A is heavily recommended.
- A: under `agents/results/` only files with a data or text ending count as records; anything else needs QA.
- B: the rule stays, and the tickets' guide says that the evidence check is what holds such scripts.
- C: nothing under `agents/results/` counts as a record for closing: every such ticket needs QA.

**52. The script that writes the reference pages is under no guard (TLS-228).** A change of
`agents/orchestrator/reference.py` could make a page say something other than the tool it describes while its
check still reports no difference. A is heavily recommended.
- A: the script joins the guard over the checks' own scripts: its change needs a second party's word.
- B: it stays outside, and its tests gain a case for each page that ties one sentence to the tool's own text.
- C: no change.

**53. A game that goes on with another ROM than its job's (TLS-233).** After a restore or a move a game may
play on its own older copy of the ROM. Today the launcher records both fingerprints and plays on, so a job's
record can name a ROM that one of its games did not play. The fix changes the play line of
`agents/players/fleet.sh` by one handed-over word, so it needs the owner's yes. A is heavily recommended.
- A: such a game is refused; it starts again on the job's ROM or is left out of the round.
- B: it plays on, and the round's manifest sets its numbers apart as "another ROM".
- C: no change: the report's line names it.

**54. After a mistaken fresh start, a restored saved game is never backed up again (TLS-240).** One path is left
after TLS-133: a machine starts a game fresh by mistake and the caretaker restores the saved game; the fresh
game's facts stay, and the backup script then takes the restored game for another one. A second loss of that
machine would cost everything played since. The fix changes the backup script. A is heavily recommended.
- A: yes: a restore also restores or removes the facts file; tests with stand-in files only.
- B: no code: the players' machine brief tells the caretaker to remove the facts file by hand after such a
  restore.
- C: no change.

**55. A players' job on the authorized list carries no fingerprint of its settings (TLS-243).** The owner's yes
for a players' job names its games, its model, the token bound and where the games end. Nothing ties the yes to
them: the same entry with other settings would run. Today only the second party's word at the push to `dev`
stands between a changed entry and a machine. The fix changes what authorizes a players' job. A is heavily
recommended.
- A: yes, built before the first play test: the entry carries a fingerprint, and an entry that no longer
  matches it is refused.
- B: yes, built after the first small play test, with that test's entry as the first real case.
- C: no change; the second party's word stays the only hold.

**56. What the players' starters load beyond the files the guard names (TLS-251).** The guard over paid work
names fourteen files. Two things a guarded starter loads are outside it: the play tools' shared names and
tables, which the interviewer imports, and a folder that could take the backup script's place.
- A (usual practice): both join the guard.
- B (best fit): only the folder that could take the backup script's place joins it. The shared names and
  tables change with ordinary tool fixes, and each such fix would then need a second word.
- C: no change; both sets of documents already say what the guard does not name.

**57. A ticket path that can reach a `.claude/` folder through a pattern (TLS-260).** The test for "documents
only" reads a pattern up to its first wildcard, so `docs/*/.claude/a.py` counts as a document. No such folder
exists, so nothing is open today. A is heavily recommended.
- A: the test reads every part of a pattern.
- B: the tool refuses such a pattern in a ticket's files.
- C: no change; the ticket is rejected with the owner's words.

**58. What becomes of a proposal that its review turned down (DOC-044).** In a proposal round every proposal is
read by a reviewer and by QA before the owner sees it. The guide does not say what happens to one that is
turned down.
- A (usual practice): it goes back to its lead once with the reasons; turned down a second time, it is listed
  for the owner as "turned down, with the reasons" and not filed.
- B (best fit): no second try: it is listed for the owner in the round's report with the reviewer's reasons and
  not filed, and the owner may ask for it.
- C: it is dropped and only counted.

**59. The kind `fleet-check` runs a short simulation without a yes of its own.** The owner's words of O44 are: "Every simulation goes through the queue." Since Dec 30
each simulation is a job of the queue and starts on the owner's dated yes. One kind of job is counted as a
script-only check although it runs a short simulation: `fleet-check` (`agents/players/fleet.sh check`: the story
check of some types, then a short boss simulation of them, about 25 minutes by the script's own header, results
under `agents/results/fleet/`). It starts no model session. `docs/WORKFLOWS.md`, "Players", says that typed by hand
it starts that simulation outside the queue, and that no script refuses the line; "Jobs and locks" says the kind
is a check. So a start by hand is the open part, not only the kind's count: `agents/players/fleet.sh`, case `check`,
runs the simulator with no queue check of its own. A is heavily recommended.
- A: it stays a check. The start by hand is then an exception to the owner's words of O44 and to rule 2 of
  `CLAUDE.md`, and only the owner may make it; the commands document names it.
- B: the check loses its simulation step, so the start by hand runs no simulation; the fleet's start then rests on
  the other steps.
- C: it becomes a kind that needs its own yes, like every other simulation. This closes the kind's count only: a
  typed `fleet.sh check` would still start the simulation, so the start by hand stays open.

**60. Who writes the documents of a small change.** In the audit the documents of every change were written by
a writer of their own, one at a time for a batch, and read by a reviewer (O75). For one changed paragraph that
cost two more agents: one ticket's three small files took about 285,000 tokens. Rule 6 of `CLAUDE.md` stays
either way: documents change in the same commit as what they describe.
- A (usual practice): the builder writes the documents of its own change, and the same reviewer reads both.
- B (best fit): the builder writes them when the change touches one document and no more than a paragraph of
  it; anything larger keeps the one writer a batch.
- C: as now.

**61. Where the design direction lives.** The owner's draft for the next session holds a design direction and
the monotype and balance invariants. They are in `docs/NEXT_SESSION.md` now, a page for one session.
`docs/DESIGN.md` is the document for what the game should be. A is heavily recommended.
- A: the next session moves the lasting parts into `docs/DESIGN.md` as its first documents ticket, shows the
  owner the diff, and the prompt then points there.
- B: they stay in the prompt for this phase and move when the first campaign package is approved.
- C: they stay in the prompt only.

**62. A lead for documents.** The owner's draft asked for a lead for each team. The seats approved on Dec 30
hold one lead for each of four owner teams (balance, player experience, art, engineering); the documents team
has two writer seats and no lead: in a proposal round the orchestrator reads its report itself.
- A (usual practice): a lead seat for documents, which reads every round's proposals for what they mean for
  the documents. One more seat: the owner's table changes.
- B (best fit): no new seat: the engineering lead carries the documents in a proposal round, and writers work
  ticket by ticket as now.
- C: as now: documents come in when a ticket is built.

**63. The rule for assets found online.** The draft says: never import an asset without verified rights;
unverified assets are reference-only. The next session's prompt keeps that and adds a list each round must
fill (`agents/work/ROUND/rights.csv`: creator, original source, licence, the rights to change and pass on,
attribution, commercial limits, verified or not). A check of that list by script is proposed as TLS-268. A is
heavily recommended.
- A: as written in the prompt, and the check by script is built before the first asset is proposed for import.
- B: as written in the prompt, without the script: the reviewer of each proposal reads the list.
- C: stricter: no asset from outside at all; everything is drawn for this project.

**64. The request for a play test** is `player-round-request.md` beside this page: what would run, on what,
with which bounds and what it would cost by the stored figures. It asks for nothing now. The owner answers it
when the next session reaches that step of the cycle. The request depends on points 10, 50, 53, 54 and 55, which
the owner answers first: its section 3, item 4, names 50, 53, 54 and 55, and its section 2 leaves the model to
point 10.

**65. Two small things only the owner can do (notes; nothing is asked).**
- Three empty helper files that an agent left outside the repository on the audit's cloud machine could not be
  removed by the session (its safety check refused, and it was not done another way). They are gone when that
  machine is; nothing is to be done unless the owner wants the session's record of it.
- Whether the two branches the audit no longer needs are gone from GitHub is said in `ledger.md`, section 9, and in the audit's report (`report.md`, which reaches `dev` after this page,
  with the last landing's second push); if GitHub refused the session, they are the owner's to delete.

**66. The evidence check after the audit (TLS-250).** `tests/evidence_check.py` lets five pages of this folder
differ from what `dev` holds (`ledger.md`, `plan.md`, `registry.md`, `risks.md`, `baseline/tests.md`), under the
comment "These lines go when that audit ends". Taking them out changes a check script, so it waits for the
owner, and the push needs a second party's word. Until then a later session could change those five pages and
the check would say nothing. The same ticket makes two more things stricter: a file that may differ must still be
there as a plain file; and the one calibration file that was corrected on your yes (O65,
`agents/sim/calibration/MACHINE.md`) is held to its corrected text, where today any later edit of it passes. (The
ticket was first filed as one the orchestrator could approve, and the five lines a second time as TLS-272; a
reviewer found both, TLS-272 is rejected, and TLS-250 waits for the owner.) A is heavily recommended.
- A: yes: the whole ticket goes with the next session's first landing, built by a coder with a reviewer and QA;
  from then on the audit's pages and the corrected calibration file are held like every other stored file.
- B: the five lines stay until the first round after the audit has ended, so that a late correction of the audit's
  pages needs no new line; then they go. The two stricter things are built as with A.
- C: the five lines stay, and the comment is changed to say so; the two stricter things are not built.

**67. One half sentence for `CLAUDE.md`.** The line added on Dec 31 says where the list of what stays closed
without the owner's yes is (`docs/WORKFLOWS.md`, "Jobs and locks"). The reviewer of that change found that the
line does not say which of the two wins: a few lines above it, tool fixes are built without asking, and the list
closes some changes of tools (the settings file, what authorizes a play job). The reviewer read the line as
keeping them closed; a reader in a hurry may not. Only the owner changes that file. A is heavily recommended.
- A: the line gains "and it holds whatever else this file says", with the next session's first landing.
- B: "tool fixes" in the line above gains "(the list below comes first)".
- C: no change.

**68. The lines of `CLAUDE.md` committed on Dec 31.** The owner chose three changes on Dec 31 at 03:18 UTC (O88:
rounds that only read and propose may run side by side; new maps need the owner's yes; a maker of public work is
credited). The exact lines were shown in the chat at 04:33 and committed at 05:49 (`fc10efef`); no answer of the
owner's came in between. A reviewer and QA found them true to the repository and to the owner's rows. The same
commit holds the lines the owner approved on Dec 30 (O48, and the pointer to the list of what stays closed, O69).
One line leans on no answer of its own: "The order of rounds is in `agents/teams/README.md`, "The cycle"." It adds
no rule: it says where the cycle the owner asked for on Dec 31 (O89 to O95) is written. A is heavily
recommended.
- A: the lines stay as committed.
- B: the pointer to the cycle is taken out again; the cycle stays in the teams' guide.
- C: the owner gives other words for any of the lines, and the next session commits those.

## 4. Found by the last review of the audit (Dec 31)

The rule of O29 lets the orchestrator approve a follow-up itself only when it changes no rule; one that brings a
new fault of a check, a new guarded file or a new refusal of a tool that people use is filed as proposed and
asked. A reviewer of the audit's last pass found on Dec 31 that some follow-ups were not handled so. Two agents
that had approved none of them then held 73 follow-ups against the rule's words (33 approved and not built, 16
proposed that said they need no yes, 24 closed ones that were filed after the rule and hold no recorded yes), and
a third reader read every ticket they marked and a sample of those they passed. Points 69 to 71 hold what they
found: 11 proposed tickets, 10 approved ones and 2 closed ones. Where the readers could not tell, or did not
agree, the ticket is here. Other follow-ups that wait for the owner have points of their own above (10, 46, 49 to
58 and 66).

**69. Proposed follow-up tickets that the rule of O29 asks about (11 tickets).** None is built. Six change a
check, the push gate or a refusal (TLS-210, TLS-252, TLS-253, TLS-255, TLS-256, TLS-268). Three change none of
these and are judgement calls of the audit (DOC-043, TLS-265, TLS-267). Two repair a script that the push gate
uses and change nothing that it asks for; they are here because the readers did not agree on them (TLS-211,
TLS-254). The orchestrator has set `needs_owner: yes` on all eleven with the ticket tool.
- DOC-043, "The guide of a proposal round says what the orchestrator does when a step did not finish": one table
  and one sentence on a step not reached, and on a second run whose cost goes into the round's row.
- TLS-210, "A check record that is not UTF-8 ends the gate with a traceback and not with a reason": the gate reads
  bytes that are not UTF-8 as an unreadable record, with a reason.
- TLS-211, "A part's record committed as executable is skipped by collect without a line": `gate_parts.py`, which
  gathers the records of a check that ran in parts, names such a record in the lines it already prints; what it
  copies and how it ends do not change.
- TLS-252, "The gate asks the settings check when a file appears beside a script the build runs": `test-routing.yaml`
  names more paths for the settings check.
- TLS-253, "The push gate looks at the records `dev` holds, not only at those of the checkout": `pre_push.py` reads
  `dev`'s records in three functions.
- TLS-254, "The documents check with `--since`: a file name without a dot, and a path part too long for the
  disk": `tests/docs_check.py` also matches a tracked name without a dot in its `--since` listing, and a path part
  too long for the disk gives one line and no traceback.
- TLS-255, "The worktree script refuses an id that is no ticket being built": `worktree.sh` refuses an unknown id
  and a ticket that is not `implementing`.
- TLS-256, "The audit's workflow scripts become tools of the repository": the audit's workflow scripts and helpers
  are built in `agents/orchestrator/workflows/` from the stored copies, which stay as records, with new tests and
  checks for that folder in the gate's table.
- TLS-265, "A stored game keeps the list of pictures its player was shown": `backup.py` stores one more file of each
  game.
- TLS-267, "One table of every map, and a map drawn as a picture": a script writes one table from `app/data/maps/`;
  a later step draws the maps.
- TLS-268, "A check of a round's source list and rights list": a script reads a round's working folder and ends
  with 1 on a fault. It is the check that point 63 asks about: it is built only under 63 A; under 63 B or C it stays
  proposed, whatever is chosen here.
- A (heavily recommended): each may be built in the next session by a coder, with a reviewer, QA and the second
  party's word that the push gate asks for a guarded file, and the report lists them (as for the six tickets of
  O74). TLS-268 follows point 63.
- B: the owner names the tickets that may be built; the others stay proposed. TLS-268 follows point 63.
- C: none is built before the owner has read each ticket: all stay proposed.

**70. Approved follow-up tickets that are not built and that the rule of O29 asks about (10 tickets).** This was
the orchestrator's own fault: O29 says that a follow-up which changes a rule is asked, and the orchestrator approved
each of these itself. A reviewer found the first of them on Dec 31, and the two audits made the list. None is built
before the owner's answer: each ticket's Log and the handoff say so.
- TLS-221, "The settings check: a binary tag written with a percent escape, and ways to hide the folder rule's
  paragraph": the check normalises percent escapes and stops counting text in some blocks.
- TLS-225, "At `add`, the files a simulator job builds on are looked at": `add` faults a job whose `builds_on` file
  is missing or differs from the job's commit.
- TLS-231, "The `tools` check runs on every push that changes a tracked Python file outside `app/`": one more rule in
  `test-routing.yaml`.
- TLS-238, "The simulator's planner can plan a failed or ended share again on the owner's new yes": a new option of
  `sim_jobs.py` that writes a plan only with a new yes.
- TLS-239, "A yes copied to another entry of the same work is held": `scheduler.py` adds the entry's id to the
  digest of a yes; a yes that waits in a queue written before the change must be given again.
- TLS-241, "The check that no script imports the simulator's file names two ways it cannot see": the check of
  `tests/tools_check.py` also reads the first argument of `mock.patch` calls, and a string target that names the
  simulator's module is a fault.
- TLS-242, "The push gate's script has a word that asks for every check": one word of `pre_push.py` (for example
  `--all`) runs or lists every check. The ticket also makes the gate for a push to `master` ask for all of them,
  whatever the changed paths are: every push to `master` then asks for every check. Nothing asked today is asked less.
- TLS-249, "A kind that starts the simulator another way cannot stand beside a spending approval with no end day":
  `job_auth.py` knows the simulator's other spelling and refuses a kind whose start reads its command from `rest`.
  It makes a refusal stricter; QA's note on the ticket adds players started as a module.
- TLS-270, "The team digest refuses a linked output file and reads a damaged game file as damaged": `team_digest.py`
  refuses a linked output file and changes two noisy phrases; QA's fourth point on the ticket widens what `--out`
  refuses.
- TLS-271, "A proposal round's review form takes sources and rights, and its briefs say that a web page's text is
  material": the review form of `proposal-round.js` gains the two lists, and the briefs say a page's text is material.
- A (heavily recommended): they stay approved and are built in the next session with the three parties (builder,
  reviewer, QA), as the six of O74 were; each is listed in the report.
- B: the owner names those that wait; the others are built as in A.
- C: all wait for a yes of their own, one by one.

**71. Built and closed without the owner's yes (2 tickets).** Both were approved by the orchestrator under the rule of
O29 although they change a rule or a check; both are closed.
- **TLS-222 loosens, and comes first.** QA's guard sentence for `gate` (`locks.py`), written at `f59783a3`, says:
  "Looser only: players jobs no longer wait for or stop a starting shell that names another lock folder, or none; an
  unwritable `failures.jsonl` no longer aborts a run." Its commit also adds a hold, past the job's limit, for what
  outlived a detached program's session. What it had: a builder; a reviewer that did not build it (accept after a fix
  by a second coder, at `2f25b94e`; accept of the documents at `25efc9ec`); QA (ready at `f59783a3`). The ticket's Log
  names what is looser for `gate`. The second party's word for each guarded file was not given at the merge
  (`c59a6d5f`): QA's sentence for `gate` is stored for the landing push, as the TLS-230 paragraph says. For
  `test-folders` (`test_locks.py`) QA's stored sentence covers this ticket's ten lock tests together with twelve
  tests of another script ("10 lock and 12 collector tests added"). On Dec 31 the second reader of `gate` for the
  landing read the whole change of `locks.py` against `dev` and gave its word. It found that of the two cases the
  first only narrows a hold that TLS-127 added in this same landing (`dev` has no such hold), and that the second
  is looser than `dev` for every kind of job.
- TLS-230, "A file with a standard module's name beside a script the build runs is a fault of the settings check":
  the settings check faults such a file in a folder of `app/`. What it had: a builder; a reviewer that did not build
  it (accept at `6e4a4acd`, and of the five document places at `dd6012a7`); QA (one verdict, ready: run at `8956f803`, recorded for
  `7f5a8d94`); the merge (`8956f803`) was the orchestrator's. The Log itself names no guard word. QA's sentences for
  `check_config.py` (`check-scripts`) and `test_check_config.py` (`test-folders`), covering `f59783a3` to `7f5a8d94`,
  are stored for the landing push.
- A (heavily recommended): both are accepted as done and listed in the report, as O74 did.
- B: the owner names a ticket that a reviewer reads once more in the next session.
- C: the owner names a ticket whose change is taken back in the next session.

**72. May the next session's prompt and the handoff be public as they are? (split from point 65).** The next
session's prompt (`docs/NEXT_SESSION.md`) and `docs/HANDOFF.md` are public with the repository, and the prompt holds
the direction of the story. Both are already public: the audit's branch that holds them has been pushed to the public
repository, so a passage taken out later leaves the earlier commits as they were. Point 61 asks where the design direction lives;
this point asks only whether any of it is kept private.
- A (heavily recommended): they stay public as they are.
- B: the owner names the passages to take out; the next commit leaves them out, and the next session keeps them in a
  note that is not in the repository. The earlier commits keep them unless the owner decides on a rewrite of the
  repository's history.
- C: the story's direction leaves the prompt and the handoff, and the owner keeps it in a note that is not in the
  repository; the prompt says only that such a note exists.

**73. Four small tickets from the last landing (TLS-274, TLS-275, TLS-276, TLS-277).** Two QA
agents read every guarded file of the landing for the second party's word that the gate asks; both gave it, and
nothing had to be put right first. Three of their notes would each add a refusal or make a test stricter, and a
fourth ticket, from the landing's own first tries, changes the push gate's script. Each is filed as a proposed
ticket that waits for you:
- TLS-274: a run of the lock script whose lock record could not be written can end with the command's own 0,
  and so be counted as passed or as done (since TLS-127; only for kinds of job that leave no program running, so
  not for players' jobs; it needs a fault of the disk or of the lock folder's file, or another program that holds
  the folder's guard too long). Proposed: such a run ends with 2.
- TLS-275: on a system without process handles (a kernel before 5.3) the lock script stops nothing when a
  kind's time limit is reached (since TLS-127; read from the code, not tried; this audit's machines have such
  handles). Proposed: either a refusal at the start of a job there, or one sentence where the script is described.
- TLS-276: one test of the team digest skips, where it should fail, if the interviewer's table of topics is
  missing.
- TLS-277: a run of the push gate that is asked to stop stops only the check that is running, and goes on with
  the next one of the same stage (the quick checks, the build, or the checks that play the game); only the later
  stages are left out. Whoever then starts another run has two in one checkout: this happened for about half a
  minute on Dec 31; the first run's records were not used. Proposed: a run that is asked to stop ends, and says
  what it did not run.
One more note, on the evidence check, went to TLS-250 (point 66).

A is heavily recommended.
- A: all four are built in the next session, each with a builder, a reviewer and QA and the second party's
  word at the push; TLS-275 as a refusal.
- B: TLS-274, TLS-276 and TLS-277 are built so; TLS-275 becomes the one sentence and no refusal.
- C: none is built; the four limits are written where the lock script, the gate and the tests are described.
