# The audit of Dec 30: the measure and the five levers

The brief's measure is useful development decisions, verified by someone else, for each million weighted tokens.
This page says what was counted, what each of the five levers did in this session, and what the numbers do not
show. State: Dec 30, 11:55 UTC; the numbers are written again when the audit ends.

Labels as in the ledger: [V] read from the session's own records or a command just run, [E] estimated, [U] not
verified. Where the numbers come from: `evidence/levers-1154.json` beside this page (a script of the audit read
every agent's transcript, the workflows' stored results, the tickets' Logs and the check records); the cost rows
and the decision rows of `ledger.md`, section 8; the three stored audits under `audit/`.

## 1. The measure

`verified decisions / (weighted tokens / 1,000,000)`. Weights: input 1, cache write 1.25, cache read 0.1, output
5 (`agents/orchestrator/agent_cost.py`). A decision is one of two things, the same from the first row to the
last (`ledger.md`, section 8, has the full wording):

- **a verified change**: one ticket built by one agent, read by a reviewer that did not build it, found ready by
  a QA agent that did neither, and closed with its evidence;
- **a verified finding**: one fault or risk that one party found and another confirmed with evidence, and that
  became a ticket, an entry of `risks.md`, or a fix inside the ticket where it was found.

Not counted: a second report of the same fault, a claim its verifier confirmed only in part, a suggestion nobody
checked, a change of wording, a change that failed review, a change without QA.

| What the brief asks to track | At 11:46 to 11:55 UTC | Source |
|---|---|---|
| Decisions proposed: tickets | 105 (TLS-107 to TLS-189, DOC-007 to DOC-028) [V] | the ticket tool |
| Decisions proposed: audit claims that got a verdict | 170 (engineering 61, the three leads 85, the four groups 24) [V] | `audit/*.json` |
| Accepted (approved by the owner's word or, for tool fixes and documents, by the orchestrator) | 87 tickets; 18 stay proposed, 14 of them for the owner [V] | the ticket tool |
| Implemented (a builder's commit exists) | 57: the 50 closed and 7 open ones (TLS-137, TLS-141, TLS-152, TLS-155, TLS-165, TLS-176, TLS-182) [V] | the tickets' Logs |
| Independently reviewed and accepted | 56: the 50 closed and 6 of the 7; TLS-141's code was found right and its verdict stays "fix" for a page outside its paths [V] | the tickets' Logs |
| QA-accepted | 50 [V] | the tickets' Logs |
| Verified changes | 51: those 50 and one test correction made before the audit, reviewed and QA'd in it (TLS-102) [V] | `ledger.md`, section 8 |
| Verified findings | 129 [V] | `ledger.md`, section 8 |
| Rejected | tickets: 0. Audit claims: 1 refuted, 60 confirmed only in part, 1 not checkable; 108 of the 170 were confirmed in full [V] | `audit/*.json` |
| Requiring rework | 37 of the 62 tickets that had agents went through at least one fix stage, 15 through two or more; QA said "not ready" on 11 of 52 tickets [V] | `evidence/levers-1154.json` |
| Weighted tokens | 190.79M at 11:46, each message once [V]; check machine 1 not in it yet | `ledger.md`, section 8 |
| Tokens not read from a cache (input, cache writes, output; unweighted) | 55.56M: agents 45.42M, orchestrator 10.13M [V] | `evidence/levers-1154.json` |
| Tokens read from a cache | 821.06M: agents 420.09M, orchestrator 400.98M [V] | the same |
| Agents | 292, in 309 transcripts (17 are later turns of an agent that was asked again); at most 20 at once, 5.4 on average [V] | the same |
| The orchestrator's own use | 67.03M of the 190.79M (35%) [V] | `ledger.md`, section 8 |
| Wall-clock time | 9 hours 25 minutes (02:30 to 11:55 UTC); the agents worked 2,861 agent-minutes in the 530 minutes between the first and the last [V] | the same |
| **The measure** | **0.94** (180 / 190.79) at 11:46; changes alone 0.27 [V] | `ledger.md`, section 8 |

How the measure moved [V]: 2.4 at 04:27, 1.5 at 05:32, 1.1 at 06:42, 0.97 at 07:33, 0.96 to 1.01 from 08:14 to
10:38, 0.94 at 11:46 (each message counted once). It was highest while the first audits' findings were being
confirmed (many findings, few tokens) and has been flat near 1 since the work became building: a built change
costs a median of 2.26M across its agents, and counts as one.

## 2. Lever 1: context isolation

**What was done.** One ticket, one agent, one git worktree; a brief that names the ticket, its paths, the checks
and what is known to fail for other reasons; reviewers and QA in checkouts of their own; summaries of 1,000 to
2,000 tokens back to the orchestrator, which reads no agent's transcript.

**What the records show.**
- Repeated discovery is the largest single cost of isolation. A builder spends 86% of its tokens before its
  first edit and a fixer 90% [V]: each fresh agent reads the ticket, the script and its tests again. The
  median builder holds 92,000 tokens of context at its first edit and 124,000 at its largest [V].
- A fresh agent with the findings in its brief is still cheaper than asking the same agent again once its
  history is long. Measured at 07:20 for 14 agents asked again: first runs 3.47M together, all later turns
  5.66M in 105 messages; one agent's later rounds cost eleven times its first run [V]. Since 06:42 an agent
  is asked again only when its history is the point (a QA agent that replays its own finding, a reader of
  guarded files that confirms its words for a later commit).
- Cross-task contamination: the ticket tool refuses a second ticket in work on a path another one holds, and
  tickets that share a file were built one after another. One case got through: a builder needed one line in a
  test outside its paths (TLS-137) and said so instead of changing it [V].
- Review effort: a first review costs a median of 0.21M and a second look 0.13M [V]; both are below a build
  (0.46M) because the reviewer reads one diff against one ticket.
- **The cost that isolation moved to the orchestrator.** Its own turns are 35% of all tokens [V]: it carries
  every ticket's state, writes every brief and records every result. Five fix rounds this morning were caused
  by its own sentences about the code, handed to a builder as decided (`ledger.md`, the log, 11:13 and 11:45).
  One command each would have caught four of them.

**Verdict.** Kept. It bounds a fault to one ticket and makes review cheap. Its price is the re-reading, which
a better brief lowers and nothing removes. Proposed, not built: a short "map" of each script (what it reads,
writes and refuses) kept beside it for builders; that is a documentation ticket to weigh against DOC-018.

## 3. Lever 2: evidence first

**What was done.** Auditors had to quote the file and line or a command's output for every finding; a second
agent tried to refute each before it became a ticket; builders name the test that fails without their change;
reviewers break the change on a copy and report the test that then fails.

**What the records show.**
- Of 170 audit claims, 108 were confirmed in full, 60 only in part, 1 was refuted and 1 could not be checked
  [V]. So about a third of what auditors wrote would have gone into tickets wrong or too wide. A verifier
  costs about 0.3M; a ticket built on a claim that is half right costs a build and a fix round, about 0.8M
  [E, from the stage medians].
- The verifiers also found 31 things the auditors had missed (the `missed` lists of `audit/leads.json` and
  `audit/groups.json`) [V]. They count only where a later ticket or a second agent confirmed them.
- Speculative building did happen where the evidence step was skipped: the five rounds named above. In each,
  the builder built the orchestrator's sentence as written although the brief said to check it against the
  code.
- One measured case of evidence over assumption: the cost script counted a message twice when its agent was
  asked again (4.06M in 162 messages by 11:46). It was found by counting, confirmed by the builder and the
  reviewer of TLS-168 on the real records, and every row of the budget was counted again [V].

**Verdict.** Kept, and widened: since 11:24 the orchestrator tries its own sentence about the code once before
it hands it to a builder.

## 4. Lever 3: batching by dependency

**What was done.** Tickets that share no path were built side by side, at most three coders at once
(`CLAUDE.md`); tickets that share a file wait for each other in chains (the table of checks, the gate's script,
the queue's script, the ticket tool, the tools check, the script that writes the reference pages). Accepted
tickets go onto an integration branch in a batch; one writer writes the batch's documents, one commit a
ticket; one QA agent reads the batch on the merged state.

**What the records show.**
- QA by batch is the clearest saving: a QA agent that read three or four tickets on one merged state cost
  0.31M a ticket (5 agents, 16 tickets); a QA agent for one ticket cost 0.82M (13 agents) [V]. The tickets
  stay separate: each has its own verdict line for its own commit.
- The same holds for documents: one writer for a batch reads the documents' rules once. A writer costs a
  median of 0.92M whether it writes for one ticket or for four [V].
- Serial chains are now the bottleneck, not the limit of three coders: of 26 approved tickets, 20 wait for a
  file another ticket holds [V, the tickets' `paths`]. Two files carry most chains: the tools check (seven
  tickets) and the queue's script (six).
- A batch's cost when it goes wrong: one ticket of the fourth batch could not land (its table makes a page
  written by a script fail the documents check), and the batch was rebuilt without it [V]. The check that
  found it takes 0.2 seconds; it now runs on the integration branch before the writer starts.

**Verdict.** Kept. Next step, proposed: split the two files that carry the chains (a test file for each rule
of the tools check; the queue's commands in modules), so that their tickets stop waiting for each other. That
is a design change of two guarded scripts and would be a ticket of its own, with the owner's word if it
changes what a push is asked.

## 5. Lever 4: progressive verification

**What was done.** The gate runs its 19 checks cheapest first and stops a group when one fails: ten quick ones
(under a minute each but the orchestrator's tests), then the build, the game's own tests and the palettes, then
six that play the ROM. A builder runs only its ticket's tests; the whole folder of the orchestrator's tests
once at its end; the reviewer and QA each run them again. The gate asks only for the checks whose inputs a
change touched.

**What the records show** (the check records under `agents/results/checks/` and the baseline's):
- Cost of one whole gate run on this machine: 7,135 seconds for the first landing, of which the story check
  is 6,923 [V]. The eighteen others take 13 to 15 minutes together.
- Expensive tests avoided: the queue's commit needed 5 of the 19 checks (4 minutes instead of 2 hours) [V].
  A failure found by a quick check before a slow one started: the documents check on the fourth batch, above;
  the settings check and the ticket check stopped nothing at a landing because builders run them first.
- Time to detect: a builder's own tests answer in seconds; a reviewer's verdict comes a median of 4.4 minutes
  after the build, a second look 2.8 minutes after a fix, QA 11.8 minutes after the merge [V, the agents' own
  durations; the waiting between them is not in these numbers].
- False confidence, found three times: (1) the whole folder of the orchestrator's tests fails under load on
  three tests although the change is right, so a red run said nothing and a green run of a part said too
  little (TLS-127, still open); (2) two reviewers accepted a ticket whose table breaks a page that only a
  script writes at the merge (TLS-189); (3) QA's evidence check failed in its own checkout only because `dev`
  had moved under it. In each the cheap check was right and the reading of it was wrong.
- The story check in parts: one part of four types took 709 seconds here against 5,569 for all eighteen
  types [V]. The first run on a cloud machine is under way; its numbers go into the second landing's records.

**Verdict.** Kept. The story check is 97% of a landing's time; that is what the check machines are for.

## 6. Lever 5: reviewers and QA by risk

**What was done.** Every change has a reviewer that did not build it and a QA agent that did neither; nothing
was closed without both. What varied with risk: a second reviewer for a change to the gate, the ticket tool or
a check script; a QA agent that reads every guarded file before a landing and gives the second party's word;
a senior coder for the two hard tickets only; QA by batch for small tool fixes and alone for the gate.

**What the records show.**
- Review throughput: 128 reviews and second looks (68 and 60) for 62 tickets, a median of 4.4 and 2.8
  minutes each [V].
- Rejection rate: a first review said "fix" 27 times of 63 (43%); a second look after a fix said "fix"
  again 20 times of 60 (33%) [V]. Builders reported "not done" themselves 5 times of 63.
- Defect escape rate, as far as it can be seen: QA found 11 of 52 tickets not ready after their reviewer had
  accepted them (21%) [V]. What escaped QA is known only where a later ticket found it: follow-up tickets
  were filed against closed work 30 times (TLS-161 to TLS-189 and DOC-021 to DOC-028 are mostly such), none
  of them a wrong result, most an edge the first ticket did not cover [E: the split was not counted].
- Rework: 37 of 62 tickets had a fix stage, 15 two or more; fixers cost 20.45M, 17% of all agents' tokens [V].
- Where the tokens went: QA 31.90M, coders and fixers 30.60M, reviewers 29.18M, writers of documents
  26.57M, senior coders 3.14M, leads 2.14M [V, 11:54]. Verification (reviewers and QA) is half of the
  agents' tokens; building is a quarter.

**Verdict.** Kept as it is: no review or QA was dropped to save tokens, and the 21% that QA still found says
none should be. The saving is in batching QA (section 4), not in less of it.

## 7. The budget

The allowance is not something this session can read [U]. The brief's 600M is a planning number [U]. The
owner read the week's usage twice (20% at 06:53 UTC, 24% at 08:44 UTC); by those two readings one percent of
the week is about 10M of this count, between 8M and 13M [E]. The owner lifted the stop at 40% and set the end
at 90% of the estimate, about 660M of this count at the cautious end, with a report at 300M and 450M and no
pause (the ledger, O25 and O28). The week starts again on Dec 31 at 19:00 UTC [V, from a cloud session's own
record of its seven-day limit].

| Share of the plan | For | Used by 11:46 |
|---|---|---|
| reconcile, risks, the four first tickets (phases 0 to 2) | 30M | about 30M [E, the count at 04:49] |
| audits of every team and subsystem, with verifiers (phase 3) | 15M | 13M [V: leads, groups and engineering auditors and verifiers] |
| building the tool fixes with review and QA (phases 3 and 4) | 250M | about 100M so far [E] |
| the two sets of documents (phase 8) | 60M | about 45M [E] |
| landings, check machines, final verification (phase 9) | 40M | under 5M so far |
| synthesis, readiness, the report (phases 5 to 7) | 15M | under 2M so far |
| kept free | 250M | |

No phase was given an equal share. Nothing here is money: no figure of this page is a charge, and the session
cannot read one.
