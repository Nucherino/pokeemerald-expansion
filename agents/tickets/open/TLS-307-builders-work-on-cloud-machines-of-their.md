---
id: TLS-307
team: tools
owner_team: engineering
title: Builders work on cloud machines of their own, five at once from the pool the check machines use
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: The owner, Jan 1, 2027, to three options for faster development: "Option 2 seems ideal, we can also increase the number of builders if we are creating new cloud machines. Make it a standing yes standard for option 2 moving forward." And to the question of the number: "Yes, set the number to five builders at once, sharing the pool of five machines with the check machines, make this the standard going forward with a standing yes approval from me"
size: hard
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: agents/orchestrator/, agents/config/resources.yaml, agents/config/test-routing.yaml, .githooks/, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/, CLAUDE.md, agents/README.md, tests/tools_check.py, agents/results/rounds.md
assignee: senior-coder-1
reviewer: tools.reviewer-2
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 tests/tools_check.py; python3 tests/docs_check.py; one real run on one machine
tokens: 0
---

## What
Three builds on one 4-core machine slow each other, and the rule held builders to three. The owner set the standard on Jan 1, 2027: each builder on a cloud machine of its own, five at once at most, counted in one pool of five machines with the check machines, as a standing yes with no end day. Nothing for it is built: there is no brief for a builder's machine, no branch of its own, no kind of job in the queue, and the spending approval (agents/config/resources.yaml) names only the check machines.

## Expected outcome


## Proposed change
1. A brief for a builder's machine beside agents/orchestrator/CHECKER.md: it builds one ticket in a fresh checkout, runs the ticket's own tests, has a second agent review the change (at most two fix rounds, each only on a reviewer's must-fix), and publishes one branch of its own (claude/build-slot-N) with the commits and a short report file; it writes no ticket file, sends no message and never pushes to dev or master. 2. The hook and the push gate refuse a builder's machine any branch but its own, as they do for a check machine. 3. A kind of job for it in the queue and an entry in the spending approval written from the owner's words, so that builders and check machines together never hold more than five pool slots; the orchestrator's count of builders follows it. 4. A script that lists the machines' branches, says which have published, and merges the accepted ones into a landing branch in the order given, stopping at a conflict. 5. The first run is one machine with one small ticket, then five. Its time and tokens are measured and written into agents/results/rounds.md, and the estimate given to the owner (a batch of eight tickets in about three hours) is put right by it.

## Accepted when
The tests that fail without the change: in the orchestrator's tests, the queue refuses a sixth machine when builders and check machines together hold five, and the gate refuses a push from a builder's slot to any branch but its own. One real run on one machine built a small approved ticket, published its branch and was merged here; its minutes and weighted tokens are recorded. The documents (CLAUDE.md, agents/teams/README.md, docs/WORKFLOWS.md, the engineer's guide) say the same as the scripts.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'agents/orchestrator/, agents/config/resources.yaml, agents/config/test-routing.yaml, .githooks/, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/, CLAUDE.md, agents/README.md, tests/tools_check.py, agents/results/rounds.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 tests/tools_check.py; python3 tests/docs_check.py; one real run on one machine' (it was '-').
- 2027-01-01, the orchestrator: depends_on set to 'TLS-306' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, to three options for faster development: "Option 2 seems ideal, we can also increase the number of builders if we are creating new cloud machines. Make it a standing yes standard for option 2 moving forward." And to the question of the number: "Yes, set the number to five builders at once, sharing the pool of five machines with the check machines, make this the standard going forward with a standing yes approval from me""
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: depends_on set to '-' (it was 'TLS-306').
- 2027-01-01, orchestrator: depends_on taken out: the scripts do not need the split of TLS-306; only the first real run follows both. The two tickets share no path now.
- 2027-01-01, the orchestrator: assignee set to 'senior-coder-1' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, senior-coder-1: Built in three rounds on branch t/TLS-307 (nine commits, tip 8af751916bf761903402a3f24c4dd28e73870fdc; the commit messages were reworded by the orchestrator to name no model, the files are the same as the reviewed tip). The brief agents/orchestrator/BUILDER.md, the script build_parts.py (publish, list, merge), the queue's kind ticket-build and the spending entry builders, one pool of five slots with the check machines, the hook and the gate refuse every push from a builder's machine but a fast-forward of its own branch claude/build-slot-N. Own runs: test_build_parts.py 16 of 16; check_config 0 faults; reference.py --check 0 differ; tools_check 257 OK; docs_check 0 missing. Not done: the real run on one machine, then five (the orchestrator's, after the landing).
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-2' (it was '-').
- 2027-01-01, tools.reviewer-2: verdict accept for commit 8af751916bf761903402a3f24c4dd28e73870fdc: Review in three passes. Pass 1: three must-fix (a file added and removed again inside the work passed the path check; picture 1 and guide 14 of the engineer's guide), all put right in round 2 and checked. Pass 2: accept, no must-fix, three should-fix (the seat of a builder's session; a report's start that hides a commit; odd text in a report), done in round 3. Pass 3: accept, no must-fix. Tried: 3000 random sequences of queue events never held more than 5 slots; real pushes from a builder's checkout to dev, master, other slots, tags: all refused; the new tests fail without the change (8 of 16 on the last round's code alone). Not checked: anything on a real cloud machine.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict not-ready for commit 35f603fc995751d628b1a0118b81248ebbfa0a42: QA of the batch (35f603fc): nothing blocks landing the code (no must-fix; a builder's checkout is refused every push but a fast-forward of its own branch; publish, list and merge refuse files outside the paths; 2000 random queue runs never held more than 5 slots; earlier limits and spending entries unchanged), but the ticket's real run on one machine, with minutes and tokens, is not done: not ready to close. Four should-fix lines on the brief and on open tickets that name the old test file. Report: agents/work/ideas-1/reviews/qa-batch12.md
- 2027-01-01, qa-release: verdict not-ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1: not ready to close: tests pass and builders have run, but agents/results/rounds.md has no minutes or weighted tokens for them yet (the orchestrator writes the rows at the phase's end from its usage notes).
