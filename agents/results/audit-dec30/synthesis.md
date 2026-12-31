# What the audit found across the teams, and what it recommends (audit of Dec 30 and 31, phase 6)

Written on Dec 31, 11:32 UTC, after every row of the registry had reached its end state (`registry.md` beside
this file, section 5). It reads across the teams: what one team's audit could not see. It rests on the audits of
the four leads and of the engineering team (`audit/leads.json`, `audit/groups.json`, `audit/engineering.json`),
on what building 150 tickets showed (`baseline/tests.md`), and on the session's own record (`ledger.md`).

A line marked [V] was read from a stored file, a ticket or a command's output; [E] is an estimate that was not
executed; [U] is not known. A team's name in brackets is its row in the registry. **Nothing on this page is a
decision.** A recommendation becomes work only as a ticket, with a builder, a reviewer and QA, and with the
owner's yes where the last column of its table says so.

## 1. The numbers behind this page

| What | Number | From |
|---|---|---|
| Tickets the audit filed | 222: 150 closed, 2 rejected, 32 approved and not built, 37 proposed, 1 not closed (DOC-008, the ticket of the audit's own records, which closes after its reviewer and QA have read them) [V] | the ticket tool, Dec 31, 11:32 UTC |
| Closed tickets whose reviewer's verdicts have the fixed form | 104; 34 of them got a `fix` before the `accept` [V] | the tickets' Logs |
| QA's lines that say not ready | 15 lines on 11 tickets, of QA's 171 lines on 148 tickets, counted by a script over the Logs of the audit's tickets at Dec 31, 09:17 UTC; 3 of them have the Log's fixed form (3 on DOC-039). After that count QA wrote 19 more lines up to 11:32 UTC, 7 of them with the verdict not-ready (5 on DOC-008, 2 on DOC-051); they are not in these figures. On every closed ticket among them a later line of QA's says ready [V] | the tickets' Logs; `evidence/levers-end.json` |
| The session's weighted tokens, each message counted once | 574.45M at Dec 31, 09:17 UTC [V by the cost script; not the account's own count] | `ledger.md`, section 8 |
| Of them the orchestrator's own turns | 200.96M (35%) [V] | the same |
| QA, coders, reviewers, writers of documents | 113.48M, 81.07M, 87.05M, 77.70M [V] | the same |
| Files that the most open tickets name | `tests/tools_check.py` 18, `docs/WORKFLOWS.md` 16, `agents/config/test-routing.yaml` 9 [V] | the open tickets' `paths` |
| The story check | 93 to 145 minutes whole on one machine (5,569 s at the audit's start; 6,923 s and 8,716 s at the first and third landings, both beside agents' tests; 5,845 s at the fifth, whole on this machine); in five parts on five machines each part took 16 to 32 minutes. At the fourth landing four parts were back within about 30 minutes; one machine stalled, its part ran on the orchestrator's machine, and the check ended 68 minutes after the machines were made [V] | `baseline/tests.md`, section 1a |
| A worktree | 0.5 GB without a build [V, measured on Dec 31, 09:30 UTC], 0.9 GB with one; on Dec 31 at 00:13 UTC the disk was full with about 70 GB of worktrees, 28 of them built [V] | `du` on a checkout; `ledger.md`, the log |
| A cloud machine for checks | about 0.24 million weighted tokens for its caretaker: 952,771 for four machines of the fourth landing [V] | `baseline/tests.md`, section 1a |

## 2. The findings, by the brief's fifteen points

**1. Coupling between teams.**
- Every team that reads a play test reads it through one line of tools: the players' tools, the run folders,
  the collection and the digests. A fault there reaches all of them at once. The audit found one such fault
  in round 4's stored reports: after a lost fight the tools showed no Badges and too much money (TLS-232) [V].
