---
id: TLS-112
team: tools
owner_team: engineering
title: A check may be made of parts run on several machines: the story check first
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best for us: Claude check VMs. I start up to 5 script-only cloud sessions through the queue, each playing 4 types at once: about 15 minutes instead of 100. Estimated 0.1-0.3M weighted tokens per machine for its caretaker. Works today. I record your dated yes and the spending approval in the settings.
size: hard
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/audit-dec30/ledger.md, section 4, O2; agents/results/checks/6eb092b0315dae1be9f48e2ed2bbeff0f248638b/ (18 checks in about 27 minutes of running time; the story check takes about 100 more)
depends_on: TLS-107
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/config/test-routing.yaml
assignee: senior-coder-1
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/pre_push.py --list; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
The story check plays 18 types, four at a time, in about 100 minutes on one machine; every other check together
takes under half an hour. The gate knows a check only as one command with one record, so the story check cannot
be shared out over machines.

## Expected outcome
A check whose table entry names `parts` can be run as N parts, each on its own machine, each writing a record of
its own; the gate counts the check as passed when it holds either the whole record, as today, or a full set of
part records that fit together. Nothing weaker than today passes.

## Proposed change
- `agents/config/test-routing.yaml`: a check may name `parts`, a list of words its command can be run with. The
  story check names the 18 types. `parts` belongs to what a check is (DEFINES), so a push that adds or changes it
  is judged by the branch's table: the first push that adds `parts` needs the whole story check once more.
- `pre_push.py --only NAME --part K/N`: runs the command with the K-th of N shares of the words (a fixed rule,
  the same on every machine, shares as even as can be) and writes `agents/results/checks/COMMIT/NAME.part-K-of-N.json`:
  a record as today plus the part (K, N, its words). The rule for checks that play the ROM holds as for `--only`.
- `pre_push.py --without NAME`: every needed check but that one, and a last line that says its parts are still to
  come.
- The gate: for a needed check with `parts`, the whole record or else, for the commit the records are for, N part
  records of one N, K from 1 to N each once, every one judged like a record (its command is the table's command
  plus exactly its share, exit code 0, its lines pass, a clean tree) and all naming the ROM of the build's record.
  A set with a part missing, twice, of another N, with words that are not its share, of another commit or another
  ROM is refused, and the refusal says which.
