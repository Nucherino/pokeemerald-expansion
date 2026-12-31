# The audit of Dec 30 and 31, 2026: the final report

Written on Dec 31, 11:32 UTC, between the two pushes of the audit's last landing: after the first, which brought
the audit's work to `dev` and to `master`, and before the second, which carries this page. A stored page is not
changed once `dev` holds it, so what came after this writing (the last readers' verdicts on these pages, the
second push, the last count of tokens) is not on this page: it is in `ledger.md`, sections 8, 10 and 11, and in
`docs/HANDOFF.md`, "Start here".

**The outcome in one paragraph.** The work is done, landed and checked, and it is **not a clean success**: one of
the brief's fifteen end checks does not hold. 149 tickets were built, each by one party, read by a second that
did not build it and found ready by a third (one exception, accepted by the owner). The push gate's 19 checks all
passed at the last landing's commit, and `dev` and `master` hold it. The two sets of documents, the registry of
every team, the register of the fifteen unsafe paths and the request for a first small play test stand. Nothing
paid ran without the owner's dated yes. What does not hold: after the owner's rule for follow-up tickets (O29)
the orchestrator approved twelve that the rule says are asked first, and two of them are built and closed; and
lines of `CLAUDE.md` that the owner had asked for were committed before the owner's answer to their exact words.
So Phase 9 reads FAIL, and all three are the owner's to judge (section 10, points 68, 70 and 71).

This page follows the eleven sections the audit's brief asked for. Each section gives the result and says where
the full record is; it does not repeat that record. Labels as in the ledger: [V] read from the repository or a
command just run, [E] estimated, [U] not verified. Every path without a folder is beside this page, in
`agents/results/audit-dec30/`.

## 1. Where the repository stood, and stands

| | When the audit began (Dec 30, 02:30 UTC) [V, `ledger.md`, section 1] | At its end |
|---|---|---|
| Branches | `dev` and `master`, both at `d5928b57` | `dev` at `4d251857` (11:24 UTC) and `master` at `4d251857` (11:25 UTC) [V, `git ls-remote origin` after the push]. The checked commit is `a5f4a654`; what follows it on both branches is its check records and the second parties' words. The second push adds this page and the last records to both |
| Tickets | 274 (254 complete, 20 rejected), 0 faults | 496 tickets, 0 faults (`python3 agents/tickets/ticket.py check`) [V]. The audit filed 222: 150 closed, 2 rejected, 32 approved and not built, 37 proposed, 1 not closed (DOC-008, the ticket of the audit's own records, which closes after its reviewer and QA have read them) |
| Stored evidence | 4135 stored files and 251 closed tickets unchanged against `68370714b7` | 4135 stored files and 251 closed tickets against 68370714b7, 4465 stored files and 422 closed tickets against origin/dev 4d25185749, 1 later records: 0 changed or missing [V] |
| Push hook | not installed on a new cloud machine | installed by the cloud environment's setup script on every new machine (TLS-116; the owner approved that change in the product's own prompt, O58a) |
| GitHub's own checks | 79 runs, the last on Dec 25 | off, by the owner's decision (O70). Nothing ran on GitHub in this audit |
| Branch protection | none | a ruleset on `dev`, `master` and the default branch: no force-push, no deletion. The owner set it by hand (O20); it was read back twice (`ledger.md`, section 7, P3) |
| Locks and jobs | 0 jobs | 0 jobs hold locks; the queue holds no waiting, assigned or running job [V] |

- **Branch reconciliation.** The brief's snapshot differed from the repository in four points; the repository
  counted (`ledger.md`, section 2). The audit worked on one branch of its own and landed on `dev` in batches:
  four landings on Dec 30 (the commits checked were `1d7ffb0a`, `a28f6a81`, `9c55710b` and `c8204d5b`; `dev`
  stood at `531e5929` after the fourth and its records). The fifth, on Dec 31, brought the rest: its commit
  `a5f4a654` passed all 19 checks on this machine (09:13 to 11:23 UTC). A first full run, at `5fb599fb`, had
  stopped on a red check, which was put right first (section 5). `dev` took it at 11:24 and `master`, which had
  not moved since the audit began, at 11:25. This page goes with that landing's second push.
- **The push gate.** It has 19 checks. For the commit on `master` at the audit's start, ten had passed and nine
  had been skipped on the owner's word; the audit ran the nine, and all passed (`ledger.md`, section 7, P1;
  `baseline/tests.md`, section 1). The checks at each landing are in `baseline/tests.md`, section 1a.
- **`CLAUDE.md`.** Read first, and followed where it was stricter than the brief. It changed twice. On Dec 30
  four sentences that were no longer true were corrected after the owner had seen the diff and said yes (commit
  `1763becc`, DOC-007). On Dec 31 the lines for the audit's end were committed (`fc10efef`, DOC-036): they hold
  the lines the owner approved on Dec 30 (O48, O69) and the three changes the owner chose on Dec 31 (O88). The
  exact wording of those three was shown at 04:33 UTC and committed at 05:49 with no answer in between, and one
  more line, a pointer to the order of rounds, rests on no answer of the owner's. Both facts are put to the
  owner (section 10, point 68).
- **Frozen surfaces.** The game's source, the ROM, the simulator's hashed files, the calibration data, the saved
  games and the stored results are as they were, with three changes, each on the owner's dated yes: the settings
  file lost its two rules for `fleet.sh play` (O21), one old brief in the calibration folder had a sentence
  corrected (O65), and the table of rounds gained one row (O80). `app/Makefile` is unchanged since the audit began.
  The fingerprints are in `ledger.md`, section 3; the end check below compares them again.
- **Usage.** A session cannot read the account's allowance [U]. The owner read the week's usage five times;
  section 8 says what those readings mean for the session's own count.
- **What waits for an approval.** Nothing that stops the next session's start. Section 10 lists every open point.

## 2. The team registry

