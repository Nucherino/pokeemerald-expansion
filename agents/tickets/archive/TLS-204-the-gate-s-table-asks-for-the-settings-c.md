---
id: TLS-204
team: tools
owner_team: engineering
title: The gate's table asks for the settings check for a `.claude` folder written in any case
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by two reviewers of TLS-174
evidence: the first review of TLS-174 (at `459ddd8c`, a note: `check_config.py`, lines 51 and 52, matches role files and settings files under `.claude/` without regard to case) and the review of its merge (at `b2189db9`, by runs: in a made-up folder the settings check's `head_faults` names `app/.Claude/commands/x.md` for a model in its head, while `pre_push.needed()` gives that path, `app/.CLAUDE/skills/y/SKILL.md` and `.Claude/commands/x.md` only the three checks every change gets); the same review, a note: `settings_check_reads()` in `agents/orchestrator/tests/test_routing.py` does not use the pattern for the heads of command and skill files that came with TLS-188
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
assignee: coder-138
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Since TLS-174 a change to a file that the settings check reads asks for that check. The settings check reads a
`.claude` folder written in any case, because on a file system that does not tell capitals from small letters
(the owner's PC) `.Claude/` and `.claude/` are one folder. The gate's table names the folder in small letters
only. A push that changes only `app/.Claude/commands/x.md` is therefore asked for three checks and not for the
settings check, although that check would name a model set in the file's head. No such file exists today.
The test that holds the table to what the settings check reads has a list of its own, and that list leaves out the
heads of command and skill files, which the check reads since TLS-188: the test cannot see this gap.

## Expected outcome
A change to a file under a `.claude` folder, in any case and at any depth, asks for the settings check, and the
test's list of what the settings check reads is the check's own, so that a later read cannot be left out unseen.

## Proposed change
- `agents/config/test-routing.yaml`: the rule (or rules) for `.claude` cover every case. The builder reads how
  the gate turns a rule's pattern into a match (`pattern` in `agents/orchestrator/pre_push.py`, which this ticket
  does NOT change) and writes the rule in a form that function takes; if no form of a rule can say it, the
  builder stops and says so, and the gate's own function becomes a question for TLS-177.
- Only `rules` differs, and no path asks for fewer checks or guards (the test that holds that passes unchanged).
- `agents/orchestrator/tests/test_routing.py`: `settings_check_reads()` takes the heads' pattern from
  `check_config.py` itself; a test with made-up paths in three cases and at three depths.
- `docs/ops/reference/push-gate-checks.md`: written by `python3 agents/orchestrator/reference.py`.
- This changes the gate's table: the push that carries it needs the guard `gate` approved by a second party.

## Accepted when
- New tests, each failing without the change: `.Claude/commands/x.md`, `app/.CLAUDE/skills/y/SKILL.md` and
  `docs/.claude/Commands/x.md` each ask for the settings check; the list of `settings_check_reads()` holds the
  heads of command and skill files.
- Over every tracked file and over made-up paths, old table against new: none asks for fewer checks or guards.
- `python3 agents/orchestrator/reference.py --check`: 0 differ.

## Decided
2026-12-30: complete. QA: ready at ec07588b, no must-fix; the merge reviewer accepted at the same commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ah.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that two reviews of TLS-174 found, of the kind the owner's answer O27 names: it makes the gate ask for MORE (the settings check for a `.claude` folder written in any case) and for less nowhere; filed after that answer and approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them (page 3 of the questions); its paths name no frozen surface of the audit (not .claude/settings.json itself: the table that says which checks a change of it asks for). It waits for TLS-174 and TLS-177, which hold the same files.
- 2026-12-30, orchestrator: From QA of TLS-174 (Dec 30, at 12f784b2), its one should-fix, for this ticket's builder: a script without a file ending that begins with #! under agents/results/ is read whole by the settings check (check_config.set_elsewhere finds 'it holds --model' in a made-up agents/results/a/run) and asks for no settings check at the gate (pre_push.needed gives 3 checks, config not among them); test_routing's settings_check_reads() takes any #! file outside NOT_READ, so a later push that holds such a file and runs the orchestrator's tests would fail on it. No such file exists today. It is the third gap of the table beside this ticket's two (the folder in capitals, the heads): close it here, with a test that fails without it.
- 2026-12-30, orchestrator: The third gap named in the line above belongs to what this ticket builds, although the section 'Accepted when' cannot be written again after the approval (the tool: 'its sections are written only before it is approved'): a made-up agents/results/a/run, a script without a file ending, asks for the settings check, shown by a new test that fails without the change; a stored record there that the settings check does not read (notes.md, data.csv, a .json record) asks for no more than before. If the table's patterns cannot name a file without an ending, this part is not built, the other parts are, and the builder's report says what the pattern function would need. The reviewer reads the change against this line too.
- 2026-12-30, the orchestrator: assignee set to 'coder-138' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-138: coder-138: built at f635a60a; the table asks for config for a .claude folder in any case (spellings written out, as patterns have no classes) and for a file under agents/results/ without an ending; the test's list holds the command and skill heads; 134 tests OK, reference 0 differ, old against new: none asks for less; open: a #! file there with an unknown ending or a dot name; docs/WORKFLOWS.md row to be updated.
- 2026-12-30, code-reviewer: verdict accept for commit f635a60a72c7ee09eac68c4c94d345ed30bda910: Review of TLS-204 at f635a60a: accept. The three new tests fail on the base table and under one-line breaks; 134 tests OK; old against new over 33,605 tracked and 871 made-up paths asks for less nowhere; only the three ticket paths changed. For the merge: docs/WORKFLOWS.md "Which checks for which change" lags the table; the push needs the guards gate and test-folders.
- 2026-12-30, orchestrator: The two lines above are the builder's own and the reviewer's own (2 agents, 204,575 tokens; the builder took six minutes). Accepted with notes only; the reviewer broke the change three ways and each new test failed, and compared old table against new itself (33,605 tracked and 871 made-up paths: none asks for less). The orchestrator's decisions on the notes. (1) A `#!` file under agents/results/ whose name has a dot and an unknown ending is still not asked for: no pattern can see a file's first bytes; left as a known limit, since no such file is tracked and the evidence check holds what is stored there. (2) The test's list still names the settings check's three patterns by hand: left, with this line as the note; a fourth pattern in check_config.py would need the list's line too. (3) The generated page's first new row lists 189 patterns and is hard to read: left; the page is the script's output and matches the table, and three wider patterns would ask for other dot folders too. (4) The row of docs/WORKFLOWS.md lags the table: the batch's one writer writes it with the builder's old and new cells (not among this ticket's paths as a builder's file). Not merged yet: it goes onto the audit's branch as one commit with its documents, after the documents ticket that changes the same section (DOC-031). The push that carries it needs a second party's word for the guards `gate` and `test-folders`.
- 2026-12-30, code-reviewer: verdict accept for commit 195496efb636c9ef7f5d41c262cf3d6034cbccf2: Review of the documents of TLS-204 at 195496ef: accept. The WORKFLOWS row matches pre_push.needed on tried paths; reference.py --check, docs_check and ticket.py check pass; note: agents/results/.x gets no settings check (code, not documents).
- 2026-12-30, code-reviewer: verdict accept for commit 030277831b4372e19ffbb5b73a6725982fbb785d: Second look at the documents of TLS-204 at 030277831b4372e19ffbb5b73a6725982fbb785d: accept; the two WORKFLOWS.md rows match pre_push.needed on made-up paths, no generated page was edited by hand, docs_check, reference --check and ticket check pass.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own (its first look and its second, after another writer's one correction, which was in the handoff and not in this ticket's documents). The writer (doc-keeper-110) gave no line of its own; from its report: the row of docs/WORKFLOWS.md, 'Which checks for which change', that starts 'anything but a document' now says that a `.claude` folder counts in any case and that a file under agents/results/ whose name holds no dot asks for the settings check; it wrote 'holds no dot' where the builder proposed 'has no ending', because the table's exception also passes a name such as `.x` (asked of `pre_push.needed`). The documents' pass for this ticket and TLS-184: 4 agents, 315,624 tokens. One note of the reviewer is about the table itself: a script named like agents/results/.x asks for no settings check, although the check would read it; kept for TLS-185's builder, who changes the same table next. Merged onto the audit's branch as ONE commit, code and documents (3651860c): each of the three files under the ticket's paths is the same as in the commit the code's reviewer accepted (f635a60a) and as the documents' reviewers read (compared). On the merged state: test_routing, test_check_config, test_pre_push and test_reference, 'Ran 195 tests in 182.742s', OK; reference 0 differ; the settings check's four lines 0 faults; documents check clean. The push that carries it needs a second party's word for the guards `gate` and `test-folders`.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit ec07588b2312fe181e1c6c413d3648307c3638d1: QA of TLS-204 at 3651860c: ready; no path asks for fewer checks or guards (33,663 tracked, 519 made-up); the only checks added are the settings check; its 3 new tests fail on the old table; no must-fix.
- 2026-12-30, orchestrator: The line above is QA's own (the QA seat; an agent that built and reviewed none of this batch, in a checkout of its own at `ec07588b`): ready, no must-fix, no should-fix; it tried 33,663 tracked and 519 made-up paths and found none that asks for fewer checks or guards. Closed on QA's word.
- 2026-12-30, orchestrator: The orchestrator's line above ends "Closed on QA's word", and that is not so yet: the ticket tool refused the closing (19:13 UTC), rightly. The merge of TLS-185 changed all three files under this ticket's paths after its reviewer's verdict, and the orchestrator had asked the merge reviewer of this batch for TLS-203 and DOC-031 only: a slip of the orchestrator's, found by the tool. A reviewer that built none of the batch reads this ticket at `ec07588b` now; it closes on that word and QA's.
- 2026-12-30, code-reviewer: verdict accept for commit ec07588b2312fe181e1c6c413d3648307c3638d1: Merge review of TLS-204 at ec07588b: accept. Only TLS-185 changed its files (guard approvals); the .claude and no-dot rules hold, 135 tests OK, reference 0 differ, none of 33,659 tracked files asks for less than at 3651860c.
- 2026-12-30, orchestrator: The line above is a reviewer's own (the code-reviewer seat; an agent that built none of this batch; 77,747 tokens for this ticket and DOC-030): the merge review at the batch's tip, which the ticket tool asked for (the line of 19:14 above). Two notes, neither new with the later merge: a script named `agents/results/.x` asks for no settings check (the known gap of TLS-185's Log), and one of the made-up paths of the ticket's test asked for the settings check before the change too. With QA's `ready` at the same commit: closed.
- 2026-12-30, the orchestrator: review to complete. QA: ready at ec07588b, no must-fix; the merge reviewer accepted at the same commit