- Documents are coupled to every code change by rule 6 of `CLAUDE.md` (they change in the same commit) and by
  the one writer a batch (O75). In the audit the documents, not the code, were what merges waited for [V: the
  ledger's log of Dec 30 and 31].
- QA is coupled to the order of merges. A verdict counts for the commit it names (TLS-171); when a later merge
  changed a file under an earlier ticket's paths, that ticket needed a second look before it closed. In one
  batch that was 3 of 9 tickets [V: QA of batch M].
- Balance reads the simulator and the players together: the simulator is tuned to the players' first tries
  (`agents/results/rounds.md`, the rows of Dec 28 and 29) [V]. A change of the players' tools can therefore move
  what the simulator is held against.

**2. Shared dependencies.**
- One test file, `tests/tools_check.py`, is named by 18 open tickets, and the commands document by
  16 [V]. The ticket tool lets no two tickets that share a path be built at once, so these are
  built one after another.
- One machine with four cores carries the orchestrator, every agent, every emulator and every build. All agents
  run as the same user with the same rights: one recursive command from the machine's root changed the modes of
  6,330 object files (Dec 30, 18:38 UTC), and the disk filled once [V].
- `dev` is where a cloud machine reads its settings from. A change of the settings' form cannot use the check
  machines for its own landing: scripts from before the form refuse the whole queue (TLS-216) [V].
- Every worktree that plays the game needs a build of its own: ten minutes and 0.9 GB [V].

**3. Duplicate responsibilities.**
- A ticket carries two team names: `team` (eleven teams by what they look at) and `owner_team` (six, by who
  answers for it). The registry's section 1 lists the tickets that fit neither cleanly [V].
- A ticket's tests are run by its builder, by its reviewer, by the orchestrator on the merged state and by QA;
  the whole test folder of the orchestrator's scripts once more for each batch (O73) [V].
- `CLAUDE.md` says the orchestrator reviews every change before it reaches `dev`; since the audit a reviewer and
  QA do that by rule, and the tool holds them to it (TLS-171, TLS-172, TLS-217) [V].
- Two places decide whether players may start: the play line's own check against the authorized list
  (`agents/orchestrator/job_auth.py`), and the queue's two kinds for players. They count a machine's emulators
  differently (TLS-130) [V].

**4. Redundant tooling.**
- Two ways to start players: `agents/players/fleet.sh play JOB=ID` with the authorized list, and a job of the
  queue through `agents/orchestrator/run_job.py`. The second has never run on a real machine [V].
- Several counts of cost that do not add up by themselves: `agents/orchestrator/agent_cost.py` for a session's
  agents, the launcher's `ktokens` for players, a file for the caretakers of a round (TLS-235), rows for the
  interviewers [V].
- Two homes for the tests of the orchestrator's scripts: `tests/tools_check.py` and
  `agents/orchestrator/tests/` [V].

**5. Failures that set off others** (each happened in the audit) [V: the ledger's log].
- An emulator outside the locks made one lock test fail at a commit that lacked TLS-127; the push of the
  simulator job's records was held; a ticket was filed for it and rejected, because TLS-127 had already
  corrected the fault (TLS-236).
- A writer of documents that reached its bound of turns returned nothing; the documents stalled, and the merges
  behind them (O76: large document tickets are split since).
- One check machine waited for a person's tap on a tool call and reported nothing; its part of the story check
  was run on the orchestrator's machine instead.
- A full disk: no new worktree, so no builder could start until worktrees were removed.

**6. Shared state and locks.**
- The locks are files in one folder outside every checkout (`~/.cache/monotype-locks`), so every checkout on a
  machine sees the same ones. A program that never asked for a lock is seen only as a stranger: reported, not
  stopped (TLS-127) [V].
- The ticket tool has one writer, the orchestrator, in one checkout. Its lock on paths holds between tickets
  that are being built or tested, not for one in review [V].
- The queue's file and the authorized list are written by the orchestrator alone, by rule. Since the audit a
  change of either needs a second party's word at the push (TLS-141, TLS-218) [V]. A players' job on the
  authorized list still carries no fingerprint of its settings (TLS-243, the owner's) [V].
- Stored results are held still by `tests/evidence_check.py`, against the commit the audit began at and against
  `dev` [V].

**7. Who may start what.**
- Held by scripts today: what the spending approval covers; the kinds of job that need the owner's own dated
  yes, each with a fingerprint and no second try; no players' job on a pool machine before one such run was
  measured; the play line reads `dev` only; the project's settings let no command run without a question [V].
- Found by the last landing's second reader in the lock script (both since TLS-127) [V: the reader's own trial
  for the first, its reading of the code for the second]: a run whose lock record could not be written can end
  with the command's own 0 and be counted as passed or done (TLS-274, proposed); on a system without process
  handles nothing is stopped at a kind's time limit (TLS-275, proposed).
- Not held by a script: a job's yes can be copied to a second entry of the same work (TLS-239, approved; it waits
  for the owner's answer to point 70 of `owner-questions-4.md`); the script that writes the reference pages is
  under no guard (TLS-228, the owner's); "a failed paid job waits for the owner" holds in the queue, not against
  a line typed by hand [V].
- The push gate runs on the machine that pushes. `git push --no-verify` passes it by, and GitHub's own checks
  are off by the owner's choice (O70); GitHub itself refuses only a force-push and a deletion of the two
  lasting branches [V].
- An agent's limits are its brief and its role file. The lists of tools for the seats that only read are
  approved and not built (TLS-181) [V].

**8. Where review was the bottleneck.** Of 104 closed tickets with verdicts in the fixed form,
34 needed a round of fixes [V]. Verdicts stopped counting after later merges on shared files. One reviewer
ran a new play check twenty times and found that it fails now and then [V]: a single run would have passed it.
The same kind of fault, in another part (TLS-246), stopped the last landing's first full run of the gate. It had
been filed that morning and not built; its cause was found in fifteen minutes once the failing run's saved game
was kept and played again: the result hung on the level that an earlier part of the check saved the game at [V].

**9. Where QA was the bottleneck.** QA worked in batches, so a ticket waited for its batch, up to about 90
minutes [E from the log's times]. QA took 20% of the session's tokens [V]. QA cannot run the story check
for each batch (100 minutes), so that check ran only at landings. Once QA's own run showed that the
orchestrator's plan for a landing would have been refused by the gate (batch M) [V].

**10. Where the cost is.** The orchestrator's own turns are the largest part: 35% [V]. In a round of
players the players are: round 4's 126 games cost about $117 of about $146 for the round's machines
(`agents/results/rounds.md`) [V, the client's figures, no bill].

**11. Where tokens were spent without gain.**
- A brief of 10,000 to 18,000 characters is read by three or four agents for one ticket [V: the launch texts].
- The same slow tests run three or four times for one ticket (point 3).
- A writer and a reviewer of documents for one changed paragraph: two more agents [V: TLS-157].
- An agent that ends at its bound of turns returns nothing, and its tokens are lost [V].
- No script fills a ticket's `tokens` field: it is 0 for every ticket of the audit, and the figures are in
  `baseline/tests.md` instead [V].

**12. Single points of failure.**
- One orchestrator approves follow-up tickets by a rule that only it applies. On the audit's last day two
  reviewers held 73 follow-ups against the owner's rule of Dec 30 (O29) and found 21 that the rule says are asked
  first: 2 built and closed, 10 approved, 9 proposed as needing no yes; 2 more were added where the readers did not
  agree [V: `owner-questions-4.md`, points 69 to 71; `ledger.md`, section 11]. No script holds that rule: the
  ticket tool takes `approved` for any ticket that says it needs no yes (R13).
- One orchestrator session. Its context was cut and summarized many times, and each summary loses detail; its
  helper scripts lived outside the repository until they were stored under `tools/` beside this file (TLS-256
  proposes them as tools) [V].
- One machine of four cores (point 2). The owner as the only one who approves: by design.
- The push hook on one machine as the only gate before `dev` (point 7).

**13. What cannot be seen.** The week's allowance: only the owner's `/usage` shows it [U for a session]. Which
model played a stored game: the game's files do not say (`player-models.md`) [V]. What one ticket cost, without
the audit's own script [V]. An emulator outside the locks, a cloud session that has stalled, the disk's free
space: each was noticed only when something failed [V].

**14. Interfaces that differ.** The owner's yes has four forms: a ticket's field, a queue entry's field with a
fingerprint, an entry of the authorized list, and the spending approval [V]. The ticket tool takes
`documentation` as an owner team and refuses `docs`, which is the lens team's name [V]. One stored round's
description names slot 1 where its record names slot 3 (stored, and kept as it is) [V].

**15. Documents that were incomplete.** Reviewers and QA found, again and again, a document that said more than
the script does (DOC-028, DOC-031, DOC-037 are three of them) [V]. The how-to guides name each operation for
which no way back is defined in the repository; there are several [V: `docs/ops/how-to/`]. Until the last day
no document said how a whole cycle of rounds runs with the new queue (now `agents/teams/README.md`, "The
cycle") [V].

## 3. What only the whole system shows

1. **The orchestrator's context is the first cost, not any team's.** The work of one team is cheap beside the
   one session that starts, reads and records all of it. Shorter sessions that start from the handoff, and
   helpers that live in the repository, save more than any saving inside a team (R1, R7).
2. **Shared files set the pace, not the number of coders.** Three coders at once helps only while their tickets
   name different files. 31 of the 70 open tickets name at least one of the same two files (R2, R3).
3. **A verdict's life is as long as its files stay still.** Merging in an order that keeps shared files for the
   end of a batch saves second looks (R2, and the order of work in a batch).
4. **The machines read `dev`, so the form of the settings is an interface between the orchestrator and every
   machine.** Changing it in one step locks the machines out of the landing that brings it (R4).
5. **Two doors to the same room.** Two ways to start players, four forms of a yes: each new rule has to be
   built and checked in every one of them, and each difference is a gap (R11, R12).
6. **What was never run cannot be called safe.** A players' job through the queue, a game under a token bound,
   an end at a Badge, the new interviewer: all are tested with stand-in files only. The first real run has to
   be small and read before the rest starts (R11).
7. **A rule that only its user applies drifts.** The owner's rule for follow-up tickets stood in the ledger; the
   orchestrator worked from a shorter form of it ("changes no rule") and judged each ticket itself. A second
   reader with the rule's own words found twelve approvals that it did not cover. The same can happen to every
   rule that no script and no second party holds (R13).

## 4. Recommendations

Each row: the teams it touches; what it depends on; what it should bring; its risk; whether the owner must
say yes; where it stands in the order; the way back; how it is checked.

| | R1. The audit's helpers become tools of the repository (TLS-256) |
|---|---|
| Teams | engineering [G-ENG, L-TLS], the orchestrator [G-ORC]; every team that builds |
| Depends on | nothing |
| Brings | the next orchestrator starts with the scripts that ran a wave of tickets, merged a worktree as one commit and ran QA in batches, and does not write them again |
| Risk | they were written for one session's paths; without tests they rot |
| Owner | yes: the folder gets its checks in the gate's table, which the owner's rule for follow-ups says is asked first (`owner-questions-4.md`, point 69) |
| Order | first, once the owner has answered point 69 |
| Way back | remove the files: nothing else reads them |
| Checked by | their own tests, and one ticket taken from start to close with them |

| | R2. `tests/tools_check.py` is split by what it tests |
|---|---|
| Teams | engineering [L-TLS], QA [G-QA]; every tool ticket |
| Depends on | the gate's table (`agents/config/test-routing.yaml`) names the check: its change needs a second party's word |
| Brings | tool tickets on different parts can be built side by side; a ticket runs the tests of its part |
| Risk | a test lost in the move; the gate asking for less than before |
| Owner | yes: the split changes a check's own test file and the gate's table, and a follow-up that changes a check or the push gate waits for the owner (`CLAUDE.md`, "Who decides"; O29) |
| Order | after R1 and the owner's yes, before the next large batch of tool tickets |
| Way back | revert the commit: it moves tests and changes no tool |
| Checked by | the same number of tests before and after; for a sample of changes the gate asks the same checks or more |

| | R3. The builder writes the documents of a small change |
|---|---|
| Teams | documents [G-DOC, L-DOC], every builder, the reviewer |
| Depends on | the owner's answer (`owner-questions-4.md`, point 60): it changes the owner's rule O75 |
| Brings | two fewer agents for a change of one paragraph; documents no longer hold merges back |
| Risk | a builder's documents say more than its code: the reviewer must compare each sentence with the script |
| Owner | yes |
| Order | after the owner's answer; with R2 |
| Way back | the rule as it is today (one writer a batch) |
| Checked by | the next ten tickets: agents for each ticket, and how many document faults the reviewer finds |

| | R4. A change of the settings' form lands in two steps |
|---|---|
| Teams | engineering [S-QUEUE, S-APPROVAL], the machines' caretakers [G-CARE, S-CLOUD] |
| Depends on | nothing; it is a way of working |
| Brings | check machines stay usable for the landing that changes the form: first the scripts that read both forms, then the settings |
| Risk | two forms alive for one landing |
| Owner | no, unless what an approval covers changes with it |
| Order | at the next such change |
| Way back | not needed: nothing is built |
| Checked by | a test in which a script of the older form reads the queue of the newer one |

| | R5. Worktrees are removed when their ticket closes, and a launch looks at the disk first |
|---|---|
| Teams | engineering [S-WORKTREE], the orchestrator [G-ORC] |
| Depends on | TLS-255 (proposed) for the script's part |
| Brings | no full disk in the middle of a batch |
| Risk | a worktree removed while its branch holds work that is not merged: the script must refuse that |
| Owner | yes for the script's part: TLS-255 adds a refusal to the worktree script, is proposed, and is one of the tickets of point 69 (`owner-questions-4.md`). Removing a closed ticket's worktree by hand needs no yes |
| Order | the removing at each close, from the start; the script's part with R1, once the owner has answered point 69 |
| Way back | none needed |
| Checked by | the script's tests; the disk's free space in each batch's record |

| | R6. The seats that only read get their lists of tools (TLS-181) |
|---|---|
| Teams | every lead and research seat [G-BAL, G-PX, G-ART, G-ENG], the reviewer and QA |
| Depends on | the owner's yes is given (O45); the research seats' lists must hold the web tools |
| Brings | a reading agent cannot write, start a session or run a paid command, by its seat and not only by its brief |
| Risk | a seat loses a tool its work needs |
| Owner | given (O45) |
| Order | before the first agent of a round is started |
| Way back | the role files as they are today |
| Checked by | each such seat started once from the orchestrator's own session, as the owner chose; no cloud session |

| | R7. The next work runs in phases, each in a session that starts from the handoff |
|---|---|
| Teams | the orchestrator [G-ORC] |
| Depends on | the handoff and `docs/NEXT_SESSION.md` being current at each phase's end |
| Brings | the largest single cost (point 10) falls: a short context costs less for every turn |
| Risk | a detail that is in no file is lost between sessions: every decision goes into a file before a phase ends |
| Owner | the owner starts each session: their choice |
| Order | from the next session on |
| Way back | one long session, as in the audit |
| Checked by | the orchestrator's share of a session's tokens, from `agents/orchestrator/agent_cost.py` |

| | R8. What cannot be seen today is recorded |
|---|---|
| Teams | engineering [S-COST, S-ROUND, S-PLAYERS], player experience [G-PX] |
| Depends on | for the game's model: the owner's yes for the players' launcher, as for TLS-133 |
| Brings | a ticket's cost in its own field; a stored game that names its model and effort; a look at each cloud machine five minutes after its start |
| Risk | small |
| Owner | yes for the launcher; no for the rest |
| Order | the ticket's cost with R1; the game's model before the first play test |
| Way back | revert; nothing stored changes |
| Checked by | a closed ticket whose field holds its cost; a stand-in game whose facts name the model |

| | R9. The open gaps in who may start what |
|---|---|
| Teams | engineering [S-GATE, S-QUEUE, S-APPROVAL], the owner |
| Depends on | TLS-239 and TLS-242 are approved and wait for the owner's answer to point 70; TLS-243, TLS-228 and TLS-251 wait for the owner (`owner-questions-4.md`, points 55, 52 and 56) |
| Brings | a yes that cannot be copied to another entry; a players' job tied to its settings; the page writer under a guard |
| Risk | each touches a guarded file: a second party's word at the push |
| Owner | yes for all five: TLS-239 and TLS-242 under point 70; TLS-243, TLS-228 and TLS-251 under points 55, 52 and 56 |
| Order | TLS-239 and TLS-243 before the first play test; the others with the next tool batch |
| Way back | revert each commit; the gate then asks as before |
| Checked by | each ticket's tests, which fail on the script as it is today |

| | R10. Play checks are proven steady before they guard anything |
|---|---|
| Teams | engineering [S-PLAY, S-MCP], QA [G-QA] |
| Depends on | TLS-245 (approved). TLS-246, the first of the two, was built and closed on Dec 31, when its fault stopped the last landing's run |
| Brings | a red check means a fault, not chance |
| Risk | twenty runs of a play check take the machine for a long time |
| Owner | no |
| Order | before the next change of the play tools |
| Way back | none needed |
| Checked by | twenty runs in a row without a failure, recorded with the ticket |

| | R11. Before the first play test, and one way to start players after it |
|---|---|
| Teams | player experience [G-PX, S-PLAYERS, S-ROUND], engineering [S-QUEUE], the caretakers [G-CARE], the owner |
| Depends on | the last landing on `dev`; the owner's held tickets (O84); TLS-263 and TLS-264 (O94), and TLS-269, which the orchestrator put with them; the owner's answers to points 10, 50, 53, 54 and 55, on which the request depends (`owner-questions-4.md`, point 64); the owner's yes for the round (`player-round-request.md`) |
| Brings | the first real run of everything that was tried with stand-ins only, on ONE machine first; then a choice between the two ways to start players, from what was measured |
| Risk | tokens; a fault in a path that never ran. The staged start bounds both |
| Owner | yes: every play test, and the choice of the one way |
| Order | after the first batch of game changes is built |
| Way back | a play test changes nothing in the game; tokens spent stay spent. No command stops player sessions that a dead launcher left running: that procedure is missing in the repository |
| Checked by | the request's own list of what counts as success and as failure |

| | R12. One form for the owner's yes |
|---|---|
| Teams | engineering [S-TICKETS, S-QUEUE, S-APPROVAL], the owner |
| Depends on | R11's choice; R9 |
| Brings | one record of a yes (who, when, the words, until when, for exactly what), read by the ticket tool, the queue and the play line alike |
| Risk | it touches everything that approves paid work: a design ticket first, shown to the owner, before any code |
| Owner | yes |
| Order | last |
| Way back | the four forms as they are |
| Checked by | the design's review by the owner; then each script's own tests |

| | R13. A second reader, or a script, for the rule on follow-up tickets |
|---|---|
| Teams | the orchestrator [G-ORC], engineering [S-TICKETS], the owner |
| Depends on | the owner's answers to points 67 and 69 to 71 (`owner-questions-4.md`) |
| Brings | a follow-up whose files stand under one of the gate's guards is approved only with the owner's recorded yes, or with a reviewer's line that classes it a repair; the rule's own words stand where the orchestrator approves (the teams' guide), not only in the ledger |
| Risk | it is itself a new refusal of a tool, so it waits for the owner; a reviewer's line for each repair costs a few thousand tokens a ticket [E] |
| Owner | yes |
| Order | with the first tool tickets built after the owner's answers; until then the orchestrator asks a reviewer for the class of every follow-up under a guard before it approves one |
| Way back | take the refusal out: the tool approves as it does today |
| Checked by | tests in a made-up tickets folder: a guarded follow-up with neither line is refused; the audit's twelve cases as examples |

## 5. The order, with what waits for what

```mermaid
flowchart TD
  L[The audit's last landing on dev] --> R1[R1 helpers as tools]
  O69[The owner's answer to point 69] --> R1
  O69 --> R5["R5 the worktree script's part (removing a closed ticket's worktree waits for nothing)"]
  L --> R6[R6 tool lists for reading seats]
  R1 --> R2["R2 split the tools' test file, on the owner's yes"]
  R6 --> I[The first idea round]
  L --> H["The owner's held tickets: TLS-156 and TLS-163"]
  L --> R10["R10 the play checks proven steady (TLS-245)"]
  H --> N["TLS-263 and TLS-264, and TLS-269 with them"]
  R10 --> N
  I --> B[The owner's picks are built]
  O64["The owner's answers to points 10, 50, 53, 54 and 55"] --> P[R11 the first small play test]
  N --> P
  B --> P
  R9a["R9 TLS-239 and TLS-243, each on the owner's yes"] --> P
  R8["R8 a game records its model, the launcher's part on the owner's yes"] --> P
  P --> W[R11 one way to start players]
  W --> R12[R12 one form of the owner's yes]
  R2 --> T[The next large batch of tool tickets]
  T --- IN["Built in that batch, each on the owner's yes: R9 TLS-242, TLS-228 and TLS-251"]
  O71["The owner's answers to points 67 and 69 to 71"] --> R13["R13 a second reader for follow-ups, with the first tool tickets after the answers"]
  Q[The owner's answer to point 60] --> R3["R3 small documents by the builder, from then on"]
```

R4 and R7 are ways of working: they wait for no ticket and no answer (R7 asks that the handoff and the prompt are
current at each phase's end). R10 is one approved ticket, TLS-245, and comes before TLS-263, which changes the
play tools and their check; it can be built beside TLS-156 and TLS-163, for the three share no file. The third of
the owner's held tickets, TLS-136, is built with the simulator's next change, whenever that is. The rest of R9 is
built in the next tool batch, each ticket on the owner's yes; the batch itself does not wait for it (the line
without an arrow). What the owner must answer, and in which point, is in `owner-questions-4.md`.

## 6. What this page leaves open

- It does not rank the game's own work: that is the next session's (`docs/NEXT_SESSION.md`).
- How much of the week's allowance a round takes is not known [U]; the first small play test measures it.
- The numbers of section 1 are this session's own counts. No bill and no reading of the account was used.
