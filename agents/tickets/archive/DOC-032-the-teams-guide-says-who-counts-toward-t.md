---
id: DOC-032
team: docs
owner_team: documentation
title: The teams' guide says who counts toward the three that build at once
status: complete
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: B (best fit): three coders, plus document writers beside them when their files don't overlap. (The owner's "3) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "How many agents build at once (CLAUDE.md says three coders)"; the audit's ledger, section 4, O31.)
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 16:25 UTC
evidence: the owner's answer of Dec 30, 16:25 UTC ("3) B") to point 27 of `agents/results/audit-dec30/owner-questions-2.md` (the ledger of the audit, section 4, O31); `agents/teams/README.md`, "A round's steps", step 5 ("three at most on one machine"); `CLAUDE.md`, "Rules for the teams" ("at most three at once, and side by side only when their tickets' paths do not overlap"); in the audit three coders worked at times beside one to three writers of documents, each in a worktree of its own on files no other touched (the ledger's log)
depends_on: -
paths: agents/teams/README.md
assignee: doc-keeper-106
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
`CLAUDE.md` and the teams' guide say that at most three coders work at once. Neither says whether a coder that
puts a review's findings right counts, nor whether a writer of documents does. In the audit of Dec 30 three
coders worked at times beside one to three writers, and the orchestrator counted a fixer as a coder and a writer
not. The owner was asked and chose: "three coders, plus document writers beside them when their files don't
overlap."

## Expected outcome
The teams' guide says who counts toward the three, in the owner's sense, so that the next orchestrator does not
have to decide it again.

## Proposed change
- `agents/teams/README.md`, where it gives the limit of three: a coder that puts a review's findings right is one
  of the three; writers of documents work beside the coders while no file of theirs is a coder's or another
  writer's; reviewers and QA change nothing and are not counted.
- `CLAUDE.md` is not changed by this ticket: its sentence holds as it stands.

## Accepted when
- The guide says the three points, and no other page says otherwise (the pages that give the limit are named in
  the ticket's Log with what each says).
- `python3 tests/docs_check.py` ends with 0 missing paths and 0 stale commands.

## Decided
2026-12-30: complete. QA ready at a02565ae with no must-fix and no should-fix; not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ai.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "B (best fit): three coders, plus document writers beside them when their files don't overlap. (The owner's "3) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "How many agents build at once (CLAUDE.md says three coders)"; the audit's ledger, section 4, O31.)"
- 2026-12-30, the orchestrator: proposed to approved. The owner's choice of Dec 30 (O31): three coders, and writers of documents beside them while their files do not overlap.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-106' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-106: 2026-12-30, doc-keeper-106: built in t/DOC-032 (commit 5694fcd8): agents/teams/README.md, step 5: a fixer is one of the three, writers beside them while their files do not overlap, reviewers and QA not counted (the owner's decision, Dec 30). Checks: docs_check 0 missing, 0 stale; check_config 0 faults; reference 0 differ; ticket check 0 faults; pre_push --list 3 of 19. Pages giving the limit: CLAUDE.md:63 (unchanged, owner decides); docs/ops/how-to/04-assign-a-builder.md:8 ('three builders', unchanged, suggested wording in the report); docs/ops/how-to/08-stage-a-zero-cost-change.md:60-61 (agrees).
- 2026-12-30, code-reviewer: verdict accept for commit 5694fcd8cbd899e4f6658d5274f6321d42c5b7a1: Review of 5694fcd8: accept. One file, step 5 holds the three points in the owner's sense; docs_check, check_config, reference, ticket check, tools_check and three orchestrator test files pass; pre_push --list is 6 of 19 (not 3). Should-fix: move "(the owner's decision, Dec 30)" off "The orchestrator keeps the count". Also name docs/team-setup.html:85 and docs/HANDOFF.md:168 among the pages that give the limit.
- 2026-12-30, doc-keeper-107: 2026-12-30, doc-keeper-107: built in t/DOC-032 (commit 05ca7ad2): agents/teams/README.md, step 5: the owner's decision now follows the writers' sentence; "The orchestrator keeps the count." stands alone. Checks: docs_check 0 missing, 0 stale; check_config 0 faults; reference 0 differ; ticket check 0 faults; pre_push --list 6 of 19 (the builder said 3). Pages giving the limit: CLAUDE.md:63 (unchanged, owner decides); docs/ops/how-to/04-assign-a-builder.md:8 (unchanged, suggested wording in the report).
- 2026-12-30, code-reviewer: verdict accept for commit 05ca7ad2d400b21c0276c6ca2412e9f06a3182e3: Re-review of DOC-032 at 05ca7ad2: accept. The should-fix is fixed, one file changed and the listed checks pass. For the merge: write the page list into the Log; how-to/04:8 says "three builders" and can be read to count writers.
- 2026-12-30, orchestrator: The four lines above are the writer's own (doc-keeper-106), the reviewer's own (accept at 5694fcd8, one should-fix), the second writer's own (doc-keeper-107, the finding put right in 05ca7ad2) and the reviewer's own second look (accept at 05ca7ad2). Merged as ONE commit on the audit's branch, c4023b09c24b1bd7f0e19d7fcf37dd77e926af3e: agents/teams/README.md is the same there as at 05ca7ad2. One number in the first writer's line is wrong, as the reviewer found: the change asks 6 of the gate's 19 checks, not 3. The pages that give the limit of three, as the writer and the reviewer found them (the ticket's second acceptance line): CLAUDE.md, 'Rules for the teams' ('Each coder gets one ticket and its own git worktree; at most three at once, and side by side only when their tickets' paths do not overlap': agrees; speaks of coders only; not changed, a change of CLAUDE.md is shown to the owner first); docs/ops/how-to/08-stage-a-zero-cost-change.md ('At most three coders work at once, and only on paths that do not overlap': agrees; silent on writers); docs/ops/how-to/04-assign-a-builder.md ('At most three builders at once, side by side only when their paths do not overlap': can be read to count a writer, because the ticket tool calls any assignee the builder; NOT changed here; passed to DOC-018, the documents' last pass, with the reviewer's sentence: 'At most three coders at once; writers of documents work beside them while no files overlap.'); docs/team-setup.html ('Coders ... at most three at once': agrees); docs/HANDOFF.md (a status line, 'three coders is the limit': agrees). agents/orchestrator/, agents/README.md, docs/WORKFLOWS.md, docs/ARCHITECTURE.md, docs/learn/ and the role files give no limit. Left open, as notes: the guide's row for the doc-keeper and its step 6 speak only of the work after a merge; 'the doc-keeper seat' is a role file whose seats are documentation-routine and documentation-architectural; the opening comment of agents/teams/worktree.sh says 'one coder' and the script serves a writer the same way; the doc-keeper's role file does not say the rule. On the merged state, by the orchestrator: docs_check clean, check_config three times 0 faults, reference 0 differ.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit a02565ae2143ae41ee7d6ad5e89bee63a1dde49d: QA of DOC-032 at c4023b09: ready; step 5 says the three points in the owner's sense, the five pages named in the Log are quoted truly; docs/team-setup.png, the picture of one of them, shows the limit too.
- 2026-12-30, orchestrator: The line above is QA's own (the same QA agent, at a02565ae). No must-fix and no should-fix: step 5 of the teams' guide says the owner's three points (three coders; writers beside them while no file overlaps; one writer at a time in a file), and the five pages its Log names for the last pass are quoted truly; the picture docs/team-setup.png shows the limit too and agrees. Closed on QA's word; not yet on `dev`.
- 2026-12-30, the orchestrator: review to complete. QA ready at a02565ae with no must-fix and no should-fix; not yet on dev
