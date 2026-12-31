---
id: TLS-286
team: tools
owner_team: engineering
title: Three real games run as a trial, and the settings, the job list and their tests say so while it runs
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: 3 short games [Three types, only to the 2nd Badge. Shows that starting, saving, questions and collecting work before your next session relies on them.] (ledger O99, 12:16 UTC). Heavily recommended: Haiku, high [For the trial of three games, one cloud machine, to the 2nd Badge, each game limited to 2.5 million tokens, valid today only.] (ledger O126, 12:43 UTC).
size: normal
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/results/audit-dec30/ledger.md, section 4, O99 and O126 (the owner's answers of Dec 31, 12:16 and 12:43 UTC); agents/results/audit-dec30/player-round-request.md, section 3 ("Commits that write an approval": the tests that hold the approval's state change in the same commit, and back when the round is over)
depends_on: -
paths: agents/config/resources.yaml, agents/orchestrator/authorized_jobs.json, tests/tools_check.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_sim_jobs.py, docs/ops/reference/queue-and-locks.md, agents/results/trial-dec31/README.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
No real player has used the play-test tools since the audit changed them: the token bound, the end at a Badge, the saving first, the
interviewer's eight topics, the questions at a Badge and the authorized job were tried with stand-ins only. The owner said yes on Dec 31
to three real games on one cloud machine, today only.

## Expected outcome
The next session's first play test does not begin with a fault of the tools: what the trial showed is written down, with its cost, and
the approval is gone again when it is over.

## Proposed change
- An entry `trial-dec31` under `spending.rounds` (both kinds that start players, one machine, until Dec 31, 19:00 UTC, the owner's words)
  and one job, `trial-dec31`: three types, starter 0, Haiku at high effort, 2,500 thousand weighted tokens a game, the end at the 2nd
  Badge, a moment after which no session starts.
- The tests that hold the approval's state say the new state in the same commit; the reference page is written again.
- When the trial is over, the job and the entry leave, the tests go back to what they said, and `agents/results/trial-dec31/README.md`
  says how the games went, what of the tools worked, what did not, and what it cost.

## Accepted when
- `python3 agents/orchestrator/job_auth.py list` names the one job and, on its branch, that it could start; no other job can start.
- After the trial the settings, the list and the tests are byte for byte what they were before it.
- The trial's page names every fault it showed, each with its ticket.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: 3 short games [Three types, only to the 2nd Badge. Shows that starting, saving, questions and collecting work before your next session relies on them.] (ledger O99, 12:16 UTC). Heavily recommended: Haiku, high [For the trial of three games, one cloud machine, to the 2nd Badge, each game limited to 2.5 million tokens, valid today only.] (ledger O126, 12:43 UTC)."
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: proposed to approved. the owner's yes is recorded (O99 and O126, Dec 31)
- 2026-12-31, orchestrator: approved to implementing. TLS-130 and TLS-287, which share its paths, are merged and in review
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit b7568a2f94ee7bf9abfce8689427dbdf51e54dfc: Both points are put right: the five-hour hold is 0.85 again and the test pins all fourteen settings. The weekly 0.98 is stricter than the owner's no-mark word for the week ending today.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. First look: fix (the job had raised the five-hour mark to 0.95 without the owner's word: the orchestrator's slip, found before anything started). The owner's words for the weekly mark: docs/HANDOFF.md, 'The weekly mark was taken off that day, on the owner's word, for the week that ends on Dec 31', and the ledger, O96. The reviewer's notes: one machine and no second start before 17:15 UTC are held by the rule alone; a game can end over its 2.5 million by its last session; the interviewer's calls are not counted in it. The ticket stays in review until the trial is over and its entry has left the files.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, code-reviewer: A second look for the guard 'approvals' at the small landing's commit 4a5460de: approve over agents/config/resources.yaml, agents/orchestrator/authorized_jobs.json and agents/orchestrator/queue.json. What may now start and was refused before is the one players job trial-dec31 (with its round entry, until Dec 31) and five script-only parts of the story check of b7568a2f on up to five check machines; nothing is newly refused.
- 2026-12-31, orchestrator: The reviewer's points beside that word: the words in the five new jobs are the owner's (O82 and O83 of the audit's ledger), but not those of the ten earlier jobs of that kind, as the orchestrator had written to it; the trial's branch is cut from the audit branch, whose sources are those of the job's commit, not from dev. The five parts are planned for the next landing's candidate, not for this small landing, which asks for no story check.
- 2026-12-31, code-reviewer: verdict accept for commit 18d386e6fe726b8e76ff62be02daea0a8c1aa3db: The page's dollar figure, turn wording, TLS-293 row and the two aides are put right, TLS-293 now says what happened and needs a test that can fail, and the machine's 0.32M stands in the page and the rounds table.
- 2026-12-31, orchestrator: The line above: the reviewer's own words, at the trial's closing commit; the look before it asked for two corrections (a dollar figure, a sentence of TLS-293), which are made.
- 2026-12-31, qa-release: verdict ready for commit 18d386e6fe726b8e76ff62be02daea0a8c1aa3db: QA at 18d386e6: the settings, the job list and their tests are back to their state before the trial, apart from TLS-264's and TLS-243's additions; the page's table matches its files and the trial branch; its tool faults have tickets. One sentence on the last commit's author is wrong.
- 2026-12-31, orchestrator: The line above: QA's own words. The sentence on the last commit's author is put right in the commit after this one, on QA's own finding: the machine's last commit is the keeper's second round, and the name it carries is that of the commit before it.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
