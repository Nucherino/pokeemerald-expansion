---
id: TLS-212
team: tools
owner_team: engineering
title: A command that works through a folder: one rule in the teams' guide and in every role file
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best for us: rule in role files. The rule goes into every role file and the teams' guide, and the settings check faults a role file without it (ticket TLS-212, built now with reviewer and QA). [The option the owner chose, as it was put to them on Dec 30; answered at 19:29 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: the ledger of the audit, section 10, 18:38:53 to 18:39:20 UTC (Dec 30): a coder's probe script failed on a relative path and its later lines ran `chmod -R u+rwX`, as root, in the parents of its scratch folder up to the machine's root; by the entries' change times the command went through nearly all of the main checkout, 838,004 entries of the worktrees' folder, /root, /tmp and most of /usr; no tracked file changed (every worktree's `git status` was empty) and the evidence check was clean; TLS-195's Log (the builder's own report and the orchestrator's note)
depends_on: -
paths: agents/teams/README.md, .claude/agents/coder.md, .claude/agents/senior-coder.md, .claude/agents/code-reviewer.md, .claude/agents/qa-release.md, .claude/agents/doc-keeper.md, .claude/agents/team-lead.md, .claude/agents/analyst.md, .claude/agents/artist.md, .claude/agents/inspector.md, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
assignee: coder-173
reviewer: code-reviewer
tests: python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest test_check_config; python3 tests/docs_check.py
tokens: 0
---

## What
Every agent on the orchestrator's machine works as root, beside every other agent's worktree and the one
`.git` they all share. Nothing but its brief keeps a command of its own inside its folder. On Dec 30 a coder's
cleanup line, written with a relative path after a step that had failed, changed file modes from the machine's
root down. It did no harm that was found: root is not bound by the bits it added, git saw no change, and the
frozen files were intact. A line of the same shape with `rm -r` would have removed the repository, every
worktree and the session's records. Since then the orchestrator's launch texts carry a rule; a role file does
not, so an agent started without such a text does not have it.

## Expected outcome
Every seat that may run commands has the rule in its own role file, in the same words, and the teams' guide
says it once for people. The settings check faults a role file that lacks it, so it cannot be dropped silently.

## Proposed change
One paragraph, the same in each role file under `.claude/agents/` and in `agents/teams/README.md`: a command
that works through a folder and everything below it (`chmod -R`, `rm -r`, `find` with `-delete` or `-exec`,
`git clean`) is run only with an absolute path that begins with the agent's own scratch folder or worktree,
after `test -d` on that path; never with a relative path, a variable that could be empty, or after a `cd`
whose failure the line does not stop at; a script of several lines begins with `set -eu`; a command that
changed something outside the agent's own folders is reported first, with the command and the time.
`agents/orchestrator/check_config.py`: one rule more, a role file without that paragraph is a fault.
It changes what every seat is told and adds a rule to the settings check: the owner's yes.

## Accepted when
- Each role file and the teams' guide hold the paragraph; the settings check names a role file from which it
  is taken out (a test in a made-up repository), and gives 0 faults on the repository.
- No other line of a role file changes: not its model, its effort, its tools or its turns.

