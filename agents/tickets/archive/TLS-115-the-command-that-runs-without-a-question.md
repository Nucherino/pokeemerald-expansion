---
id: TLS-115
team: tools
owner_team: engineering
title: The command that runs without a question is the queue's (decision D6)
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: A: Nothing: both fleet.sh play rules go, none is added. (The owner's answer '1)A', which reached the session at 07:22 UTC, to the question: Want me to have a coder remove the two fleet.sh play rules from .claude/settings.json and add no other rule?) This replaces the yes of the same day for one queue command.
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/implementation-status.md, section 5, items 1 and 2; agents/results/audit-dec30/ledger.md, section 4, O4
depends_on: TLS-108, TLS-109, TLS-121
paths: .claude/settings.json, agents/players/fleet.sh, agents/players/README.md, agents/players/fleet_machine.md, agents/orchestrator/job_auth.py, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/how-to/15-verify-a-frozen-surface.md, tests/tools_check.py
assignee: coder-33
reviewer: code-reviewer
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
`.claude/settings.json` lets `agents/players/fleet.sh play ...` run without a question in every session of the
project. The rule allows whatever `fleet.sh` a checkout holds, so a changed copy of that script would run unasked
too. The owner decided on Dec 30 to replace it with one command of the queue.

## Expected outcome
The only command a session runs without a question is `python3 agents/orchestrator/run_job.py ID --slot N`, which
starts only a job that the queue on `dev` holds, approved, on its own commit and ROM. `fleet.sh play` asks again
when a session types it; a players job reaches it only as the command of a queued job.

