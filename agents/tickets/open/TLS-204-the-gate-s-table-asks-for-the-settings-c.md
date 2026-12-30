---
id: TLS-204
team: tools
owner_team: engineering
title: The gate's table asks for the settings check for a `.claude` folder written in any case
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ah.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that two reviews of TLS-174 found, of the kind the owner's answer O27 names: it makes the gate ask for MORE (the settings check for a `.claude` folder written in any case) and for less nowhere; filed after that answer and approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them (page 3 of the questions); its paths name no frozen surface of the audit (not .claude/settings.json itself: the table that says which checks a change of it asks for). It waits for TLS-174 and TLS-177, which hold the same files.
- 2026-12-30, orchestrator: From QA of TLS-174 (Dec 30, at 12f784b2), its one should-fix, for this ticket's builder: a script without a file ending that begins with #! under agents/results/ is read whole by the settings check (check_config.set_elsewhere finds 'it holds --model' in a made-up agents/results/a/run) and asks for no settings check at the gate (pre_push.needed gives 3 checks, config not among them); test_routing's settings_check_reads() takes any #! file outside NOT_READ, so a later push that holds such a file and runs the orchestrator's tests would fail on it. No such file exists today. It is the third gap of the table beside this ticket's two (the folder in capitals, the heads): close it here, with a test that fails without it.
- 2026-12-30, orchestrator: The third gap named in the line above belongs to what this ticket builds, although the section 'Accepted when' cannot be written again after the approval (the tool: 'its sections are written only before it is approved'): a made-up agents/results/a/run, a script without a file ending, asks for the settings check, shown by a new test that fails without the change; a stored record there that the settings check does not read (notes.md, data.csv, a .json record) asks for no more than before. If the table's patterns cannot name a file without an ending, this part is not built, the other parts are, and the builder's report says what the pattern function would need. The reviewer reads the change against this line too.
- 2026-12-30, the orchestrator: assignee set to 'coder-138' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
