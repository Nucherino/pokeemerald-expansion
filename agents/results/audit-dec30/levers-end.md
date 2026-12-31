# The audit of Dec 30 and 31: the measure and the five levers, at the audit's end

`levers.md` beside this page holds the same report as of Dec 30, 11:55 UTC. It stays as the landing put it on
`dev`: a stored file is not changed once `dev` holds it. This page is its end state, written on Dec 31, 07:58 UTC.

Labels as in the ledger: [V] read from the session's own records or a command just run, [E] estimated, [U] not
verified. Where the numbers come from: `evidence/levers-end.json` beside this page (the audit's own script read
every agent's transcript, the workflows' stored results, the tickets' Logs and the check records up to
Dec 31, 07:58 UTC); the ticket tool; the cost rows and the decision rows of `ledger.md`, section 8.

## 1. The measure

`verified decisions / (weighted tokens / 1,000,000)`. The weights and the two kinds of decision (a verified
change, a verified finding) are as `levers.md`, section 1, and `ledger.md`, section 8, give them.

| What the brief asks to track | At the audit's end | Source |
|---|---|---|
| Decisions proposed: tickets | 214 (TLS-107 to TLS-276, DOC-007 to DOC-050) [V] | the ticket tool |
| Decisions proposed: audit claims that got a verdict | 170, as on Dec 30: each team and subsystem was audited once [V] | `audit/*.json` |
| Accepted (approved by the owner's word or, for tool fixes and documents, by the orchestrator) | 181: 146 closed, 33 approved and not built, 2 not closed (DOC-008 in implementing, DOC-050 in implementing). 31 stay proposed, 26 of them for the owner. 2 were rejected: TLS-236 (the fault it names was already corrected by TLS-127) and TLS-272 (the same change as the first half of TLS-250) [V] | the ticket tool |
| Built, reviewed by an agent that did not build it, found ready by QA and closed | 146 [V] | the tickets' Logs; `baseline/tests.md`, section 3 |
| Verified changes | 147: those 146 and one test correction made before the audit, reviewed and QA'd in it (TLS-102) [V] | `ledger.md`, sections 6 and 8 |
| Verified findings | at least 203: the 166 counted by hand up to Dec 30, 15:28 UTC, and 37 since. The 37 are counted by a script: one for each `fix` of a reviewer and each `not-ready` of QA, in the Log's fixed form, on one of the 61 tickets closed after that count; each was put right by a second party and accepted by a later look before the ticket closed. A verdict that held several faults counts once, and a verdict written before the Log had its fixed form is not counted, so this is a floor [V for the floor] | `ledger.md`, section 8; the tickets' Logs |
| Requiring rework | 91 of the 149 tickets that had agents went through at least one fix stage, 29 through two or more. QA's lines say "not ready" on 11 of the 109 tickets that have a line of QA's [V] | `evidence/levers-end.json` |
| Weighted tokens | 563.05M at Dec 31, 07:58 UTC, each message once (581.00M with the one-hour cache counted at 2) [V by the cost script; it is not the account's count]. The seat probe and the cloud machines add about 3.9M by their own figures [E] | `ledger.md`, section 8 |
| Tokens not read from a cache (input, cache writes, output; unweighted) | 157.62M: agents 125.32M, orchestrator 32.30M [V] | `evidence/levers-end.json` |
| Tokens read from a cache | 2646.29M: agents 1411.18M, orchestrator 1235.11M [V] | the same |
| Agents | 828, in 845 transcripts (17 are later turns of an agent that was asked again); at most 20 at once, 3.62 on average [V] | the same |
| The orchestrator's own use | 195.18M of the 563.05M (35%) [V] | the same |
| Wall-clock time | from Dec 30, 02:30 UTC to this page's time; the agents worked 6,274 agent-minutes in the 1,734 minutes between the first and the last [V] | the same |
| **The measure** | **changes alone: 0.26** (147 / 563.05); **with the findings: at least 0.62** [V] | |
| The same, turned round | one verified change for every 3.8M weighted tokens; one verified decision for every 1.6M at most [V] | |

How it moved [V, the rows of `ledger.md`, section 8]: with the findings 2.4 at 04:27 on Dec 30, 0.94 at 11:46,
0.93 at 15:28, 0.84 at 17:31; changes alone 0.27 at 11:46, 0.31 at 15:28, 0.29 at 17:31 and 0.26 at the
end. The measure was highest while the first audits' findings were being confirmed (many findings, few tokens).
Changes alone stayed near 0.3 for the whole audit: a closed ticket cost a median of 2.90M across its
agents (2.26M at 11:54 on Dec 30), and the dearest, DOC-018 with the two sets of documents, 8.66M [V].

## 2. Lever 1: context isolation

**What was done.** One ticket, one agent, one git worktree; a brief written as a file that names the ticket, its
paths, the checks and what is known to fail for other reasons; reviewers and QA in checkouts of their own;
structured reports back to the orchestrator, which reads no agent's transcript.

**What the records show.**
- Reading again is still the price. A builder spends 87% of its tokens before its first edit and a
  fixer 84% [V] (86% and 90% at 11:54 on Dec 30). The median builder holds 93,084 tokens at its
  first edit and 135,218 at its largest [V].
- After Dec 30, 06:42 no agent was asked again by a message: the 17 later turns are all from before [V].
  A fix went to a fresh agent with the findings in its brief.
- The orchestrator's share did not fall: 35% of all tokens at the end, 35% at 11:46 on Dec 30 [V]. It
  carries every ticket's state, writes every brief and records every result in one long session.
- Three failures of isolation, each in the ledger's log. A coder's command worked through the machine's root
  (Dec 30, 18:38 UTC: a recursive change of file modes; no tracked file changed, and the modes were set back).
  The rule for such commands is now in every role file, and the settings check faults a role file without it
  (TLS-212). The disk filled once with worktrees and builds (Dec 31, about 00:13 UTC), and agents stalled until
  worktrees were removed (TLS-255, proposed). Agents left scratch files in shared places five times.

**Verdict.** Kept. What it costs is the orchestrator's long session: the cross-team page recommends phases in
sessions that start from the handoff (`synthesis.md`, section 4).

## 3. Lever 2: evidence first

**What was done.** Every finding with its file and line or a command's output; a second agent tries to refute it
before it becomes a ticket; a builder names the test that fails without the change; a reviewer breaks the change
on a copy; since Dec 30, 11:24 UTC the orchestrator tries its own sentence about the code before it hands it on,
and since Dec 30, 20:33 UTC no time goes into a record unless a clock, a commit or a log file gave it.

**What the records show.**
- A first review said `fix` 61 times of 194 (31%), a second look after a fix
  24 times of 120 (20%) [V, the workflows' stored results]. So about one change
  in three was not right as first built, and a reviewer with the ticket and the diff found it.
- The orchestrator's own sentences stayed the weakest evidence. The ledger's log names 38 slips of its own
  between Dec 30, 10:06 UTC and Dec 31, 05:53 UTC (a time written from memory, a claim in a brief that a
  command would have corrected, a step out of order), and 5 of agents [V, counted from the log's entries; the
  owner asked for the list on Dec 30: O78]. QA corrected claims of the orchestrator's briefs in each of the last
  three QA passes. None reached `dev` uncorrected as far as a later reader found.
- The tools held where a reading failed: the evidence check named a stored page the orchestrator had edited
  after a landing (Dec 30, 12:56 UTC); the ticket tool refused three closings because a later merge had changed
  a file under the ticket's paths after its review (Dec 30, 14:22 and 19:13 UTC; Dec 31, 05:48 UTC).

**Verdict.** Kept. The lesson is the same as on Dec 30: one command before a sentence is written costs less
than the round of fixes after it.

## 4. Lever 3: batching by dependency

**What was done.** Tickets that share no path side by side, at most three coders at once; tickets that share a
file one after another; accepted tickets merged in a batch, one writer after another for the batch's documents,
QA agents that read a batch on the merged state, each ticket with its own verdict for its own commit.

**What the records show.**
- QA: 96 QA agents for the 109 tickets that have a line of QA's, 1.01M a ticket over
  the whole audit [V]. Measured on Dec 30, 11:54: 0.31M a ticket in a batch of three or four, 0.82M for a ticket
  read alone. The later batches were larger and their QA read deeper (every guarded file, both sets of
  documents), so the average rose.
- The chains did not shorten. Of the 66 audit tickets that are not closed, 18 name
  `tests/tools_check.py`, 15 `docs/WORKFLOWS.md`, 9 `agents/config/test-routing.yaml`
  and 7 `agents/orchestrator/scheduler.py` [V, the tickets' `paths`]. The tool lets no two tickets that
  share a path be built at once.
- Landings were batches too: four on `dev` before this page was written, and the fifth carries this page.

**Verdict.** Kept. The next step is the one proposed on Dec 30 and not built: split the files that carry the
chains (`synthesis.md`, section 4).

## 5. Lever 4: progressive verification

**What was done.** The gate runs its 19 checks cheapest first and asks only for those whose inputs a change
touched; a builder runs its ticket's tests, the reviewer and QA run them again; the whole folder of the
orchestrator's tests once after each batch's merges (the owner, O73); the story check in five parts on check
machines where a landing allowed it (the owner, O2 and O82).

**What the records show** (the check records under `agents/results/checks/` [V]):
- The story check: 12 passed, median 1,314 seconds a record; the whole check on this machine took 5,566 to 6,923 seconds at the
  first and third landings, and its parts on five machines 16 to 32 minutes each at the second and fourth.
- The orchestrator's tests: 14 passed and 2 failed, median 285 seconds. One failed record is from the night before the audit (Dec 30,
  00:31 UTC). The other is the third landing's first try (Dec 30, 14:42 UTC): the gate found a test that another
  ticket had made out of date, before anything was pushed, and it was put right (TLS-200). Two more failures of
  this check, at a commit of records only, are in the ledger (section 9a) and not among the stored records: a
  test that depended on the machine's load, made steady since (TLS-127). That commit reaches `dev` with the last
  landing, after the check has passed on it.
- The game's own tests: 5 passed, median 813 seconds. The check of the teams' sets: 7 passed and 1 failed; the failed record is from the
  night before the audit (Dec 30, 00:39 UTC).
- Checks avoided: the audit's last commits before the landing change documents and records only, and the gate
  asks 6 of its 19 checks for them (`pre_push.py --list`) [V].

**Verdict.** Kept. The story check is still most of a landing's time; in parts on five machines it is about
half an hour.

## 6. Lever 5: reviewers and QA by risk

**What was done.** Every change has a reviewer that did not build it and a QA agent that did neither; nothing
was closed without both. With the risk grew: a second reviewer or a senior coder for a hard ticket; a QA agent
that reads every guarded file before a landing and gives the second party's word; a reviewer's look at QA's
commit when a later merge changed a file of an earlier ticket.

**What the records show.**
- Builders reported "not done" themselves 12 times of 226 [V].
- QA said "not ready" on 11 of 109 tickets after their reviewer had accepted them [V]. Of the
  tickets whose Log has the fixed form, QA's `not-ready` stands in: DOC-039.
- Rework: fixers cost 35.72M, 10% of the agents' tokens (17% at 11:54 on Dec 30) [V].
- Where the tokens went [V]: QA 110.04M, coders 80.68M, reviewers 85.27M, writers of
  documents 77.70M, senior coders 7.20M, analysts 4.42M, leads 2.18M. Reviewers and QA
  together are 53% of the agents' tokens.
- One exception to the three different agents, accepted by the owner (O81): TLS-118, the branch rules, was made
  by the owner by hand; the orchestrator read it back and QA read it again from GitHub.

**Verdict.** Kept as it is. No review and no QA was dropped to save tokens.

## 7. The budget

The allowance is not something this session can read [U], and the brief's 600M is a planning number [U]. The
owner read the week's usage five times: on Dec 30 20% at 06:53 UTC, 24% at 08:43, 37% at 16:16 and 45% at 20:14,
and on Dec 31 67% at 06:51 (with it, 97% of the allowance of the model family the orchestrator runs on). Between
the readings of Dec 30 one percent of the week was 7.3M to 11.3M of this count with the one-hour cache counted
at 2 (`ledger.md`, section 8); over the last step, from 45% to 67%, it was 9.7M. From the last reading, at
556.70M of the count, the count of Dec 31, 07:58 UTC (581.00M) stands at about 69% to 70% of the
week [E: 67 + (581.00M - 556.70M) / 11.3M or / 7.3M]. The owner's own reading is the real figure. The owner
let the run go to the end of the week's allowance (O25, O96); the plan's earlier line at 90% of the estimate
(O28) is at about 670M of this count at the cautious end. By model family, each message once: sonnet 347.02M, fable 197.40M, haiku 11.43M, opus 7.20M [V].
No figure of this page is money, and no bill was read.

By what the agents did [V, `evidence/levers-end.json`]:

| Stage | Agents | Weighted tokens |
|---|---|---|
| building a ticket | 124 | 71.54M |
| fixing after a review or QA | 125 | 35.72M |
| first reviews | 211 | 52.32M |
| second looks after a fix | 122 | 19.80M |
| looks at what a later merge changed | 16 | 6.86M |
| QA | 96 | 110.04M |
| writing documents | 102 | 50.89M |
| the teams' and subsystems' audits | 20 | 5.69M |
| everything else (match, other, proposals, rate, read, research, tickets, web tools probe, writer) | 29 | 15.01M |
| all agents | 845 transcripts | 367.87M |
| the orchestrator's own turns | | 195.18M |

By model family, agents and orchestrator together [V, the cost script]: sonnet 347.02M, fable 197.40M, haiku 11.43M, opus 7.20M.

By the brief's phases [E, from the stages above and the log's times; the session did not count by phase]:
reconciling, the risk register and the four first tickets (phases 0 to 2) about 30M; the audits of every team
and subsystem with their verifiers (phase 3) about 13M; building the tool fixes with review and QA (phases 3
and 4) about 300M; the two sets of documents and the other documents (phase 8) about 110M; landings, check
machines and the final verification (phase 9) about 25M; the levers, the cross-team page, the readiness page
and the report (phases 5 to 7) about 10M; the rest is the orchestrator's recording between them.