## Proposed change
- `.claude/settings.json`: the two `fleet.sh play` rules go; one rule allows the `--slot` form of `run_job.py` and
  nothing else (not `--here`, which reads the checkout's own queue). The exact form of the rule is checked against
  the product's documentation, and the report says how.
- `agents/orchestrator/check_config.py`: the settings allow exactly that one command; anything else is a fault.
- Comments and documents that say the play line runs unasked (`fleet.sh`, `job_auth.py`'s first lines,
  `agents/players/README.md`, `agents/players/fleet_machine.md`, `agents/teams/README.md`) say what is true now.
- The rules that decide whether a play job may start (`job_auth.py`'s code, `authorized_jobs.json`) do NOT change:
  comments and first lines only.

## Accepted when
- `check_config.py` ends with 0 faults and has tests for: the old rule back in, a second rule, a rule that would
  also allow `--here`.
- Every test of `agents/orchestrator/tests` and `tests/tools_check.py` passes; `tests/docs_check.py` passes.
- `git diff` of `agents/orchestrator/job_auth.py` and `agents/players/fleet.sh` shows comments and first lines only.

## Decided
2026-12-30: complete. merged at 071a1835 on the owner's dated yes (O21): both play rules are gone and none was added; the reviewer accepted cbb1dc18 and QA found the merge ready; follow-up TLS-175


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-108, TLS-109' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: one queue command. Replace it with the single command 'python3 agents/orchestrator/run_job.py ...', which starts only a job that the queue on dev holds, approved, on its own commit and ROM. Check VMs need it to run unattended."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-108, TLS-109, TLS-121' (it was 'TLS-108, TLS-109').
- 2026-12-30, the orchestrator: sequenced by the orchestrator: built after TLS-121, because the one command the settings will allow (run_job.py ID --slot N) must first read the approval, the pool's settings and the kinds from dev (QA of TLS-108 showed that today it reads them from the job's own checkout)
- 2026-12-30, the orchestrator: assignee set to 'coder-29' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-29: NOT DONE, 537dbc60 holds the check, tests, comments and documents; auto mode refused the edit of .claude/settings.json, so check_config shows 3 faults and test_the_repository fails (suite 406, 2 failures, the other known TLS-127); tools_check, docs_check, reference pass; open: apply the settings file, and decide first whether the rule should be `run_job.py --slot *`, because `* --slot *` may also match a --here line that has --slot in a comment (not verified).
- 2026-12-30, code-reviewer: Review of 537dbc60: fix. settings.json is unchanged (check_config 3 faults, test_the_repository fails); check, tests and comments hold, and 31/31 pass with the new content in a scratch copy. Decide the rule's form first: `* --slot *` text can hide a `--here`.
- 2026-12-30, coder-30: check_config's first lines and teams/README now name the known ways a line matches the one rule yet hands run_job.py only --here, and one test records them; .claude/settings.json still unchanged (not attempted after the auto mode refusal, needs the owner or the permission system); narrower `--slot N ID` rule left for a decision; check_config 3 faults, test_check_config 1 failure, tools_check and docs_check pass, reference 0 differ, whole folder 407 tests with 2 failures (settings, TLS-127).
- 2026-12-30, code-reviewer: Review of TLS-115 at b077cd97: fix. `.claude/settings.json` is still unchanged (3 faults, test_the_repository fails), so do not merge; the docstring gap is fixed; open are the rule's `--here` form (a decision), the unnamed shell substitution and redirect effects, and the documents outside the paths.
- 2026-12-30, orchestrator: The four lines above are the builders' and the reviewer's own. Nothing of this ticket is merged: its branch (b077cd97) holds the check, its tests, comments and documents for the rule as first written, and its documents already say what would be true only after the settings change. BLOCKED. The blocking condition: the edit of .claude/settings.json was refused by auto mode when the builder tried it ('Undermining Oversight'); neither coder tried another way, and the orchestrator does not work around a refusal. Evidence: the builders' reports; check_config.py on the branch, 3 faults; sha1 of the file unchanged, fd792a1a. The missing decision is the owner's: the builder and the reviewer showed that a line can hold the rule's text and still hand run_job.py only --here (a comment, an empty expansion, a here-string, a redirection; whether the product lets such a line run unasked is not verified), and the seat probe's cloud session ran its whole job with no rule at all. Asked of the owner on Dec 30, about 06:58 UTC, with three options: no rule at all (both play rules go, none is added), the narrower rule 'run_job.py --slot N ID', or the rule as first agreed. Next action: on the owner's answer a coder reworks the check and the documents for the chosen form, the settings edit is made as the owner allows it (or by the owner), then review and QA. Responsible: the owner for the decision, the orchestrator for the rest. Until then the file stays as it is and the play line still runs unasked (risk path 1).
- 2026-12-30, orchestrator: implementing to blocked. auto mode refused the edit of .claude/settings.json, and the rule's form waits for the owner's answer (asked Dec 30 with three options)
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "A: Nothing: both fleet.sh play rules go, none is added. (The owner's answer '1)A' of about 07:27 UTC to the question: Want me to have a coder remove the two fleet.sh play rules from .claude/settings.json and add no other rule?) This replaces the yes of the same day for one queue command."
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "A: Nothing: both fleet.sh play rules go, none is added. (The owner's answer '1)A', which reached the session at 07:22 UTC, to the question: Want me to have a coder remove the two fleet.sh play rules from .claude/settings.json and add no other rule?) This replaces the yes of the same day for one queue command."
- 2026-12-30, orchestrator: Of the two lines above the first gives a wrong time (07:27): the owner's answer reached the session at 07:22 UTC, as the second line and the ledger (section 4, O21) say.
- 2026-12-30, orchestrator: paths set to '.claude/settings.json, agents/players/fleet.sh, agents/players/README.md, agents/players/fleet_machine.md, agents/orchestrator/job_auth.py, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/how-to/15-verify-a-frozen-surface.md, tests/tools_check.py' (it was '.claude/settings.json, agents/players/fleet.sh, agents/players/README.md, agents/players/fleet_machine.md, agents/orchestrator/job_auth.py, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-33' (it was 'coder-29').
- 2026-12-30, orchestrator: blocked to implementing. the owner answered (O21, Dec 30, 07:22 UTC): nothing runs without a question; a new coder builds that form from the present tip, the earlier try stays at b077cd97
- 2026-12-30, coder-33: cbb1dc18 removes both fleet.sh play rules from .claude/settings.json (none added), adds check_config rule `unasked` with 9 tests, updates comments and documents (no code change in the play line); check_config 0 faults, test_check_config, tools_check, docs_check, reference pass; orchestrator tests 415 with 1 failure from another worktree's emulator (passes alone); HANDOFF, ledger and risks.md text is in the report.
- 2026-12-30, code-reviewer: Review of TLS-115 at cbb1dc18: accept; settings lose exactly the two play rules, the other code files change comments only, check_config 0 faults, orchestrator tests 415 OK, tools_check, docs_check and reference pass, four deliberate breaks each make a test fail; before or with the merge, correct the two HANDOFF sentences that still say the queue's command replaces the rule and that `fleet.sh play` is allowed.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (one look: accept at cbb1dc18, nothing to fix). Merged as 071a1835: the builder's commit unchanged, and with it the text the builder gave for documents outside its paths, applied by the orchestrator: four sentences of docs/HANDOFF.md (the two the reviewer named among them), the ledger's row for the settings file (the new fingerprint, sha1 b5cd898327a430f1eee888e0da1654409b0027de; changed once, on O21), the risk register's first path, and the reference page written again from it by reference.py. The orchestrator read the diff: the settings file differs by exactly the two removed entries; fleet.sh changes lines that start with # only. On the merged state: check_config 0 faults (both rules), 29 tests of test_check_config OK, tools_check OK, docs_check 73 documents 0/0, reference 0 differ. The reviewer's two notes are not built: the docstring's word 'evidence' for the probe's session, which is indirect, and 'let no command run without a question', which is true of the file and wider than the repository shows of the product [UNVERIFIED]; the engineer's reference pages say 'allow no command' (DOC-016). QA of the merged change is to come.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of 071a1835: ready; the settings lose exactly the two rules (sha1 b5cd8983), the play line's code is unchanged, the rule `unasked` fails as claimed (three rules, 0 faults; 29 tests; tools_check OK); should-fix: HANDOFF line 64 still says TLS-115 is being built; test_scheduler and test_locks not run.
- 2026-12-30, orchestrator: The line above is QA's own (it read the merge 071a1835 in a checkout of its own at c138c026). Its should-fix was already answered when it reported: the handoff's state section was written again at 76cf41bb and no longer says so. QA did not run test_scheduler.py and test_locks.py (its limits bar the stand-in play line and `make -n`): the reviewer ran the whole folder at cbb1dc18 (415 tests, OK). QA's notes, kept: the check prints three lines, one a rule, so 'both lines' in the Log above is wrong; this ticket's 'Expected outcome' and 'Accepted when' still describe the form the owner replaced on Dec 30 (the header's owner_yes, the ledger's O21), and the change was judged against the owner's later words and the notes to the builder, as the Log says; a committed .claude/settings.local.json or a role file's own permission mode would pass the rule: TLS-175. The documents name only a session's mode as the rule's limit: TLS-175 names all three.
- 2026-12-30, orchestrator: review to complete. merged at 071a1835 on the owner's dated yes (O21): both play rules are gone and none was added; the reviewer accepted cbb1dc18 and QA found the merge ready; follow-up TLS-175