## Decided
2026-12-30: complete. QA: ready at 56ca01e6 (no must-fix); a reviewer's look at the later change under its paths: accept at the same commit; merged on the audit branch as 7f9f76cb; not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed after the accident of Dec 30, 18:38:53 to 18:39:20 UTC (the ledger's log; TLS-195's Log). The owner's yes is needed (it changes what every seat is told and adds a rule to the settings check). Until then the rule stands in every launch text and in the 21 prepared notes files (since 18:58 UTC), which only the orchestrator's own launches carry. It goes to the owner with two other ways (the audit's questions, page 3): builders on machines of their own, which costs tokens beyond this session; or the launch texts alone, as now.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: rule in role files. The rule goes into every role file and the teams' guide, and the settings check faults a role file without it (ticket TLS-212, built now with reviewer and QA). [The option the owner chose, as it was put to them on Dec 30; answered at 19:29 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'coder-173' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-173: built at 119afde3 (t/TLS-212): one paragraph on commands that work through a folder in the nine role files and the teams' guide; its words are FOLDER_RULE in check_config.py; new rule folder_commands (own printed line); two sentences of the script put right. test_check_config 90 OK (8 new, all fail on the old script); test_routing, test_reference, test_pre_push 137 OK; settings, reference, docs, evidence and ticket checks clean; old script against new: no older fault passes. Unsure: three additions to the wording; a commit writes the shared .git, outside the worktree the rule names; role files further down than the root's .claude/agents are not asked.
- 2026-12-30, code-reviewer: verdict accept for commit 119afde3ff46001612d6c0f99043b0805bd86bc9: Review of TLS-212 at 119afde3: accept. Both acceptance lines hold; the 8 new tests fail on BASE; old against new script gives the same exit codes on 16 cases with and without PyYAML; all listed checks pass; no must-fix. Notes: contrived hiding forms still count, the rule's prefix wording, and documents to update at the merge.
- 2026-12-30, orchestrator: The two lines above are the agents' own: the coder and a reviewer that did not build it: accept at 119afde3, nothing to fix (2 agents, 255,498 tokens). The orchestrator's decisions on the notes. (1) The builder's three additions to the paragraph's wording ('and any other like them', 'has no `..` in it', the example with an empty variable) stay: each makes the rule narrower, none wider. (2) 'A path that begins with your own scratch folder' could be read as a prefix of letters (a neighbour folder whose name begins the same), and a link inside the folder that points outside is not covered: kept as the rule's wording, which is the one the owner saw (the ledger, O38); named here as its limit. (3) 'Nothing outside your own scratch folder and worktree is yours to change' is literal, and a commit in a worktree writes the shared git store: kept; a builder's commit in its own worktree is what it is asked for, and the sentence is about files. (4) The check takes a few contrived ways of hiding the paragraph for holding it (an HTML block, a code fence never closed rightly, an indent of two spaces and a tab), and it reads the root's `.claude/agents/` only: known limits of a check whose purpose is that no role file loses the paragraph by accident. (5) Agents started before the merge do not get the paragraph from their role file: the orchestrator keeps it in every launch text until this ticket is on dev. The pages that quote the settings check's output (it prints five lines now) are written by one writer on the integration branch; then the merge as one commit.
- 2026-12-30, doc-keeper-129: The documents (commit ba82645b on the integration branch): TLS-212 documents committed as ba82645b in /home/user/wt/docs-j7, not pushed. - Untrue before: three pages quoted the old third line of check_config.py, two of them also showed four lines instead of five, and the descriptions of the check left out the folder rule. - docs/WORKFLOWS.md (row for `.claude/`), agents/README.md and agents/orchestrator/README.md: added that every role file and the teams' guide hold the paragraph. - docs/ops/reference/teams.md and the learn page 1-who-may-start-and-decide.md: new third line and fifth line, copied from a run; the learn page also explains the fifth. - docs/ops/reference/approvals.md: new third line. The sentence above the block now says 21:15 UTC, `dev` b1c92487 and a checkout holding TLS-212; I re-ran all six commands, and only line 5 printed differently. - Left for you: docs/HANDOFF.md (near line 213) still says TLS-212 "waits for the owner". It was outside my task. - Not shown by these checks: that any agent follows the rule. - One temporary file went in the scratchpad's root instead of under docs-j8/; it is removed.
- 2026-12-30, code-reviewer: verdict accept for commit ba82645b07209c65705d34e1d5cdb4d2e42f0138: Review of the documents of TLS-212 at ba82645b: accept; the changed sentences match check_config.py, the five printed lines match a run, and test_check_config passes (90 tests).
- 2026-12-30, code-reviewer: verdict accept for commit d756d1397d6208ab1a894c88098c184f7c9f33dc: Second look at the documents of TLS-212 at d756d139: accept; no finding was open against it, the five printed lines in the documents match check_config.py, and the document checks pass.
- 2026-12-30, orchestrator: The three lines above are the documents' writer's (doc-keeper-129) and the reviewer's two (accept at ba82645b, and at d756d139 after the other ticket's fix). Decisions on the notes: (1) the sentence over the quoted block in docs/ops/reference/approvals.md now names the writer's own run (Dec 30, 21:15 UTC, in a checkout that holds this ticket): kept; (2) the handoff's line that this ticket waits for the owner is the orchestrator's to put right; (3) the writer says that one temporary file of its own went into the scratchpad's root instead of its own folder and was removed: outside the repository, nothing else touched.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged as 7f9f76cb (code as reviewed at 119afde3, documents as reviewed at d756d139); its tests run on the merged state
- 2026-12-30, orchestrator: Tests on the merged state, by the orchestrator in a checkout of its own at 7f9f76cb (Dec 30, 21:26:36 to 21:30:25 UTC, beside five emulators of the fourth landing's unit tests): `python3 -m unittest test_check_config test_routing test_reference test_pre_push`: Ran 227 tests in 227.871s, OK. On the audit branch at the merge: `check_config.py`: five lines, each ending 0 faults (the fifth: 9 role files and agents/teams/README.md hold the paragraph); `reference.py --check`: 6 reference pages checked, 0 differ; `tests/docs_check.py`: 83 documents checked, 0 missing paths, 0 stale commands; `ticket.py check`: 418 tickets, 0 faults; `tests/evidence_check.py`: 0 changed or missing. The twelve code files are byte for byte those of the reviewed commit 119afde3 (cmp); `.claude/settings.json` is unchanged.
- 2026-12-30, orchestrator: testing to review. merged as one commit; the reviewer accepted the code at 119afde3 and the documents at d756d139, and the merged files are those; its tests passed on the merged state; QA next (batch L)
- 2026-12-30, code-reviewer: verdict accept for commit 56ca01e6899e65cb363dfbec17bca26cb85e9703: Look at the later change under this ticket's paths at 56ca01e6: accept; only the guide's sentence on a hand start's model differs (TLS-132), true of playthrough.py and batch.sh. Role files, check_config.py and its test are unchanged, the folder paragraph is byte for byte d756d139's, and check_config.py gives 0 faults on all five lines.
- 2026-12-30, orchestrator: The line above is a reviewer's own (the same agent and run as the look for TLS-127). Why it was asked: the merge of TLS-132 (7f2d7e56) changed one passage of agents/teams/README.md, a file under this ticket's paths, after the reviewer's accept at d756d139; the passage was read at the commit QA reads (56ca01e6). The reviewer's measure: the paragraph on commands that work through a folder has 790 bytes and the same sha256 at both commits.
- 2026-12-30, qa-release: verdict ready for commit 56ca01e6899e65cb363dfbec17bca26cb85e9703: QA of TLS-212 at 7f9f76cb: ready; role files gain only the paragraph, identical in all nine and the guide; older faults are still named; 8 of 8 new tests fail on the old script; known hiding limits hold (TLS-221).
- 2026-12-30, orchestrator: The line above is QA's own (the same agent and checkout as for TLS-143): ready, no must-fix. Its note: the guide's heading 'What every seat is told' and the sentence 'Every agent has a shell' say more than is so (the player, the interviewer, the caretaker and the orchestrator have no role file; the paragraph's last sentence says what holds for them), and the cloud machines' briefs do not carry the paragraph (they run a fixed list of commands): a wording note for DOC-035, which holds the guide next. Closed on QA's word on the audit branch; not yet on dev.
- 2026-12-30, orchestrator: review to complete. QA: ready at 56ca01e6 (no must-fix); a reviewer's look at the later change under its paths: accept at the same commit; merged on the audit branch as 7f9f76cb; not yet on dev
