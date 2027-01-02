# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.

## Start here (Dec 31, 2026, 18:08 UTC)

**The session of Dec 31, 19:10 UTC onward (the new week) is at work on the prompt below.** Where it stands, newest first; the block under it is
the state it started from.

- Jan 2, 2027, 15:36 UTC. **The play test is over (twenty games, all at five Badges); its evidence waits at the
  push gate; the simulations are prepared.** What a new session needs:
  - *The play test.* The three caretakers are archived (usage in the round's caretakers file). The evidence is on
    the branch `evidence-play20` in `/home/user/wt/dev` (9988cb4b the evidence, 1003c645 the first gate's records,
    then TLS-347's repair picked onto it): the games' folders, the two tables' rows, the machines' digests and
    albums as new files of the round's folder, the bosses and levels tables, the round's record, manifest
    ("complete: yes; comparable: yes") and digests, and the row in `agents/results/rounds.md`. The first gate
    failed on one test (`test_aggregate.RoundFour` took every stored game for one of round four): TLS-347 repairs
    it (built, with its reviewer); the gate is running again. When it passes: commit its records, a qa-release
    agent gives the approvals word, `--gate`, push `HEAD:dev`, merge `dev` into the session branch. TLS-332 (the
    play test's spending entry and pins) is still to be built.
  - *What the players showed.* In the owner's paper (`agents/work/ideas-1/for-the-owner-after-the-12-hours.md`,
    "From the players": points 6 to 14, each with options). The three analysts' reports are in the session's
    scratch folder and are summed up there. No bug of the game; two tool tickets (TLS-345 being built, TLS-346
    after it: they share `tests/play/check_play.py`).
  - *The simulations* (`play20-sim`, 18 jobs, one a type, eleven bosses, at the players' levels, on this machine
    under the standing yes; the cloud pool is closed for simulator jobs without a new dated yes and a
    `spending.rounds` entry). A checkout of their own, `/home/user/wt/sim` on branch `play20-sim` at 9988cb4b, is
    being built (its ROM must be db867522...). The plan, the round's record and the run script are in the session's
    scratch folder `simplan/` (made by `make_plan.py` there; to make them again, read the analyst's steps below).
    Steps once the evidence is on `dev`: put the commit into the plan and `round.json` (`sed s/__COMMIT__/...`),
    in `/home/user/wt/sim`: `scheduler.py add PLAN`, `scheduler.py plan --dry-run`, then the run script detached
    (`setsid nohup`), which runs `run_job.py ID --here` for each job and waits for free emulators before each; a
    job holds all four emulators, so other emulator checks on this machine wait (a file `PAUSE` beside the script
    holds the next job back). Never build or merge in that checkout once a job has run. Afterwards
    `aggregate.py play20-sim`, commit the round's folder and the queue on that branch, merge into `dev`.
    A failed job gets no second try.
  - *The owner's answer of 15:14 UTC* ("I already said all needed tools are auto approved for your autonomy with
    in the next 12 hours"; the ledger): TLS-341 is approved. It is built after BUG-031 (they share
    `tests/evidence_check.py`), on a branch that holds BAL-055 (56d9d6cc), TLS-340 (7d6e8210) and BUG-031; QA
    then checks the three together. No more questions to the owner about tool tickets in this window.
  - *Reviewed and waiting for QA or a landing:* TLS-337 (on the session branch), TLS-340 (7d6e8210, branch
    `tls-340-build`), BAL-053 (18e89d92, `bal-053-build`), BAL-055 (56d9d6cc, `bal-055-build`); TLS-344 (058f8301,
    `tls-344-build`, on BAL-053) is with its reviewer. QA's second batch (BAL-052, TLS-336, BUG-034 at b07f3fd7,
    checkout `/home/user/wt/qa20`) is still running; landing 19 follows it (wave 2 and that batch).
  - *Being built:* BUG-031 (senior-coder-11), TLS-345 (coder-80), TLS-347 (coder-82, its whole-suite run).
- Jan 2, 2027, 13:46 UTC. **The eighteenth landing is on `dev` (d4058e67 at 13:21 UTC, then its round records
  29c8c990), and the play test is running.** TLS-335 (the emulator's pinned release) is closed. Each caretaker
  took the reviewed script from `dev` as described below and started its two play lines at about 13:22 UTC; the
  first backups are on `claude/p20-m1`, `m2` and `m3` (13:38 UTC: games of Fighting, Poison and the others under
  `agents/saved_runs/*-average-0-p20` and `-p20b`). About 1 h 40 min of the window was lost; STOP_AT is unchanged
  (Jan 3, 09:49 UTC). Look at the machines through their branches
  (`git fetch origin "+refs/heads/claude/p20-*:refs/remotes/origin/claude/p20-*"`), not through their events.
  **When the games end (corrected at 14:55 UTC by an analyst's reading of the scripts):** NOT `backup.py restore`
  and `playthrough.py --report`: the report writes both digests and `gym_attempts.csv` again from the local games
  alone. Never merge a machine's branch or check out its `agents/results` (about 38,000 older lines are gone on
  those branches). In `/home/user/wt/dev`, on a branch from `origin/dev`: take the twenty folders
  `agents/saved_runs/*-p20` and `*-p20b` from the three branches with `git checkout BRANCH -- FOLDERS`; add the
  branches' rows for those games to `playthrough_runs.csv` (kept sorted by its first field) and
  `gym_attempts.csv` (appended), the older rows untouched; the machines' two digests and album go as NEW files
  in a folder for each machine under the round's folder in `agents/results/rounds/` (the stored digests do not change, so the evidence check needs no new
  line); `agents/players/bosses.py p20,p20b --no-fetch`; `agents/sim/levels_from_games.py p20`; `round.json`
  shaped like `league-above`'s (games by tag, `jobs` empty, the three machines, the commit the games record:
  2ed8622f, the ROM db867522); the caretakers archived and their usage in `caretakers.json`;
  `aggregate.py play20 --from-branch` with the three branches, then `--check`; `digest.py play20`; the row in
  `agents/results/rounds.md`; the checks; the push gate. Everything under `agents/results` is held to its bytes
  once on `dev`, so the manifest, the caretakers' rows and the levels are finished first. Then TLS-332 (the jobs,
  the round's entry and the pins removed), the bugs the players hit fixed, ONE paper for the owner, and the League
  and Gym simulations of all 18 types through the queue with `--levels` and the levels file that `levels_from_games.py` wrote (the
  players stopped at the 5th Badge, so Gyms 6 to 8 and the League are read at the built-in levels).
  **Campaign piece 1:** wave 2 (BUG-026, UI-034, TLS-313) is accepted by its reviewers and with QA in
  `/home/user/wt/qa19`; wave 3 is BAL-052 (built, d0fe4339 on `bal-052-build`, with its reviewer; its Bag-full
  picture shows the wrong moment and must be taken again) and BAL-055 (being built; the board still says
  `approved` because the ticket tool waits for TLS-313 to be complete: the note is in its Log). All of it gathers
  on the session branch and lands as the nineteenth landing; TLS-313 asks for the story check of all 18 types.
  **Tool tickets being built beside them:** TLS-337 (a look at the disk's room and the worktrees that can go) and
  TLS-336 (the setup installs the pinned emulator whole). BUG-031 and BUG-033 are with an analyst who brings them
  up to date before a builder is briefed (BUG-026 already fixed part of BUG-031).
  **Lessons of this stretch:** `gate_parts.py collect` takes ONE `--from` followed by all five branches (a
  repeated `--from` keeps only the last); the ticket tool refuses a new path on a ticket that holds the owner's
  yes, refuses `implementing` while a path is shared with a ticket being built, and refuses it while a dependency
  is not complete; finished worktrees fill the disk (at 11:55 UTC a build failed on it: remove a landing's and
  QA's checkout when they are closed); a check machine's cost is read from `archive_session`'s answer (its
  `usage` block), not from its list of events.
- Jan 2, 2027, 12:25 UTC. **The seventeenth landing is on `dev` (2ed8622f, then its round records); the play
  test has NOT started a game yet.** The three caretaker sessions were started at 11:40 UTC (`claude/p20-m1` to
  `m3`), and all three stopped before any game: a fresh machine had no emulator, because the download link in
  `agents/mcp/setup.sh` is dead (the mGBA project moved its builds). The caretakers rightly refused a one-off
  download line and asked for a reviewed change of the tracked script. That is TLS-335 (the pinned release 0.11.0
  from the project's GitHub, with its checksum; built, accepted by its reviewer, with QA): the eighteenth landing
  carries it and is under way (candidate e85c07a5, the ROM unchanged, checkout `/home/user/wt/land18`). **When it
  is on `dev`:** tell each caretaker by message to fetch `dev` and install the emulator with that reviewed script
  WITHOUT changing its checkout (`git show origin/dev:agents/mcp/setup.sh | (cd agents/mcp && bash -s)`: the six
  jobs are tied to the sources of their commit, so the machine's files under `app/`, `agents/mcp`, `agents/players`
  and `agents/sim` stay those of 2ed8622f), to make its branch `claude/p20-mN` at 2ed8622f where it is still on
  `dev`, then the smoke test and the two start lines. STOP_AT stays Jan 3, 09:49 UTC: the lost hours are not given
  back, and a replacement machine needs the owner's new yes. **The owner's words of 10:16 and 10:17 UTC (ledger):**
  twelve hours without them; bugs and tool faults are fixed without asking (builder, reviewer, QA as always);
  story changes they already decided are built; what the players show goes into ONE paper with bugs fixed and
  suggestions with options; every team hears the goal, "make the best ROM hack ever made" (now in
  `agents/teams/README.md`, "The goal, and what each part does for it", and in every brief). **Being built, each in
  a worktree (wave 2 of campaign piece 1):** BUG-026, UI-034, TLS-313. They and the next waves
  (`agents/work/ideas-1/campaign-piece-1-final.md`, "4. Waves") gather on the session branch and land after the
  play test: while play jobs are authorized nothing under `app/`, `agents/players` or `agents/sim` reaches `dev`.
  **Closed since 08:30:** BAL-047, TXT-055, TLS-322, TLS-325, TLS-328, TLS-331. **Filed:** TLS-332 (take `play20`'s
  entry, jobs and pins out afterwards), TLS-333, TLS-334, TLS-336 (a half-unpacked emulator passes for ready),
  TLS-337 (the disk filled with finished worktrees at 11:55 UTC: a build and a builder stopped; six worktrees and
  seven scratch folders were removed, nothing of the repository was lost). **Lessons:** after `scheduler.py add`
  always `scheduler.py plan` (leaving it out cost landing 17 its first five check machines); remove a landing's
  and QA's worktrees when the landing is closed.
- Jan 2, 2027, 08:30 UTC. **The seventeenth landing is being put together; the play test starts on its build.**
  The sixteenth landing's sixteen tickets are closed, its queue records and round are on `dev`, and the showcase's
  data is updated. The owner decided the play test (ledger, Jan 2, 07:15 to 07:40; TLS-331): twenty games of the
  cheap player model at high effort, two of each of Fighting, Poison, Bug, Steel, Fire, Electric, Ice, Dragon, Dark
  and Fairy, first starter, to the 5th Badge, 3.5M tokens a game at most, three cloud machines with a caretaker
  each, over within 24 hours of the start, no replacement and no second try without a new yes. Players come before
  the simulations, which are then read at the levels the players reached; the late game gets a second play test
  after part 1 is built, on its own yes. In the landing (all on the session branch, reviewed unless said): BAL-047
  (the Strawberry Sweet at the TM clerk), TXT-055 (its text says how Milcery evolves: the owner kept the spin),
  TLS-322 (the smoke test passes a first battle the wild Pokémon flees at 20% HP or less), TLS-325 (a yes only on a
  proposed ticket), TLS-326 (closed), TLS-331 (the round `play20` under `spending.rounds` with its pins; with its
  reviewer), TLS-328 (two emulator starts never take one port; being built). Then one QA, the landing, and on its
  candidate, after the build and before the gate, the six authorize lines of TLS-331's Log (`tests/tools_check.py`
  fails in one test until they are there; STOP_AT at most 24 hours after the start and before the entry's
  `until`). Then three caretaker sessions from `dev` on `claude/p20-m1` to `m3` (first message in TLS-331's Log).
  While players play nothing is built and no simulation runs. Afterwards: `backup.py restore`, `bosses.py
  p20,p20b`, `levels_from_games.py`, and the jobs, the entry and the pins come out again. TLS-329 waits for
  TLS-325 to close (after QA).
- Jan 2, 2027, 07:22 UTC. **The sixteenth landing is on `dev`** (second candidate, merge commit b805498b: 13 of 13
  checks here, five story parts on check machines, three guards' words from a second party). On `dev` now: BUG-027,
  BUG-028, TXT-048, BAL-051, BUG-030, MAP-001, TXT-049, TXT-051 to TXT-054, BUG-025, BUG-032, TLS-316, TLS-324,
  TLS-327, TLS-317's paper. **Not yet done after it:** the queue's events for its five story jobs are committed on
  the session branch and still need their gate, the second party's word for `approvals` and the push; closing the
  landed tickets (each has QA's ready; where files changed since, a merge reviewer's accept at the landed commit);
  the showcase's data. **Next, on the owner's word of today (ledger): the play test first** (ten Haiku players, one
  per changed type, as approved for after this landing; `docs/WORKFLOWS.md`, "Players"), **then** the League and
  Gym simulations of all 18 types through the queue (standing yes until Jan 7), read at the levels the players
  reached. **Tool tickets approved and unbuilt:** TLS-322 (the owner's yes: a fled first battle at 20% HP or less
  passes and is counted), TLS-325, TLS-326, TLS-328 (side by side: their paths do not overlap), then TLS-329, then
  TLS-330. **Lesson:** a kept check machine may refuse a job that comes by message (two of five did): every
  candidate gets fresh check sessions.
- Jan 2, 2027, 05:47 UTC. **The sixteenth landing's first candidate was given up: the gate's check `evidence`
  failed** (BUG-025 had changed two lines of `app/src/monotype/sim.c`, a file that check watches). Its five story
  parts passed on the check machines and are recorded (the round `landing-16-first` under the rounds folder of the results, in the `dev`
  checkout; that queue commit was in its gate at this time and still needs the second party's word and the push).
  **Put right:** BUG-032 (the file as `dev` holds it; accepted) is merged. **Before the second candidate:** TLS-327
  (the style page's repair; a coder in a worktree) is merged and reviewed; one short QA of BUG-032, TLS-327 and
  TLS-324 at one commit; then the order of `docs/WORKFLOWS.md` again from step 1 with `dev`'s new commit as BASE
  (the five check sessions of slots 6 to 10 are kept and take the new jobs by a message with the new words; their
  ids are in the scratch file of the landing, which a new session does not have: then start five new ones).
  **QA's third look** found the batch ready at 71477640; an inspector read all eight Badge scenes: no fault.
  **The owner, Jan 2 (ledger):** the style rules follow the base game (TLS-324, built; QA: not ready, repaired by
  TLS-327); a new screen follows the base's look and an addition to a redrawn screen matches that screen
  (`docs/DESIGN.md`, "Look"); the Porytiles result stays with its note (TLS-317, closed); BUG-031 may touch the
  evidence check's table ("Give that ticket my approval to touch the evidence tables check"): it moves the
  simulator to the Badge list and closes the last places that hold one entry a Gym, is hard, and comes before
  BUG-029, which now waits for it. **Tool tickets filed today, all the orchestrator's to approve unless marked:**
  TLS-322 (needs the owner: the smoke test counts a fled first battle as a fault), TLS-325 (the ticket tool's dead
  end after an early yes), TLS-326 (the builder's brief on refusals), TLS-328 (two play runs can take one port),
  TLS-329 (flag a ticket whose paths name a watched file; the builder runs the evidence check), TLS-330 (a
  builder cannot hand in a fix round after publishing). **Lessons:** run `python3 tests/evidence_check.py` before
  a candidate is built, and read a ticket's paths against the check's FILES; a builder machine publishes once, so
  a fix round is a new job, never a message; nothing is committed in the `dev` checkout while its gate runs.
- Jan 2, 2027, 04:05 UTC. **The sixteenth batch is whole on the session branch (head 71477640) and with QA for
  its third look; the landing follows on its word.** `dev` is at 5f99ad66 (queue records only since the fifteenth
  landing); `/home/user/wt/dev` holds five unpushed queue commits, which go with the landing's queue commit (run
  the gate on a tree nobody edits: a record made while queue.json changed was refused). **In the batch, merged and
  not on `dev`:** BUG-027, BUG-028, TXT-048, BAL-051 with BUG-030 (the first battle stays Lv. 2; QA's first look
  found it at Lv. 3 and the smoke test losing), MAP-001 (the tower always stands), TXT-049 and TXT-051 to TXT-054
  (no Leader's Badge line promises a stat or speaks of obedience: the owner's "Option 3, do the same for all gyms
  as well"; Winona says "This BADGE is proof that you soared / higher than my bird POKéMON."), BUG-025 (every
  count of Badges reads one list, but for the simulator's start: BUG-032). QA's words: second look ready at 2d27e97b for BAL-051, BUG-030, MAP-001,
  TXT-049, TXT-051; the third look (BUG-025, TXT-052 to TXT-054; pictures of all eight Badge scenes into
  `/home/user/wt/qa16/agents/runs/qa16c-boxes/` for an inspector) is running. **After QA:** log its lines; close
  what the tool lets close; candidate build; plan with `gate_parts.py plan story 5 --first-slot 6`; five check
  machines; guards' words with `--base origin/dev`; push; then the showcase's data, the simulations, the ten Haiku
  players, and part 1's second wave on builder machines: BUG-026 (hard) and TLS-313, both waiting for BUG-025 to
  be complete, then BAL-055, BAL-052, BAL-053 (`campaign-piece-1-final.md`, "Waves"). **Every ticket of part 1 has
  the owner's yes** (ledger, Jan 2): also UI-034 (Trainer Card drawing B3 with SEALS over the marks,
  `trainer-card/b3a-*`, nine places in part 1), BAL-055 (all twenty teams of `part-1-balance-tables.md`), BAL-056
  (Stone Edge in the Seafloor Cavern). **Waiting for the owner:** TLS-322 (the smoke test counts a first battle
  the wild Pokémon flees as a fault; accepting it would let something pass that fails today). **A merge reviewer
  is reading** nine tool tickets of the fifteenth landing (TLS-315, TLS-161, TLS-231, TLS-238, TLS-253, TLS-254,
  TLS-306, TLS-311, TLS-314): the tool closes them only with an accept at QA's commit f8ba2de1, because other
  merged work touched their files; TLS-316 waits for TLS-315. **Follow-ups not yet filed:** Misty's box in Oldale
  (Lileep); `CAPS` in `monotype_exchange.py`; mGBA in a worktree under the system's temporary folder; May's and
  Brendan's phone lines about the tower (noted on BUG-029); a person in Rustboro City who speaks of obedience;
  `monotype_gym_advice.py` rewrites 21 lines of `gym_advice.h` (the drifted rows, BAL-048). **Lessons:** grep for
  every form of a word before writing a ticket's "Expected outcome" (Juan's "obedience" was missed by a search
  for "obey"); a builder's branch is merged before its slot is given out again; `depends_on` asks for the
  dependency to be complete, so order two text tickets by hand.
- Jan 2, 2027, 02:21 UTC. **Part 1 of the story is decided and approved as tickets; its first three are on
  builder machines; the sixteenth batch is with QA.** `dev` is still at 0ad2c06d; `/home/user/wt/dev` holds
  unpushed queue commits (wave 17 done, waves 18 and 19 started, TXT-049 done) whose `pre_push` run and
  `approvals` word are still owed. **Merged on the session branch, not on `dev`:** BUG-027, BUG-028, TXT-048 (it
  changed 12 advice rows before Gyms 2 to 8 beyond the two boxes; the owner: "keep the advice rows"), BAL-051 (the
  wild rule, 2 levels a Badge). A QA agent checks the four in `/home/user/wt/qa16` at f83aa6be (build, all tests,
  smoke, story check of Fire, Electric, Ground, Fairy, pictures of Clay's and Valerie's boxes for an inspector).
  On its word: the sixteenth landing with check machines, as the entry below says. **Built, reviewed on its
  machine, not merged:** TXT-049 (four Leaders promised a stat their Badge does not give; `claude/build-slot-3`,
  6d17777c; merge it after the landing, with the reviewer's wording for Roxanne: "With the STONE BADGE, POKéMON
  obey / you up to LV 20, even traded ones."). **On builder machines:** BUG-025 (every count of Badges reads one
  list; slot 1, a senior coder, from dbb1d40e) and MAP-001 (the tower always stands; slot 2, from 102687ff). Part
  1's other tickets all wait for BUG-025: the order is in `agents/work/ideas-1/campaign-piece-1-final.md`, "Waves"
  (next BUG-026 and TLS-313, then BAL-055). **The owner's picks of Jan 2** (ledger, word for word): late power-ups
  are more Mega Stones and battle items now, a fourth stage later with room kept for it (BAL-052, BAL-053,
  TLS-320; calendar in `late-game-gifts-table.md`); Brandon's words version B and the MIRAGE BADGE
  (`brandon-words.md`); the Ember Dig as plan B with grunts nobody walks round (`ember-dig/plan-b-v2.png`), its
  words option 1 (`ember-dig-words.md`), the way down the game's own cave mouth; Brandon's team with swaps by
  type, TM Earthquake, the levels after Gym 5 and the League at 78, 79, 82, 81, 83, the other nineteen trainers'
  teams (`part-1-balance-tables.md`); the Badge's picture C, the hourglass (`mirage-badge/badge-c.png`); Stone
  Edge in the Seafloor Cavern (BAL-056); the Trainer Card as drawing B3 with a word for the seals, nine places in
  part 1. **Approved on those words:** BAL-052 to BAL-056, BUG-029, MAP-002, MAP-003, MAP-005, TXT-050, STY-001,
  TLS-320, TLS-321. Three of them (MAP-002, TXT-050, STY-001) say that their new lines are shown to the owner
  before they reach `dev`. **Not approved yet:** UI-034 (the art director draws B3 once more with the seals' word,
  `trainer-card/b3a-*`; an inspector looks; the owner sees it; then the yes). MAP-004 (the plans) is in `review`
  and needs QA's word to close, because its folder holds scripts. **Follow-ups not yet filed:** Misty's box in
  Oldale warns of a Lileep Roxanne does not send; `CAPS` in `app/dev_scripts/monotype_exchange.py` does not match
  the wild ceilings; mGBA fails in a worktree under the system's temporary folder unless TMPDIR is set elsewhere;
  the plan's "Walls" want Fire in Mote's rain, and Grass and Fairy in Koga's Gym without a Bag. **Lessons:** a yes
  is recorded only once the owner has seen what the ticket holds (a call that approved a ticket before its table
  was shown was refused); new art goes to an inspector until it says "may be shown", two or three rounds each;
  ask about every part of a table, not only its headline (the nineteen other teams needed a second question).
- Jan 2, 2027, 00:45 UTC. **The fifteenth landing is on `dev` (374c69dc): the variety whole** (BAL-038 to BAL-046,
  BAL-050's TMs and held items for retyped Pokémon, TXT-046's first round) **and the tools** (TLS-161, TLS-181,
  TLS-225, TLS-231, TLS-238, TLS-253, TLS-254, TLS-306, TLS-311, TLS-312, TLS-314, TLS-315, TLS-319, DOC-068). QA's
  words: `agents/work/ideas-1/reviews/qa-tools15.md` and `qa-variety15.md`; all in `review`, none closed: the
  variety tickets' simulator lines are not met yet. `dev` is at 0ad2c06d (queue pushes since). **Merged on the
  session branch, not yet on `dev`:** BUG-027 (Wattson's rematch in code, Coalossal for Flannery's second
  Magcargo; machine review accept). **On builder machines now** (wave 17, slots 1 to 3, from 10a39702): BAL-051
  (the owner's new wild level rule: the gap under the party's strongest is 2 a Badge, in place of 4), TXT-048
  (Clay's box says what helps, Valerie's drops Snubbull; it took TXT-047's place and is TXT-046's second round),
  BUG-028 (the Order Up test exact again; the landing's second party named its widened tolerance). **Next, in
  order:** merge the three; QA of BUG-027, BAL-051, TXT-048, BUG-028 in a checkout of its own; the sixteenth
  landing with check machines (plan with `--first-slot 6` while slot 4 is parked; give the guards' second party
  `--base origin/dev`, not the planning base: the gate compares with `dev`'s tip); then the showcase's data
  (standing yes; its page still says "30–60 families", "47 Pokémon with new types" and Aggron Steel/Rock: new
  wording is proposed to the owner), the League and Gym simulations of all 18 types through the queue (standing
  yes until Jan 7), the rematches of Wattson and Flannery among them, and the play test: ten Haiku players, one
  per changed type. They wait for the sixteenth landing so that they run with the new wild rule. **The story:**
  the owner chose the order "build part 1, play-test it, then decide the rest", decided B (only the Mirage Tower
  is lost for good) and E (exchanges set with the variety work), and answered part 1's nine questions ("Yes to
  all nine"); all in the ledger and in `agents/work/ideas-1/story-for-the-owner.md`. Part 1's tickets can be
  written and approved now, but for four that need a picture or words first: the Trainer Card (three pictures),
  the Ember Dig's map (three plans), the fifth Badge's picture, Brandon's words. Decisions A (Maxie and Archie)
  and C (which side piece first) wait for part 1's play test. Points for later parts:
  `agents/work/ideas-1/story-points-for-later.md`. **Asked, not answered:** which late-game power-ups
  (`agents/work/ideas-1/late-game-power-ups.md`: more Mega Stones with battle items, heavily recommended; a
  Z-Crystal; a fourth stage later). **Rules changed by the owner:** a tool ticket that makes a check stricter or
  repairs it needs no yes (`CLAUDE.md`, "Who decides"). **Still parked:** TLS-239 on `claude/build-slot-4` (the
  queue's plan prints STOP and LOOK lines for it; it lands alone when the queue has no waiting or assigned
  entry). **Lessons:** a landing's candidate stays as it is from its build to the push, so the owner's answers
  of that hour are kept in a note and written down after; a ticket's sections cannot be rewritten once approved
  (file a new one); look at a check run's records before stopping it (a finished run was stopped and run again).
- Jan 1, 2027, 19:38 UTC. **The owner is back and has answered everything asked; the variety is built whole and
  waits for its landing.** Every answer is in `agents/work/ideas-1/ledger.md` (sections of Jan 1, 18:00 UTC on),
  word for word. `dev` is at 7c45bcf6 (queue pushes only since the fourteenth landing; one more queue push, commit
  991ecd06 in `/home/user/wt/dev`, waits for the `approvals` word). The session branch holds, merged and not yet on
  `dev`: **the variety** (BAL-039 to BAL-046 with BAL-038 whole: Jumpluff for Winona, Empoleon for Juan, Aggron's
  Iron Head; BAL-042 whole: Shelmet with the Linking Cord; BAL-044's Mudbray with Iron Head at 28) and **tools**:
  TLS-238, TLS-253, TLS-231, TLS-161, TLS-312, TLS-254, TLS-181, TLS-225, TLS-315 (the Art team's style kit), each
  reviewed and in `review`, none with QA's word yet. TLS-239 is built and reviewed but NOT merged
  (`claude/build-slot-4`): it changes how a queued job's yes is matched, so it lands alone when the queue holds no
  waiting or assigned entry. **Running:** the Xatu fix of BAL-038 (Winona's rematch pair; builder machine, slot 2),
  TLS-314 (slot 1), a review of TLS-311 (the story check's driver, built at bcd22755 on `t/TLS-311` in
  `/home/user/wt/variety`: Dragon clean 3 of 3). **Next, in order:** merge TLS-311 after its review; the Xatu fix;
  then BAL-050 (TMs for retyped Pokemon, the owner's option 2: all of the list but Dragon Dance for the new
  Dragons; list in `agents/work/ideas-1/variety/bal-050-retyped-teachables.md`) and TXT-046 (Ground mentor's
  box), one after the other because their paths meet; QA of the whole batch; a candidate from the session branch
  and `origin/dev`; the fifteenth landing with check machines; then the showcase's data (the owner's standing yes,
  `docs/WORKFLOWS.md`, "Showcase"), the League and Gym simulations of all 18 types through the queue (standing yes
  until Jan 7), and the play test: ten Haiku players, one per changed type. **Art:** the owner chose human-made
  pieces plus a style kit and a style reviewer; Sorrel is shelved; Mote and Lumi are picked as first drawn
  (`agents/work/ideas-1/leaders/`). Tickets TLS-315 (built), TLS-316 (the reviewer seat, Opus, medium effort; waits
  for TLS-315 to be complete), DOC-067, TLS-317, SPR-015. Tuxemon's Granny, Fisher and Disciple may be used under
  CC BY-SA 4.0 (`agents/work/ideas-1/research/tuxemon-question.md`). **Campaign piece 1:** four tickets a player
  cannot see are approved (BUG-025, BUG-026, TLS-313, TLS-314); the first three wait for the variety to land.
  **Open with the owner:** the campaign's five open decisions (1, 3, 4, 6, 7 of `story-1-campaign-v4.md`),
  TXT-045's words, the Trainer Card layout, whether later levels rise in piece 1, TLS-318 (a lock test that failed
  once under load). **Lessons of this stretch:** read a builder's session (`get_session`) before calling its branch
  unpublished; stop a process by its id, never by name (two coders' test runs were killed by a name pattern).
- Jan 1, 2027, 17:46 UTC. **The fourteenth landing is on `dev`: the tools batch** (43d82578): TLS-153, TLS-160,
  TLS-194, TLS-210, TLS-223, TLS-229, TLS-270, TLS-309, tickets and papers; the game is untouched. It was made as
  ONE commit on `dev`'s tree with the session branch's files outside the game (c4a0bdaf), because every tool work was
  built on commits that hold the variety batch: a merge would have marked the variety's commits as merged without
  their files. 19 checks here and the story check in five parts on check machines (slots 6 to 10) passed; QA ready
  (`agents/work/ideas-1/reviews/qa-tools14.md`); five guards' words by a second party. Closed: TLS-153, TLS-160,
  TLS-194, TLS-229, TLS-270; TLS-210, TLS-223, TLS-309 and TLS-306 wait for a merge reviewer's accept (running).
  **The variety batch is still off `dev`**: the cause of Dragon's failed story check is known. The game is right;
  the check's fight driver (`Run.fight()`, `tests/play/story_check.py`) takes the party menu for the fight's end
  when a Pokemon faints with the fight still on, and never picks the next one (3 of 10 tries on the batch at the
  Lilycove rival, 0 of 40 on the base). TLS-311 (proposed, `needs_owner: yes`) is the fix; the session's permission
  check refused my approving it myself, so it waits for the owner. After the owner's yes: a coder builds TLS-311,
  review, QA, then the variety candidate is made anew from `land/variety` and `origin/dev`. BAL-049 (discovered):
  a rival's lead does not always come out last. **Builders:** TLS-238 built and reviewed on a machine, merged into
  the session branch (review). TLS-225 stopped (blocked): its rule makes a test in `test_sim_jobs.py` fail, outside
  its paths; its work stays on `claude/build-slot-5`, so slot 5 is parked beside slots 1 to 3 (BAL-042, BAL-038,
  TLS-161). Wave 7 started 17:45 UTC on slots 4, 6, 7, 8, 9: TLS-239, TLS-254, TLS-253, TLS-231, TLS-181; their
  queue commit (with the round `landing-jan01-14`) is local in `/home/user/wt/batch12` (branch `land/tools14`) and
  goes to `dev` after its five checks and the `approvals` word. `/home/user/wt/dev` is behind: `git pull --ff-only`.
- Jan 1, 2027, 16:05 UTC. **The thirteenth landing is stopped: the story check fails for Dragon** on the joined
  batch (17 types pass; the 19 other checks passed here; QA's word was ready). Nothing of the batch is on `dev`.
  `dev` is at d3315534: it holds the queue's commit with the five story parts of candidate 7ea5e8ec (slots 6 to 10;
  run, four passed, part 3 failed; their events are not recorded yet; the check machines' sessions are ended). The
  checked merge commit was da6c7a90 (checkout `/home/user/wt/batch12`, branch `land/batch14`, its records not
  committed). In the Dragon run the game sits in the party menu from the rival's scene in Lilycove on; a senior coder
  is finding the cause in `/home/user/wt/variety` (fix only if the batch made the game wrong; the check is not
  changed to pass). **Next:** with the cause known, a new candidate from `land/variety` and `origin/dev`, QA's word
  on what changed, a new plan of five parts (`gate_parts.py plan ... --first-slot 6 --out` a new file name, because
  slots 1 to 3 hold parked machines), and the landing. The session's machine was restarted once at 15:15 UTC:
  files and checkouts stayed, running commands were lost. Tool tickets: TLS-153, TLS-160, TLS-194 (second try,
  accepted), TLS-210, TLS-223, TLS-229, TLS-270, TLS-309 are in the session branch and wait for QA and a tools
  landing; TLS-161 is blocked on the owner (two entries of the gate's table); its machine's session is open (slot 3).
  The queue still shows build-tls-161, build-tls-223 and build-tls-229 as running: their `done` events wait until
  `dev` may take a commit again (223 and 229 ended; their sessions are ended).
- Jan 1, 2027, 13:54 UTC. **Seven variety tickets are joined and in the session branch** (137b041a; the joined
  branch is `land/variety`, checkout `/home/user/wt/variety`, ROM sha1 603f17ac): BAL-039, BAL-040, BAL-041, BAL-043,
  BAL-044 without its Mudbray line, BAL-045, BAL-046; with them TLS-270 and the clip tool TLS-309. The joiner's runs:
  whole `make check` 5849 passed, no failure; smoke 55 of 55; skipped, to-do and known failing counts as on the base.
  The Gym advice table took the batch's own 17 rows; Ground before Roxanne stays, because Oldale's hand-written box
  names it (asked of the owner); the rows that had drifted before are BAL-048. Families a run can catch: average 41,
  from 34 (Dragon) to 60 (Water). **QA of the batch is running** (its report goes to
  `agents/work/ideas-1/reviews/`). **Then the thirteenth landing**, with check machines for the story check; after
  it the simulations of the League and the Gyms on the new build (queue, standing yes), and the closing of the seven
  tickets that are whole. The play test waits: the owner's yes is for when the variety is finished, and BAL-038 and
  BAL-042 are parked on the owner's choices (their machines' sessions are open, slots 1 and 2), BAL-044's Mudbray
  too. Four tool tickets are on machines (TLS-194, TLS-153, TLS-160, TLS-210 on slots 4 to 7, from 80501f52).
  A slot's branch must be contained in the commit a new start is made from: after a join is merged into the session
  branch every joined slot is free again. The scheduler gives the lowest free slot and cannot be told which. The
  machines' usage so far is noted for the round's row: coders 7 to 86 minutes and an estimated 1.5 to 5.2 dollars a
  ticket, the senior coder's BAL-039 148 minutes and 11.2. The `dev` checkout holds queue commits that are not pushed.
- Jan 1, 2027, 11:55 UTC. **The twelfth landing is on `dev`** (2432a07f): the pool of builders' and check machines
  holds ten (TLS-310, closed), TLS-248 (QA ready; it closes on a merge reviewer's accept, asked for), the queue's
  entries for the builders and the round `league-four`. Six checks passed, four guards had a second party's word, QA's
  report is `agents/work/ideas-1/reviews/qa-batch13.md`; DOC-066 holds three pages on locks that are untrue now.
  **Ten machines are out.** Two have published and are parked on a choice of the owner's, their work on their
  branches, not reviewed, their sessions still open: slot 2, BAL-038 (Lapras and Aggron's line built; Tropius waits
  for Winona's replacement; Juan's Dewgong in place of Lapras was the builder's own choice and needs the owner's
  word; the Aggron line needs one line in `app/src/monotype/trials.c`, which is outside the ticket's paths and needs
  the owner's word too); slot 1, BAL-042 (Tangela built; Shelmet cannot evolve in a Poison run and waits for the
  owner: Linking Cord, a level, or left out). Still building: BAL-039 to BAL-041 (slots 3 to 5, from 03a4c40b),
  BAL-043 to BAL-046 and TLS-270 (slots 6 to 10, from 0907331d, started 11:51 UTC). The `dev` checkout holds one
  commit that is not pushed (the five starts). TLS-309 (the clip tool) lands with the variety: a new script asks for
  every check, and the routing entry its reviewer named is not added, because it makes a file ask for fewer checks
  than before, which is the owner's to allow. **Next:** as in the entry below, from "when a machine publishes".
- Jan 1, 2027, 11:15 UTC. **The owner is away for about twelve hours and left these words** (all in
  `agents/work/ideas-1/ledger.md`): no cap on tokens for the plan; the variety tickets side by side on machines of
  their own, joined by one senior coder; machines as needed (the scripts hold five until TLS-310 lands: ten); picture
  proposals for Sorrel, Lumi and Mote (made, shown, no pick yet); one play test of three Haiku players (Dragon, Ice,
  Fairy, to the 2nd Badge) once the variety is on `dev`; BAL-047 by a Strawberry Sweet in the shop; the first campaign
  piece as tickets (written: `agents/work/ideas-1/campaign-piece-1.md`, sixteen drafts, nothing filed or built).
  **State:** the eleventh landing is on `dev` (TLS-306, TLS-307's code, TLS-308). ANI-036 and ANI-037 are closed on
  the owner's ear. The trial of the builders' machines: one machine built TLS-248 in 15 minutes (accept, published;
  its work is merged into the session branch and waits for QA and a landing). Five machines run now: BAL-038 to
  BAL-041 on slots 2 to 5 from commit 03a4c40b, BAL-042 on slot 1 from 96a80a09. A slot's branch keeps its last
  ticket, and this session cannot delete a branch on GitHub: before a slot is used again, its work is merged into the
  branch the next start is made from. The ticket tool lets one of tickets that share a path be `implementing`: the
  other variety tickets stay `approved` while they are built, with a log line. **Next, in order:** when a machine
  publishes, `build_parts.py list`, end its session (its usage goes into the round's row), `scheduler.py event done
  --job ID --session-ended` in the `dev` checkout, log the ticket; then BAL-043 to BAL-046, BAL-047 and BAL-036 on
  the free slots; one senior coder joins the nine (`build_parts.py merge`, conflicts by hand, generated tables by
  their scripts); QA; the landing with check machines; the League and Gym simulations on the new build; the play
  test; the four found faults (BUG-024, DOC-065, TLS-305, TXT-044, approved) and the tool tickets on free slots;
  TLS-309 and TLS-310 with a landing of tools. **The `dev` checkout holds commits that are not pushed**: the queue's
  entries for the builders and the round `league-four` (BAL-035: four levels above the aces weak hands win 75 of 100,
  strong 96). **Waiting for the owner:** the six story decisions of `agents/work/ideas-1/story-1-campaign-v4.md`,
  the Leaders' pictures, the words of TXT-045 (`agents/work/ideas-1/txt-045-words.md`), whether the tickets of the
  first campaign piece that a player cannot see may be built, whether the play test may have ten players, and
  whether the showcase's data may be updated.
- Jan 1, 2027, 09:25 UTC. **The tenth landing is done** (`dev` at the merge commit `07fefe21`, its records after it). It
  holds the eleven tickets named in the block below and the session's papers. Closed: all but ANI-036 and ANI-037, which
  wait for the owner's ear. One check machine cut its job short with a ten-minute limit; its part ran here, and the briefs
  now give the limit as a number (TLS-308). **Next, in this order:** TLS-306 and TLS-307 are built and accepted by their
  reviewers and merged on the local branch `land/batch12` with the documents' lines for the split test folder; QA of that
  batch is running; then its landing (the eleventh), then the trial of one builder machine with a small ticket, then five;
  then BAL-035's 720 simulated fights through the queue.
- Jan 1, 2027, 07:40 UTC. **The tenth landing is under way; two tool tickets are being built.** Since Dec 31 the owner chose
  direction B with story 1, "The Fourteen" (`agents/work/ideas-1/story-1-campaign-v3.md`; every answer of the owner is in
  `agents/work/ideas-1/ledger.md`), and said yes to twelve tickets of the improvements list and to nine of variety (BAL-038 to
  BAL-046, not built). Built, accepted by their reviewers and found ready by QA
  (`agents/work/ideas-1/reviews/qa-batch10.md`, `qa-batch11.md`): DOC-062, DOC-064, TXT-038, TXT-039, TXT-042, TXT-043, BAL-037,
  ANI-036, ANI-037, UI-033, TLS-304. They are on the landing branch with the session's papers; the story check runs in five
  parts on five check machines and the other checks here (`docs/WORKFLOWS.md`, "Which checks for which change"). After the
  push the tickets are closed, except ANI-036 and ANI-037, which stay in review until the owner has heard the chime and
  listened at BATTLE SPEED FAST. Still approved and not built: BAL-036. To run through the queue on the landed build when
  nothing builds: BAL-035's 720 simulated fights (the owner's standing yes for simulations on the session's machine, to
  Jan 7). **Being built:** TLS-306 (the hack's unit tests split by area) and TLS-307 (builders on cloud machines of their
  own), for the owner's standard of Jan 1: five builders at once, each on its own cloud machine, in one pool of five with the
  check machines (`agents/teams/README.md`, "A round", step 5). They land next, then a trial: one builder machine with a
  small ticket, then five. **Seats:** the balance and engineering leads run on opus since Jan 1
  (`agents/config/models.yaml`). **Open with the owner:** BAL-047 (Milcery cannot evolve: no Sweet can be had); the owner's
  ear for ANI-036 and ANI-037; the campaign chapter by chapter, beginning with fourteen Badges and Gym 5; pictures of the
  three new Leaders before any art is made. **Known and left:** `showcase/data.js` lacks BAL-037's three items until the
  next update of the showcase the owner agrees to. The blocks below are older.
- 21:27 UTC. **The ninth landing is done.** `dev` holds BUG-020, BUG-021, TXT-034 and TXT-035 (`c68e2470`) and the jobs' records
  with the queue's events (`d09b3cd7`). Story check: five parts on five check machines, all passed; 13 other checks passed here; QA
  ready, no must-fix. The four tickets are closed, the machines' sessions are ended (their rows:
  `agents/results/rounds/landing-dec31-9/caretakers.json`), the worktrees are removed. The session branch holds `dev` and, beyond it,
  the round's papers and the closed tickets, which reach `dev` with the phase's last landing.
- 21:13 UTC. **The owner has been asked to choose.** Track 1: the three directions went through two reviews each (all six said
  revise), one must-fix pass and one QA (A ready, B not ready narrowly, C not ready; no further pass). The owner's page is
  `agents/work/ideas-1/for-the-owner-directions.md` (also a private web page, with three phone sketches); the full table is
  `directions-full-table.md` beside it. The orchestrator recommends B. **Nothing of the detail work starts before the owner's pick.**
  Track 2: the list `for-the-owner-improvements.md` (22 proposed tickets) went out with it, with the question of how much to
  build. The landing: all five story parts passed on the machines and the 13 other checks passed here; QA of the batch is
  running; then collect and push (the block below). Cost at 21:00 UTC: 51.6M weighted of the 105M for this phase.
- 20:32 UTC. **The ninth landing is under way** (BUG-020, BUG-021, TXT-034, TXT-035, all four accepted by their reviewer and merged as
  one commit each). Candidate `c084032f`, merge commit `224c9689` (the one that is checked), base `d829a5e8`; the queue's five story
  parts are on `dev` (`259427c4`) with QA's word; five check machines were started at 20:31 UTC with the brief and their words (jobs
  `story-K-of-5-c084032f-d829a5e8`, branches `claude/check-slot-K`), and every other check runs here in the worktree
  `/home/user/wt/LANDING-9`. Still to do, in the order of `docs/WORKFLOWS.md`, "Which checks for which change", steps 6 and 7: QA of the
  merged batch and its word for the guard `check-scripts`, collect, push to `dev`, the round's records (`landing-dec31-9`), the
  machines' rows and their sessions ended, the four tickets closed. From here to that push `dev` takes no other commit.
  **Track 1:** the three writers' final texts are stored; six reviewers read them (the script's step `review`). Then one must-fix
  pass, one `qa-release` over all three, the owner's page. **Track 2:** QA found 19 of 28 ready; they are filed as proposed tickets
  with three follow-ups; the owner's list is `agents/work/ideas-1/for-the-owner-improvements.md` and has not been sent yet.
- 20:05 UTC. **Track 1 (the three directions):** the writers' first texts (`proposals-campaign-a.md`, `-b.md`, `-c.md`) and all five
  answers (`answer-maps.md`, `answer-balance.md`, `answer-engineering.md`, `answer-text.md`, `answer-look.md`, pictures in `campaign/`) are
  in `agents/work/ideas-1/`. The three writers are finishing with the answers (final texts arrive as `final-campaign-*.md` in the session's
  scratch folder and are stored over the first texts). Then: two reviews each (the call is at the end of `next-steps.md`), one must-fix
  round, one `qa-release` over all three, the owner's page. **Track 2 (what fits any campaign):** the four proposals files are corrected once
  after their review (28 proposals; the one on Gyms 1 to 3 is rejected), and QA runs in two parts. Then: filing with `ticket.py propose`,
  the owner's list. **The landing:** TXT-034 (521d2bd2), TXT-035 (d3dc2636) and BUG-020 (981bcd01) are accepted by their reviewer, BUG-021
  (3ebd7e9a) is with its reviewer; all four are commits in worktrees under `/home/user/wt/`, not merged and not pushed. The accept texts
  for `after_accept.py merge` are in the session's scratch folder, so a new session asks the reviewers' verdicts from the tickets' logs.
  Cost by the session's own count at 19:53 UTC: 19.3 million weighted tokens.
- 19:15 UTC. The six start checks passed with no fault. The owner's `/usage` reading of the new week: 0 percent, all models and the fable family.
  The owner handed in a research paper of their own (`agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md`), which answers rows
  4, 6 and 7 of the pages for the owner, and asked for research on ten more hacks by name: three researchers run (the round's ledger). The three
  writers of the campaign directions and the four leads start when that research is stored. BUG-021, TXT-034 and TXT-035 are `implementing`,
  each with a coder in a worktree under `/home/user/wt/`; BUG-020 follows when one of the three is done.

**What comes next is the game.** The owner's audit of Dec 30 and 31 is closed, the tools it asked for are built, and
the first round of reading for the longer campaign is done and checked. The prompt for the next session is
[`NEXT_SESSION.md`](NEXT_SESSION.md): three directions for the campaign, for the owner to choose from, and beside them
the improvements that fit any campaign. The page that stood here at the audit's end is a record now:
`agents/results/handoff-dec31.md`.

- **The branches.** `dev` and `master` hold the same state, landed in the evening of Dec 31: all of the work named here.
  The first commands of the prompt ("Repository authority: the first half hour") bring the history that the checks need
  and take in `origin/dev`.
- **What Dec 31 brought** (the audit's hours: `agents/results/audit-dec30/ledger.md`, section 10; the afternoon after
  it: section 12).
  - *The first idea round, `ideas-1`, up to its proposals:* 17 audits of the whole game, 12 research papers on other
    hacks, 536 sources, five checkers; the same afternoon five answers to what a campaign depends on (`answers/`: the
    way to level 100, closed places ready to use, every line of today's plot, which reported faults are real, which
    fights cannot be avoided), with their own checkers' page, the animations of the other 571 moves
    (`audit/animation-3-every-other-move.md`), and the brief the three campaign directions start from
    (`campaign-brief.md`). All of it is in `agents/work/ideas-1/`; its `README.md` says which page holds what, and
    `campaign-facts.md` is the one to read first. **Nothing is proposed yet**: the next step is the three directions.
  - *The first numbers for the longer campaign's League:* In single fights against one of today's five, average hands
    win the first try in 85 of 100 at the aces' own level, 94 four levels above and 98 eight above, which is how far a
    team at 100 stands above aces at 95 and at 90; weak hands win 56 at level and 90 eight above. All five in a row were
    not fought; multiplied out, average hands get through in about 43, 75 and 89 of 100. So aces at 90 do not by
    themselves make a League that such a team must think about: its five teams have to. 4,140 simulated fights; the
    table and what it does not say are in `agents/work/ideas-1/next-steps.md`, "Measured already".
  - *The owner's direction for the game*, in `docs/DESIGN.md`, "Where the game is going", and in the owner's longer
    words in `agents/work/ideas-1/direction.md`. The owner has read the section and lets it stay (O130), and has chosen
    since: the next version starts as a new game (O132), and level 100 is for the team of six (O133).
  - *The owner's answers O97 to O137* (section 4 of the ledger, word for word). Those that shape the next phase are
    in the prompt's table.
  - *Tools for the campaign*, each described in `docs/WORKFLOWS.md`, "A round's evidence": every map in one table and
    any map as a picture (`map_table.py`), a new map drawn from a plan written as text (`map_sketch.py`), a changed map
    checked for doors, edges and ways that do not fit (`map_check.py`), the level a team reaches with the trainers there
    are or with those of a plan (`level_curve.py`), a round's sources and art rights checked (`research_check.py`).
    `app/README.md`, "Changing the game: where each thing is", says where each thing of the game stands and what limits
    it.
  - *Tools for play tests:* a game keeps its save from after each Badge, and a lost machine no longer costs a game its
    token count or its backup; after each Badge one question goes to the Story, Text or Maps team; a play round can ask
    the questions its idea round left open; the interviewer asks only of the session that saw the thing, and a short
    game is asked too; a game on another ROM than its job's is refused; the queue counts all four emulators of a
    players' job.
  - *A trial of the play tools.* Three real games on one cloud machine, each to the 2nd Badge, played by Haiku at high
    effort: 12 to 16 minutes and 0.50 to 0.67 million weighted tokens a game. Starting, playing, ending, saving and
    collecting work. Nobody was interviewed, because the games were over before the interviewer's second look: put right
    since (TLS-291). Open: a game that ends at its end Badge leaves no save of that Badge and sometimes no closing
    review (TLS-292), and the backup's look-up of the author's name fails with an error (TLS-293). The page with every
    number: `agents/results/trial-dec31/README.md`.
  - *A ticket after its review:* `python3 agents/orchestrator/workflows/after_accept.py merge ID …` makes a reviewed
    worktree one commit, runs the checks you name and brings the ticket to `review`; its `close` takes QA's word
    (TLS-256; how, in `agents/orchestrator/workflows/README.md`). It stops at the first refusal and leaves the checkout
    and the tickets as they were. It is new: read what it prints, and what the guide says it does not see yet (TLS-302).
- **Open with the owner.** Nothing that holds work up. The seven questions of Dec 31 were answered at 16:42 and 16:44
  UTC (rows O130 to O136 of the ledger), one more at 17:05 (O137); what follows from each stands in the prompt's table.
  Wanted from them: a `/usage` reading of the new week, and three pages of `agents/work/ideas-1/pages-for-the-owner.md`
  that turn automated readers away (rows 4, 6 and 7).
- **Tickets.** 533 tickets at 18:08 UTC (0 faults, by `python3 agents/tickets/ticket.py check`): 441 closed, 22 turned
  down, 32 approved and waiting, 37 proposed, 1 in review (TLS-264). `agents/tickets/BOARD.md` lists every open one with
  its title.
  - *Tool tickets wait* (the owner, O100): one is built only when it blocks work on the game. Those with the owner's yes
    keep it. When more than one is built: the ticket tool refuses two at work that share a file, and nearly all of them
    touch `tests/tools_check.py`, so they go one after the other.
  - *Ready without more design, and the first thing to build:* **BUG-021**, approved. A legendary that leaves the fight
    by itself (Golisopod in Marine Cave does so when it falls to half its HP) is gone for good, as if it had been
    beaten: 3 of 7 recorded fights. A bug fix needs no yes; it changes the ROM, so it asks most of the push gate's
    checks, the long story check among them. Three more land with it: BUG-020 (comments in the code) and, on the owner's
    yes of Dec 31 (O134), **TXT-034** and **TXT-035** (lines of the game's text that are not true). Saved games in which
    BUG-021 has happened need nothing: the next version starts as a new game.
  - *Beside them:* BUG-019 (the players' tool names a Pokémon wrongly) goes with the next change of its files. SPR-013
    (Water's mentor on dry floors) needs the owner's pick from pictures.
  - *TLS-264* stays in review until the first play round that has a list of questions: its last point is that the
    owner's yes for that list is recorded with the round's job.
  - *TLS-136* is built with the simulator's next change, whenever that is, after its yes is asked again (point 75 of
    the audit's `report.md`: the ticket names a test file that does not exist).
- **The owner's words that bind the next session** (all of them: the ledger, section 4).
  - A play test starts only on the owner's own yes, each time: a small one between batches of changes, the full 126
    games before a release (O93), six games of each type on Haiku and one on Sonnet; for a shorter one the owner is
    asked for one model by name (O111). Beside a play test only the reading of code and research on the web go on;
    nothing is built, and proposals wait until each team has read its part of it (O92).
  - Simulator jobs on the session's own machine, through the queue, have the owner's standing yes until Jan 7, 2027
    (O95), in this phase only for a number nobody has (O124). A simulator job on a cloud machine keeps its own yes.
  - A long run (a check, a simulator job, a player round) is split across cloud machines without asking again (O82, O83,
    O85). That starts nothing: what needs a yes still needs it.
  - GitHub's own checks stay off (O70). A release needs every check of the gate passed (O68). `master` takes `dev` when
    a batch is ready, and only what the remote's `dev` already holds; not during the next phase (the prompt).
  - The owner is reached by a phone notification only when a step cannot go on without them, and once when a final
    report is ready (O59).
  - The session's link stays in a commit's message (O37). No exact model identifier goes into a file or a commit's
    message; a model is asked for by its family's name (Haiku, Sonnet).
- **How the audit ended.** Fourteen of its fifteen end checks held. The fifteenth did not: the orchestrator had approved
  twelve follow-up tickets that the owner's rule says are asked first, and had committed a few lines of `CLAUDE.md`
  before an answer. The owner settled the tickets on Dec 31 (O114, O115). Their yes to the lines (O113) rests on a
  question that said the lines had been shown to them, which was not so: they got them at 16:28 UTC and on a question
  card at 16:40, and they stay (O131). The report is `agents/results/audit-dec30/report.md`; what each part built is in
  the record page named above and in `agents/tickets/CLOSED.md`; how each tool is used now is in `docs/ops/README.md`
  (an engineer) and `docs/learn/README.md` (a student). Nothing of the game, the ROM, the simulator's hashed files,
  saved games or stored results was changed by it; one sentence of one calibration page
  (`agents/sim/calibration/MACHINE.md`) was corrected on the owner's yes (O65).
- **Cost.** By the session's own count, weighted as the allowance counts (`agent_cost.py`, each message once), it had
  used 756 million tokens on Dec 31 at 18:08 UTC, 784 million with the one-hour cache counted at 2: sonnet 455, fable
  199, opus 91, haiku 11 million. The owner's last reading of the week was 73 percent, at 12:12 UTC on Dec 31, when the
  count stood at 623 million. A new week begins at 19:00 UTC on Dec 31; its reading has not been taken. The fable
  family's own allowance ended that morning at 199 million. Every reading and count: the ledger, sections 8 and 12.
- **Machines.** No cloud machine of the session of Dec 30 and 31 is needed any more: the check machines, the trial's
  machine and the pool machine are archived, and no scheduled task is left. The branches `claude/check-slot-1` to
  `claude/check-slot-5` stay on GitHub for the next landing's fresh machines (O62). `claude/seat-probe-dec30` and
  `claude/pool-slot-3` are no longer needed: what they held is on `dev`. `claude/trial-dec31` is the only copy of the
  trial's saved games and session logs: it stays until the owner says otherwise. A session may not delete a branch on
  GitHub (403); the owner can, on GitHub's page of branches. A new cloud machine comes up with the push hook installed,
  the game and the emulator built (the environment's setup script).

## Working habits that cost something to learn

The lasting rules are in `CLAUDE.md` and `agents/teams/README.md`.

- A time in a record comes from a clock or a file read just before (`date -u`, a commit, a log), never from memory. A
  state or a verdict is read from the ticket or from the agent's own report. A count is stated only after a script
  counted it.
- **A longer message to the owner is sure to arrive whole only at the end of a turn, on a question card or in a file.**
  One that is written in the middle of the work, before a tool is used, stands in the conversation's record as one or
  two sentences that sum it up, unless it is short (up to about 170 characters is safe). On Dec 31 eight messages turned
  out to have gone that way, the text for the design page and five questions among them. That the owner was told, asked
  or shown something is written down only after the message was found in the record, never from a note or a summary (the
  ledger, section 12, "What was never sent in full").
- An agent's commit in its worktree is never pushed as it is: its diff is applied and committed by the orchestrator
  (`python3 agents/orchestrator/workflows/after_accept.py merge`). A Log line by `code-reviewer` or `qa-release` holds
  that agent's own words; the orchestrator's words go in a line of its own.
- When a later merge changes a file under an earlier ticket's paths, the earlier verdict no longer counts for that file:
  a reviewer looks at the commit QA ran at before the ticket closes.
- Reviewers found the documents saying more than the scripts do, again and again. Have every sentence that states a rule
  compared with the script that is said to hold it. A brief for QA is checked like any other document before it is sent.
- A chain of shell commands after a script begins with `set -e`. A builder or reviewer that works through a folder uses
  absolute paths inside its own scratch folder and tests that a folder exists before removing it.
- On a cloud machine the first `tests/play/check_play.py` or `tests/play/check_server.py` in a new worktree fails before
  it tests anything, because the tool server cannot fetch its one package: run
  `uv sync --script agents/mcp/mcp_server.py` there first (TLS-278).
- A worktree with a build takes about 0.9 GB: remove it when its ticket closes. The disk filled once.
- An emulator that runs outside the locks makes the machine-dependent tests fail: run those while the machine is quiet,
  and never rebuild beside one.
- When a check fails, copy its run's folder before anything is started again: the cause may be found by playing on from
  the failed run's own saved game (TLS-246 was).
- A stop signal ends only the check that a run of the push gate is on, not the run (TLS-277): end the main process too,
  and start nothing before `python3 agents/orchestrator/locks.py status` shows no job.
- Never import `agents/sim/sim.py`. Never run `agents/orchestrator/aggregate.py` on a stored round without `--check`.
  `agents/results/rounds.md` only grows.
- A round's lists and pictures under `agents/work/` ask the quick checks only (TLS-294), and a change of a trainer, a
  species or a map asks for the tests that read them (`game-tables`, the push gate's twentieth check, TLS-289). A figure
  in those tests that is meant to change is changed in the same work, with the reviewer's word.
- An agent that reaches its seat's limit of turns reports nothing: the brief names the turn by which it reports.
- pokecommunity.com and reddit.com refuse an automated reader; web search and smogon.com work. A password never goes
  into the repository, the conversation or notes.

## Carried over from before the audit

The blocks of Dec 27 to 30 are a record: `agents/results/handoff-dec27-30.md`. What of them is still open or still
holds:

- **Balance, the owner's to decide, none of it built.** What the boss changes of Dec 29 (BAL-034) are stands in
  `docs/DESIGN.md`, "Bosses and balance"; the measured fights are in `agents/results/calibration_bal034/`. The figures
  below are win rates in percent in that folder's `report.csv`, pooled over the types of a class and over the mentor's
  advice. The round `ideas-1` read them again, for every boss: `agents/work/ideas-1/audit/balance-2-bosses.md`.
  - Phoebe: for neutral types her levels hardly count. They win 90 at her ace's level, 89 one or two under it and 84
    three or four under it, where the band asks for 50 to 65; weak types win 50, 37 and 27. She needs another team: a
    proposal with a measurement.
  - The mentor's advice table (`app/src/monotype/data/gym_advice.h`) was not made again for the boss teams of Dec 29. A
    rerun of its script changed 35 of the 144 rows when this was written (21 on Jan 2, 2027, after the variety and TXT-048), which is a balance change: the owner's yes and a new measurement.
  - Furthest from their bands after the change, besides her: Tate and Liza, Winona and Glacia (above); Wally in Mauville
    (neutral types 92 at his level, above, and 46 three or four under it, below); the rival at Ever Grande and Drake
    (neutral types 76 at their level, 2 under the floor; against Drake strong types are above at every level step).
  - The classes strong, neutral and weak stand as saved in `agents/sim/calibration/matchups_measured.csv`: they are not
    saved again from later fights, or the cells regroup with every run.
- **A rule of those days that no other page holds.** A hold mark of the players' launcher is never moved above the one
  the owner knows without their word. The weekly mark was taken off on Dec 28, on the owner's word, for the week that
  ended on Dec 31; whether the new week has one is the owner's to say. The owner makes the next release when they are
  ready: do not ask about 1.0.1.
- **Never checked by anyone**, as far as the records say. How the tracks of ANI-030 and the revenge fanfare sound; a
  link battle with the aura; Maxie, Archie and the League in a real fight for the lines of TXT-026 (unit tests only);
  the mentor's answers about TMs, aide and PC after a lost fight against the rival, on screen (unit tests only); a
  player under Lv60 against the Leaders' rematches of BAL-019; battle animations in play (they are off in agents'
  games).
- **Small things.** The mentor's advice table with the TMs' prices was promised to the owner on Dec 28, and no record
  says that they got it. `python3 app/dev_scripts/monotype_gym_advice.py --markdown` prints such a table, but it first
  writes the game's own table anew (the 35 rows above): run it only in a worktree of its own, and what it prints is the
  new table, not the one the game has. `showcase/look.png` shows the look before the auras changed: it is taken again
  when the owner says the showcase is updated. Round 5's games are not in the repository, only the tables made from
  them. `BtlController_HandleFaintAnimation` starts each knock-out animation twice (the base's code, left).
- **Named before and never made a ticket:** Winona as the late wall; two guardians that resist the player's own type;
  more wild Pokémon for the thin types; a heal before Maxie and Archie (Archie is won 86% at the first try).

## A round of play testers

It is step 5 of the cycle (`agents/teams/README.md`, "The cycle") and starts as an authorized job: the owner's yes for
the round is written with `python3 agents/orchestrator/scheduler.py authorize`, and each machine starts its games with
`agents/players/fleet.sh play JOB=ID` (`docs/WORKFLOWS.md`, "Players"; the machine's brief is
`agents/players/fleet_machine.md`). A job names its model, its effort, where its games end and a token bound for one
game. How the trial of Dec 31 went is above and in `agents/results/trial-dec31/README.md`. The last full round (round 4,
Dec 27: 126 games, all with 8 Badges) was run before these tools; how is in `agents/results/handoff-dec31.md`, "A round
of play testers". What it taught: players who read the game as text cannot answer questions about looks, and a question
about a fight the session did not see gets a made-up answer (TLS-078). About 19 cloud sessions ran at one time; the 20th
was refused.

A fleet machine that is lost: start a new session on the same branch with the same line,
`uv run agents/players/backup.py restore` first; the launcher takes up the saved games.

## Release

`docs/WORKFLOWS.md`, "Release", and `agents/teams/release.md` (ticket REL-001). Only on the owner's word. **Version 1.0
is out** (Dec 27, on the owner's word): `monotype/1.0.0` on GitHub, made by the owner (a cloud session may not: 403),
with `Pokemon-Emerald-Monotype-v1.0.bps`. Its ROM was built from clean at `0c49bec5f0` (SHA-1
`07cba2f0cf642ec824863182f5291b6e7d0490e2`). The release's notes lost their headings and links when pasted; the owner
may paste them again from the ticket's draft.

## Where things are

- `dev` and `master` are the lasting branches; every commit has the owner as author. No pull request unless the owner
  asks. Other branches on GitHub are the owner's to delete.
- `agents/saved_runs` holds round 4's games (`r4e`, `r4f`, `r4s`: 126 games, with the pictures of their reports, without
  the talk). Earlier rounds' games and old diaries are in git history (`ebd52c087e`, `79a0751049`).
- The cloud environment's setup script must name the paths as they are (`agents/mcp/cloud_setup.sh` is the copy to
  compare).
- After any move of files: `python3 tests/docs_check.py`.
- The audit's records are in `agents/results/audit-dec30/` (start with `report.md`), its helper scripts in the folder
  `tools/` there. A proposal round's working files go to `agents/work/ROUND/` (`agents/work/README.md`).

## The owner's standing words

- All answers of Dec 30 and 31 are in `agents/results/audit-dec30/ledger.md`, section 4, word for word. A question or a
  finding goes to the owner with three options (`CLAUDE.md`, "Talking to the owner").
- The goal of a round: every type with every starter through the whole game; every bug, visual ones too, and
  suggestions; agents as close to a human player as possible for the fewest tokens.
- Bugs and tool faults are fixed without asking. Screens, sprites and animations: alternatives as pictures for the owner
  to pick, and none is on `dev` before the yes. Sprite alternatives are drawn for any Pokémon a player calls dull.
  Balance: the owner decides, from the tracker's numbers.

## Traps

- `tests/evidence_check.py` holds a stored file still once `dev` has it: what is new about a stored round or a stored
  page goes into a new file. `agents/results/rounds.md` only grows.
- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`) and, where it sets
  `CLAUDE_AUTO_BACKGROUND_TASKS`, moves one that takes 2 minutes to the background, with the next calls stuck behind it.
  `playthrough.py` changes both for its players (`CLIENT_ENV`); other clients of the tools need the same.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 13 minutes (791 seconds on Dec 31), `check_server.py` 1.
- To try a tool: `agents/players/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.

## Open with the owner

- What stands under "Open with the owner" above.
- From the audit, still open: points 34, 46, 47, 51, 52, 56, 57, 59, 60, 66, 67 and 73 of
  `agents/results/audit-dec30/owner-questions-4.md`, and points 74 to 77 in section 10 of `report.md` beside it, each
  with three options. The page's other points are answered (the ledger, O104 to O137). All but a few concern tools and
  wait with them (O100): take one up when its work comes up, not before.
- Theirs if they wish: the wording of the bosses', practice-fight and revenge lines; the showcase's data after the level
  changes (`showcase/data.js` is regenerated, the page itself is updated only on their word).
