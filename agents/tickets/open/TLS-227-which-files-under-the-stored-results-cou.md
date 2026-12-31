---
id: TLS-227
team: tools
owner_team: engineering
title: Which files under the stored results count as records when a ticket closes
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: the fourth landing's guard reader (a QA agent, Dec 30): `agents/tickets/ticket.py`, `documents_only()` and `RECORDS`: everything under `docs/`, `agents/results/` and `agents/tickets/proposals/` counts as a record whatever its ending, and `agents/results/` holds scripts (`agents/results/calibration_ctl/topup1/*.sh`); the owner's page, point 34 (which tickets close on the reviewer's word), still open
depends_on: TLS-180
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
Since TLS-172 a ticket closes only on QA's "ready", except where every path is a document or a record. The
tool counts every file under the stored results as a record, scripts among them. Those scripts are held still
by the evidence check today, so no such ticket can land; the rule itself is wider than it reads.

## Expected outcome
The owner decides, with point 34, whether a script under the stored results counts as a record for closing.

## Proposed change
Three options. A, best practice and heavily recommended: under `agents/results/` only files with a data or
text ending count as records (`.md`, `.json`, `.csv`, `.gz`, `.txt`, `.png`); anything else needs QA. B: the
rule stays and the tickets' guide says that the evidence check is what holds such scripts. C: nothing under
`agents/results/` counts as a record for closing: every such ticket needs QA.
It changes which tickets may close without QA: the owner's.

## Accepted when
- The owner's dated yes names the option.
- A or C: tests in made-up ticket folders show the new refusal; `ticket.py check` on the repository: 0 faults.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-31, orchestrator: One more case for the same decision (Dec 31, from the build and review of TLS-214; the page docs/ops/reference/ticket-states.md says it openly since that ticket): of a pattern among a ticket's paths, `documents_only()` reads the folders only before its first `*`, `?` or `[`, so a ticket whose path is `docs/*/.claude/a.py` counts as documents only and can close without QA's `ready`, although such a pattern can reach a settings folder below `docs/`. No ticket has such a path today (`ticket.py check` would not say so either way). Whether a pattern that can reach a `.claude/` folder, or any pattern at all, should make a ticket need QA is the same kind of rule as this ticket's question, and is the owner's with it. Since TLS-214 the script that writes the reference pages keeps fingerprints of this function and of the names it reads: a change here makes `reference.py --check` fail until the page's sentence is read again.
