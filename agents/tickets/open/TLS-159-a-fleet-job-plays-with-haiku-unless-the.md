---
id: TLS-159
team: tools
owner_team: player-experience
title: A fleet job plays with Haiku unless the owner's yes names another model and why
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F2 and PLA-O4 (confirmed)
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/job_auth.py, agents/orchestrator/tests/test_scheduler.py
assignee: -
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py
tokens: 0
---

## What
In round 4, 18 Sonnet games cost $61 and 108 Haiku games $56, for 17.7 against 17.3 reports a game. A job already
names its model; nothing asks why a costlier one was chosen.

## Expected outcome
A costlier player is a decision the owner made for a stated reason, not a default.

## Proposed change
`scheduler.py authorize` refuses a play job with another model than Haiku unless the owner's words name the model.
Whether a stronger player is worth its price for some question is the owner's.

## Accepted when
- A test: a play job with another model and words that do not name it is refused; with words that name it, it is
  written as today.
- The owner's yes for the rule is recorded in the ticket.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: The owner's answer of Dec 30 on which model plays (asked at 19:47 UTC; the owner first asked back, at 19:50 UTC: 'You say the same number of reports but is the quality of the reports/recommendations higher for one models?'; the answer was that report quality by model was never measured; then, at 19:52 UTC): Heavily recommended: measure first. I compare the two models' reports from round 4's stored evidence (how many became tickets, how many only one model found, per game and per dollar) and bring this point back to you with the numbers. No players run; nothing is built for it before. So this ticket stays proposed, and nothing of it is built, until the owner has seen those numbers.
- 2026-12-30, orchestrator: The measure the owner asked for first (O53, Dec 30) is made, from round 4's stored evidence only: agents/results/audit-dec30/player-models.md, with its numbers in player-models.json beside it (5 agents, 1,048,129 tokens; no player ran). In short: a single report is about as good from either line (two blind raters, 161 reports: no clear difference in what can be acted on, detail or insight; the label is right in 100% of line S's against 91%); a report to act on costs 4.5 cents from line H (Haiku, high effort, 108 games) against 26 cents from line S (Sonnet, low effort, 18 games); of the round's 24 tickets 12 have a report from S's 18 games and 13 from H's 108, 6 and 7 of them from that line alone. It cannot show that the model made the difference (effort and games a type differ too). One of the four planned analyses returned nothing (the blind match of the 103 reports labelled bug); the QA agent's own match stands in, one checker, labelled so. The decision (which players the next round uses) goes back to the owner with three options in the final report; this ticket stays proposed until then, and nothing is built for it.
- 2026-12-31, orchestrator: The owner's own words of Dec 31, 12:24 UTC, asked which model plays the games: "It’s supposed to be 6 haiku and 1 sonnet per type for the full play testing. For shorter rounds request a specific model for me to approve." So the full play test is six Haiku games and one Sonnet game for each type (126 games), and the request for every shorter round names one model for the owner to approve. This ticket's rule as written (Haiku unless the words say why) is not what the owner chose; it stays proposed and is not built.
