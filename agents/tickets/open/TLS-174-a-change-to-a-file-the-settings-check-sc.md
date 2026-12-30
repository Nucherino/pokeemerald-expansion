---
id: TLS-174
team: tools
owner_team: engineering
title: A change to a file the settings check scans asks for the settings check
status: review
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: a follow-up from the reviews of the routing table's ticket
evidence: the two reviews of TLS-120 (the ticket's Log, Dec 30): `check_config.py` scans scripts and documents at run time (session tools that may not be named, retired names), and most of them, `agents/mcp/mcp_server.py` among them, do not ask for the check `config`; `app/*.mk` asks for neither `config` nor `orchestrator-tests` although `test_locks.py` reads it through `make -n`
depends_on: TLS-120
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md
assignee: coder-118
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_routing.py agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
TLS-120 made every check run that imports a changed file, or that loads it by path in the case of the tools
check. The settings check is left: `agents/orchestrator/check_config.py` reads role files, launchers, briefs and
scripts when it runs, and a change to most of them does not ask for it. So a change can still reach `dev` without
the one check that reads the changed file. The same holds for `app/*.mk`, which a lock test reads through
`make -n`.

## Expected outcome
Every file that `check_config.py` opens when it runs asks for `config`, and `app/*.mk` asks for the
orchestrator's tests; the test of the table names how it knows.

## Proposed change
- List what `check_config.py` opens (as TLS-120 did for `tests/tools_check.py`: by reading the code, with an
  audit hook on its own process as a second look), and add rules for those paths.
- A rule for `app/*.mk`.
- A rule that makes a change of `agents/mcp/cloud_setup.sh` ask for `orchestrator-tests`: the class `Setup` of
  `test_pre_push.py` reads that file (the line that switches the push hook on, TLS-116), and today a change of
  it asks for the play checks only (found by QA of TLS-120). The same look for every other file a test under
  `agents/orchestrator/tests/` opens outside its own folder.
- `test_routing.py` names the files in a test of its own; the expected lists of `test_pre_push.py` that change
  are corrected in the same commit, and only by additions.
- The table of `docs/WORKFLOWS.md`, "Which checks for which change", and the generated reference page follow.

## Accepted when
- The new test fails on the table as it is before the change, for each file it names.
- No path asks for fewer checks than before (TLS-120's test of that passes unchanged).
- Only `rules` differs in the table: no check's command, kind, tier, pass or fail line, parts, guard or second
  party changes.
- The number of checks a change to a document alone asks for is stated in the ticket's Log before and after: if
  it grows for every document, say so and stop for the orchestrator's word.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-m.md.
- 2026-12-30, orchestrator: QA of TLS-120 (08:22 UTC, Dec 30) found one more path of this kind: `agents/mcp/cloud_setup.sh` is read by `agents/orchestrator/tests/test_pre_push.py` (class `Setup`, the test of the line that switches the push hook on, TLS-116), but a change of it asks for no `orchestrator-tests`. The Proposed change gains a line for it. The ticket has no yes and is not approved, so its text may change.
- 2026-12-30, the orchestrator: section 'Proposed change' written.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From the builder of TLS-135 (coder-61, Dec 30, its report on `f4ed2787`; not yet read by its reviewer): the settings check now reads every tracked script for a model or an effort (`git ls-files`; 195 files read), but the push gate asks for the check `config` only on some paths, so a new script under `agents/mcp/`, `agents/sim/` or `app/dev_scripts/` is not checked at its push. The builder's proposal for the table: paths `agents/mcp/**`, `agents/sim/**`, `app/dev_scripts/**`, `Makefile`, `*.sh`, `*.py`, checks `config`, with the reason "check_config reads every tracked script for a model or an effort". It is this ticket's subject: build the rule from what `check_config.py` reads at this ticket's base, not from this list.
- 2026-12-30, orchestrator: From QA of TLS-175 (Dec 30, at `0f5d5bf5`), for this ticket's builder: the settings check now faults a second settings file or a permission mode in a role file under ANY `.claude/` folder, but the gate's table asks for the check `config` only for some folders: `pre_push.needed()` for `docs/.claude/settings.local.json`, `app/.claude/agents/x.md` and `showcase/.claude/settings.json` gives the always-run checks only, and for `app/.claude/settings.local.json` the build's checks and no `config`. A file under a `.claude/` folder anywhere in the tree is a file the settings check scans: it asks for `config`, with a test for each of the four paths.
- 2026-12-30, orchestrator: Seen at a merge on Dec 30 (`pre_push.py --list --base 883a601c`): `agents/.gitignore` is a path no rule of the table knows, so a change of one ignore line asks for every check, the play checks included. For this ticket's builder: say in the report which checks an ignore file should ask for and why; add a rule only if it asks for no fewer checks than the files it hides could need (an ignore file can hide a stored result from the evidence check), with a test.
- 2026-12-30, orchestrator: assignee set to 'coder-118' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-118: TLS-174, builder: not built. Rules covering all that check_config.py reads take every document it scans from 3 checks to 4 (82 tracked .md files), so it stopped for the orchestrator's word; nothing committed, base checks pass.
- 2026-12-30, code-reviewer: verdict fix for commit 459ddd8c37246b90880c5cecc9ef59916407c98c: Review of TLS-174 (coder-118): nothing built or committed (HEAD = base 459ddd8c), checks green. The stop holds: four named documents would go from 3 checks to 4, and 82 of 1032 tracked .md files would grow. Waits for the orchestrator's word before a build; the next build should also match .claude without regard to case.
- 2026-12-30, coder-119: TLS-174: built (39824c5b scripts, settings, app/*.mk, .claude and test reads; 98bbef80 documents). One document the settings check searches goes from 3 checks to 4 (82 of 1032 .md files; records stay at 3), for the orchestrator to accept or drop with 98bbef80. 85 routing and gate tests pass; the reference page is to be written at the merge; docs/WORKFLOWS.md conflicts with the current integration branch.
- 2026-12-30, code-reviewer: verdict accept for commit 98bbef80c8277245cc8cac613d6b5524590abe67: Review of TLS-174 at 98bbef80: accept. Only `rules` differ and no path asks for fewer checks or guards; one searched document alone goes from 3 to 4 checks (82 of 1032 .md files, not every document); 85 tests of test_routing and test_pre_push pass; at the merge write push-gate-checks.md and add the count to this Log.
- 2026-12-30, orchestrator: The four lines above are their agents' own, in the order things happened. (1) The builder (coder-118) stopped and built nothing, as its brief told it to when one document alone would ask for more checks: the settings check searches the documents under docs/, agents/, tests/, showcase/ and .claude/ for retired names, so a rule for all that it reads takes such a document from 3 checks to 4. (2) The reviewer read that nothing was built ('fix', at the base) and said the decision was the orchestrator's, and that no fixer should be sent before it. (3) The orchestrator's own script sent a second coder all the same: it treated the reviewer's 'fix' as a list of points to put right. That is a fault of the script, not of an agent, and it is corrected (a builder's 'not done' now comes back to the orchestrator before any review or second coder). The second coder (coder-119) built the ticket in two commits and kept the open point apart: `39824c5b` leaves every document at 3 checks, `98bbef80` adds the settings check for a searched document. (4) The reviewer's second look: accept at `98bbef80`; only `rules` differ, no path asks for fewer checks or guards over every tracked file and sixteen made-up paths, each new test fails on the base's table. DECIDED by the orchestrator, after the fact and on what was measured: `98bbef80` stays. The count the last 'Accepted when' line asks for: a change to ONE DOCUMENT ALONE that the settings check searches (docs/STORY.md, agents/README.md, tests/README.md, and 79 more: 82 of the 1032 tracked .md files) asks for 4 checks where it asked for 3; the fourth is `config`, a quick check of about two seconds; the tickets' files, the records under agents/results/ and every other document stay at 3. That is what the ticket's 'Expected outcome' says (a file the settings check reads asks for it), and it makes a push be asked for more, never less. The stop in the brief was the orchestrator's own guard against a larger cost, and this is not one. What else grows, for the landing's reader: scripts under agents/mcp/ and agents/sim/ now also ask for the orchestrator's tests (about five minutes), because one of those tests reads every script. `agents/.gitignore` gets no rule and keeps all 19 checks. At the merge: the page of the gate's checks is written by its script, and docs/WORKFLOWS.md takes the audit branch's `.claude` row and then this ticket's three rows.
- 2026-12-30, doc-keeper-66: Documents of TLS-174 (f66e3f98): in docs/WORKFLOWS.md the new row for the settings check no longer says 'every script' (the check skips scripts in tests/, in the orchestrator's tests and in app/ outside app/dev_scripts/); guide 08's example of a documents-only commit shows docs/STORY.md and 4 of 19, copied from a run in a made-up repository; the page of the gate's checks is written by its script (4 rows added). docs_check 0 missing and 0 stale, reference --check 0 differ, the ticket check 0 faults. Left alone, wrong before this ticket: tutorial 4, step 2, quotes a rule without `story`; the older `.claude/` row of WORKFLOWS.md says more than is read.
- 2026-12-30, code-reviewer: verdict accept for commit f66e3f98c646cfbbcd7e5327c8f2f29e36b411f5: Review of the documents of TLS-174 at f66e3f98: accept; the changed sentences match the code (tried in made-up repositories), reference --check 0 differ, docs_check 0 missing and 0 stale, ticket check 0 faults, test_routing 16 OK, test_pre_push 69 OK; a searched document alone asks for 3 checks before and 4 after.
- 2026-12-30, orchestrator: The line of doc-keeper-66 above is put together by the orchestrator from the writer's report (the writer gave no line of its own; every clause is the report's); the line after it is the documents' reviewer's own. Two older faults the writer and the reviewer named go to the documents' tickets: tutorial 4's quoted rule lacks `story` (DOC-018's last pass), and the `.claude/` row of docs/WORKFLOWS.md (DOC-031, which holds that file). The merge: docs/WORKFLOWS.md has moved on the audit's branch since this ticket's base (the rows of TLS-149, TLS-146 and TLS-188), so the merged file is not the reviewed one; a reviewer reads the merged commit before the ticket moves on.
- 2026-12-30, code-reviewer: verdict accept for commit b2189db92dd7059eba3b7c072517e49781fca2c3: Review of the merge of TLS-174 at b2189db9: accept; five files equal f66e3f98, WORKFLOWS gains just the three rows, 127 tests OK, no path asks for less. Follow-ups: the table misses .Claude in capitals; of 82 documents that gain config only 58 go from 3 to 4 (22 go 4 to 5, 2 go 8 to 9).
- 2026-12-30, orchestrator: The line above is the reviewer's own: a reviewer that built none of this read the orchestrator's merge (`b2189db9` on the local branch `t/merge-h`: the ticket's three commits on the audit's branch as it stood at 15:19, with docs/WORKFLOWS.md merged by hand) and ran the tests on the merged state. Over 33,596 tracked files 1,341 ask for more and none for fewer checks or guards; only `rules` differs (26 before, 30 after, every old one kept). A CORRECTION of the count in the orchestrator's line above and of the last 'Accepted when' line's answer: 82 documents gain the settings check, and of those 58 go from 3 checks to 4, 22 from 4 to 5 and 2 from 8 to 9 (documents that already asked for more for another reason). Its should-fix is in the accepted code, not in the merge: the settings check reads a `.claude` folder written in any case (on the owner's PC `.Claude/` and `.claude/` are one folder), and the table's rule names it in small letters only, so `app/.Claude/commands/x.md` asks for three checks and not for the settings check. The first reviewer had asked for it too. It goes to a ticket of its own (TLS-204, filed with this line), with the reviewer's third note (the test's own list of what the settings check reads leaves out the heads of command and skill files, which came with TLS-188).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: The orchestrator's checks on the merged state of this batch's four tickets (the whole folder of the orchestrator's tests once, under the third landing's load: 645 tests, three failed, all three among the tests TLS-127 names, each passed alone): written out in the Log of TLS-151.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 12f784b24276313a12acfeed12317d8c4cd9045d: QA of TLS-174 at 19e25532: ready; no tracked or made-up path loses a check or guard; 1,341 and 82 hold; 43 failures on the old table (36 claimed); one gap, no such file today: a #! script with no ending under agents/results/ asks no settings check.
- 2026-12-30, orchestrator: The line above is QA's own (in a checkout of its own at `12f784b2`, an agent that built and reviewed none of it): ready, no must-fix; over 33,602 tracked and 39,478 made-up paths, old table against new, 1,341 ask for more and none for less, and no path loses a check or a guard. Three corrections of this ticket's earlier lines, from QA: (1) 'each new test fails on the base's table' holds for four of the five: `test_a_path_beside_the_new_rules_that_no_rule_knows_still_gets_every_check` passes on the old table too (it guards against a loss); (2) on the old table the folder's routing tests give 43 failures, not the 36 the line claimed; (3) 'records under agents/results/ stay at 3' is not true of 72 stored command scripts there, which gain the settings check and the orchestrator's tests (18 go from 3 to 5 checks, 54 from 4 to 6): more is asked, never less. QA's one should-fix is a gap for a kind of file that does not exist today: a script without a file ending that begins with #! under agents/results/ is read whole by the settings check and asks for no settings check; it goes to TLS-204 (the table's other two gaps), as QA suggests. Notes kept: test_tickets.py reads every ticket file and those ask for no orchestrator's tests (an older decision; the ticket check always runs); `app/.claude/x` and two pictures over 400 kB ask for the settings check though it does not read them (cost 0.8 s); seven expected lists of older tests in test_pre_push.py were widened, none loosened. QA's sentences for the guards gate and test-folders are kept for the next landing.
