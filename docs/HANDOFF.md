# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.


**Start here (Dec 31, 12:01 UTC): the owner's audit of Dec 30 and 31 has ended, and not as a clean pass: one of its
fifteen end checks did not hold (the orchestrator approved twelve follow-up tickets that the owner's rule says
are asked first, and two of them were built; it also committed a few lines of `CLAUDE.md` before an answer:
`agents/results/audit-dec30/owner-questions-4.md`, points 68, 70 and 71). Every phase and gate is in the
completion matrix (`agents/results/audit-dec30/ledger.md`, section 11). What comes next is work on the game
itself, and its prompt is [`NEXT_SESSION.md`](NEXT_SESSION.md). This block replaces the three that the audit
wrote here while it ran; what happened hour by hour is the log of `agents/results/audit-dec30/ledger.md`
(section 10). What was still open from before the audit stands below this block; the older blocks themselves are a
record now, `agents/results/handoff-dec27-30.md`, and nothing is to be done because it stands there.**
- **The landing.** The audit's work is on `dev` and on `master`. On Dec 31 the fifth landing's commit `a5f4a654`
  passed all 19 checks of the push gate; `dev` took it at 11:24 UTC and `master` at 11:25 UTC. This block, the
  final report and the last records came with a second push of documents and records only. Start from `dev`: the
  first commands of `docs/NEXT_SESSION.md` ("Repository authority") bring it and the history that the checks
  need, then `git checkout -B <your branch> origin/dev`.
- **After the audit's end (since Dec 31, 12:02 UTC).** The same session goes on until about 18:00 UTC with approved
  tool tickets, on the branch `claude/nifty-ramanujan-kb2tzk`; they go to `dev` only, never to `master`. Under way:
  TLS-281 (the saving half of TLS-156: the launcher keeps a game's save at each new Badge; the owner's yes of Dec
  30), TLS-273, TLS-259 and TLS-128. TLS-156, the starting from a saved game, stands as proposed again and waits for the
  owner's own word. The lists of tickets below are as the audit left them at 12:01 UTC. If this line still stands
  when you read it, that work did not land: the branch holds what was merged, and `python3
  agents/tickets/ticket.py board` says where each ticket stood.
- **Read in this order.** `docs/NEXT_SESSION.md`: the owner's goal after the audit, the teams, the order of
  rounds, and the questions to put to the owner first. Then three parts of `agents/results/audit-dec30/`: section
  4 of `ledger.md` (the owner's answers word for word, O1 to O96; the whole file is very long), section 10 of
  `report.md` (every open decision, with the letter the audit recommends) and sections 2 to 4 of
  `owner-questions-4.md` (the same decisions with their options; those of points 74 to 77 stand in `report.md`).
  The rest when a step needs it: `report.md` (what is done, verified, blocked, not run), `synthesis.md` (what the
  audit found across the teams and what it recommends, in order), `registry.md` (every team, seat and subsystem
  with the state it ended in), `risks.md` (the 15 unsafe paths), `player-round-request.md` (the request for a
  first small play test) and the ledger's other sections (the cost in 8, the completion matrix in 11, the log in
  10). How each tool works now is in `docs/ops/README.md`: sixteen guides, eleven reference pages of which a
  script writes six, four pictures. `docs/learn/README.md` teaches the same system to a newcomer.