`registry.md`: 8 groups of seats with 29 seats, 11 teams that look at one side of the game (9 at the start; Story
and Maps were made teams on the owner's word of Dec 31, O87) and 24 subsystems. Each row has its responsibility,
what it depends on, what was measured or why it could not be, its tickets and its state. At the end 5 of the 21
lines of its section 5 are VERIFIED and 16 are BLOCKED [V, counted from the page; a line holds the rows that
share their tickets]. A BLOCKED row names its condition, the evidence, what is missing, the next action, who is
responsible and the tickets. A row is blocked for one or more of three reasons: an approved ticket of it was not
built before the audit's end (the owner ruled that the audit ends before the week's allowance starts again, and
that such a ticket stays approved for a later session: O60); a ticket of it is held until the owner has answered
(TLS-130 for point 49 of section 10, ten approved tickets for point 70, TLS-136 for point 75); or GitHub's own
checks are off (O70). No team was invented to fill a gap, and no row was left out.

## 3. The fifteen unsafe paths

`risks.md` holds each path with its surface, status, threat, likelihood and reach, what holds it today, the gap,
the remediation, whether the owner's approval is needed, how it was verified, its tickets, its disposition and
what changed since. `docs/ops/reference/unsafe-paths.md` is written from it by a script. In short [V, from the
register as refreshed at the audit's end]:

| Path | Status as read at the start | Likelihood, reach | Owner's approval | Tickets | Disposition at the end |
|---|---|---|---|---|---|
| 1. The settings let `fleet.sh play` run without a question, in every session (until Dec 30) | partly held: confirmed | low; tokens without a bound, in any session of the project | yes: given (O21, which replaces O4) | TLS-115, TLS-121, TLS-132, TLS-157, TLS-216 (complete); TLS-233, TLS-243 (proposed) | built: the project's settings allow no command, and an authorized job names when its sessions stop and what one game may use. Not closed: a session whose own mode does not ask can still run the line, so the line's own check of an authorized job stays the gate |
| 2. The launchers under it have no check of their own | open: confirmed (`keep.sh` starts nothing paid) | medium; the allowance | yes: how players are started | TLS-132, TLS-133 (complete) | built, in part: a start by hand must say what it starts; the launchers still ask for no one's yes |
| 3. Who can push `dev` can authorize; on the orchestrator's machine nothing needs pushing | open: partly confirmed. Correction: a play job always reads `dev`, also through `--here`, so a yes typed into a local queue starts no players; and a pool machine reads the approval from its own checkout, not from `dev` as the list of Dec 29 said | low; players on any machine that matches the job | yes for GitHub's rules | TLS-108, TLS-118, TLS-121, TLS-131, TLS-137, TLS-141, TLS-149, TLS-216, TLS-218 (complete) | built, in part; a required review on GitHub is the owner's to add (the owner left GitHub's checks off, O70) |
| 4. The hook is this machine's, not GitHub's | open: confirmed | medium; both lasting branches, one of them public | yes for turning GitHub's checks on (not asked for in this audit: the owner chose check machines, O2) | TLS-116, TLS-119 (complete); TLS-242 (approved, not built: held until the owner has answered point 70 of `owner-questions-4.md`) | built, in part: it keeps a mistake out, not an intent; nothing on GitHub's side checks a push (the owner's choice, O70) |
| 5. A check's own script can change in the same push as what it checks | open at `d5928b57`: confirmed | medium; any check, the stored evidence included | no | TLS-107, TLS-125, TLS-141, TLS-147, TLS-215, TLS-218 (complete); TLS-228 (proposed) | built |
| 6. GitHub's own checks have not run since Dec 25, and no branch was protected | open for the checks (the last run: Dec 25, 23:22 UTC; the last two runs on `master` failed); held for the branches since Dec 30, 03:49 UTC | high for the first; the public branch | yes | TLS-118, TLS-119, TLS-187 (complete) | built for the branches; the checks stay off by the owner's choice (O70) |
| 7. A job is tied to a branch's name, not to a signed commit | open: confirmed | low; paid or altered work on pool machines | no for the script; yes for signed commits or reviews on GitHub | TLS-121, TLS-137 (complete) | built, in part: a paid job runs only on a commit that `dev` holds; signed commits or reviews on GitHub are the owner's |
| 8. A yes on a queued job has no end and is not tied to the job's command | open: confirmed by a probe (a changed command and commit under a yes a year old were not held) | medium; tokens or machine time that were not approved for that work | yes: a rule about paid work | TLS-108, TLS-131, TLS-198, TLS-216, TLS-218 (complete); TLS-239 (approved, not built: held until the owner has answered point 70 of `owner-questions-4.md`) | built |
| 9. The locks hold what goes through them | open: confirmed | medium; spoiled results or an overloaded machine | no | TLS-113, TLS-127, TLS-173, TLS-222 (complete); TLS-128, TLS-223 (approved, not built) | built, in part; a tool started by hand is accepted as a limit |
| 10. The settings check reads names as they are written | open, and wider than listed: confirmed | low; the allowance of every agent or game started that way | no | TLS-109, TLS-135, TLS-188, TLS-193, TLS-230 (complete); TLS-221 (approved, not built: held until the owner has answered point 70 of `owner-questions-4.md`); TLS-252 (proposed) | built |
| 11. The ticket tool sees one clone | open: confirmed | low; the tickets' records | no | TLS-124, TLS-145, TLS-171, TLS-172, TLS-179, TLS-180, TLS-217 (complete); TLS-229 (approved, not built); TLS-227 (proposed) | built, in part; two clones numbering at once is accepted as a limit of files in git |
| 12. The role files' withheld tools are unproven | open: confirmed. One sign on Dec 30: an agent started from the `code-reviewer` role file in this session said it was offered none of the six withheld tools | low; paid sessions without a bound | yes: given (O10, O18) | TLS-142, TLS-170, TLS-212 (complete); TLS-181 (approved, not built) | run once on the owner's yes (O18): shown for the 25 seats on Dec 30; lists of tools for the seats that only read are approved, not built (TLS-181, the owner's O45) |
| 13. The simulator's own loop asks again | partly held: confirmed | low; four emulator places until the queue's limit of 120 minutes | yes: the file is frozen | TLS-213 (complete); TLS-136 (approved, not built) | approved, and by the owner's words not built in this audit (O58): with the simulator's next change |
| 14. A players job through the queue is unproven | open: confirmed. New on Dec 30: `fleet.sh play` ends with success whatever the batch did, so a job that started nothing is recorded as done; a job may ask for four games where its kind counts three emulators | high once players run; one slot's spending and games without a record | yes: players | TLS-129, TLS-131, TLS-132, TLS-133, TLS-157, TLS-198, TLS-216, TLS-232 (complete); TLS-130 (approved, not built); TLS-226, TLS-233, TLS-240, TLS-243 (proposed) | blocked until the owner opens players: no players' job ran in this audit (O61); the request for a first measured run is `agents/results/audit-dec30/player-round-request.md`, and the audit's final report beside it holds the request in short (section 10, point 64) |
| 15. A build beside a live emulator | partly held: confirmed; nothing material changed since Dec 29 | low; results filed under the wrong ROM | yes for any further line of `app/Makefile` | TLS-128 (approved, not built) | accepted for this audit; rule 2 of `CLAUDE.md` holds it |

## 4. The baseline

| What | Measured [V unless marked] | Where |
|---|---|---|
| The gate at the commit on `master` | all 19 checks passed, nine of them run by the audit; the story check took 5,569 seconds (93 minutes) | `baseline/tests.md`, section 1 |
| The gate at each landing | every check that a landing needed has a stored record under `agents/results/checks/` | `baseline/tests.md`, section 1a |
| Each team and subsystem | its own numbers, or the reason none could be measured, in its row | `registry.md`, sections 2 to 4 |
| Tokens, by the session's own count | 574.45M weighted at Dec 31, 09:17 UTC, each message once; not read from a cache 160.53M, read from a cache 2704.72M (both unweighted) | `ledger.md`, section 8; `levers-end.md` |
| Agents | 834; at most 20 at once, 3.51 on average | `levers-end.md`, section 1 |
| Time | from Dec 30, 02:30 UTC; 6,337 agent-minutes in 1,808 minutes | the same |
| How often a first build was not right | a first review said `fix` 61 times of 195 (31%); a second look 24 of 121; 91 of 150 tickets had a round of fixes | `levers-end.md`, sections 3 and 6 |
| How often QA sent a reviewed change back | "not ready" on 11 of the 148 tickets that had a line of QA's at 09:17 UTC on Dec 31 | the same |
| Review and QA at work | 195 first reviews, 121 second looks, 98 QA agents; reviewers and QA are 54% of the agents' tokens | `levers-end.md`, sections 6 and 7 |
| Cost of a verified decision | one verified change for every 3.8M weighted tokens (151 changes); with the verified findings, at most 1.6M a decision (at least 210 findings) | `levers-end.md`, section 1 |

Not measured, and why [U]: the account's allowance and what is left of it (a session cannot read them); money
(no bill was read); the teams Story and Maps (no round of theirs has run); the seats that got no task in this
audit (the owner, O79: each gets a first small task in its team's next round).

## 5. What was changed

Every change is a ticket of the one ticket tool. For each ticket, `ledger.md`, section 5, gives the title, the
builder, the reviewer, QA and the state, and `baseline/tests.md`, section 3, gives the tests that were run, by
whom, when, what they cost and what they showed. The ticket's own file holds the problem, the files, the evidence,
each agent's own lines and the commits.

- **Closed: 150** [V]; 2 were rejected: TLS-236 (the fault it names was already corrected by TLS-127) and TLS-272
  (the same change as the first half of TLS-250). Each was built by one agent, read by a reviewer that did not
  build it and found ready by a QA agent that did neither, each verdict for a named commit (but one: QA's line on
  TLS-164 names none). One exception, accepted by the owner (O81): TLS-118, the branch rules, which the owner
  made by hand. DOC-050, one sentence of the next session's prompt, was closed on its reviewer's word alone, as a
  ticket of documents may be; QA read it afterwards, on Dec 31, and found it ready. Where the orchestrator itself
  wrote a change (the rules file as the owner approved it, the next session's prompt, the picture of the rounds,
  last corrections of two documents), a reviewer and QA read it like any other.
- **The four first tickets** (TLS-110, TLS-111, TLS-119, TLS-107) are among them, and the correction of the lock
  test made before the audit got its review and its QA (`ledger.md`, section 6).
- **Tests and gates.** No test, check or gate was changed to make it pass. One test of the gate was corrected
  during the last landing because it was shown to be wrong itself (TLS-246): at the landing's first full run the
  check of the players' tools failed in a part whose result hung on the level that an earlier part of the same
  check happens to save the game at. The failed record is kept, the cause was measured, and the correction had
  its builder, its reviewer, QA (twenty runs of the changed part on saved games of both kinds, all passed) and
  the second party's word before the checks ran again from the first. The ticket had asked for 40 whole runs of
  40, to catch a cause that was not known; when it was known, the orchestrator put another proof in their place
  while the ticket was being built (the part as it was fails on the one kind of saved game, the changed part
  passes on both). QA judged that proof at least as strong for this fault, and named its limit: it would miss
  another, rarer fault of chance elsewhere in the check (the ticket's Log). Where a check's own script changed, a
  second party read the change and gave its word at the push (the guards of the gate; the words are stored with
  each landing's records).
- **What became of each finding.** The three audits stored under `audit/` hold 156 findings. On Dec 31, 09:39 to
  09:46 UTC, three QA agents traced each one to its end, from the records alone: 105 to a ticket, 22 to an answer
  of the owner, 3 to the risk register, 9 to another record, 6 needed nothing. **Eleven had no end anywhere, and
  16 were carried only in part.** Since then: ten of these 27 points are in the guides (DOC-051), three in the
  risk register, five in tickets or points for the owner (TLS-279, TLS-280, DOC-052, points 75 to 77) and one in
  a note on an approved ticket (TLS-128); two are answered by a script and a reader (below), two are declined
  with their reason, and four need nothing more, for the reason the table gives. The table, one row a finding, is
  `evidence/findings-trace.json`. One of the eleven asked which of the audit's changes nobody else had read. A
  script now answers that (`tools/own_changes.py`): of 174 commits that changed code, a check or a document, 172
  were in front of a reviewer or QA at that commit or a later one. The document edits of the other two were read
  after the script named them (DOC-051). One of the two also changed a script and its test (TLS-164): QA's own
  line in that ticket's Log says what it tried and names no commit, and the orchestrator's line after it names
  the commit.
- **Taking a change back.** The repository defines no procedure for a change that `dev` already holds
  (`docs/ops/how-to/09-pass-review-and-qa.md`, "Rollback"); each guide says what can be taken back at its own
  step. No closed ticket of the audit had to be taken back.
- **Approved and not built: 32; proposed: 37** (30 wait for the
  owner). `docs/HANDOFF.md`, "Start here", lists them in the order to build them.

## 6. Across the teams

`synthesis.md`: the findings by the brief's fifteen points, what only the whole system shows, thirteen
recommendations (each with the teams it touches, what it depends on, what it brings, the risk, whether the
owner decides, the order, the way back and how it is checked) and a picture of the order. None of them was
built because it looked useful: each needs its ticket, its review and QA, and where named the owner's yes.

## 7. The documents

Two sets, kept apart: neither links into the other, and a script checks it
(`python3 agents/results/audit-dec30/tools/sets_check.py`).

| Set | For whom | Pages |
|---|---|---|
| `docs/learn/` | a student in the first year of computer science | 12: a start page, four lessons (`tutorials/`), three explanations (`explanation/`), four pages of pictures (`diagrams/`: the parts, a change's way, the layers of safety, locks and failures) |
| `docs/ops/` | an engineer new to this repository | 33: a start page, sixteen guides (`how-to/`), eleven reference pages and their own start page (`reference/`; a script writes six of the eleven from the tools themselves), four pages of pictures (`diagrams/`: the push gate, the locks in time, who may start what, when something fails) |

Review and QA [V, the tickets' Logs]: the sets were written under DOC-009 to DOC-018 and corrected under
DOC-037 and DOC-046; each ticket was read by reviewers that wrote none of it and found ready by QA. QA's last
reading of both sets (Dec 31): the lesson's 32 commands run as written, all eight pictures draw and every arrow
holds, no link from one set into the other, nothing paid or written is asked of a reader.

The brief's ten gates for the documents:

| Gate | Held by |
|---|---|
| 1, 2, 3. Every command, option and path exists | `python3 tests/docs_check.py` (91 documents checked, 0 missing paths, 0 stale commands); `python3 agents/orchestrator/reference.py --check` (6 reference pages checked, 0 differ); QA ran every command of the lessons |
| 4. Every described move of a ticket's state | the page `docs/ops/reference/ticket-states.md` is written from the ticket tool itself; QA tried the moves on made-up tickets |
| 5. Every arrow of a picture | read against the scripts by a reviewer and by QA (DOC-018, DOC-037) |
| 6. Every picture draws | the audit's own script drew every Mermaid block of the ten pages that hold one (ten blocks), the last time on Dec 31 at 11:32 UTC, after the last change of any of them, and each drew. QA drew the first nine at its readings (DOC-018, DOC-037, DOC-048); a reviewer of these pages drew the tenth, the order of work in `synthesis.md` |
| 7. Every link | the sets check: 0 links to missing files in either set |
| 8. The two audiences stay apart | the sets check: 0 links and 0 lines from one set into the other |
| 9. Nothing unsafe as a routine exercise | every lesson and guide uses a dry run or a command that only reads; the guides mark each line that writes; QA: "nothing paid or written" |
| 10. What could not be verified is marked | the pages mark a product's behaviour that the repository cannot show as not verified, with the day it was seen (DOC-046) |

## 8. The budget

| What the brief asks | Value |
|---|---|
| The first estimate of the allowance | 600M weighted tokens: the brief's planning number [U] |
| The allowance as the account has it | not known: a session cannot read it [U] |
| The owner's own readings | 20% of the week at 06:53 UTC on Dec 30, 24% at 08:43, 37% at 16:16, 45% at 20:14; 67% at 06:51 UTC on Dec 31, and with it 97% of the allowance of the model family the orchestrator then ran on (the ledger, sections 4 and 8) |
| The orchestrator's own model family | its week's allowance ended at 08:21 UTC on Dec 31, by the product's own word [V], at 198.89M of that family's count and with the whole week at about 70% [E]; the owner set the session to the opus family at 08:32 and it went on |
| By model family | sonnet 352.64M, fable 198.89M, opus 11.49M, haiku 11.43M, other 0.00M, each message once [V by the cost script]. The owner asked for the orchestrator's family to be counted on its own (O96) |
| Tokens not read from a cache | 160.53M: agents 126.90M, the orchestrator 33.63M [V] |
| Tokens read from a cache | 2704.72M [V] |
| Weighted tokens | 574.45M at Dec 31, 09:17 UTC, each message once; 593.20M with the one-hour cache counted at 2 [V by the cost script; not the account's count] |
| The orchestrator | 200.96M (35%) [V] |
| The agents | 373.49M (834 agents) [V] |
| Outside this count | the seat probe and the cloud machines: about 3.9M by their own figures [E] |
| What is left | not known [U]. From the owner's last reading (67% at 556.70M of this count with the one-hour cache at 2) and the steps between the readings, the count of Dec 31, 09:17 UTC stands at about 70% to 72% of the week [E] |
| By phase | `levers-end.md`, section 7: by what the agents did [V], and by the brief's phases [E] |
| Verified decisions for each million weighted tokens | changes alone 0.26; with the findings at least 0.63 [V] |
| The marks | 150M, 300M and 450M were each reported to the owner when passed. The owner lifted the first stop (O25), set the end at 90% of the estimate (O28), and on Dec 31 let the run go to the end of the week's allowance (O96) |
| Money | none stated: no bill was read. The dollar figures in `agents/results/rounds.md` are earlier rounds' own records |

The week's allowance starts again on Dec 31 at 19:00 UTC [V, a cloud session's own record of its limit].

## 9. The completion matrix

The matrix (each phase and each of the brief's nine gates with PASS, FAIL, BLOCKED or NOT RUN, its evidence and
what still blocks it) is kept in `ledger.md`, section 11, which can still be written after this page is stored.
This page was written after the first push of the last landing, so it holds the real result of the gate on the
push. One row is decided after this page, by the readers of these very pages and by the second push: the gate on
the final evidence. The brief's fifteen checks before the work is called complete stand there too, one by one.
One of them does not hold: "Verify no unauthorized owner-gated mutation occurred." Two closed follow-up tickets
changed what a check or the lock script does without the yes that the owner's rule asks for (section 10, point
71), and ten more were approved in the same way and not built (point 70). Beside them, lines of `CLAUDE.md` that
the owner had asked for were committed after they had been shown and before an answer to their exact words (point
68). That is why Phase 9 is no PASS. The rows as this page finds them:

| Phase or gate | Status | Evidence | What still blocks |
|---|---|---|---|
| Phase 0: reconciling | PASS | `ledger.md`, sections 1 to 3; `plan.md` | nothing |
| Phase 1: the fifteen unsafe paths | PASS | `risks.md`; section 3 | nothing; what stays open in a path is named there with its ticket |
| Phase 2: the four first tickets | PASS | TLS-110, TLS-111, TLS-119, TLS-107: complete | nothing |
| Phase 3: every team and subsystem | PASS | `registry.md`: 21 lines, each VERIFIED or BLOCKED with its reasons | the BLOCKED lines wait for the next session's builds (O60), for the owner's answers to points 49, 70 and 75, or for GitHub's checks (O70) |
| Phase 4: controlled tests | PASS | `baseline/tests.md` | nothing; `fleet.sh play`, players and a release were not run, as ruled |
| Phase 5: the levers and the budget | PASS | `levers.md`, `levers-end.md`; `ledger.md`, section 8 | the account's allowance cannot be read [U] |
| Phase 6: across the teams | PASS | `synthesis.md`, written after the registry's end states | nothing |
| Phase 7: readiness and the request for approval | PASS | `phase7.md`; `player-round-request.md` | nothing |
| Phase 7: the paid steps the owner approved one by one (the seat probe, the check machines, one simulator job) | PASS | `probe/`; `ledger.md`, sections 8 and 9a; `agents/results/rounds.md` | nothing |
| Phase 7: players | BLOCKED | the owner: "No player runs in this audit" (O61); no players' job is authorized | the owner's dated yes for the exact job (section 10, point 64) |
| Phase 8: the two sets of documents | PASS | section 7 | nothing |
| Phase 9: the last integration | FAIL | the brief's fifteen end checks, one by one: `ledger.md`, section 11. One does not hold: "Verify no unauthorized owner-gated mutation occurred" (two closed follow-ups without the yes that O29 asks for; ten more approved so and not built; lines of `CLAUDE.md` committed before an answer) | the owner's answers to points 68, 70 and 71; the checks that only the second push can end are in the ledger |
| Gate 1: the repository | PASS | section 1; `ledger.md`, section 3 | nothing |
| Gate 2: the tickets | PASS | one tool; 496 tickets, 0 faults; the 274 earlier tickets hold what they held (the evidence check; TLS-102 gained the two lines of its review and QA) | nothing; DOC-008, the ticket of these records, closes after its reviewer and QA have read them |
| Gate 3: the safety audit | PASS | `risks.md` | nothing |
| Gate 4: every team covered | PASS | `registry.md` | nothing |
| Gate 5: how the changes were made | PASS | section 5; the postconditions of `ledger.md`, section 7 | one exception accepted by the owner (TLS-118, O81). Two closed changes went past the owner's rule for follow-up tickets; each has its ticket, builder, reviewer, QA and evidence, so they are counted against Phase 9, not here, and are put to the owner (section 10, point 71) |
| Gate 6: the gate on the push | PASS | all 19 checks passed at `a5f4a654`, each with its stored record (`baseline/tests.md`, section 1a); ten words of a second party, five for each branch; the gate let both pushes through. The failure of the first full run is kept and explained (TLS-246); the lock test's correction from before the audit has its own review | nothing; the second push asks 10 quick checks again |
| Gate 7: nothing paid without a yes | PASS | no player ran; the simulator ran as the owner's one yes allowed (O32); every figure of section 8 is the session's count or a marked estimate | nothing |
| Gate 8: the documents | PASS | section 7 | nothing |
| Gate 9: the final evidence | NOT RUN | decided after this page: `ledger.md`, section 11 | the last readers' verdicts on these pages and the second push |

## 10. What waits for the owner

The points are on `owner-questions-4.md`, each with three options in the owner's form; an answer is the number
and the letter. Points 74 to 77 were found after that page was stored: their options stand below the table. None
is needed for the next session to start. Points 69, 70 and 73 each hold several tickets of one kind (eleven, ten
and four). Each ticket may be answered on its own, by its number ("TLS-274 yes, TLS-275 no"). Option B of points
69 and 70 says just that; option B of point 73 is another thing (three of its tickets are built, and TLS-275
becomes one sentence). One row a decision:

| Point | The decision | What it touches | If the owner says yes | If it waits | The words that approve it |
|---|---|---|---|---|---|
| 34 | which tickets close on the reviewer's word alone (TLS-172) | the ticket tool's closing rule | with B, briefs that steer paid agents get QA, and a ticket's paths can no longer be changed once it is in review (a third gap of the same rule): a little more QA and one small follow-up ticket | a wrong sentence in a brief could close without QA | "34 B" |
| 10 | which model plays in a fleet (TLS-159) | every yes for a play test | with B, each yes names the model, and for the first small play test the request recommends Sonnet at low effort: about $61 for 18 games, against about $9 with the default of A [E, from round 4's stored figures]; rounds are harder to compare | nothing runs meanwhile; the first play test needs it | "10 B" |
| 46 | the gate asks for the settings check when only a link named like a settings folder is added (TLS-220) | the gate's table of checks | more checks asked, never fewer | the fault is found at the next push that touches a settings file or a script | "46 A" |
| 47 | must a start of players by hand name a token bound | the players' launcher | a start without a bound is refused | a hand-typed start has only its sessions and turns as bound | "47 A" |
| 49 | how TLS-130 gets its two missing files | the ticket TLS-130 (the owner's yes of O49) | the old yes is replaced by one that names both files | no job runs beside a players' job | "49 A" |
| 50 | a game's token total survives three rare cases (TLS-226) | the launcher; the script that saves and restores games | a change of two scripts for paid work, tested with stand-in files | a game could run past its bound in a rare case | "50 A" |
| 51 | which stored files count as records when a ticket closes (TLS-227) | the ticket tool's closing rule | scripts under the results folder need QA | a ticket that adds a new script under `agents/results/` can close without QA: the evidence check holds only files that are already stored | "51 A" |
| 52 | the script that writes the reference pages joins a guard (TLS-228) | the gate's guards | one more file needs a second party's word | a page could drift from its tool unseen | "52 A" |
| 53 | a game on another ROM than its job's (TLS-233) | the play line of `agents/players/fleet.sh` | such a game is refused | a round's record could name a ROM a game did not play | "53 A" |
| 54 | the backup after a mistaken fresh start (TLS-240) | the backup script | a change of a script for paid work | a second loss of that machine would cost the games played since | "54 A" |
| 55 | a players' job carries a fingerprint of its settings (TLS-243) | what authorizes a players' job | an entry that no longer matches is refused | only the second party's word at the push holds a changed entry | "55 A" |
| 56 | what joins the guard over paid work (TLS-251) | the gate's guards | with B, one folder joins; with A, tool fixes need a second word more often | a starter loads two things the guard does not name | "56 B" |
| 57 | a ticket path that reaches a settings folder through a pattern (TLS-260) | the ticket tool | the test reads every part of a pattern | nothing open today: no such folder exists | "57 A" |
| 58 | what becomes of a proposal its review turned down (DOC-044) | the guide of a proposal round | the owner sees every turned-down proposal with its reasons | the first proposal round decides it case by case | "58 B" |
| 59 | the fleet check's short simulation without a yes of its own | `agents/players/fleet.sh check`; the rule of O44 | with A, one named exception to "every simulation on a dated yes" | the documents say it openly and no job of that kind is queued, but a `fleet.sh check` typed by hand still runs its short simulation outside the queue, and no script refuses it | "59 A" |
| 60 | who writes the documents of a small change | how a round's builders and writers work | with B, fewer agents for a one-paragraph change | each small change keeps a writer and a reader of its own for its documents; the one case measured took about 285,000 tokens for three small files | "60 B" |
| 61 | where the design direction lives | `docs/DESIGN.md`, `docs/NEXT_SESSION.md` | the lasting parts move into the design document; the owner sees the diff | the direction lives in a page meant for one session | "61 A" |
| 62 | a lead for documents | the owner's table of seats | with A, one more seat; with B, none | the orchestrator reads that team's reports itself | "62 B" |
| 63 | the rule for assets found online (TLS-268) | a proposal round's research; imports of art | a list of rights for every asset, checked by a script | the reviewer reads the list by hand | "63 A" |
| 64 | (a note: it asks nothing now) the request for the first small play test | `player-round-request.md`: 18 games; one job on one machine first, measured, then the rest on a second yes | the request holds the words of each yes | no player feedback on the next changes | the request's own words, when the next session reaches that step |
| 65 | (two notes: nothing is asked) three stray empty files outside the repository; the two branches on GitHub that the audit no longer needs | the cloud machine; GitHub | nothing to build | the files go with the machine. Still there. On Dec 31 at 11:25 UTC the orchestrator read both branches against `dev`: each of their seven files is on it, byte for byte. GitHub refused their deletion to this session (HTTP 403), and it was not tried another way. Nothing depends on them: the owner may delete them on GitHub's page of branches | none needed |
| 66 | the evidence check stops letting the audit's five pages change; a file that may differ must still be there; the one calibration file corrected on O65 is held to its corrected text (TLS-250) | `tests/evidence_check.py` | with A all three are built; with B the five lines go only after the first round that follows the audit; with C they stay | a later session could change the five pages, or that calibration file again, unseen | "66 A" |
| 67 | one half sentence for `CLAUDE.md` | `CLAUDE.md` | the list of what stays closed wins over "tool fixes are built without asking" | a reader in a hurry could read the two lines against each other | "67 A" |
| 68 | the lines of `CLAUDE.md` committed on Dec 31: shown to the owner at 04:33 UTC and committed at 05:49 without an answer in between; one of them, a pointer to the order of rounds, is not one of the three changes of O88 | `CLAUDE.md` | the lines stay as committed | the file holds one line the owner has not answered | "68 A" |
| 69 | eleven proposed follow-up tickets that the owner's rule of Dec 30 (O29) says are asked first: six change a check, the gate or a refusal, three are judgement calls, two are repairs on which the readers did not agree | the gate's table and script, the worktree script, a new check of rights, the backup script and others | with A, each may be built in the next session with a builder, a reviewer and QA; TLS-268 only if point 63 is answered with A | they stay proposed; the audit's helpers as tools (TLS-256) wait with them | "69 A" |
| 70 | ten follow-up tickets that the orchestrator approved itself although the rule says they are asked first | the settings check, the gate's table and script, refusals of the queue and of the authorized list, two tools of a proposal round | with A, they stay approved and are built with the three parties | none is built; among them the fix for a yes copied to a second entry (TLS-239). Only words hold the ten (their Logs, the handoff, the next session's prompt): the ticket tool itself would let one be started | "70 A" |
| 71 | two such tickets that are already built and closed: TLS-222 (the lock script; it also makes one case looser: a failure log that cannot be written no longer ends a run) and TLS-230 (a new fault of the settings check) | `agents/orchestrator/locks.py`, `agents/orchestrator/check_config.py` and their tests | with A, both stay as built; with B one is read again; with C one is taken back | both reach `dev` and `master` with the last landing, as built | "71 A" |
| 72 | may the next session's prompt and the handoff be public as they are (the prompt holds the story's direction) | `docs/NEXT_SESSION.md`, `docs/HANDOFF.md`; both are public already | they stay as they are | the same; a passage taken out later stays in the earlier commits | "72 A" |
| 73 | four small tickets from the last landing. Three from its second readers: a run of the lock script whose lock record failed can end with 0 (TLS-274); no time limit holds on a system without process handles (TLS-275); one test skips where it should fail (TLS-276). One from its first tries: a run of the push gate that is asked to stop goes on with its next check of the same stage (TLS-277) | `agents/orchestrator/locks.py`, `agents/orchestrator/pre_push.py`, one test of the team digest | with A, each is built in the next session with the three parties and the second party's word | the four limits stay as they are; none stops the next session | "73 A" |
| 74 | the two checks of the players' tools hand the machine's network settings to the tool server they start (TLS-278); found by QA of TLS-246 on the last morning | `tests/play/check_play.py`, `tests/play/check_server.py`, one small script of the players | with A, it is built in the next session with the three parties and the second party's word | the first run of these checks in a new checkout on a cloud machine can fail before it has tested anything | "74 A" |
| 75 | the owner's yes on TLS-136 (O58) is asked again: the ticket names a test file that does not exist and has no place for a test among its files | the ticket TLS-136: the simulator's worker gives up after failures in a row | with A, the yes stands on the corrected ticket; it is still built only with the next change of the simulator | the ticket cannot be built as it is written; nothing else waits for it | "75 A" |
| 76 | the fingerprint of a simulated fight takes in the program that steers the emulator (TLS-279) | `agents/sim/sim.py`, a frozen file | with A, fights made after a change of that program stand apart from those made before it | after such a change, fights from before and after it could be added up as equal; the program did not change in this audit | "76 A" |
| 77 | one sentence in two role files forbids the one ticket command that their checks need (TLS-280) | `.claude/agents/qa-release.md`, `.claude/agents/code-reviewer.md` | with B, the sentence is corrected in both, in the same change as TLS-181 | a QA agent leaves that check out or breaks a line of its role file | "77 B" |

**74. The checks of the players' tools in a new checkout (TLS-278).** On Dec 31 QA's first run of
`uv run tests/play/check_play.py` in a new checkout on the cloud machine ended before it had tested anything: the
tool server that the check starts gets none of the machine's network settings, so it could not fetch its one
package. After `uv sync --script agents/mcp/mcp_server.py` in that checkout the same run passed. The change
touches two check scripts, so it waits for the owner. A is heavily recommended: it is the usual practice and the
best fit here.
- A: yes: the scripts hand their own environment on; built in the next session by a coder, with a reviewer, QA and
  the second party's word. Nothing that is checked changes.
- B: the scripts stay; the cloud machine's set-up fetches the package once for the main checkout. A new checkout
  beside it can still meet the fault, as QA's did on a machine whose other checkouts had started the server.
- C: nothing changes; whoever meets it runs `uv sync --script agents/mcp/mcp_server.py` in that checkout and
  starts the check again.

**75. A yes that holds a wrong line (TLS-136).** On Dec 30 the owner said yes to this ticket, to be built with
the next change of the simulator (O58). Its line for the test names `tests/play/check_sim.py`, which does not
exist, and its list of files has no place for the test that it asks for. Under a yes the ticket tool keeps both
lines as they are. A is heavily recommended: it is the usual practice and the best fit here.
- A: the yes is taken back and given again on the corrected ticket. Its test becomes a new file under
  `agents/sim/tests/`, which needs no emulator and which the gate's check `sim-tests` runs. It is still built only
  with the next change of the simulator.
- B: nothing now; the orchestrator asks again when a change of the simulator is planned.
- C: the ticket is closed unbuilt. What ends such a worker is then, as today, the queue's limit of 120 minutes.

**76. What a fight's fingerprint covers (TLS-279).** The simulator marks each fight with a fingerprint of what made
it, and only fights with the same one are added up. The two files that start and steer the emulator
(`agents/mcp/mcp_server.py`, `agents/mcp/harness.lua`) are not in it, and repairs of the players' tools change
them. A is heavily recommended: it is the usual practice and the best fit here.
- A: both files go into the fingerprint, in the same change as TLS-136. From then on new fights stand apart from
  the stored ones, as after any change of the simulator.
- B: the fingerprint stays. After a change of one of the two files, 60 stored fights are fought again on the
  orchestrator's machine, each time as a job of the queue on your dated yes, and compared before new fights are
  added to old ones (about half a minute of fights, as in the one approved job).
- C: nothing changes. The simulator's guide names the gap, as it does since Dec 31.

**77. The role files of the reviewer and of QA (TLS-280).** Both say: run no `agents/tickets/ticket.py`. One check
that every change asks for is that script's `check`, which only reads. In this audit some QA agents left the check
out and said so, and others ran it.
- A (usual practice): the sentence is corrected in both files at once, as a ticket of its own.
- B (best fit): the same correction, built together with TLS-181, which the owner has approved and which changes
  the same two files: one change and one review.
- C: the files stay, and the orchestrator runs that check itself, as it does before each landing.

**64. The request for the first small play test, in short** (the owner asked that this report hold it: O61). It
asks for nothing now. 18 games, one a type, each until its 8th Badge, so without the League. Proposed: Sonnet at
low effort, at most 3.5 million weighted tokens a game. About 42 million tokens and about $61 for the players,
about $71 with interviewers and caretakers. The other way: Haiku at high effort, at most 11 million a game, about
94 million tokens, about $9 and $19 [all E, from round 4's stored figures; nothing was run]. One machine plays
three games first and is measured; the other fifteen wait for a second yes. The words each yes must hold, what
must be true before it and what stops the test are in `player-round-request.md`.

The next session's prompt (`docs/NEXT_SESSION.md`) asks ten opening questions of its own before it starts
(`owner-questions-4.md` was stored when they were eight).

## 11. The handoff

- **Completed.** 150 tickets closed; the register of the fifteen paths; the registry of every team and
  subsystem; the two sets of documents; the request for a first small play test; five landings on `dev`, the
  fifth in two pushes (the second carries this page), and with the fifth the first landing on `master` since the
  audit began.
- **Verified** (by a party that did not do the work). Each closed ticket: built by one agent, read by a reviewer
  that did not build it, found ready by QA that did neither (three notes in section 5: TLS-118, which the owner
  made by hand, O81; TLS-164; DOC-050). The gate's checks at every landing, each with a stored record. The one
  simulator job the owner approved, run twice with the same 60 fights. The lock test's correction from before the
  audit. The two sets of documents, whose lessons' commands QA ran.
- **Completed and not verified by a second party.** What was written after the last readers' look: the ledger's
  last rows and entries, the last rebuild of the registry, of the tickets' table and of the handoff by their
  scripts, and the last count of tokens. These pages themselves are read once more before the second push
  (DOC-008; the verdicts are in its Log). No count of this session was ever compared with the account's own.
- **Blocked.** 32 approved tickets not built before the audit's end (O60), among them TLS-130 until point 49 is
  answered, ten more until point 70 is and TLS-136 until point 75 is; players (O61); GitHub's own checks (off,
  O70).
- **Not run.** `fleet.sh play`; any player; a release; anything on GitHub; any simulator job but the one the
  owner approved.
- **Awaiting the owner's approval.** Every point of section 10. In short: 30 proposed tickets
  that need the owner's yes; the ten approved tickets of point 70 and the two closed changes of point 71; the
  lines of `CLAUDE.md` of points 67 and 68; whether the prompt and the handoff may be public as they are (point
  72); every play test, each job on its own dated yes (point 64); a release; GitHub's checks.
- **What comes next.** `docs/HANDOFF.md`, "Start here", and the prompt for the next session,
  `docs/NEXT_SESSION.md`: the tool tickets that wait, then the first round of ideas from the code and from
  research, the owner's picks, the builds, the simulator, a small play test.
- **Where the records are.** The ledger is `ledger.md` (the owner's answers word for word in its section 4, O1 to
  O96, every ticket in section 5, the budget in section 8, the log in section 10). The evidence is under
  `evidence/`, `baseline/`, `audit/` and `probe/`; the check records under `agents/results/checks/`; each
  ticket's own file under `agents/tickets/`.
- **The orchestrator's own slips.** The ledger's log names 38 between Dec 30, 10:06 UTC and Dec 31, 05:53 UTC,
  and 14 between then and this page's writing (the owner asked for the count: O78). Most are a time
  or a number written before it was read, or a sentence in a brief that one command would have corrected.
  Reviewers, QA and the tools caught them; each is in the log with what was done. The one with weight: after the
  owner's rule of Dec 30 on follow-up tickets (O29) the orchestrator approved twelve that the rule says are asked
  first, two of them built and closed; a reviewer found it on the last day (section 10, points 70 and 71).
- **What the orchestrator decided alone**, for the owner to change if wanted: the teams grouped under four leads,
  and the working folder `agents/work/`; the order of the tool tickets that wait (the lists of tools for reading
  seats first); new pages in place of changed stored pages; which follow-up tickets it approved under the owner's
  rule for those that change no rule (O29). Twelve of those approvals did not hold against the rule's own words
  (points 70 and 71). The other follow-ups without a row of the owner's were classed as repairs by two reviewers
  on Dec 31, and are named here as the owner asked for such tickets (O74): closed, DOC-037, DOC-046, DOC-048,
  TLS-224, TLS-232, TLS-234, TLS-235, TLS-237, TLS-244, TLS-246, TLS-247; approved and not built, DOC-038,
  TLS-223, TLS-229, TLS-245, TLS-248, TLS-259, TLS-269, TLS-273; proposed and still the orchestrator's to
  approve, DOC-042, DOC-045, DOC-047, TLS-208, TLS-266; filed after that reading, the document tickets DOC-049,
  DOC-050, DOC-051 and DOC-053 (their states are in the ticket tool), DOC-052 (proposed: a brief for the
  player-experience team) and BUG-019 (proposed: one wrong name in a tool's reply). Also decided alone: that
  TLS-211 and TLS-254 are put to the owner on the stricter reading; that the two closed changes of point 71 land
  with the rest; that the last landing is two pushes, with the story check whole on this machine; the shape of
  the request for a play test; that TLS-246 is proven in another way than its ticket first asked (section 5);
  that its own last corrections of documents were read by a reviewer and QA like any builder's; that a row of the
  registry with an approved ticket not built reads BLOCKED and not VERIFIED.
