---
id: TLS-181
team: tools
owner_team: engineering
title: The seats that only read are given a list of tools, and it is shown that each still does its work
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best for us: lists, local test. Each reading seat gets a list of tools; shown to work by starting each such seat once from my own session. No cloud session. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: the second half of TLS-135, split off because its proof is a paid run
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe item 10 and finding cost-3 (partly); TLS-135 as it was filed (this is its second half); agents/results/audit-dec30/probe/README.md (what each seat was offered on Dec 30)
depends_on: TLS-135
paths: .claude/agents/, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md
assignee: coder-35
reviewer: tools.reviewer-23
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest agents/orchestrator/tests/test_check_config.py
tokens: 0
---

## What
TLS-135 as it was filed held two things: a wider settings check, and this. No role file says which tools its
seat needs: TLS-135 found that each withholds the same six. A seat that only reads (the inspector, the reviewer,
QA, the analysts) keeps the tools to edit files, to publish and to send messages, so "it changes nothing" is a
sentence of its brief and not a property of the seat. A reviewer and QA need a shell to run tests, and a shell
can change files: a list of tools narrows what such a seat holds; it does not make the seat unable to write.

TLS-135 asked that the seat probe be run again after the change. The probe is a cloud session that starts every
seat once: a paid run beyond the orchestrator's own session, which the owner approved once (Dec 30) and which is
used up. So this half needs the owner's yes and was split off.

## Expected outcome
The owner decides whether the reading seats get a list of tools, and how it is shown that each still does its
work.

## Proposed change
Three options; the owner picks one.
- A, best practice: each reading seat's role file gets a `tools` line that names what the seat needs, and the
  seat probe is run again in one cloud session. The first run counted 1,607,365 weighted tokens
  (`agents/results/audit-dec30/evidence/probe-session-usage.json`); a second run is of that order [ESTIMATED].
- B, best for us: the same `tools` lines, shown by starting each reading seat once from an orchestrator's own
  session (no cloud session), with `seat_probe.py check` reading the answers. The cloud probe waits for the next
  change of the product or of a role file.
- C: the seats stay as they are, and `agents/teams/README.md` says that "changes nothing" is a rule of the brief
  and not a limit of the seat.
With A or B the settings check gains a rule: a reading seat's role file has a `tools` line.

## Accepted when
- The owner's dated yes names the option.
- A or B: `seat_probe.py check` passes for the answers of the new run; no reading seat's answer holds a tool
  outside its list; one review and one QA run started after the change can read, search and run a test.
- C: the guide's sentence is changed and nothing else.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-p.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: lists, local test. Each reading seat gets a list of tools; shown to work by starting each such seat once from my own session. No cloud session. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: For whoever builds this: the seats that research (the research leads, the research analyst, the art director, and every seat a proposal round gives a research step: agents/teams/README.md, "A proposal round") read the web, so their lists of tools must hold the web search and the page fetch, or a proposal round's research step can read nothing. The ticket's text does not say so; the reviewer of the next session's prompt (DOC-039) found on Dec 31 that the prompt promised it and no record did.
- 2026-12-31, orchestrator: From the tracing of Dec 31 (G-QA-missed-1): the role files of the reviewer and of QA say 'run no agents/tickets/ticket.py', and the check 'tickets' that every change asks for is that script's 'check', which only reads. TLS-280 asks for the owner's yes to correct the two sentences; point 77 of the audit's report offers to do it together with this ticket, which changes the heads of the same two files.
- 2026-12-31, orchestrator: For whoever builds this, from the second rehearsal of the next session's start (Dec 31, at 5a12dded): the reviewers and QA of a proposal round do research of their own as well (the owner's draft: 'Reviewers and QA must independently research alternatives and a different community perspective'), so the lists of code-reviewer, qa-release, doc-keeper, analyst, artist and team-lead all hold WebSearch, WebFetch and ToolSearch (the tool search loads the first two where they are not offered at once). Shown by one real search and one page read in each of these seats' own start, not by the list alone.
- 2027-01-01, the orchestrator: assignee set to 'coder-35' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-35: Built on a machine (slot 9, from 62c5bd18, 12 minutes; published 17:57 UTC, taken in at 19:15). Each of the seven role files of seats that do not build (analyst, artist, code-reviewer, doc-keeper, inspector, qa-release, team-lead) has a tools line; coder and senior-coder have none. check_config.py has a new rule, tool_lists. Only artist and doc-keeper have Edit and Write; the inspector has Read, Glob and ToolSearch alone; code-reviewer and qa-release also Monitor and TaskStop; no list holds a connector or the emulator's server. test_check_config 100 OK (23 new tests fail without the change); test_seat_probe 55 OK. NOT DONE: the ticket's proof, starting each reading seat once from the owner's own session and running seat_probe.py check on the answers. The reference page seats-and-models.md remade at the merge.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-23' (it was '-').
- 2027-01-01, tools.reviewer-23: verdict accept for commit 026e15f448a9b1e56179afa3d9a6f200fa282f0d: Review on the machine at 04bfcb65: accept after one fix round (must-fix, fixed: a reviewer started in a session begun before the line was added was offered tools outside its list; resumed, it was held to it; the guide records this). Open, none must-fix: seat_probe.py may fail the inspector, which has no loadable tools (read from the code, not run); tool_lists does not fault 'tools: ~' and the like without PyYAML, and lets any name pass; agents/teams/README.md could say the resumed reviewer was held to its list.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, orchestrator: The seat probe, run from the orchestrator's own session on Jan 1, 2027 (option B): each of the 25 planned seats started once with the probe's question; collected into agents/work/ideas-1/probe-jan01/ (README.md, seats.json). seat_probe.py check: 23 of 25 planned seats pass, 3 faults in 2 seats. (1) art.visual-qa (the inspector): it was offered Read and Glob alone, no tool search and nothing to load, so it made no search and the probe cannot pass it; the role file's line names ToolSearch, the runtime gave none. (2) documentation-routine (the doc-keeper on its own model): it had the tool search and made no call; its answer lists Read, Grep, Glob, Bash, Edit, Write, ToolSearch and, to load, WebFetch and WebSearch: nothing outside its list. No seat's answer, loadable list or search result holds a withheld name (column 'Withheld and loadable' and 'Withheld and returned': none for all 25). Every reading seat's callable and loadable tools are inside its role file's list: analyst and team-lead Read, Grep, Glob, Bash, ToolSearch, WebSearch, WebFetch; artist and doc-keeper also Edit and Write; code-reviewer and qa-release also Monitor and TaskStop; the inspector Read and Glob. The 'Accepted when' line 'seat_probe.py check passes' does not hold as written: the check does not pass. 628,979 weighted tokens.
- 2027-01-01, qa-release: verdict not-ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): not ready to close: seat_probe.py check on the stored result ends with 1 (23 of 25). The rest holds: check_config 0 faults, a removed tools line is faulted, 100 and 55 tests pass, the QA seat itself could read, search and run a test. Asked of the owner on Jan 1, 2027: accept as it stands with a follow-up for the probe, or hold open.
- 2027-01-01, orchestrator: The owner, Jan 1, 2027, 21:41 UTC: 'TLS-181 Accept it as it stands' (option 1 as asked: the ticket is accepted with the probe's stored result, 23 of 25; a follow-up ticket lets the probe pass a seat that has no tool search, and waits for the owner's own yes as a change of a check). The line of 'Accepted when' about the probe's check is met in this form by the owner's word.