- **Tickets.** The audit filed 222 tickets (TLS-107 to TLS-280, DOC-007 to DOC-053, and BUG-019): 151 are closed,
  2 rejected (TLS-236: TLS-127 had already corrected its fault; TLS-272: the same change as the first half of
  TLS-250), 32 approved and not built, 37 proposed. Each closed one was built by one agent, read by a reviewer
  that did not build it and found ready by QA that did neither; the one exception is TLS-118 (the owner set the
  branch rules by hand, the orchestrator read them back). `python3 agents/tickets/ticket.py check` counts no
  fault. A ticket not built in the audit stays approved for a later session (O60). What is open, in the order to
  take it:
  - *First.* By the owner's words: TLS-156 (A game can start from a saved game at a Badge); TLS-163 (The move
    animations the hack changed are played by a standing check); TLS-136 (The simulator's worker gives up after
    failures in a row); TLS-263 (A Badge's review looks at the game through one team's eyes in turn, and a report
    can name its team); TLS-264 (A play round asks the questions its idea round left open). Of TLS-156 only the
    saving is approved, not the starting: the saving is filed first as a ticket of its own. Built with TLS-263
    and TLS-264, and approved by the orchestrator as a repair, not by the owner's words: TLS-269 (The interviewer
    offers a topic only from what a running session showed, and its tests read the brief as built).
  - *Approved and not built, 26 more.* They change tools and documents, not what a player meets. TLS-130 waits
    for the owner's answer about its paths (`owner-questions-4.md`, point 49). Ten of these are not built before
    the owner's answer to point 70 of `owner-questions-4.md` (the audit's orchestrator approved them itself,
    although the owner's rule of O29 says that such a follow-up is asked first): TLS-221, TLS-225, TLS-231,
    TLS-238, TLS-239, TLS-241, TLS-242, TLS-249, TLS-270, TLS-271. TLS-128 (The locks: waiting and counting);
    TLS-130 (A players job runs no more emulators than its kind counts, and starts only itself); TLS-153 (The
    check of the sets says that the build is missing); TLS-160 (A picture that a ticket cites is kept where a
    clone can see it); TLS-161 (A check redraws each generated screen and compares it with the file in the game);
    TLS-181 (The seats that only read are given a list of tools, and it is shown that each still does its work);
    TLS-194 (The queue's script: four edges of entries written by hand); TLS-197 (The interviewers' cost rows
    record the time in UTC); TLS-207 (The gate's own scripts cannot be made to load a file beside them in a
    standard module's place); TLS-221 (The settings check: a binary tag written with a percent escape, and ways
    to hide the folder rule's paragraph); TLS-223 (Tests that make a queue leave no lock file in the machine's
    real lock folder); TLS-225 (At `add`, the files a simulator job builds on are looked at); TLS-229 (`unyes`
    refuses a ticket with a damaged status in one line, and the page of the ticket states shows the way back from
    a yes); TLS-231 (The `tools` check runs on every push that changes a tracked Python file outside `app/`);
    TLS-238 (The simulator's planner can plan a failed or ended share again on the owner's new yes); TLS-239 (A
    yes copied to another entry of the same work is held: the digest of a yes names the entry's id); TLS-241 (The
    check that no script imports the simulator's file names two ways it cannot see); TLS-242 (The push gate's
    script has a word that asks for every check); TLS-245 (The play tools' wait for the saved game: tests for its
    two untested paths, and an error whose advice can be followed); TLS-248 (The lock script: four small points
    its two reviewers left as notes); TLS-249 (A kind that starts the simulator another way cannot stand beside a
    spending approval with no end day); TLS-259 (At the title screen `state` reads a game that is not loaded as
    no Badges and no money); TLS-270 (The team digest refuses a linked output file and reads a damaged game file
    as damaged); TLS-271 (A proposal round's review form takes sources and rights, and its briefs say that a web
    page's text is material); TLS-273 (A proposal round's QA is asked for research of its own, and its form takes
    it); DOC-038 (Three document points beside the animation brief: the artist's role file, the test-name form of
    `TESTS=`, how long the tools' check takes).
  - *Proposed, 7 that the orchestrator may approve* (a follow-up that changes no rule: O29). TLS-208 (Two broken
    draw files are refused without the file's name); TLS-266 (The simulator's guide of level shifts says what the
    script rewrites); DOC-042 (The row of checks for a balance change no longer says to delete a results file);
    DOC-045 (The commands document says that a yes for one job also serves once the standing yes is over);
    DOC-047 (The picture of the teams and rounds: four labels); DOC-052 (A brief for the player-experience team:
    what its seats read after a play test and what they hand in); BUG-019 (`catch` names the Pokémon it caught
    when it is asked during the evolution after a catch).
  - *Proposed, 30 that need the owner's yes* (each is a point of `owner-questions-4.md`, sections 2 to 4, except
    TLS-278, TLS-279 and TLS-280: those are points 74, 76 and 77, in section 10 of `report.md` beside it).
    TLS-159 (A fleet job plays with Haiku unless the owner's yes names another model and why); TLS-210 (A check
    record that is not UTF-8 ends the gate with a traceback and not with a reason); TLS-211 (A part's record
    committed as executable is skipped by collect without a line); TLS-220 (The gate asks for the settings check
    when a link named like a settings folder changes); TLS-226 (A game's carried total survives a cut-short state
    file and a restore without a save, and a held game keeps its row); TLS-227 (Which files under the stored
    results count as records when a ticket closes); TLS-228 (The script that writes the reference pages is under
    a guard of the push gate); TLS-233 (Under an authorized job, a game whose own ROM is not the job's is
    refused); TLS-240 (After a mistaken fresh start on a replaced machine a restored saved game is never backed
    up again); TLS-243 (An authorized players' job carries a digest of its settings); TLS-250 (The evidence check
    after the audit: the audit's five lines go, and a file that may differ is still a file); TLS-251 (The guard
    over paid work: what the players' starters load beyond the files it names); TLS-252 (The gate asks the
    settings check when a file appears beside a script the build runs); TLS-253 (The push gate looks at the
    records `dev` holds, not only at those of the checkout); TLS-254 (The documents check with `--since`: a file
    name without a dot, and a path part too long for the disk); TLS-255 (The worktree script refuses an id that
    is no ticket being built); TLS-256 (The audit's workflow scripts become tools of the repository); TLS-260 (A
    ticket whose paths hold a pattern that can reach a `.claude/` folder is not a documents-only ticket); TLS-265
    (A stored game keeps the list of pictures its player was shown); TLS-267 (One table of every map, and a map
    drawn as a picture); TLS-268 (A check of a round's source list and rights list); TLS-274 (A run whose lock
    record could not be written does not end with the command's own 0); TLS-275 (The lock script says what it
    cannot do where the system has no process handles); TLS-276 (The digest's pairing test fails, and no longer
    skips, when the interviewer's table of topics is missing); TLS-277 (A run of the push gate that is asked to
    stop ends, and starts no further check); TLS-278 (The checks of the players' tools hand their own network
    settings to the tool server they start); TLS-279 (The simulator's fingerprint of a fight leaves out the
    program that steers the emulator); TLS-280 (Two role files forbid the one ticket command that their checks
    need); DOC-043 (The guide of a proposal round says what the orchestrator does when a step did not finish);
    DOC-044 (What becomes of a proposal that its review rejected or QA found not ready).
  - *The order to build in.* The ticket tool refuses two tickets at work that share a file; the files named here
    are those that decide the order.
    1. TLS-181, alone (`.claude/agents/`, the teams' guide, `check_config.py`). It is closed before the first
       audit or research agent of a round is started. The lists of the seats that research, review or do QA in a
       round must hold the web tools (its Log).
    2. Side by side, with no file in common: the saving half of TLS-156 (size hard, so a `senior-coder`; its Log
       says what is accepted now, and that the half becomes a ticket of its own), TLS-163 and TLS-245.
    3. TLS-263, once that half (`playthrough.py`) and TLS-245 (`check_play.py`) are closed (`synthesis.md`, R10).
       The part of it in `team_digest.py`, a file its paths do not name, is built as its Log says.
    4. TLS-269, once the saving half of TLS-156 is closed (`tests/tools_check.py`).
    5. The round's script, one after another: TLS-271 on the owner's yes (the prompt's opening question 10),
       before the first research step; TLS-273, best before the first QA step (while it is not built, QA gets
       that task by hand, as the prompt says); TLS-264, once TLS-269 is closed too (`interview.py`), before the
       first play test.
    6. After TLS-181: DOC-038 (`artist.md`), before the first animation round; DOC-052 (the teams' guide, so not
       beside TLS-273), once the orchestrator has approved it.
    7. TLS-136 with the simulator's next change, and after the owner's answer to point 75 of `report.md`: its
       test line names a file that does not exist.
    8. The others as the owner's answer to the prompt's opening question 2 says, except those that wait for an
       answer of their own (above).
- **What works now that did not before the audit.** One line each; the ticket ids lead to
  `agents/tickets/CLOSED.md`, and `docs/ops/` says how each part is used.
  - *Pushes and checks.* GitHub refuses a deletion or a force-push of `dev` and `master` (a ruleset the owner
    made; TLS-118). The push gate asks every check that reads a changed file (TLS-120, TLS-174), keeps a record
    of each and never writes over one (TLS-147), and asks a second party's word, the reviewer's or QA's, for a
    change to a check's own script, to the gate's own files, to the files the build runs from, and to what
    approves or starts paid work (TLS-107, TLS-140, TLS-141, TLS-185, TLS-199, TLS-215, TLS-218). A long check
    can be made of parts run on several cloud machines (TLS-112, TLS-114): at the fourth landing the story
    check's five parts took 16 to 32 minutes each; four were back within about 30 minutes, one machine stalled,
    its part ran on the orchestrator's machine, and the check ended 68 minutes after the machines were made.
    Whole on one machine the check took 93 to 145 minutes. GitHub's own checks stay off, by the owner's choice
    (O70); the workflow file holds the same checks (TLS-119) and has not run.
  - *The queue, the locks and paid work.* The spending approval says what it covers and the scripts hold to it:
    script-only checks on up to five machines, with no end day (TLS-108, TLS-216; O83). A simulator job or a
    players job is of a kind that needs the owner's own dated yes for that job: the yes names its end day and
    the exact job, a failed paid job is not started a second time by itself, and such a job names a commit that
    `dev` holds (TLS-131, TLS-137, TLS-190, TLS-234). No script may import `agents/sim/sim.py`: importing it
    starts the simulator (TLS-213). The project's settings allow no command without a question (TLS-115; O21).
  - *Players.* A job names where its games end and a token bound for one game, and a second launcher does not
    pay for the same games (TLS-132, TLS-157); the launcher reads a draw (TLS-110, TLS-146); a replaced machine
    does not write over saved games (TLS-133); a players job that does not start is recorded as failed
    (TLS-129); after a lost fight the play tools read the right state (TLS-232). All of this was tried with
    stand-in files and the game's own checks: no player ran in the audit (O61). The queue does not yet count a
    players' job's emulators as the play line does (TLS-130, which waits for the owner's answer to point 49):
    start nothing else on a machine beside a players' job.
  - *A round's evidence.* A round is collected from every machine's branch, with a manifest that names what could
    not be read, what was swapped and what each caretaker cost (TLS-111, TLS-134, TLS-143, TLS-152, TLS-154,
    TLS-224, TLS-235); the evidence check also watches what `dev` holds (TLS-125).
  - *The teams and the rounds (Dec 31, on the owner's words O87 to O95).* Story and Maps are teams, with ticket
    ids `STY-` and `MAP-` (TLS-257). A proposal round is run by owner team under its one lead, with
    `agents/orchestrator/workflows/proposal-round.js` (TLS-258; tried with made-up reports only: start with ONE
    team and read what it cost). The order of rounds is "The cycle" in `agents/teams/README.md` (DOC-040), and
    its picture is `docs/team-setup.png` (DOC-041). The interviewer asks eight topics in turn, and about looks
    only what a player was shown (TLS-261, TLS-158). `agents/orchestrator/team_digest.py ROUND` sorts a play
    round's reports, answers and lost places by team (TLS-262).
  - *Tickets.* A reviewer's or QA's verdict is a line of a fixed form that names its commit; the moves to
    `review` and `complete` rest on the reviewer's `accept` and QA's `ready`; builder, reviewer and QA are three
    different seats (TLS-171, TLS-172, TLS-217). The owner's recorded yes holds a ticket's title, paths and tests
    still (TLS-145, TLS-180).
  - *Seats and cost.* The owner's table of seats is in force, and the one probe the owner approved showed each
    of the 25 seats served as the table says (TLS-109, TLS-142). `agents/orchestrator/agent_cost.py` counts the
    orchestrator's own turns with the agents', each message once, by model family (TLS-117, TLS-126, TLS-168).
  - *Documents.* Two sets kept apart: `docs/learn/` for a student (12 pages) and `docs/ops/` for an engineer (33
    pages), with six reference pages written by `agents/orchestrator/reference.py` from the files that hold the
    facts (DOC-009 to DOC-018, TLS-144).
- **The owner's words that bind the next session** (every answer, O1 to O96: the ledger, section 4).
  - A play test starts only on the owner's own yes, each time: a small one (18 games, one a type) between
    batches of changes, the full 126 before a release (O93). Beside a play test only reading and research run;
    nothing is built (O92). No player ran in this audit; the request for a first small play test, with its
    numbers and what the yes must name, is `agents/results/audit-dec30/player-round-request.md`.
  - Simulator jobs on the orchestrator's own machine, through the queue, have the owner's standing yes until Jan
    7, 2027 (O95); the owner renews it. A simulator job on a cloud machine keeps its own yes. Before a simulator
    job is queued in an idea round, the prompt's opening question 8 is answered.
  - First after the audit: the three tickets the owner held for it (TLS-156, the saving only; TLS-163; TLS-136
    with the simulator's next change), before a player round is asked for (O84). TLS-263 and TLS-264 come before
    the first play test (O94); TLS-269 goes with them, which is the orchestrator's addition.
  - A long run (a check, a simulator job, a player round) is split across cloud machines without asking again
    (O82, O83, O85). That starts nothing: what needs a yes still needs it.
  - GitHub's checks stay off (O70). A release needs all 19 checks passed (O68). `master` takes `dev` when a
    batch is ready, and only what the remote's `dev` already holds.
  - The owner is reached by a phone notification only when a step cannot go on without them, and once when a
    final report is ready (O59, said for the audit: keep to it until the owner says otherwise).
  - The session's link stays in a commit's message (O37); no model's name goes into any file or message.
- **What the audit did not do.** No player ran and no round of a team was started. Of the paid validation
  (phase 7 of the owner's brief) only what the owner approved step by step ran: the seat probe, the check
  machines, and ONE simulator job, once on this machine and once on one cloud machine, with the same 60 fights
  (`agents/results/audit-dec30/phase7.md`; the ledger, section 9a). GitHub's checks were not turned on. The
  game, the ROM, the simulator's hashed files, saved games and stored results were not changed; one sentence of
  one calibration file was corrected on the owner's yes (O65; `agents/sim/calibration/MACHINE.md`), and the
  evidence check knows it.
- **Cost.** By the session's own count (`agents/orchestrator/agent_cost.py` over the session's files; not the
  account's reading): 574.4 million weighted tokens at 09:17 UTC on Dec 31, each message once (593.2 million with
  the one-hour cache counted at 2): the orchestrator's own turns 201.0 million, 834 agents 373.5 million (QA
  113.5, coders 81.1, reviewers 87.0, writers of documents 77.7). The seat probe and the cloud machines add about
  3.9 million by their own figures [estimate]. The owner's fifth `/usage` reading, on Dec 31 at 06:51 UTC, was
  67% of the week (and 97% of the allowance of the model family the orchestrator then ran on) at 556.7 million of
  this count with the cache at 2. That family's own allowance ended at 08:21 UTC, at 198.9 million of its count,
  99 percent of it the orchestrator's own turns, while the whole week stood at about 70 percent [estimate]; the
  owner set the session to the opus family and it went on. So a session whose orchestrator runs on the fable
  family ends that family's allowance first: keep the orchestrator's turns few and give the reading and building
  to the seats. Between the readings one percent of the week was 7.3 to 11.3 million of this count, so the
  session stood at about 70 to 72 percent of the week at this count; by model family, each message once: sonnet
  352.64M, fable 198.89M, opus 11.49M, haiku 11.43M, other 0.00M [estimate: the owner's `/usage` is the real
  figure]. No bill was read; no allowance or balance is known to a session. The ledger's section 8 holds every
  count.
- **Machines.** No cloud session of the audit is alive: the ten check machines, the probe's session and the
  simulator's pool machine are archived. The five branches `claude/check-slot-1` to `claude/check-slot-5` stay on
  GitHub for the next landing's fresh machines (O62). The branches `claude/seat-probe-dec30` and
  `claude/pool-slot-3` are no longer needed: each of their seven files is on `dev`, byte for byte (read on Dec 31
  at 11:25 UTC). The owner decided to have them deleted (O62), but GitHub refused that to the audit's session
  (HTTP 403) and it was not tried another way: the owner can delete them on GitHub's page of branches. A new
  cloud machine comes up with the push hook installed (the environment's setup script, which the owner approved
  on Dec 30). A fresh checkout holds no built game: build once before anything that plays it.
- **Working rules the audit taught the orchestrator** (the lasting ones are in `CLAUDE.md` and
  `agents/teams/README.md`; these are habits).
  - A time in a record comes from a clock or a file read just before (`date -u`, a commit, a log), never from
    memory. A state or a verdict is read from the ticket or from the agent's own report, never from a list of
    running steps. A count is stated only after a script counted it.
  - An agent's commit in its worktree is never pushed as it is: its diff is applied and committed by the
    orchestrator (`agents/results/audit-dec30/tools/merge_ticket.py`). A Log line by `code-reviewer` or
    `qa-release` holds that agent's own words; the orchestrator's words go in a line of its own.
  - When a later merge changes a file under an earlier ticket's paths, the earlier verdict no longer counts for
    that file: a reviewer looks at the commit QA ran at before the ticket closes.
  - Reviewers found the documents saying more than the scripts do, again and again. Have every sentence that
    states a rule compared with the script that is said to hold it.
  - A chain of shell commands after a script begins with `set -e`. A builder or reviewer that works through a
    folder uses absolute paths inside its own scratch folder and tests that a folder exists before removing
    it (the rule is in every role file since TLS-212; one recursive command from the machine's root changed the
    modes of 6,330 object files on Dec 30).
  - On a cloud machine the first `tests/play/check_play.py` or `tests/play/check_server.py` in a new worktree fails
    before it tests anything, because the tool server cannot fetch its one package: run
    `uv sync --script agents/mcp/mcp_server.py` there first (TLS-278, point 74 of `report.md`).
  - A worktree with a build takes about 0.9 GB. The disk filled once, with 28 built ones among about 70 GB of
    worktrees: remove a worktree when its ticket closes.
  - An emulator that runs outside the locks makes the machine-dependent tests fail: run those while the machine
    is quiet, and never rebuild beside one.
  - When a check fails, copy its run's folder before anything is started again: the cause of the fault that stopped
    the last landing (TLS-246) was found by playing on from the failed run's own saved game.
  - A stop signal ends only the check that a run of the push gate is on, not the run (TLS-277, proposed): end the
    main process too, and start nothing before `python3 agents/orchestrator/locks.py status` shows no job.
  - Never import `agents/sim/sim.py`. Never run `agents/orchestrator/aggregate.py` on a stored round without
    `--check`. `agents/results/rounds.md` only grows.
  - In the first play test with the new interviewer, read its `skipped` lines: they show which topics found
    nothing to ask about.
  - A brief for QA is checked like any other document before it is sent: QA found claims of the orchestrator's
    own briefs untrue more than once.
  - pokecommunity.com and reddit.com refuse an automated reader (HTTP 403, Dec 31); web search and smogon.com
    work. A password never goes into the repository, the conversation or notes.
- **Open with the owner.** `agents/results/audit-dec30/owner-questions-4.md`, sections 2 to 4: each point with
  three options. Its points 69 to 71 are follow-up tickets that the audit's orchestrator approved, or left open
  as needing no yes, against the owner's rule of O29: nothing of points 69 and 70 is approved or built before the
  owner's answer. Points 74 to 77, found after that page was stored, are in section 10 of `report.md` beside it.
  The prompt's ten opening questions are asked first; the points of that page can wait for the moment their work
  comes up.

**Carried over from before the audit.** The blocks of Dec 27 to 30 that stood here are a record now, word for word:
`agents/results/handoff-dec27-30.md`. Nothing is to be done because it stands there. What of them was still open or
still holds on Dec 31:
- **Balance, the owner's to decide, none of it built.** What the boss changes of Dec 29 (BAL-034) are stands in
  `docs/DESIGN.md`, "Bosses and balance"; the measured fights are in `agents/results/calibration_bal034/`, and the
  win rates before and after in the record's block of Dec 29. The figures below are win rates in percent in that
  folder's `report.csv`, pooled over the types of a class and over the mentor's advice.
  - Phoebe: for neutral types her levels hardly count. They win 90 at her ace's level, 89 one or two under it and
    84 three or four under it, where the band asks for 50 to 65; weak types win 50, 37 and 27. She needs another
    team: a proposal with a measurement.
  - The mentor's advice table (`app/src/monotype/data/gym_advice.h`) was not made again for the boss teams of Dec
    29. A rerun of its script changes 35 of the 144 rows, which is a balance change: the owner's yes and a new
    measurement.
  - Furthest from their bands after the change, besides her: Tate and Liza, Winona and Glacia (above); Wally in
    Mauville (neutral types 92 at his level, above, and 46 three or four under it, below); the rival at Ever Grande
    and Drake (neutral types 76 at their level, 2 under the floor; against Drake strong types are above at every
    level step).
  - The classes strong, neutral and weak stand as saved in `agents/sim/calibration/matchups_measured.csv`: they are
    not saved again from later fights, or the cells regroup with every run.
- **Rules of those days that no other page holds.** A hold mark of the players' launcher is never moved above the
  one the owner knows without their word (learnt on Dec 28, when the orchestrator tried it). The weekly mark was
  taken off that day, on the owner's word, for the week that ends on Dec 31, and the launcher still has none unless
  its start names `HOLD_WEEK`; whether the new week has one is the owner's to say. The owner makes the next release
  when they are ready: do not ask about 1.0.1. (Their word of Dec 28 that a tool's fault is put right while a play
  round runs no longer holds: since Dec 31 nothing is built beside one, O92. Such a fault is noted, and put right
  after the round, without asking.)
- **Never checked by anyone**, as far as the records say. How the tracks of ANI-030 and the revenge fanfare sound;
  a link battle with the aura; Maxie, Archie and the League in a real fight for the lines of TXT-026 (unit tests
  only); the mentor's answers about TMs, aide and PC after a lost fight against the rival, on screen (unit tests
  only); a player under Lv60 against the Leaders' rematches of BAL-019.
- **Small things.** The mentor's advice table with the TMs' prices was promised to the owner on Dec 28, and no
  record says that they got it. `python3 app/dev_scripts/monotype_gym_advice.py --markdown` prints such a table,
  but it first writes the game's own table anew (the 35 rows above): run it only in a worktree of its own, and what
  it prints is the new table, not the one the game has. `showcase/look.png` shows the look before the auras
  changed: it is taken again when the owner says the showcase is updated. Round 5's players' notes on screens were
  never read by a team, and that round's games are not in the repository (whether the owner has a copy was asked on
  Dec 29 and not answered). Where a fixed copy of the emulator may be kept was asked the same day and not answered.
  `BtlController_HandleFaintAnimation` starts each knock-out animation twice (the base's code, seen on Dec 28 and
  left).

## A round of play testers

Since the audit of Dec 30 and 31 a play round is step 5 of the cycle (`agents/teams/README.md`, "The cycle"; the
picture is `docs/team-setup.png`). It starts as an authorized job: the owner's yes for the round is written with
`python3 agents/orchestrator/scheduler.py authorize`, and each machine starts its games with
`agents/players/fleet.sh play JOB=ID` (`docs/WORKFLOWS.md`, "Players"). A job names its model, its effort, where
its games end and a token bound for one game. The request for the first small play test is
`agents/results/audit-dec30/player-round-request.md`. What follows is how round 4 ran, before those tools; the
lines of that day start nothing now.

Only on the owner's word. **The fourth round (Dec 27) is done:** 126 games on the build of `master` as it was,
all with 8 Badges. Only about 19 cloud sessions run at one time (the 20th start was refused), so each of 18 machines
played its type's seven games: each starter by Haiku at high effort as an explorer (tag `r4e`) and as a flyer (tag
`r4f`), and one game by Sonnet at low effort (tag `r4s`; starter = the type's place in the menu modulo 3, explorer
on even places, flyer on odd). Branches `claude/r4e-TYPE-0`, games `TYPE-average-N-TAG`. A machine's three lines
(`fleet_machine.md`, "A machine with several start lines"; these are the lines of that day, and they start nothing
any more: since Dec 29 the play line is `fleet.sh play JOB=ID`, `docs/WORKFLOWS.md`, "Players"):
`TYPES="TYPE" MODEL=haiku EFFORT=high TAG=r4e LEVELS=average STARTERS="0 1 2" J=3 TRAVEL=explorer HOLD_FIVE=0.85 HOLD_WEEK=0.80 sh agents/players/fleet.sh play`,
the same with `TAG=r4f TRAVEL=flyer`, and
`TYPES="TYPE" MODEL=sonnet EFFORT=low TAG=r4s LEVELS=average STARTERS="N" J=1 TRAVEL=explorer` (or `flyer`) with the same holds.
The machines send no message at the end (only when something is broken): the round is collected from the branches.
From about an hour in, one Sonnet interviewer a machine (`agents/players/interview.py`, TLS-074, the owner's wish)
asked each player a question every 20 minutes or so; the answers are in each game's `interview.md`, the cost in
`interview_cost.csv` among each machine's results. What it taught: players who read the game as text cannot answer
questions about looks, and a question about a fight the session did not see gets a made-up answer (TLS-078). The
rounds before it (`all54`, `r2x54`, `r3x54`) were every type with each of its three starters by Haiku at high
effort; their rows are in `agents/results/rounds.md`.

- One cloud session a type, titled `TAG TYPE: three starters`, on its own branch `claude/TAG-TYPE` (type in lower
  case). Each follows `agents/players/fleet_machine.md` with this line (`TRAVEL=mixed` gives explorers and flyers; the
  difficulty figure is the mean of the two; the line of that day, which starts nothing since Dec 29: a play line is
  now `fleet.sh play JOB=ID`):
  `TYPES="TYPE" MODEL=haiku EFFORT=high TAG=TAG LEVELS=average STARTERS="0 1 2" J=3 HOLD_FIVE=0.85 HOLD_WEEK=0.80 TRAVEL=mixed sh agents/players/fleet.sh play`
- Its keeper pushes saved games and report files every 15 minutes, and it sends one message when its three games have
  ended (about three hours). Games wait by themselves when the plan's five-hour window is 85% used or the week 80%. A
  machine may wait for the owner to approve its start line.
- Do not rebuild the ROM on a machine whose games run. Tool fixes reach running games without a restart:
  `git checkout origin/master -- agents/mcp/play agents/mcp/play_tools.py agents/players/playthrough.py`, no rebuild
  (a game gets them at its next session).
- Collect into a working branch, one machine at a time: `git fetch origin claude/TAG-TYPE`; copy its
  `agents/saved_runs/TYPE-average-N-TAG` without `sessions/` into `agents/saved_runs`, the `sessions/` into
  `agents/runs/NAME.sessions` (remove `agents/runs/NAME` first if it was restored before) and its album into an
  untracked folder for inspectors. Then `uv run agents/players/backup.py restore`,
  `python3 agents/players/bosses.py TAG --no-fetch` (commit its two files),
  `uv run agents/players/playthrough.py --report` and `python3 agents/players/moves.py TAG`.
- Then one `team-lead` per team, reading digests only, album sheets and screen sheets to inspectors, tickets through
  `ticket.py` (check `agents/teams/known_not_faults.md` first), the round's row in `agents/results/rounds.md`, the
  owner's list of tickets marked **Owner**, and the machines' sessions archived (the owner deletes the branches).

## A lost machine

Set it up as `docs/WORKFLOWS.md`, "Set up a machine", says. A fleet machine that is lost: start a new session on the
same branch with the same line, `uv run agents/players/backup.py restore` first; the launcher takes up the saved games.

## Release

`docs/WORKFLOWS.md`, "Release", and `agents/teams/release.md` (ticket REL-001). Only on the owner's word.

**Version 1.0 is out (Dec 27, on the owner's word):** the release `monotype/1.0.0` on GitHub, made by the owner (a
cloud session may not: 403), with `Pokemon-Emerald-Monotype-v1.0.bps` (21 MB). The release ROM was built from clean
at `0c49bec5f0` (SHA-1 `07cba2f0cf642ec824863182f5291b6e7d0490e2`; the commits after it change no source of the
game). Checked: the whole check set on the same sources (the handoff of that day says so; no page here holds its
counts), the smoke test on the release ROM (54 of 54, the Pokédex step skipped as it must be), the patch rebuilt
the ROM in the script's own check and in Flips, and the file downloaded from the release is the checked one, byte
for byte. The base was built from `pret/pokeemerald` (`make compare`: OK). `README.md`'s "Play it" and the showcase
say so. The release's notes lost their headings and links when pasted (plain text); the owner may paste them again
from the ticket's draft.

## Where things are

- `dev` and `master` are the lasting branches; every commit has the owner as author. No pull request unless the owner
  asks. Other branches on GitHub are the owner's to delete (a session may not: 403).
- `agents/saved_runs` holds round 4's games (`r4e`, `r4f`, `r4s`: 126 games, with the pictures of their reports,
  without the talk). Round 5's games (`r5b`) are not in it, only the tables made from them. Earlier rounds' games and
  old diaries are in git history (`ebd52c087e`, `79a0751049`).
- The cloud environment's setup script must name the paths as they are (`agents/mcp/cloud_setup.sh` is the copy to
  compare).
