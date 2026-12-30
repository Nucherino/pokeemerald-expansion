---
id: TLS-134
team: tools
owner_team: engineering
title: A round's collection does not call junk comparable
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings ev-2, ev-4, ev-6 (confirmed), ev-3 (confirmed, low)
depends_on: TLS-111
paths: agents/orchestrator/aggregate.py, agents/orchestrator/digest.py, agents/orchestrator/tests/test_aggregate.py, agents/orchestrator/tests/test_digest.py
assignee: coder-51
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
`aggregate.py` takes any text as a commit or a ROM's hash, so games that agree on "x" read as comparable; it
says "comparable: yes" while planned games or jobs are missing; a second row with one run's name in the table of
games silently replaces the first. `digest.py --check` passes when its count of answers differs from the
manifest's.

## Expected outcome
Only 40 hex digits are a commit or a hash, a round with something missing is of unknown comparability, a run
named twice is a fault, and a count that differs fails the check.

## Proposed change
- `aggregate.py`: a commit or a ROM's hash is 40 hex digits; anything else is named as a fault of the game's row and is never compared. `comparable` is unknown, not yes, while a planned game or job is missing. A run named twice in the table of games is a fault that names both rows; neither replaces the other.
- `digest.py --check` fails when its count of answers is not the manifest's.
- No stored manifest, digest or result is rewritten: the stored round r4 must collect to the manifest that is stored.

## Accepted when
- A test for each that fails on today's scripts; the stored round r4 still collects to the stored manifest.

## Decided
2026-12-30: complete. built by coder-51 (`b84435a2`), accepted by a reviewer that did not build it; its documents written by doc-keeper-40 and accepted by another reviewer; merged on the audit's branch as `a1c7ef4b`; QA in a checkout of its own: READY, the 4 new tests fail on the old scripts and the stored round r4 collects to the stored manifest unchanged. Not yet on `dev`: the second landing brings it. A clean run of the whole test folder is owed with that landing (three load failures outside this change, TLS-127). Follow-ups in TLS-152.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: From the leads' audits of Dec 30: this ticket also belongs to the balance group and the player-experience group in the registry (the digest and the collection the leads read); TLS-152 and TLS-155 build on it.
- 2026-12-30, orchestrator: section 'Proposed change' written.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-51' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-51: TLS-134 built (b84435a2): only 40 hex digits are a commit or ROM hash, a round with a planned game or job missing is not "comparable: yes", a run named twice in the table is a fault, and digest --check fails on a count that is not the manifest's; 4 new tests fail on the old scripts and pass now (27 of 27), r4 check, docs and reference checks as before, stored r4 files unchanged; whole orchestrator folder 441 tests with only the 3 known load failures (TLS-127).
- 2026-12-30, code-reviewer: Review of TLS-134 at b84435a2: accept. Four faults reproduced in made-up rounds, each new test fails without its change, r4 files unchanged; folder of tests 441 run, only the three known TLS-127 failures; docs text still to be added at the merge.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own. The reviewer's two notes are not put right here and go to the next tickets on these scripts: when a junk value makes a round's comparison unknown, the GAP line still says the commit and the ROM are 'not recorded' although something was recorded (the FAULT line above it gives the real reason); and one junk value turns a visible 'no' (two different real commits) into 'unknown', so TLS-152 must not read unknown as 'no difference seen'. The documents (docs/WORKFLOWS.md, 'A round's evidence', and docs/ops/reference/evidence-manifest.md) are written on the integration branch by a writer and read by another reviewer before the merge.
- 2026-12-30, doc-keeper-40: TLS-134: WORKFLOWS 'A round's evidence' and the manifest page now give the 40-hex rule, not comparable while something is missing, the doubled run, `report_lines` and digest's count check. Tutorial 3: a FAULT line can also mean a file holds what cannot be right (the builder said learn needed nothing). The r4 check output still matches.
- 2026-12-30, code-reviewer: Review of the documents of TLS-134 at d3d94019: accept. The 40-hex, missing, doubled-run and count-check sentences held in made-up rounds, the r4 --check output matches the pages, and 27 tests pass.
- 2026-12-30, orchestrator: The two lines above are the documents' writer's own words for this ticket, from its report, and the documents' reviewer's own line. Merged on the audit's branch as `a1c7ef4b`: the code as its reviewer accepted it (`b84435a2`; each file compared, the same), the documents as their reviewer accepted them (`d3d94019`), and the generated page of commands written by its script, in one commit. The merged tree is the integration branch's tree outside the ticket files and the records (compared: no difference). The stored round's two files have the fingerprints they had. The documents' reviewer's note on guide 13 (its 'If it fails' names MISSING and FAILED lines and not FAULT, which is older than this change) goes to DOC-018's Log.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of TLS-134 at a1c7ef4b: READY; the 4 new tests fail on the old scripts, 27 pass, r4 unchanged, no made-up round newly passes; note: the script's opening text says "unknown" where differing commits give "no".
- 2026-12-30, orchestrator: The line above is QA's own. QA read the four in a checkout of its own at `7432f6ae` (the audit's branch after the four merges) and ran the whole folder of the orchestrator's tests once there: 471 tests, `FAILED (failures=2, errors=1)`, the three tests known to fail while another run's four emulators play (TLS-127); QA did not run it again on a quiet machine. A clean run of the whole folder is still owed: it comes with the checks of the second landing, which must pass before `dev` takes any of this. QA's two notes are not put right here and go to TLS-152's Log, the next ticket on this script: its opening text says that a missing game or job makes a round's comparability "unknown", where two differing commits make it "no"; and the manifest page's row on `faults` does not say that the hex letters must be small. The stored round r4 collects to the stored manifest with the old script and the new (QA compared all three).
- 2026-12-30, orchestrator: review to complete. built by coder-51 (`b84435a2`), accepted by a reviewer that did not build it; its documents written by doc-keeper-40 and accepted by another reviewer; merged on the audit's branch as `a1c7ef4b`; QA in a checkout of its own: READY, the 4 new tests fail on the old scripts and the stored round r4 collects to the stored manifest unchanged. Not yet on `dev`: the second landing brings it. A clean run of the whole test folder is owed with that landing (three load failures outside this change, TLS-127). Follow-ups in TLS-152.