- `agents/config/resources.yaml`: a kind `gate-part` (no emulators and no groups of its own, because the check
  takes its own kind's locks; 150 minutes; one command: `python3 agents/orchestrator/pre_push.py --base SHA --only
  NAME --part K/N`, each word held by the pattern), added to what the spending approval covers.

## Accepted when
- New tests in `agents/orchestrator/tests/test_pre_push.py` with a made-up repository and a stand-in check: the
  shares of 18 words for N = 1 to 6 are disjoint, complete and even; a full set passes the gate; each of the
  refusals above is a test; a push that adds `parts` is asked for the whole check by the branch's table; a part
  record is refused for a check without `parts`; `--without` leaves that check out and says so.
- The queue accepts a `gate-part` job with the command above and refuses one with another word.
- Every test of `agents/orchestrator/tests` passes. No emulator is started by the tests.
- The builder's report gives the text for docs/WORKFLOWS.md; the orchestrator puts it in with the merge.

## Decided
2026-12-30: complete. built by a coder (the branch's commits up to f8f09d54), accepted by a code-reviewer that did not build it after one fix by another coder, found ready by QA in its own checkout; merged as 03ab674c. One part was then run for real on this machine: two types in 709.1 s on the baseline's ROM (agents/results/audit-dec30/baseline/trial/)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: evidence set to 'agents/results/audit-dec30/ledger.md, section 4, O2; agents/results/checks/6eb092b0315dae1be9f48e2ed2bbeff0f248638b/ (18 checks in about 27 minutes of running time; the story check takes about 100 more)' (it was 'agents/results/audit-dec30/ledger.md, section 4, O2; agents/results/checks/6eb092b031c1e7b8a6e9c1bb6f5d5d0f0e2a5c6e/ (18 checks in about 27 minutes, the story check about 100 more)').
- 2026-12-30, the orchestrator: depends_on set to 'TLS-107, TLS-108' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: Claude check VMs. I start up to 5 script-only cloud sessions through the queue, each playing 4 types at once: about 15 minutes instead of 100. Estimated 0.1-0.3M weighted tokens per machine for its caretaker. Works today. I record your dated yes and the spending approval in the settings."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/config/test-routing.yaml' (it was 'agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/config/test-routing.yaml, agents/config/resources.yaml').
- 2026-12-30, orchestrator: depends_on set to 'TLS-107' (it was 'TLS-107, TLS-108').
- 2026-12-30, orchestrator: decided by the orchestrator, Dec 30: the queue's kind gate-part (the last line of 'Proposed change' and the second line of 'Accepted when') is built in TLS-114 with the rest of the check machines, not here. Reason: agents/config/resources.yaml is being changed by TLS-108, and the tool does not let two tickets be built on one path. This ticket is the gate alone: parts in the table, --part, --without, and the gate's judgment of a set of part records
- 2026-12-30, orchestrator: assignee set to 'senior-coder-1' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: decided by the orchestrator, Dec 30, after reading how the gate uses DEFINES: parts does NOT join DEFINES. A check whose definition differs between the pushed table and the branch's table can only be left out by a second party (--skip), and the owner's rule for the landing is real records for all 19 checks, no skips. Instead: a whole record is judged as today and satisfies both tables; a set of part records counts only when the branch's own table (the older one) names the same parts for that check. So the push that adds or changes parts is judged by a whole record, as the ticket's first bullet wants, without any skip. Also decided: when a whole record exists for the commit it alone is judged and the part records are not consulted; and for a check with parts, the number its pass line counts must be the number of words it was run with (all of them for a whole record, the share's for a part)
- 2026-12-30, code-reviewer: built by senior-coder-1 (abdd2459): parts in the routing table (the story check's 18 types), one share rule for runner and gate (every N-th word from the K-th on), --only NAME --part K/N with a record NAME.part-K-of-N.json, --without NAME, and the gate's judging of a set. First review: accept; no way found to get a set through with a share not run; five of six one-line breaks of the rule were caught by the tests, the sixth (a gate that never asks for the last part) was not; a record with lines that are not lists ended the gate in a traceback. Fixed by coder-13 (f8f09d54): the last part of a set is tested for N = 2, 3, 5 and fails against the broken gate; such a record is refused in one sentence. Second review: accept; 44 gate tests OK; the whole folder 230 tests with the one known load failure. Notes kept for later tickets: a record that is not UTF-8 still ends in a traceback (the push is refused); a number inside judged_on is dropped as before. Merged as 03ab674c with the text for docs/WORKFLOWS.md. After the merge: test_pre_push.py 44 OK, docs_check 0 faults, check_config 0 faults, --list 19 of 19. No real part has been run
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of the merged commit 03ab674c, read at 69fd24e5 in a checkout of its own: READY. No must-fix, no should-fix. 44 gate tests OK; own attacks on part sets in made-up repositories (a part missing; fewer words in the part, the lines or the command; broken record shapes; sets of two N together; another commit or ROM; the same push adding, reordering or dropping parts; a skip by someone who is no second party) were all refused with a reason, with one traceback that the Log already knows (a record that is not UTF-8). By reading, nothing the gate refused before is let through. Notes: the push that brings 'parts' still needs the whole story check once; a part record without a state is refused with a thin message; no part has run on a second machine, so whether another machine's build gives the same ROM is not shown.
- 2026-12-30, orchestrator: review to complete. built by a coder (the branch's commits up to f8f09d54), accepted by a code-reviewer that did not build it after one fix by another coder, found ready by QA in its own checkout; merged as 03ab674c. One part was then run for real on this machine: two types in 709.1 s on the baseline's ROM (agents/results/audit-dec30/baseline/trial/)