- How a fleet of machines is run: `agents/players/fleet.sh`, `batch.sh`, one branch a machine. Keep a machine awake by
  waiting on the process id.
- After any move of files: `python3 tests/docs_check.py`.
- The audit's records are in `agents/results/audit-dec30/` (start with `report.md`); its helper scripts are in
  `agents/results/audit-dec30/tools/` (TLS-256 proposes them as tools of the repository). A proposal round's
  working files go to `agents/work/ROUND/` (`agents/work/README.md`).

## The owner's standing words

- Since the audit: all 96 answers the owner gave on Dec 30 and 31 are in `agents/results/audit-dec30/ledger.md`,
  section 4, word for word; the ones that bind the next session are in the first block of this page. A question
  or a finding goes to the owner with three options (`CLAUDE.md`, "Talking to the owner").
- The goal of a round: every type with every starter through the whole game; every bug, visual ones too, and
  suggestions; agents as close to a human player as possible for the fewest tokens.
- Bugs and tool faults are fixed without asking. Screens, sprites and animations: alternatives as pictures for the
  owner to pick, and none is on `dev` before the yes. Sprite alternatives are drawn for any Pokémon a player calls
  dull. Balance: the owner decides, from the tracker's numbers.

## Traps

- `tests/evidence_check.py` holds a stored file still once `dev` has it: what is new about a stored round or a
  stored page goes into a new file. `agents/results/rounds.md` only grows.
- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`) and, where it sets
  `CLAUDE_AUTO_BACKGROUND_TASKS`, moves one that takes 2 minutes to the background, with the next calls stuck behind
  it. `playthrough.py` changes both for its players (`CLIENT_ENV`); other clients of the tools need the same.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 8 minutes, `check_server.py` 1.
- To try a tool: `agents/players/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.

## Open with the owner

- From the audit: `agents/results/audit-dec30/owner-questions-4.md` (sections 2 to 4, each point with three
  options), and the ten opening questions of `docs/NEXT_SESSION.md`.
- Theirs if they wish: the wording of the bosses', practice-fight and revenge lines; the showcase's data after the
  level changes (`showcase/data.js` is regenerated, the page itself is updated only on their word).
- Named before and never made a ticket: Winona as the late wall, two guardians that resist the player's own type; from
  round 4: more wild Pokémon for the thin types, a heal before Maxie and Archie (Archie is won 86% at the first try).
- Known gap: battle animations are off in agent runs, so nobody sees those.
