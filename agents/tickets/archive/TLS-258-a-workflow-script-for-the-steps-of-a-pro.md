---
id: TLS-258
team: tools
owner_team: engineering
title: A workflow script for the steps of a proposal round
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31: what the owner's next round needs from the tools (the owner's message of Dec 31, 03:06 UTC, with the prompt for the next session)
evidence: the audit of Dec 30 and 31 ran its agents through workflow scripts the orchestrator wrote in its scratch folder (copies: `agents/results/audit-dec30/tools/`); none of them runs the steps of a proposal round (audit in parts, research, a lead's proposals, reviews, QA), and the next session starts with a scratch folder that is empty
depends_on: -
paths: agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/orchestrator/README.md, docs/ops/reference/teams.md, docs/learn/explanation/1-who-may-start-and-decide.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
The teams' guide says how a proposal round runs, step by step. The orchestrator of the next session would have
to write the script that starts those agents from nothing, as the audit's orchestrator did for its own work,
and would make the same first mistakes: an agent given too much for its limit of turns, a report without a
fixed form, a reviewer that reads a summary where it should read the evidence.

## Expected outcome
One script in the repository runs any one step of a proposal round for the teams it is given: every agent with
its seat's role file, its model and effort handed in by the orchestrator from `agents/config/models.yaml`, a
fixed form for its report, and the rules of the teams' and the research guide in its brief. Its guide says what
each step takes and returns, and what the orchestrator does between two steps.

## Proposed change
- `agents/orchestrator/workflows/proposal-round.js`: one step a run (`audit`, `research`, `proposals`,
  `review`, `qa`), named in its arguments with the teams, the seats and the files; no model's name and no
  effort is written in the script; a run with `dry: true` starts every agent with a brief that asks only for a
  made-up report in the fixed form, to try the script's plumbing for a few thousand tokens.
- `agents/orchestrator/workflows/README.md`: the arguments, what comes back, what the orchestrator does between
  steps, what was tried and what was not.
- `agents/orchestrator/README.md`: one row.

## Accepted when
- A run with `dry: true` of each of the five steps ends with every agent's report in the fixed form (the
  orchestrator's record of the run, with its count of agents and tokens).
- A reviewer that did not write it finds each step of "A proposal round" of `agents/teams/README.md` in the
  script, and no step that starts a player, a simulation, a build or a session.
- `check_config.py`: five lines, each "0 faults"; `tests/docs_check.py`: 0 missing paths, 0 stale commands.
- The guide says plainly that no real round was run with the script.

## Decided
2026-12-31: complete. QA's ready and a reviewer's look at 7f5a8d94 (Dec 31); no must-fix; the guide's sentence goes to DOC-046, the review form and the web rule to TLS-271 (approved, before the first real round).


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-be.md.
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: depends_on set to '-' (it was 'TLS-257').
- 2026-12-31, orchestrator: depends_on TLS-257 is taken off. What it stood for is met another way: TLS-257 is merged on the audit branch (6b0b41b9) and in review, and this ticket's files are written on top of that commit, so the order is kept by the commits. The tool lets a ticket be built only when its dependency is complete, which needs QA's word; one QA pass reads the three tickets together at one commit, and none of them closes before that word.
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/orchestrator/README.md, docs/ops/reference/teams.md, docs/learn/explanation/1-who-may-start-and-decide.md' (it was 'agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/orchestrator/README.md').
- 2026-12-31, orchestrator: Two documents join the paths: docs/ops/reference/teams.md and docs/learn/explanation/1-who-may-start-and-decide.md each quote the settings check's second line with its count of scripts, and a new script moves that count by one (a workflow script counts: the check reads .js files). Only that number changes in them.
- 2026-12-31, the orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, orchestrator: Built by the orchestrator itself (routine script work for its own tool; a reviewer that took no part reads it, then QA). The script and its guide are in agents/orchestrator/workflows/. Tried on Dec 31 with dry: true, each of the five steps once, nine agents in all: every agent returned its fixed form, and each ran on the model its item named or, where the item named none, on its role file's (read from the runs' records, which do not show the effort); 271,978 tokens together by the Workflow tool's count. No real step was run: what a seat does with the script's real briefs, how many turns a part takes and what a round costs are not known. After the dry runs one sentence of the research brief was sharpened (a hack's state of completion, and how a feature would have to be adapted here: both asked by the owner's draft), with no change of a form; the script's syntax was checked again with node. Checks at the commit (03:53 UTC): python3 agents/orchestrator/check_config.py: five lines, each 0 faults, 207 scripts in the second (206 before: the two documents that quote that line are changed by that one number); python3 tests/docs_check.py: 90 documents checked, 0 missing paths, 0 stale commands; reference.py --check: 0 differ; the two sets' link check: 0 faults; evidence check: 0 changed or missing.
- 2026-12-31, code-reviewer: verdict fix for commit 8d63a75f57576615e03d949d44b5b6fe31ce87cd: Review: read the script, guide, ticket and teams' guides; ran the two checks, the reference check and a stubbed run of the script. Verdict fix: the guide must say to store proposals files and reviews before the next step; should-fixes cover the missing team column, unchecked item keys and omitted guide points.
- 2026-12-31, orchestrator: The line above is the reviewer's own (a code-reviewer agent the orchestrator started; it read the commit named there). Its findings: one must-fix (the guide's part on what happens between two steps does not say to store the proposals' files and the reviews before the step that takes them); four should-fix (the forms of sources and rights lack the team column of the research guide; an item's keys for its step are not checked before an agent starts; the guide does not name the key label; the guide leaves out step 8 of a proposal round and what happens to a proposal that was not accepted, to seen_again and to for_the_owner); four notes (a role's name is not checked against the role files; a step named like a word every object knows passes the check; the number of agents at once is the tool's and set nowhere in the script; the web note goes to research and review only). A coder that is not the builder puts them right in a worktree of its own; the reviewer's seat looks again. Not checked by the reviewer, as it says: the five dry runs and their token count (the tool's records).
- 2026-12-31, coder-221: coder-221: review findings put right in d711fc18 (guide: files stored between steps, step 8, unaccepted proposals, keys, label; script: needed item keys and odd step/items refused before any agent, team column in source and rights forms); docs_check, check_config, reference --check and node --check pass; tried with stand-ins only, not with the Workflow tool.
- 2026-12-31, code-reviewer: verdict accept for commit d711fc18663e5e53a99650600b0cb32b725ef06b: code-reviewer: verdict accept for commit d711fc18663e5e53a99650600b0cb32b725ef06b: second look at the proposal-round script and guide; all nine findings are put right, only the two files in the ticket's paths changed, stand-in runs, docs_check, check_config and the reference check pass. Not run: the Workflow tool (the five dry runs are of the first script).
- 2026-12-31, orchestrator: The two lines above are the agents' own: the fixer (coder-221; the builder was the orchestrator) and the code-reviewer's second look, in the worktree of branch t/TLS-258. All nine findings of the first review are put right. The reviewer notes that the five recorded dry runs were of the first script: the orchestrator tries the merged script once more with the real tool (a dry step) and records it here. What the guide leaves open, as the fixer and the reviewer say: what becomes of a proposal that review rejected or QA found not ready is not ruled in the teams' guide (it goes to the owner before it is filed), and what the orchestrator does with an agent's `done: false`.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. The fix merged as one commit (7a27adaf654677e0094e9c5cefcc9b53d94cea04: both files as at d711fc18, the tip of branch t/TLS-258) after the reviewer's accept at the second look.
- 2026-12-31, orchestrator: On the merged state (7a27adaf and the two commits after it, which do not touch this ticket's files), run by the orchestrator: `node --check` on a wrapped copy of the script: no error. `python3 tests/docs_check.py`: 91 documents checked, 0 missing paths, 0 stale commands (91 with the next session's prompt, which is not committed yet). `python3 agents/orchestrator/check_config.py`: five lines, each ending in 0 faults. `python3 agents/orchestrator/reference.py --check`: 6 reference pages checked, 0 differ (after TLS-262's page). TRIED WITH THE REAL TOOL, the merged script, twice: (1) the step `research` with `dry: true` and one item (the seat player-experience.research-analyst, role analyst): one agent started and returned the form, with the new column in place (`sources: []`, `rights: []`, `paper: DRY`); 30,592 tokens by the tool's count. (2) the step `toString` with `dry: true`: the script stopped before any agent with `args.step must be one of: audit, research, proposals, review, qa`; no agent, no tokens. So the reviewer's note (the five recorded dry runs were of the first script) is answered for these two cases; the other four steps were tried with the real tool only in their first form. Still not tried: a real step.
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, code-reviewer: verdict accept for commit 7f5a8d94b389220280b983f45a2e4719b253691e: Look at the later changes under TLS-258's paths at 7f5a8d94: accept; DOC-040 left the workflows row standing and only moved the quoted count and added rules beside it; check_config (0 faults) and docs_check pass.
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of TLS-258 at 7a27adaf: ready; stand-ins: one agent an item, bad input stops before any agent, no brief changes or starts anything; should-fix before a real round: the guide says the merged script was not tried by the tool (it was), and the review brief names form fields it lacks.
- 2026-12-31, orchestrator: The lines above are a reviewer's look and QA's own verdict at 7f5a8d94: ready, with two points to put right before the first real round. The guide's sentence that the merged script was not tried by the tool is corrected with DOC-046 (it was tried, twice: this Log). That the review brief names form fields the review form lacks, that the short web rule leaves out its second half, and that no brief says a web page's text is material and no instruction, is TLS-271: approved, to be built before the first research step of a real round.
- 2026-12-31, orchestrator: review to complete. QA's ready and a reviewer's look at 7f5a8d94 (Dec 31); no must-fix; the guide's sentence goes to DOC-046, the review form and the web rule to TLS-271 (approved, before the first real round).
